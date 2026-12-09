"""Multimodal evidence (Session 6): recordings, video and images become text the AI can reason over,
every line tagged with where it came from: [00:15] in a recording, [frame 2] in a video, [image] in a photo.

    python -m app.multimodal data/media/promoter_interview.wav

- Speech-to-text and vision models INTERPRET a file, so what they return is SOFT evidence.
- What your code MEASURES (e.g. counting pixels of a colour in part of an image) is HARD evidence.
- Each file is read once; the result is saved next to it as <file>.extracted.json and reused, because reading
  media is slow and costs money. Those saved results also let the app run offline (MODEL=mock).
Add your own media to data/media/ and your own measurements below.
"""
from __future__ import annotations

import base64
import io
import json
import sys
from pathlib import Path

from PIL import Image, ImageSequence

from app.llm import chat
from app.models import Source

MEDIA = Path(__file__).resolve().parent.parent / "data" / "media"
AUDIO, VIDEO, IMAGES = {".wav", ".mp3", ".m4a"}, {".gif"}, {".png", ".jpg", ".jpeg"}
FRAME_EVERY = 1          # describe every Nth video frame; for a real video, one frame every 10 seconds or so
VISION_PROMPT = ("Describe only what is visible that matters to a financial investigation: people, vehicles, "
                 "stock, signs and names. One or two plain sentences. Do not guess.")


def describe(img: Image.Image) -> str:
    """A vision model's description of one image, through the one LLM door (so it is costed and budgeted)."""
    buf = io.BytesIO()
    img.convert("RGB").save(buf, format="PNG")
    url = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    reply = chat([{"role": "user", "content": [{"type": "text", "text": VISION_PROMPT},
                                               {"type": "image_url", "image_url": {"url": url}}]}], purpose="vision")
    return (reply["content"] or "").strip()


def transcribe(path: Path) -> list[dict]:
    """Speech to text with time stamps, on a CPU laptop (pip install faster-whisper)."""
    try:
        from faster_whisper import WhisperModel
    except ImportError as e:
        raise RuntimeError("Install faster-whisper to transcribe audio: pip install faster-whisper") from e
    segments, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(str(path))
    return [{"locator": f"{int(s.start) // 60:02d}:{int(s.start) % 60:02d}", "text": s.text.strip()} for s in segments]


def _read(path: Path) -> list[dict]:
    ext = path.suffix.lower()
    if ext in AUDIO:
        return transcribe(path)
    if ext in VIDEO:
        frames = list(ImageSequence.Iterator(Image.open(path)))
        return [{"locator": f"frame {i + 1}", "text": describe(f)} for i, f in enumerate(frames) if i % FRAME_EVERY == 0]
    if ext in IMAGES:
        return [{"locator": "image", "text": describe(Image.open(path))}]
    raise ValueError(f"Unsupported media type: {path.name}")


def extract(path: str | Path) -> Source:
    """The AI's reading of one media file, as SOFT evidence with located lines (saved, so read only once)."""
    path = Path(path)
    saved = path.with_name(path.name + ".extracted.json")
    if saved.exists():
        data = json.loads(saved.read_text(encoding="utf-8"))
    else:
        data = {"title": f"AI reading of {path.name}", "segments": _read(path)}
        saved.write_text(json.dumps(data, indent=2), encoding="utf-8")
    lines = "\n".join(f"[{s['locator']}] {s['text']}" for s in data["segments"])
    kind = "audio_transcript" if path.suffix.lower() in AUDIO else "media_description"
    return Source(id=f"media:{path.stem}", kind=kind, content=f"{data['title']}\n{lines}")


def count_colour(path: str | Path, rgb: tuple[int, int, int], box: tuple[int, int, int, int]) -> int:
    """HARD evidence starts here: code measures the image itself (pixels of one colour inside a box)."""
    return list(Image.open(path).convert("RGB").crop(box).get_flattened_data()).count(tuple(rgb))


def all_media(folder: Path = MEDIA) -> dict[str, Source]:
    files = [p for p in sorted(folder.glob("*")) if p.suffix.lower() in AUDIO | VIDEO | IMAGES]
    return {s.id: s for s in map(extract, files)}


if __name__ == "__main__":
    for target in sys.argv[1:] or [str(MEDIA)]:
        found = all_media(Path(target)).values() if Path(target).is_dir() else [extract(target)]
        for s in found:
            print(f"--- {s.id} ({s.kind}, {'HARD' if s.hard else 'SOFT'})\n{s.content}\n")

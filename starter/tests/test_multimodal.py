"""Multimodal evidence: what an AI hears or sees is SOFT and located; what code measures is HARD."""
import shutil

import pytest

from app import llm, multimodal
from app.models import Source


def test_saved_readings_are_reused_located_and_soft(monkeypatch):
    monkeypatch.setattr(multimodal, "chat", lambda *a, **k: pytest.fail("no model call expected"))
    s = multimodal.extract(multimodal.MEDIA / "promoter_interview.wav")
    assert s.kind == "audio_transcript" and not s.hard
    assert "[00:15] Promoter: Narmada Foods has nothing to do with my family." in s.content
    assert "[frame 2]" in multimodal.extract(multimodal.MEDIA / "warehouse_walkthrough.gif").content


def test_code_measurements_of_an_image_are_hard():
    shed3_yard = (340, 150, 600, 330)
    tanker_pixels = multimodal.count_colour(multimodal.MEDIA / "satellite_2026-11-08.png", (232, 118, 22), shed3_yard)
    assert tanker_pixels // (22 * 9) == 8                        # eight tanker trucks, counted by code
    assert Source(id="sat", kind="measurement", content="8 tankers at Shed 3").hard


def test_a_new_image_is_read_by_the_model_once_and_saved(tmp_path, monkeypatch):
    img = tmp_path / "yard.png"
    shutil.copy(multimodal.MEDIA / "satellite_2026-11-08.png", img)
    calls = []
    monkeypatch.setattr(multimodal, "chat", lambda m, purpose: calls.append(purpose) or {"content": "Tankers parked."})
    assert "[image] Tankers parked." in multimodal.extract(img).content
    multimodal.extract(img)
    assert calls == ["vision"] and (tmp_path / "yard.png.extracted.json").exists()

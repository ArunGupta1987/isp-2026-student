"""Contradictions (Sessions 3-4): the AI finds them; code checks them; a named person confirms them.

    python -m app.contradictions

The AI reads all your evidence together (numbers from tools, documents, recordings, video, images) and reports
pairs of statements that cannot both be true, quoting each exactly. Code then checks every quote against its
source and throws out any it cannot find (an invented quote is the most common AI error). A contradiction is
HARD only if every source it cites is HARD, and it should change a decision only after a person confirms it
(record that with the reviewer feedback in app/feedback.py).
"""
from __future__ import annotations

import json

from pydantic import ValidationError

from app.llm import chat
from app.models import Contradiction, Source

PROMPT = """You are a skeptical analyst. Read ALL the evidence together: numbers, documents, transcripts of
recordings, descriptions of video frames and images. Find pairs of statements that cannot both be true, or that
make each other much less believable, especially what someone SAID against what numbers, images or documents SHOW.
Quote each statement EXACTLY as written, with its locator (the text in [brackets] at the start of its line) if it
has one. Code checks every quote word for word and throws out any it cannot find.
Reply with ONLY JSON: {"contradictions": [{"id": "c1", "explanation": "...", "confidence": 0.8,
  "question": "what a person should check", "citations": [{"source_id": "...", "quote": "...", "locator": ""},
  {"source_id": "...", "quote": "...", "locator": ""}]}]}"""


def _norm(s: str) -> str:
    return " ".join(s.lower().replace("’", "'").split())


def check(c: Contradiction, sources: dict[str, Source]) -> Contradiction:
    """Code's part: two different sources, every quote really there (at its locator), strength from the sources.
    Code never decides whether two statements conflict; that is the AI's reasoning and a person's call."""
    notes = []
    if len({x.source_id for x in c.citations}) < 2:
        notes.append("needs at least two different sources")
    for x in c.citations:
        src = sources.get(x.source_id)
        if src is None:
            notes.append(f"cites a source that does not exist: {x.source_id}")
            continue
        text = src.content
        if x.locator:
            text = "\n".join(ln for ln in text.splitlines() if ln.strip().startswith(f"[{x.locator}]"))
            if not text:
                notes.append(f"no [{x.locator}] in {x.source_id}")
                continue
        if _norm(x.quote) not in _norm(text):
            notes.append(f"quote not found in {x.source_id}{' at ' + x.locator if x.locator else ''}: \"{x.quote}\"")
    if notes:
        return c.model_copy(update={"status": "rejected", "notes": notes, "strength": None})
    hard = all(sources[x.source_id].hard for x in c.citations)
    return c.model_copy(update={"status": "verified", "notes": [], "strength": "HARD" if hard else "SOFT"})


def find(sources: dict[str, Source]) -> tuple[list[Contradiction], list[Contradiction]]:
    """Ask the AI for contradictions, check each in code. Returns (verified, rejected)."""
    listing = "\n\n".join(f"[{s.id}] ({s.kind})\n{s.content[:1500]}" for s in sources.values())
    reply = chat([{"role": "system", "content": PROMPT}, {"role": "user", "content": listing}], purpose="contradictions")
    try:
        raw = [Contradiction.model_validate(x) for x in json.loads(reply["content"])["contradictions"]]
    except (ValidationError, json.JSONDecodeError, KeyError, TypeError):
        return [], []                      # an unusable answer finds nothing; it never invents a finding
    checked = [check(c.model_copy(update={"status": "proposed", "strength": None, "notes": []}), sources) for c in raw]
    return [c for c in checked if c.status == "verified"], [c for c in checked if c.status == "rejected"]


def demo_sources() -> dict[str, Source]:
    """The example case: numbers from the tools (HARD), recordings, video and images, and public web pages."""
    from app import multimodal, tools
    gst = tools.gst_turnover(**tools.MOCK_ARGS["gst_turnover"])["turnover_by_period"]
    bank = tools.bank_credit_summary(**tools.MOCK_ARGS["bank_credit_summary"])["monthly"]
    out = [Source(id="gst_turnover", kind="api_data",
                  content="GST turnover: " + "; ".join(f"{p}: INR {v / 1e5:.1f} lakh" for p, v in gst.items()
                                                       if isinstance(v, (int, float)))),
           Source(id="bank_credits", kind="api_data",
                  content="Bank credits: " + "; ".join(f"{m}: INR {v['credits_inr'] / 1e5:.1f} lakh from "
                                                       f"{v['largest_payer']} ({v['largest_payer_share_pct']}% largest)"
                                                       for m, v in bank.items()))]
    from app import web_research
    pages, _ = web_research.research("Kandla Mundra port operations September 2026")
    return {s.id: s for s in out} | multimodal.all_media() | pages


if __name__ == "__main__":
    found, refused = find(demo_sources())
    for c in found:
        print(f"VERIFIED ({c.strength}): {c.explanation}")
        for x in c.citations:
            print(f"    {x.source_id} {x.locator}: \"{x.quote}\"")
    for c in refused:
        print(f"REJECTED by code: {'; '.join(c.notes)}")

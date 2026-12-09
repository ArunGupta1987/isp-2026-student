"""Data models: the exact shape the LLM's answer must have. Pydantic checks it in code.

Replace these with your own product's models (Session 3-4). Keep them strict: if the LLM's
output doesn't fit, the agent must retry or hand the case to a human, never guess.
"""
from typing import Literal

from pydantic import BaseModel, Field


class Finding(BaseModel):
    title: str = Field(min_length=3, max_length=120)
    evidence: list[str] = Field(min_length=1, description="Facts from tool results that support this finding")
    severity: Literal["low", "medium", "high"]


class Report(BaseModel):
    summary: str = Field(min_length=10)
    findings: list[Finding]
    needs_human: bool = Field(description="True if a person must review before any action is taken")


# ---- Evidence and contradictions (Sessions 3-5) ----------------------------------------------------
# Code, never the LLM, decides which kinds of evidence are HARD. Anything an AI interprets (a transcript, a
# description of an image) or anything someone merely says is SOFT. Change this set for your own product.
HARD_KINDS = {"api_data", "document", "transaction", "measurement"}


class Source(BaseModel):
    """One piece of evidence the AI may reason over; lines can start with a locator like [00:15]."""
    id: str
    kind: str
    content: str = Field(min_length=3)

    @property
    def hard(self) -> bool:
        return self.kind in HARD_KINDS


class Citation(BaseModel):
    source_id: str
    quote: str = Field(min_length=3)
    locator: str = ""          # e.g. "00:15" in a recording, "frame 2" in a video


class Contradiction(BaseModel):
    """Proposed by the AI; checked by code (app/contradictions.py); confirmed by a named person."""
    id: str
    citations: list[Citation] = Field(min_length=2)
    explanation: str = Field(min_length=10)
    confidence: float = Field(default=0.5, ge=0, le=1)
    question: str = ""
    status: str = "proposed"   # proposed -> verified | rejected
    strength: str | None = None   # "HARD" or "SOFT", set by code from the sources
    notes: list[str] = []

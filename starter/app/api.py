"""The web API behind your React interface (web/), Session 9.

    python -m app.api            # http://localhost:8000  (serves web/dist once you have run `npm run build` in web/)

The React app never calls the model or your tools directly: it calls these endpoints, which call the same
tested Python code. Add an endpoint here (with a test in tests/test_api.py) for each new thing a screen needs.
"""
from __future__ import annotations

import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app import agent, config, contradictions
from app.feedback import record_feedback
from app.llm import ledger
from app.prompts import active_version

DIST = Path(__file__).resolve().parent.parent / "web" / "dist"
app = FastAPI(title="Agentic Finance Starter API")


class Task(BaseModel):
    task: str


class Review(BaseModel):
    task: str
    verdict: str          # approve | reject | override
    note: str = ""
    reviewer: str


@app.get("/api/status")
def status():
    s = ledger.summary()
    return {"model": config.MODEL, "prompt": active_version(), "budget_usd": config.BUDGET_USD,
            "spent_usd": s["total_usd"], "calls": s["calls"], "unpriced_calls": s["unpriced_calls"]}


@app.post("/api/run")
def run(body: Task):
    if not body.task.strip():
        raise HTTPException(422, "Give the agent a task.")
    return agent.run(body.task)


@app.get("/api/contradictions")
def contradiction_check():
    """The AI looks for contradictions across the evidence; code has checked every quote before you see it.
    A person confirms or dismisses each one through /api/feedback (task "contradiction:<id>")."""
    found, rejected = contradictions.find(contradictions.demo_sources())
    return {"verified": [c.model_dump() for c in found], "rejected_by_code": len(rejected)}


@app.post("/api/feedback")
def feedback(body: Review):
    if not body.reviewer.strip():
        raise HTTPException(422, "Every review is attributed: enter your name.")
    if body.verdict not in ("approve", "reject", "override"):
        raise HTTPException(422, "Verdict must be approve, reject or override.")
    record_feedback(body.task, body.verdict, body.note, body.reviewer)
    return {"recorded": True}


if (DIST / "index.html").exists():
    app.mount("/assets", StaticFiles(directory=DIST / "assets"), name="assets")

    @app.get("/{path:path}", include_in_schema=False)
    def spa(path: str):
        f = DIST / path
        return FileResponse(f if path and f.is_file() else DIST / "index.html")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.api:app", host=os.getenv("HOST", "127.0.0.1"), port=int(os.getenv("PORT", "8000")))

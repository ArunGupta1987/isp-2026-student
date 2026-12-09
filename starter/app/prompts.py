"""Versioned system prompts. prompts/ACTIVE names the approved version; older versions are
kept so any version can be restored (rollback)."""
from pathlib import Path

from app import config

PROMPTS_DIR = config.ROOT / "prompts"
ACTIVE_FILE = PROMPTS_DIR / "ACTIVE"


def active_version() -> str:
    return ACTIVE_FILE.read_text(encoding="utf-8").strip()


def active_prompt_text() -> str:
    return (PROMPTS_DIR / active_version()).read_text(encoding="utf-8")


def versions() -> list[str]:
    return sorted(p.name for p in PROMPTS_DIR.glob("system_v*.md"))


def next_version() -> str:
    nums = [int(Path(v).stem.split("_v")[1]) for v in versions()]
    nums += [int(p.stem.split("_v")[1]) for p in (PROMPTS_DIR / "candidates").glob("system_v*.md")]
    return f"system_v{max(nums, default=0) + 1}.md"

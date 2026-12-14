"""Tokens used per message in one Claude Code thread.

python thread_tokens.py            newest thread
python thread_tokens.py c8fbafcf   thread whose ID starts with this (dashboard > Recent Sessions)
python thread_tokens.py --test     self-check
"""
import json
import sys
from bisect import bisect_right
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "claude-usage"))
from scanner import parse_jsonl_file

KINDS = ("input_tokens", "output_tokens", "cache_read_tokens", "cache_creation_tokens")


def my_messages(path):
    """(timestamp, text) for each message a person typed."""
    found = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                r = json.loads(line)
            except ValueError:
                continue
            # shortcut: a message queued while Claude is working is logged differently and
            # counts toward the one before it; handle that record type if numbers look off.
            if r.get("type") != "user" or r.get("isMeta") or (r.get("origin") or {}).get("kind") != "human":
                continue
            content = r["message"]["content"]
            if not isinstance(content, str):
                content = " ".join(b.get("text", "") for b in content if b.get("type") == "text")
            found.append((r["timestamp"], " ".join(content.split())))
    return found


def per_message(messages, turns):
    """[new input, reply, re-read] tokens for each message: everything until the next one."""
    starts = [t for t, _ in messages]
    totals = [[0, 0, 0] for _ in messages]
    for turn in turns:
        i = max(bisect_right(starts, turn["timestamp"]) - 1, 0)
        totals[i][0] += turn["input_tokens"] + turn["cache_creation_tokens"]
        totals[i][1] += turn["output_tokens"]
        totals[i][2] += turn["cache_read_tokens"]
    return totals


def selfcheck():
    turn = lambda ts: dict(zip(KINDS, (1, 2, 3, 4))) | {"timestamp": ts}
    assert per_message([("2", "a"), ("5", "b")], [turn("1"), turn("3"), turn("5"), turn("9")]) == [[10, 4, 6], [10, 4, 6]]
    print("ok")


def main():
    if "--test" in sys.argv:
        return selfcheck()
    prefix = sys.argv[1] if len(sys.argv) > 1 else ""
    files = list((Path.home() / ".claude" / "projects").glob(f"*/{prefix}*.jsonl"))
    if not files:
        sys.exit(f"No thread starting with '{prefix}'")
    path = max(files, key=lambda p: p.stat().st_mtime)
    messages = my_messages(path)
    if not messages:
        sys.exit(f"No typed messages in {path.stem}")
    turns = [t for f in [path, *(path.parent / path.stem).glob("subagents/**/*.jsonl")]
             for t in parse_jsonl_file(f)[1]]

    sys.stdout.reconfigure(errors="replace")
    print(f"Thread {path.stem}\n")
    print(f"{'#':>3} {'new input':>13} {'reply':>13} {'re-read':>13} {'total so far':>13}  message")
    running = 0
    for n, ((_, text), (new, reply, reread)) in enumerate(zip(messages, per_message(messages, turns)), 1):
        running += new + reply + reread
        print(f"{n:>3} {new:>13,} {reply:>13,} {reread:>13,} {running:>13,}  {text[:50]}")


if __name__ == "__main__":
    main()

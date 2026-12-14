"""Tokens used per message in one Claude Code thread (a thread is one chat).

Needs only Python: nothing else to install. It reads the chats Claude Code saves on this
laptop, changes nothing, and sends nothing anywhere.

python thread_tokens.py            newest thread
python thread_tokens.py c8fbafcf   thread whose ID starts with this (the ID is printed at the top)
python thread_tokens.py --test     self-check
"""
import json
import sys
from bisect import bisect_right
from pathlib import Path

KINDS = ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")


def records(path):
    """Every readable line of a saved thread."""
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                yield json.loads(line)
            except ValueError:
                continue


def my_messages(path):
    """(timestamp, text) for each message a person typed."""
    found = []
    for r in records(path):
        # shortcut: a message queued while Claude is working is logged differently and
        # counts toward the one before it; handle that record type if numbers look off.
        if r.get("type") != "user" or r.get("isMeta") or (r.get("origin") or {}).get("kind") != "human":
            continue
        content = r["message"]["content"]
        if not isinstance(content, str):
            content = " ".join(b.get("text", "") for b in content if b.get("type") == "text")
        found.append((r["timestamp"], " ".join(content.split())))
    return found


def token_counts(lines):
    """One {timestamp, token counts} for each reply from Claude."""
    replies = {}
    for n, r in enumerate(lines):
        if r.get("type") != "assistant":
            continue
        message = r.get("message") or {}
        usage = message.get("usage") or {}
        counts = {kind: usage.get(kind) or 0 for kind in KINDS}
        if any(counts.values()):
            # Claude Code saves one reply as several lines with the same ID: keep only the last.
            replies[message.get("id") or n] = {"timestamp": r.get("timestamp", ""), **counts}
    return list(replies.values())


def per_message(messages, turns):
    """[new input, reply, re-read] tokens for each message: everything until the next one."""
    starts = [t for t, _ in messages]
    totals = [[0, 0, 0] for _ in messages]
    for turn in turns:
        i = max(bisect_right(starts, turn["timestamp"]) - 1, 0)
        totals[i][0] += turn["input_tokens"] + turn["cache_creation_input_tokens"]
        totals[i][1] += turn["output_tokens"]
        totals[i][2] += turn["cache_read_input_tokens"]
    return totals


def selfcheck():
    usage = dict(zip(KINDS, (1, 2, 3, 4)))
    turn = lambda ts: {**usage, "timestamp": ts}
    assert per_message([("2", "a"), ("5", "b")], [turn("1"), turn("3"), turn("5"), turn("9")]) == [[10, 4, 6], [10, 4, 6]]
    reply = lambda ts: {"type": "assistant", "timestamp": ts, "message": {"id": "a", "usage": usage}}
    assert token_counts([reply("1"), reply("2"), {"type": "user"}]) == [turn("2")]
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
             for t in token_counts(records(f))]

    sys.stdout.reconfigure(errors="replace")
    print(f"Thread {path.stem}\n")
    print(f"{'#':>3} {'new input':>13} {'reply':>13} {'re-read':>13} {'total so far':>13}  message")
    running = 0
    for n, ((_, text), (new, reply, reread)) in enumerate(zip(messages, per_message(messages, turns)), 1):
        running += new + reply + reread
        print(f"{n:>3} {new:>13,} {reply:>13,} {reread:>13,} {running:>13,}  {text[:50]}")


if __name__ == "__main__":
    main()

"""trace.py - read Claude Code's saved record of a helper (subagent) and show what it did.

Usage (in a terminal, in this folder):
  py trace.py --list FOLDER                 list the newest records in FOLDER (pick one)
  py trace.py RECORD.jsonl                  step table + trace.html
  py trace.py RECORD.jsonl --html out.html  choose the html name
  py trace.py --team COORD.jsonl H1.jsonl H2.jsonl ...   tree: coordinator on top, helpers under it
        [--since 2026-12-20T17:55:00] [--until ...]       (UTC) only count the coordinator's steps in this window
  add --no-cost to hide the cost columns.

RECORD is a file like  ...\\.claude\\projects\\<project>\\<session>\\subagents\\agent-<id>.jsonl
"""
import json, sys, os, glob, html
from datetime import datetime

USD_INR = 92  # assumption, printed with every cost
# US dollars per million tokens (Anthropic price list, 20 Dec 2026)
PRICES = {
    "haiku":  {"in": 0.10, "out": 0.50, "cw": 0.125, "cr": 0.01},
    "sonnet": {"in": 2.00, "out": 10.00, "cw": 2.50, "cr": 0.10},
}


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


def price_of(model):
    m = (model or "").lower()
    for k, p in PRICES.items():
        if k in m:
            return p
    return None  # unknown model: cost not shown rather than guessed


def cost_usd(use, model):
    p = price_of(model)
    if not p:
        return None
    return (use["in"] * p["in"] + use["out"] * p["out"] + use["cw"] * p["cw"] + use["cr"] * p["cr"]) / 1e6


def label(tools):
    """Plain-words description of what a step did."""
    if not tools:
        return "wrote its answer"
    parts, reads = [], []
    for b in tools:
        n, i = b["name"], b.get("input", {})
        if n == "Read":
            reads.append(os.path.basename(i.get("file_path", "?")))
        elif n in ("Write", "Edit"):
            parts.append("saved " + os.path.basename(i.get("file_path", "?")))
        elif n == "Bash":
            c = i.get("command", "")
            what = i.get("description") or ""
            if "py " in c or "python" in c:
                parts.append("ran Python code" + (": " + what if what else ""))
            else:
                parts.append("ran a command: " + (what or c.strip().replace("\n", " ")[:50]))
        elif n == "Agent":
            parts.append("started a helper: " + i.get("description", ""))
        elif n == "SubagentHandback":
            parts.append("handed its finished answer back")
        elif n in ("Grep", "Glob"):
            parts.append("searched files")
        else:
            parts.append("used " + n)
    if reads:
        parts.insert(0, "read %d file%s: %s" % (len(reads), "s" * (len(reads) > 1), ", ".join(reads)))
    return "; ".join(parts)


def load(path, since=None, until=None):
    """One record -> dict(name, model, steps[], t0, t1). A step = one model reply plus the tools it ran."""
    meta = {}
    mp = path[:-6] + ".meta.json"
    if os.path.exists(mp):
        meta = json.load(open(mp, encoding="utf-8"))
    rows = []
    for line in open(path, encoding="utf-8"):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get("type") in ("assistant", "user", "api-request") and r.get("timestamp"):
            rows.append(r)
    steps, cur, req = [], None, None
    for r in rows:
        t = ts(r["timestamp"])
        if r["type"] == "api-request":
            req = t
            continue
        if r["type"] == "assistant":
            m = r["message"]
            u = m.get("usage") or {}
            if cur is None or cur["id"] != m.get("id"):   # several rows can be ONE reply: count it once
                cur = {"id": m.get("id"), "start": req or t, "reply_end": t, "end": t, "model": m.get("model"),
                       "use": {"in": u.get("input_tokens", 0), "out": u.get("output_tokens", 0),
                               "cr": u.get("cache_read_input_tokens", 0), "cw": u.get("cache_creation_input_tokens", 0)},
                       "tools": []}
                steps.append(cur)
            cur["use"]["out"] = max(cur["use"]["out"], u.get("output_tokens", 0))
            cur["reply_end"] = cur["end"] = t
            cur["tools"] += [b for b in m["content"] if b.get("type") == "tool_use"]
        elif r["type"] == "user" and cur and isinstance(r["message"].get("content"), list):
            cur["end"] = t   # a tool result came back: the step ends when its last tool finished
        req = None if r["type"] == "user" else req
    if since:
        steps = [s for s in steps if s["start"] >= ts(since + "+00:00" if "+" not in since and "Z" not in since else since)]
    if until:
        steps = [s for s in steps if s["start"] <= ts(until + "+00:00" if "+" not in until and "Z" not in until else until)]
    for s in steps:
        s["secs"] = s["end"] - s["start"]
        s["label"] = label(s["tools"])
        s["tool"] = ", ".join(sorted({b["name"] for b in s["tools"]})) or "(none)"
        s["waits"] = any(b["name"] == "Agent" for b in s["tools"])
        s["tin"] = s["use"]["in"] + s["use"]["cr"] + s["use"]["cw"]
        s["usd"] = cost_usd(s["use"], s["model"])
    models = sorted({s["model"] for s in steps if s["model"]})
    return {"path": path, "id": os.path.basename(path)[6:-6], "desc": meta.get("description", ""),
            "model": ", ".join(models), "steps": steps,
            "t0": steps[0]["start"] if steps else 0, "t1": steps[-1]["end"] if steps else 0}


def totals(a):
    st = a["steps"]
    t = {k: sum(s["use"][k] for s in st) for k in ("in", "out", "cr", "cw")}
    t["tin"] = t["in"] + t["cr"] + t["cw"]
    costs = [s["usd"] for s in st]
    t["usd"] = None if any(c is None for c in costs) else sum(costs)
    t["secs"] = a["t1"] - a["t0"]
    t["wait"] = sum(s["end"] - s["reply_end"] for s in st if s["waits"])  # time spent inside "start a helper" calls
    return t


def inr(usd):
    return "n/a" if usd is None else "Rs %.4f" % (usd * USD_INR)


def text_table(a, cost=True):
    out = ["%s  (%s)  %s" % (a["id"], a["model"], a["desc"]), ""]
    h = "%-4s %-72s %7s %10s %7s" % ("step", "what it did", "seconds", "tokens in", "out")
    if cost:
        h += " %11s" % "cost (Rs)"
    out += [h, "-" * len(h)]
    for i, s in enumerate(a["steps"], 1):
        row = "%-4d %-72s %7.1f %10s %7s" % (i, s["label"][:72], s["secs"], format(s["tin"], ","), format(s["use"]["out"], ","))
        if cost:
            row += " %11s" % inr(s["usd"]).replace("Rs ", "")
        out.append(row)
    t = totals(a)
    row = "%-4s %-72s %7.1f %10s %7s" % ("", "TOTAL", t["secs"], format(t["tin"], ","), format(t["out"], ","))
    if cost:
        row += " %11s" % inr(t["usd"]).replace("Rs ", "")
    out += ["-" * len(h), row]
    out.append("tokens in = new input + cache write + cache read (cache read = text the model re-read cheaply).")
    return "\n".join(out)


def kinds_line(t):
    return "input %s, cache write %s, cache read %s, output %s" % tuple(format(t[k], ",") for k in ("in", "cw", "cr", "out"))


def cost_block(agents, coord=None):
    L = ["Cost at the model's own price (US$ per million tokens: " + "; ".join(
        "%s in %.2f / out %.2f / cache write %.3f / cache read %.2f" % (k, p["in"], p["out"], p["cw"], p["cr"])
        for k, p in PRICES.items()) + ")", "Assumption: US$1 = Rs %d." % USD_INR]
    tot = 0.0
    if coord:
        t = totals(coord)
        L.append("  coordinator (%s): %s -> $%.5f = %s" % (coord["model"], kinds_line(t), t["usd"] or 0, inr(t["usd"])))
        tot += t["usd"] or 0
    hs = 0.0
    for a in agents:
        t = totals(a)
        L.append("  helper %-26s (%s): %s -> $%.5f = %s" % (a["desc"][:26], a["model"], kinds_line(t), t["usd"] or 0, inr(t["usd"])))
        hs += t["usd"] or 0
    L.append("  helpers together: $%.5f = %s" % (hs, inr(hs)))
    L.append("  WHOLE RUN: $%.5f = %s%s" % (tot + hs, inr(tot + hs), "" if coord else " (helpers only)"))
    return "\n".join(L)


def tree_text(coord, helpers, cost=True):
    ct = totals(coord)
    own = ct["secs"] - ct["wait"]
    def line(prefix, a, t, own_secs=None, extra=""):
        s = "%s%-34s %6.1f s   in %9s  out %7s" % (prefix, a, own_secs if own_secs is not None else t["secs"], format(t["tin"], ","), format(t["out"], ","))
        if cost:
            s += "   %s" % inr(t["usd"])
        return s + extra
    L = [line("", "YOU (coordinator, %s)" % coord["model"].replace("claude-", ""), ct, own, "   [own steps only; %.1f s more spent waiting]" % ct["wait"])]
    for i, h in enumerate(helpers):
        last = i == len(helpers) - 1
        t = totals(h)
        L.append(line("`-- " if last else "|-- ", "%s (%s)" % (h["desc"][:24], h["model"].replace("claude-", "")), t))
    return "\n".join(L)


# ---------------------------------------------------------------- HTML
COLORS = {"Read": "#1f77b4", "Bash": "#d95f02", "Write": "#2ca02c", "Edit": "#2ca02c", "Agent": "#7b3fa0",
          "SubagentHandback": "#555555", "(none)": "#999999"}


def render_html(groups, title, cost=True, note=""):
    """groups: list of (heading, agent, indent). Rows share one time axis, so bars show who ran when."""
    allsteps = [s for _, a, _ in groups for s in a["steps"]]
    if not allsteps:
        return "<html><body>no steps</body></html>"
    t0 = min(s["start"] for s in allsteps)
    span = max(max(s["end"] for s in allsteps) - t0, 0.001)
    # totals across all agents
    tot = {"tin": 0, "out": 0, "usd": 0.0, "cr": 0, "cw": 0, "in": 0}
    unknown = False
    for _, a, _ in groups:
        t = totals(a)
        for k in ("tin", "out", "cr", "cw", "in"):
            tot[k] += t[k]
        if t["usd"] is None:
            unknown = True
        else:
            tot["usd"] += t["usd"]
    cards = [("Run time", "%.1f s" % span), ("Steps", str(len(allsteps))), ("Tokens in", format(tot["tin"], ",")), ("Tokens out", format(tot["out"], ","))]
    if cost:
        cards.append(("Cost", "n/a" if unknown else "Rs %.2f" % (tot["usd"] * USD_INR)))
    rows = []
    for heading, a, indent in groups:
        t = totals(a)
        rows.append('<tr class="agent"><td colspan="7" style="padding-left:%dpx">%s <span class="m">%s &middot; %.1f s &middot; in %s &middot; out %s%s</span></td></tr>' % (
            10 + indent * 28, html.escape(heading), html.escape(a["model"].replace("claude-", "")), t["secs"],
            format(t["tin"], ","), format(t["out"], ","), (" &middot; " + inr(t["usd"])) if cost else ""))
        for i, s in enumerate(a["steps"], 1):
            left = (s["start"] - t0) / span * 100
            w = max(s["secs"] / span * 100, 0.6)
            c = COLORS.get(s["tool"].split(",")[0], "#c0392b")
            rows.append('<tr><td class="n" style="padding-left:%dpx">%d</td><td>%s</td><td class="tool">%s</td>'
                        '<td class="bar"><div class="track"><div class="b" style="left:%.2f%%;width:%.2f%%;background:%s"></div></div></td>'
                        '<td class="r">%.1f s</td><td class="r">%s</td><td class="r">%s</td></tr>' % (
                            10 + indent * 28 + 14, i, html.escape(s["label"]), html.escape(s["tool"]), left, w, c, s["secs"],
                            format(s["tin"], ","), format(s["use"]["out"], ",")))
    return """<!doctype html><html><head><meta charset="utf-8"><title>%(title)s</title><style>
body{font-family:Segoe UI,Arial,sans-serif;margin:10px 24px;color:#111;background:#fff;font-size:16px}
h1{font-size:24px;margin:0 0 6px}
.cards{display:flex;gap:14px;margin-bottom:8px}.card{border:2px solid #222;border-radius:8px;padding:2px 14px;min-width:120px}
.card b{display:block;font-size:26px}.card span{font-size:14px;color:#333}
table{border-collapse:collapse;width:100%%}th{text-align:left;border-bottom:3px solid #222;font-size:15px;padding:4px}
td{border-bottom:1px solid #ccc;padding:2px 4px;vertical-align:middle}
tr.agent td{background:#eef;font-weight:700;font-size:17px;border-top:2px solid #224}.m{font-weight:400;font-size:15px;color:#223}
.n{width:50px}.tool{width:150px;font-weight:600}.bar{width:300px}.r{text-align:right;white-space:nowrap}
.track{position:relative;height:14px;background:#eee;border-radius:3px}.b{position:absolute;top:0;height:14px;border-radius:3px}
.note{font-size:14px;color:#333;margin-top:8px}
</style></head><body><h1>%(title)s</h1><div class="cards">%(cards)s</div>
<table><tr><th>#</th><th>What it did</th><th>Tool</th><th>When (bar = how long)</th><th class="r">Time</th><th class="r">Tokens in</th><th class="r">out</th></tr>
%(rows)s</table><div class="note">Tokens in = new input + cache write + cache read. %(note)s Bars share one clock: left edge = start of the run, full width = %(span).1f s.</div></body></html>""" % {
        "title": html.escape(title), "cards": "".join('<div class="card"><b>%s</b><span>%s</span></div>' % (v, k) for k, v in cards),
        "rows": "\n".join(rows), "note": html.escape(note), "span": span}


def list_records(folder):
    fs = sorted(glob.glob(os.path.join(folder, "agent-*.jsonl")), key=os.path.getmtime, reverse=True)[:15]
    for f in fs:
        mp = f[:-6] + ".meta.json"
        m = json.load(open(mp, encoding="utf-8")) if os.path.exists(mp) else {}
        print("%s  %-10s %s" % (datetime.fromtimestamp(os.path.getmtime(f)).strftime("%H:%M:%S"), m.get("model", "?"), f))
        print("          %s" % m.get("description", ""))


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__); return
    opts = {"--html": None, "--since": None, "--until": None}
    pos, cost, team, lst = [], True, False, False
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in opts:
            opts[a] = argv[i + 1]; i += 2; continue
        if a == "--no-cost": cost = False
        elif a == "--team": team = True
        elif a == "--list": lst = True
        else: pos.append(a)
        i += 1
    if lst:
        list_records(pos[0]); return
    if team:
        coord = load(pos[0], opts["--since"], opts["--until"])
        coord["desc"] = "coordinator"
        helpers = [load(p) for p in pos[1:]]
        print(tree_text(coord, helpers, cost))
        if cost:
            print(); print(cost_block(helpers, coord))
        out = opts["--html"] or "trace-team.html"
        groups = [("YOU - the coordinator", coord, 0)] + [("Helper: " + h["desc"], h, 1) for h in helpers]
        open(out, "w", encoding="utf-8").write(render_html(groups, "Team run: coordinator and helpers", cost, "Coordinator steps that start helpers show the time spent waiting."))
        print("\nwrote", out); return
    a = load(pos[0], opts["--since"], opts["--until"])
    print(text_table(a, cost))
    if cost:
        print(); print(cost_block([a]))
    out = opts["--html"] or "trace.html"
    open(out, "w", encoding="utf-8").write(render_html([("Helper: " + a["desc"], a, 0)], "Trace: " + (a["desc"] or a["id"]), cost))
    print("\nwrote", out)


if __name__ == "__main__":
    main(sys.argv[1:])

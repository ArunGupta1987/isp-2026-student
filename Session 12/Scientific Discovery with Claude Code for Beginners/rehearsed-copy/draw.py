# usage: py draw.py villages.csv plan.csv "Title" out.html "score text" [extra.csv]
# Same scale on every map: 60 km district -> 660 px. Dot radius grows with sqrt(people).
# extra.csv (optional): second kind of marker (green circles, "new service points") as x,y lines.
import csv, sys, math
vf, pf, title, out, sc = sys.argv[1:6]
extra = sys.argv[6] if len(sys.argv) > 6 else None
V = list(csv.DictReader(open(vf)))
rd = lambda p: [tuple(map(float, l.split(","))) for l in open(p) if l.strip()]
P = rd(pf); X = rd(extra) if extra else []
S = 11.0; M = 40
px = lambda x: M + x*S
py_ = lambda y: M + (60-y)*S
d = []
for r in V:
    rad = 2.0 + 0.11*math.sqrt(int(r["people"]))
    d.append(f'<circle cx="{px(float(r["x_km"])):.1f}" cy="{py_(float(r["y_km"])):.1f}" r="{rad:.1f}" fill="#2b6cb0" fill-opacity="0.6" stroke="#1a365d" stroke-width="1"/>')
for x,y in P:
    cx, cy = px(x), py_(y)
    d.append(f'<rect x="{cx-11:.1f}" y="{cy-11:.1f}" width="22" height="22" fill="#e53e3e" stroke="#000" stroke-width="2.5"/><text x="{cx:.1f}" y="{cy+6:.1f}" font-size="16" font-weight="700" text-anchor="middle" fill="#fff">B</text>')
for x,y in X:
    cx, cy = px(x), py_(y)
    d.append(f'<polygon points="{cx:.1f},{cy-9:.1f} {cx+8:.1f},{cy+6:.1f} {cx-8:.1f},{cy+6:.1f}" fill="#38a169" fill-opacity="0.85" stroke="#000" stroke-width="2"/>')
svg = "\n".join(d)
leg1 = '<rect x="740" y="300" width="22" height="22" fill="#e53e3e" stroke="#000" stroke-width="2.5"/><text x="775" y="319" font-size="24" fill="#222">bank branch</text>' if P else ''
leg2 = '<polygon points="751,497 764,521 738,521" fill="#38a169" stroke="#000" stroke-width="2.5"/><text x="775" y="519" font-size="24" fill="#222">village agent / van stop</text>' if extra else ""
open(out, "w", encoding="utf-8").write(f'''<!doctype html><meta charset="utf-8"><title>{title}</title>
<body style="margin:0;background:#fff;font-family:Arial,sans-serif"><svg width="1280" height="720" viewBox="0 0 1280 720">
<rect width="1280" height="720" fill="#fff"/>
<rect x="{M}" y="{M}" width="{60*S}" height="{60*S}" fill="#f7fafc" stroke="#333" stroke-width="2"/>
{svg}
<text x="740" y="90" font-size="30" font-weight="700" fill="#1a202c">{title}</text>
<text x="740" y="210" font-size="92" font-weight="800" fill="#c53030">{sc}</text>
<text x="740" y="250" font-size="26" fill="#2d3748">average km to the nearest branch or agent</text>
{leg1}
<circle cx="751" cy="360" r="8" fill="#2b6cb0" fill-opacity="0.55" stroke="#1a365d"/><text x="775" y="368" font-size="24" fill="#222">village (bigger dot = more people)</text>
<line x1="740" y1="430" x2="{740+10*S}" y2="430" stroke="#000" stroke-width="4"/><text x="740" y="460" font-size="24" fill="#222">scale: 10 km</text>
{leg2}
</svg>''')

"""Recompute the README's headline figures from the raw file and draw its charts (light and dark SVG).

    python scripts/make_charts.py        (needs numpy and pandas; does not use the notebook)
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
KEYS = ["channel", "age_range", "coupon"]
AGES = ["18-30", "31-45", "46-60", "60+"]
THEMES = {
    "light": dict(bg="#ffffff", ink="#191919", soft="#666666", grid="#e6e6e6", a="#257de0", b="#f47230", mute="#b8bec6"),
    "dark": dict(bg="#0d1117", ink="#efefef", soft="#9c9c9c", grid="#30363d", a="#338ced", b="#e76624", mute="#565d66"),
}
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

# ---- figures
d = pd.read_csv(ROOT / "data" / "Q2_mkt_data.csv")
d = d[d.nb_units < 10].copy()                                   # four bulk orders left out
d["send"] = np.where(d.channel == "SMS", 0.05, 0.075)
d["mkt"] = d.send + d.nb_units * 40 - d.order_value             # sending + coupon redeemed
d["unit"] = 18 * d.nb_units
d["profit"] = d.order_value - d.unit - d.send                   # order_value is already net of the coupon
c = d.groupby(KEYS)[["mkt", "unit", "profit"]].sum()
c["roi"], c["ppm"] = c.profit / (c.mkt + c.unit), c.profit / c.mkt
share = lambda s: s / s.sum()
young = c.index.get_level_values("age_range") != "60+"
actual, stopped, proposed = share(c.mkt), share(c.mkt.where(young, 0)), share(c.roi.clip(lower=0))

code = pd.Series(range(len(c)), index=c.index).reindex(pd.MultiIndex.from_frame(d[KEYS])).to_numpy()
M, U, R = (d[k].to_numpy() for k in ("mkt", "unit", "profit"))
rng, held = np.random.default_rng(0), []
for _ in range(500):
    tr = rng.random(len(d)) < 0.5
    (m, u, r), (mt, _, rt) = ([np.bincount(code[k], v[k], len(c)) for v in (M, U, R)] for k in (tr, ~tr))
    w = np.clip(r / (m + u), 0, None)
    held.append((w / w.sum()) @ (rt / mt))
low, mid, high = np.percentile(held, [2.5, 50, 97.5])
bars = [("Current plan", (actual * c.ppm).sum(), 0), ("Current plan, without the 60+ age group", (stopped * c.ppm).sum(), 0),
        ("New plan", (proposed * c.ppm).sum(), 1), ("New plan, tested on other messages", mid, 1)]
print(f"profit ${c.profit.sum():,.0f}, spend ${c.mkt.sum():,.0f}, held-out range {low:.2f} to {high:.2f}")
for name, v, _ in bars:
    print(f"  {name}: ${v:.2f} per marketing dollar")
moves = pd.DataFrame({"actual": actual, "proposed": proposed}).groupby(level=["age_range", "channel"]).sum()
print((moves * 100).round(1).to_string())


# ---- drawing
def head(W, H, t, title, sub):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" role="img"><title>{title}</title>',
            f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>',
            f'<text x="24" y="38" font-size="22" font-weight="600" fill="{t["ink"]}">{title}</text>',
            f'<text x="24" y="62" font-size="15" fill="{t["soft"]}">{sub}</text>']


def text(x, y, s, t, size=15, color="ink", anchor="start", weight=400, halo=False):
    h = f' stroke="{t["bg"]}" stroke-width="5" paint-order="stroke"' if halo else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{t[color]}"{h}>{s}</text>'


def line(x1, y1, x2, y2, color, width=1):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"/>'


def profit_chart(t):
    W, L, T, row, bar = 960, 320, 96, 44, 22
    H, x = T + row * 4 + 44, lambda v: L + v / 2 * (W - L - 110)
    o = head(W, H, t, f"Every $1 of marketing would bring ${bars[2][1]:.2f} of profit, up from ${bars[0][1]:.2f}",
             "Profit for every $1 spent on messages and coupons, one month of data")
    for v in (0, 0.5, 1, 1.5, 2):
        o += [line(x(v), T - 6, x(v), T + row * 4, t["grid"]), text(x(v), T + row * 4 + 22, f"${v:.2f}", t, 13, "soft", "middle")]
    for i, (name, v, hero) in enumerate(bars):
        y, e, tip = T + i * row + (row - bar) / 2, x(v), x(v)
        ink, weight = ("ink", 600) if hero else ("soft", 400)
        o.append(text(L - 14, y + 16, name, t, 15, ink, "end", weight))
        o.append(f'<path d="M{L},{y} H{e - 4:.1f} Q{e:.1f},{y} {e:.1f},{y + 4} V{y + bar - 4} Q{e:.1f},{y + bar} {e - 4:.1f},{y + bar} H{L} Z" fill="{t["a" if hero else "mute"]}"/>')
        if i == 3:
            tip = x(high)
            o.append(line(x(low), y + bar / 2, tip, y + bar / 2, t["ink"], 2))
            o += [line(x(q), y + 5, x(q), y + bar - 5, t["ink"], 2) for q in (low, high)]
        o.append(text(tip + 10, y + 16, f"${v:.2f}", t, 15, ink, weight=weight, halo=True))
    return "\n".join(o + ["</svg>"]) + "\n"


def move_chart(t):
    W, L, T, row = 960, 220, 128, 38
    rows = [(f"{a.replace('-', '–')} age group, {ch}", moves.loc[(a, ch)]) for a in AGES for ch in ("SMS", "Email")]
    H, x = T + row * 8 + 44, lambda v: L + v / 0.3 * (W - L - 110)
    o = head(W, H, t, "The biggest change: more budget for SMS to the 46–60 age group", "Share of the marketing budget for each channel and age group")
    for px, k, s in ((24, "b", "Current plan"), (156, "a", "New plan")):
        o += [f'<circle cx="{px + 7}" cy="90" r="6.5" fill="{t[k]}"/>', text(px + 21, 95, s, t, 14)]
    for v in (0, 0.1, 0.2, 0.3):
        o += [line(x(v), T - 6, x(v), T + row * 8, t["grid"]), text(x(v), T + row * 8 + 22, f"{v:.0%}", t, 13, "soft", "middle")]
    for i, (name, r) in enumerate(rows):
        y, big = T + i * row + row / 2, abs(r.proposed - r.actual) > 0.05
        ink, weight = ("ink", 600) if big else ("soft", 400)
        o += [text(L - 14, y + 5, name, t, 15, ink, "end", weight), line(x(r.actual), y, x(r.proposed), y, t["soft"], 2)]
        o += [f'<circle cx="{x(v):.1f}" cy="{y}" r="7" fill="{t[k]}" stroke="{t["bg"]}" stroke-width="2"/>' for v, k in ((r.actual, "b"), (r.proposed, "a"))]
        o.append(text(x(max(r.actual, r.proposed)) + 14, y + 5, f"{r.actual:.0%} → {r.proposed:.0%}", t, 14, ink, weight=weight, halo=True))
    return "\n".join(o + ["</svg>"]) + "\n"


def heat_chart(t):
    W, L, T, cw, rh = 960, 110, 126, 134, 46
    o = head(W, T + (rh + 2) * 4 + 20, t, "The best channel depends on the age group, and the 60+ age group loses money",
             "ROI: profit for every $1 of total cost (message, coupon and production). Blue makes money, orange loses money")
    for j, (ch, cp) in enumerate([(a, b) for a in ("SMS", "Email") for b in (2, 4, 6)]):
        x = L + j * (cw + 2) + (8 if j > 2 else 0)
        o.append(text(x + cw / 2, T - 12, f"{ch}, ${cp} coupon", t, 14, "soft", "middle"))
        for i, a in enumerate(AGES):
            v = c.roi[(ch, a, cp)]
            base, f = (t["a"], min(v / 0.65, 1)) if v > 0 else (t["b"], min(-v, 1))
            o.append(f'<rect x="{x}" y="{T + i * (rh + 2)}" width="{cw}" height="{rh}" rx="4" fill="{base}" fill-opacity="{0.10 + 0.55 * f:.2f}"/>')
            o.append(text(x + cw / 2, T + i * (rh + 2) + 29, f"{v:.2f}".replace("-", "−"), t, 16, "ink", "middle", 600))
    o.append(text(L - 14, T - 12, "Age group", t, 14, "soft", "end"))
    for i, a in enumerate(AGES):
        o.append(text(L - 14, T + i * (rh + 2) + 29, a.replace("-", "–"), t, 15, "ink", "end"))
    return "\n".join(o + ["</svg>"]) + "\n"


for name, theme in THEMES.items():
    for k, f in (("roi-heatmap", heat_chart), ("profit-per-dollar", profit_chart), ("budget-moves", move_chart)):
        (ROOT / "assets" / f"{k}-{name}.svg").write_text(f(theme), encoding="utf8", newline="\n")

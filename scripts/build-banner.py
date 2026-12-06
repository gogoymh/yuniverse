#!/usr/bin/env python3
"""Build assets/yuniverse-banner.svg: an animated 8-bit banner that carries the Yuniverse icon.

The banner is plain SVG + CSS keyframes (no script, no external files), so GitHub renders
and animates it inside any README. Run again after editing; the output is deterministic.
Usage: python3 scripts/build-banner.py [output-path]
"""
import math
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "assets" / "yuniverse-banner.svg"
W, H = 1200, 320
CYAN, INDIGO, VIOLET, PINK, GOLD, WHITE = "#38BDF8", "#818CF8", "#A78BFA", "#F472B6", "#FDE68A", "#F8FAFC"
SERVICES = [
    "preconquer", "auto-ontology-mcp", "ontology-anything", "git-ontology-agent",
    "drawing-mcp", "fewshot-ai-photo-sorter", "sentence-monster", "scholar-monster",
]

def log(msg):
    print(f"[yuniverse-banner] {msg}", file=sys.stderr)

# 5x7 pixel font. '*' is a diamond separator, '>' a play arrow.
FONT = {
    "A": ".###.|#...#|#...#|#####|#...#|#...#|#...#", "B": "####.|#...#|#...#|####.|#...#|#...#|####.",
    "C": ".###.|#...#|#....|#....|#....|#...#|.###.", "D": "####.|#...#|#...#|#...#|#...#|#...#|####.",
    "E": "#####|#....|#....|####.|#....|#....|#####", "F": "#####|#....|#....|####.|#....|#....|#....",
    "G": ".###.|#...#|#....|#.###|#...#|#...#|.####", "H": "#...#|#...#|#...#|#####|#...#|#...#|#...#",
    "I": ".###.|..#..|..#..|..#..|..#..|..#..|.###.", "J": "..###|...#.|...#.|...#.|...#.|#..#.|.##..",
    "K": "#...#|#..#.|#.#..|##...|#.#..|#..#.|#...#", "L": "#....|#....|#....|#....|#....|#....|#####",
    "M": "#...#|##.##|#.#.#|#.#.#|#...#|#...#|#...#", "N": "#...#|#...#|##..#|#.#.#|#..##|#...#|#...#",
    "O": ".###.|#...#|#...#|#...#|#...#|#...#|.###.", "P": "####.|#...#|#...#|####.|#....|#....|#....",
    "Q": ".###.|#...#|#...#|#...#|#.#.#|#..#.|.##.#", "R": "####.|#...#|#...#|####.|#.#..|#..#.|#...#",
    "S": ".####|#....|#....|.###.|....#|....#|####.", "T": "#####|..#..|..#..|..#..|..#..|..#..|..#..",
    "U": "#...#|#...#|#...#|#...#|#...#|#...#|.###.", "V": "#...#|#...#|#...#|#...#|#...#|.#.#.|..#..",
    "W": "#...#|#...#|#...#|#.#.#|#.#.#|#.#.#|.#.#.", "X": "#...#|#...#|.#.#.|..#..|.#.#.|#...#|#...#",
    "Y": "#...#|#...#|.#.#.|..#..|..#..|..#..|..#..", "Z": "#####|....#|...#.|..#..|.#...|#....|#####",
    "-": ".....|.....|.....|.###.|.....|.....|.....", ",": ".....|.....|.....|.....|.##..|..#..|.#...",
    ".": ".....|.....|.....|.....|.....|.##..|.##..", "&": ".##..|#..#.|#.#..|.#...|#.#.#|#..#.|.##.#",
    "*": ".....|..#..|.###.|#####|.###.|..#..|.....", ">": "#....|##...|###..|####.|###..|##...|#....",
    " ": ".....|.....|.....|.....|.....|.....|.....",
}

def glyph_path(ch, x, y, p):
    """Pixel runs of one glyph as path data; each run is one rectangle."""
    out = []
    for r, row in enumerate(FONT[ch.upper()].split("|")):
        for m in re.finditer(r"#+", row):
            w = (m.end() - m.start()) * p
            out.append(f"M{x + m.start() * p:g} {y + r * p:g}h{w:g}v{p:g}h{-w:g}z")
    return "".join(out)

def text_path(text, x, y, p):
    return "".join(glyph_path(c, x + i * 6 * p, y, p) for i, c in enumerate(text))

def text_width(text, p):
    return len(text) * 6 * p - p

def cells_path(cells, p, ox=0, oy=0):
    """Merge pixel cells (col, row) into horizontal runs."""
    rows = {}
    for c, r in cells:
        rows.setdefault(r, set()).add(c)
    out = []
    for r in sorted(rows):
        cols = sorted(rows[r])
        start = prev = cols[0]
        for c in cols[1:] + [None]:
            if c is not None and c == prev + 1:
                prev = c
                continue
            w = (prev - start + 1) * p
            out.append(f"M{ox + start * p:g} {oy + r * p:g}h{w:g}v{p:g}h{-w:g}z")
            if c is not None:
                start = prev = c
    return "".join(out)

def stepped_rect(x, y, w, h, s):
    """Rectangle with 3-step pixel corners."""
    return (f"M{x + 3*s} {y}H{x + w - 3*s}v{s}h{s}v{s}h{s}v{s}h{s}V{y + h - 3*s}h{-s}v{s}h{-s}v{s}h{-s}v{s}"
            f"H{x + 3*s}v{-s}h{-s}v{-s}h{-s}v{-s}h{-s}V{y + 3*s}h{s}v{-s}h{s}v{-s}h{s}z")

def icon_markup():
    """The brand icon, verbatim, with its ids kept (they are already prefixed with yu)."""
    raw = (ROOT / "assets" / "yuniverse-icon.svg").read_text(encoding="utf-8")
    body = raw.split(">", 1)[1].rsplit("</svg>", 1)[0]
    body = re.sub(r"\s*<title[^>]*>.*?</title>\s*<desc[^>]*>.*?</desc>", "", body, flags=re.S)
    return body.strip()

rng = random.Random(7)
css, body = [], []

# Background: 8-bit sky bands.
bands = ["#07061A", "#0A0A22", "#0D0E2B", "#110F33", "#15123B", "#1A1444", "#1E164B", "#231852"]
bh = H / len(bands)
body.append('<g id="sky">' + "".join(
    f'<rect y="{i * bh:g}" width="{W}" height="{bh + 1:g}" fill="{c}"/>' for i, c in enumerate(bands)) + "</g>")

# Parallax starfield: each layer is drawn twice and slides one width to the left.
for name, n, size, color, secs in (("far", 70, 2, "#64748B", 48), ("mid", 40, 4, "#CBD5E1", 24), ("near", 16, 4, WHITE, 12)):
    pts = "".join(f'<rect x="{rng.randrange(0, W, 4)}" y="{rng.randrange(8, H - 44, 4)}" width="{size}" height="{size}"/>'
                  for _ in range(n))
    body.append(f'<g class="drift-{name}" fill="{color}"><g>{pts}</g><g transform="translate({W} 0)">{pts}</g></g>')
    css.append(f".drift-{name}{{animation:drift {secs}s steps({W // 4}) infinite}}")
css.append(f"@keyframes drift{{to{{transform:translateX(-{W}px)}}}}")

# Twinkling cross stars.
twinkles = [(310, 30), (560, 26), (712, 92), (884, 34), (1170, 120), (628, 268), 
            (980, 236), (1150, 40)]
for i, (x, y) in enumerate(twinkles):
    c = [WHITE, CYAN, VIOLET, PINK, GOLD][i % 5]
    body.append(f'<path class="tw" style="animation-delay:{i * 0.23:.2f}s" fill="{c}" '
                f'd="M{x} {y - 8}h4v8h8v4h-8v8h-4v-8h-8v-4h8z"/>')
css.append(".tw{animation:tw 1.6s steps(1) infinite}"
           "@keyframes tw{0%{opacity:1}25%{opacity:.35}50%{opacity:0}75%{opacity:.6}}")

# Comet with a pixel trail.
trail = "".join(f'<rect x="{-i * 10}" y="{-i * 3}" width="{8 - i}" height="{8 - i}" opacity="{1 - i * 0.13:.2f}"/>'
                for i in range(1, 7))
body.append(f'<g class="comet"><g fill="{CYAN}">{trail}</g><rect width="8" height="8" fill="{WHITE}"/></g>')
css.append(".comet{animation:comet 7s steps(60) infinite}"
           "@keyframes comet{0%{transform:translate(-120px,10px);opacity:1}"
           "26%{transform:translate(1320px,150px);opacity:1}27%,100%{transform:translate(1320px,150px);opacity:0}}")

# Pixel planet with a ring (right side).
P, R, CX, CY = 6, 11, 1070, 126
ring_back, ring_front, planet = [], [], {}
for r in range(-R, R + 1):
    for c in range(-R, R + 1):
        if c * c + r * r <= R * R + R * 0.6:
            d = math.hypot(c + 4, r + 4) / (R * 1.9)  # light from top-left
            shade = 0 if d < 0.35 else 1 if d < 0.6 else 2 if d < 0.82 else 3
            if shade < 3 and d > 0.12 + shade * 0.24 + 0.08 and (c + r) % 2 == 0:
                shade += 1  # ordered dither at band edges
            planet.setdefault(shade, []).append((c, r))
for r in range(-9, 10):
    for c in range(-20, 21):
        v = (c / 19) ** 2 + ((r - c * 0.18) / 3.6) ** 2
        if 0.62 < v < 1.12:
            (ring_back if (r - c * 0.22) < 0 else ring_front).append((c, r))
ox, oy = CX - P // 2, CY - P // 2
planet_svg = [f'<path fill="#7C3AED" opacity=".85" d="{cells_path(ring_back, P, ox, oy)}"/>']
for shade, color in enumerate(["#C4B5FD", "#A78BFA", "#7C3AED", "#3B1D7A"]):
    planet_svg.append(f'<path fill="{color}" d="{cells_path(planet.get(shade, []), P, ox, oy)}"/>')
planet_svg.append(f'<path fill="{PINK}" d="{cells_path(ring_front, P, ox, oy)}"/>')
body.append('<g class="bob-slow">' + "".join(planet_svg) + "</g>")
# Moon on a 12-frame orbit; hidden while it passes behind the planet.
frames = []
for k in range(13):
    a = 2 * math.pi * k / 12
    mx, my = 120 * math.cos(a), 34 * math.sin(a) - 30 * math.cos(a) * 0.3
    hidden = my < 0 and abs(mx) < R * P
    frames.append(f"{k * 100 / 12:.2f}%{{transform:translate({mx:.0f}px,{my:.0f}px);opacity:{0 if hidden else 1}}}")
body.append(f'<g transform="translate({CX - 6} {CY - 6})"><path class="moon" fill="{GOLD}" '
            f'd="M4 0h4v4h4v4h-4v4h-4v-4h-4v-4h4z"/></g>')
css.append(".moon{animation:moon 4.8s steps(1) infinite}@keyframes moon{" + "".join(frames) + "}")

# The brand icon, inside a pulsing pixel aura.
IX, IY, IS = 56, 44, 196
aura = "".join(f'<path class="aura" style="animation-delay:{i * 0.2:.1f}s" fill="none" stroke="{c}" stroke-width="4" '
               f'd="{stepped_rect(IX - 8 - i * 8, IY - 8 - i * 8, IS + 16 + i * 16, IS + 16 + i * 16, 4)}"/>'
               for i, c in enumerate([CYAN, VIOLET, PINK]))
css.append(".aura{animation:aura 1.2s steps(1) infinite}@keyframes aura{0%{opacity:.9}33%{opacity:.35}66%{opacity:0}}")
body.append(f'<g class="bob">{aura}<g shape-rendering="geometricPrecision" transform="translate({IX} {IY}) scale({IS / 512:g})">{icon_markup()}</g>'
            + "".join(f'<path class="tw" style="animation-delay:{0.4 * i:.1f}s" fill="{WHITE}" '
                      f'd="M{IX + x * IS / 512 - 2:g} {IY + y * IS / 512 - 14:g}h4v10h10v4h-10v10h-4v-10h-10v-4h10z"/>'
                      for i, (x, y) in enumerate([(150, 128), (362, 128), (256, 262), (256, 398)]))
            + "</g>")
css.append(".bob{animation:bob 1.2s steps(1) infinite}.bob-slow{animation:bob 2.4s steps(1) infinite}"
           "@keyframes bob{50%{transform:translateY(-4px)}}")

# Header line with a blinking play arrow.
TX = 330
body.append(f'<path class="blink" fill="{GOLD}" d="{glyph_path(">", TX, 42, 3)}"/>'
            f'<path fill="#BAE6FD" d="{text_path("MINHYEONG YU ECOSYSTEM", TX + 30, 42, 3)}"/>')
css.append(".blink{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}")

# Title: hopping letters with a color wave and a hard pixel shadow.
TP, TY = 10, 88
palette = [CYAN, INDIGO, VIOLET, PINK, GOLD, PINK, VIOLET, INDIGO]
wave = "".join(f"{i * 100 / len(palette):.1f}%{{fill:{c}}}" for i, c in enumerate(palette))
css.append(f"@keyframes wave{{{wave}100%{{fill:{CYAN}}}}}"
           ".ltr{animation:hop 2.4s steps(1) infinite}"
           "@keyframes hop{0%{transform:translateY(0)}6%{transform:translateY(-10px)}12%{transform:translateY(-4px)}18%{transform:translateY(0)}}"
           ".ltr .fg{animation:wave 2.4s steps(1) infinite}")
for i, ch in enumerate("YUNIVERSE"):
    x = TX + i * 6 * TP
    body.append(f'<g class="ltr" style="animation-delay:{i * 0.12:.2f}s">'
                f'<path fill="#2E1065" d="{glyph_path(ch, x + 5, TY + 5, TP)}"/>'
                f'<path class="fg" style="animation-delay:{i * 0.15:.2f}s" fill="{CYAN}" d="{glyph_path(ch, x, TY, TP)}"/></g>')

# Tagline with a blinking cursor.
L1, L2 = "A CONNECTED UNIVERSE OF AI AGENTS,", "ONTOLOGY, CREATIVE & SCHOLARLY TOOLS."
body.append(f'<path fill="#CBD5E1" d="{text_path(L1, TX, 184, 3)}{text_path(L2, TX, 212, 3)}"/>'
            f'<rect class="blink" x="{TX + text_width(L2, 3) + 9}" y="212" width="15" height="21" fill="{CYAN}"/>')

# Marquee of the eight services along the bottom.
MY, MP = 284, 2
items = " * ".join(s.upper() for s in SERVICES) + " * "
span = len(items) * 6 * MP
copies = math.ceil(W / span) + 1
mq = "".join(text_path(items, k * span, MY, MP) for k in range(copies))
body.append(f'<rect y="{MY - 10}" width="{W}" height="34" fill="#05040F" opacity=".7"/>'
            f'<rect y="{MY - 12}" width="{W}" height="2" fill="{VIOLET}" opacity=".6"/>'
            f'<path class="marquee" fill="#E0F2FE" d="{mq}"/>')
css.append(f".marquee{{animation:marquee {span / 45:.1f}s steps({span // 2}) infinite}}"
           f"@keyframes marquee{{to{{transform:translateX(-{span}px)}}}}")

# CRT scanlines and a color-cycling pixel frame.
frame = stepped_rect(2, 2, W - 4, H - 4, 4)
css.append(".frame{animation:frame 1.8s steps(1) infinite}"
           f"@keyframes frame{{0%{{stroke:{CYAN}}}33%{{stroke:{VIOLET}}}66%{{stroke:{PINK}}}}}"
           "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" shape-rendering="crispEdges" role="img" aria-labelledby="title desc">
<title id="title">Yuniverse</title>
<desc id="desc">Animated 8-bit banner: the Yuniverse icon, the YUNIVERSE title, a ringed pixel planet and a marquee of the eight services in the Yuniverse.</desc>
<style>{"".join(css)}</style>
<defs>
<clipPath id="ybClip"><path d="{frame}"/></clipPath>
<pattern id="ybScan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" opacity=".22"/></pattern>
</defs>
<g clip-path="url(#ybClip)">
{chr(10).join(body)}
<rect width="{W}" height="{H}" fill="url(#ybScan)"/>
</g>
<path class="frame" d="{frame}" fill="none" stroke="{CYAN}" stroke-width="4"/>
</svg>
"""
OUT.write_text(svg, encoding="utf-8")
log(f"wrote {OUT} ({len(svg.encode())} bytes)")

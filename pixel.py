#!/usr/bin/env python3
"""Workshop-and-desktop pixel banner for Awesome Craft macOS. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


# 3x5 pixel font
F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["110", "111", "101", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    "V": ["101", "101", "101", "101", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.blink{animation:tw 1s steps(1) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""

# Warm slate and amber workshop (original palette, not a product colourway)
wall = ["#121016", "#18141c", "#1e1a22", "#242028", "#2c2630", "#342c38", "#3c3440"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
r(0, 28, W, 6, "#0c0a10")
r(0, 28, W, 1, "#5a4830")

title = "CRAFT MACOS"
tx, ty = 26, 2


def glyph(ch, x, y, col="#efe6d2"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#efe6d2")

for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#d4a574", "#c4b070", "#8fbf90", "#c4b8a0"][i % 4]
    r(x, 8, 1, 1, col, cls)

r(2, 26, 96, 2, "#5a4a32")
r(2, 28, 96, 5, "#2a2218")
r(2, 28, 96, 1, "#7a6848")

# Left: a tiled window grid (generic panes, not a product mark)
r(5, 14, 22, 12, "#1c1814")
r(5, 14, 22, 1, "#d4a574")
r(7, 16, 8, 4, "#2a2418")
r(8, 17, 5, 1, "#d4a574", "led")
r(16, 16, 9, 4, "#243018")
r(17, 17, 5, 1, "#8fbf90", "led2")
r(7, 21, 8, 4, "#201c18")
r(8, 22, 5, 1, "#c4b070", "led3")
r(16, 21, 9, 4, "#2a2418")
r(17, 22, 6, 1, "#c4b8a0")

# Centre: a menu-bar strip with a few generic status cells
r(30, 15, 28, 11, "#1a1614")
r(30, 15, 28, 1, "#c4b8a0")
r(32, 17, 24, 2, "#242028")
r(33, 17, 3, 2, "#8fbf90", "led")
r(37, 17, 3, 2, "#d4a574", "led2")
r(41, 17, 3, 2, "#c4b070", "led3")
r(50, 17, 5, 2, "#6a7a88")
r(32, 20, 24, 5, "#201c18")
r(34, 21, 10, 2, "#efe6d2", "glow")
r(34, 24, 16, 1, "#d4a574")

# Right: a terminal / prompt card
r(62, 14, 33, 12, "#18141c")
r(62, 14, 33, 1, "#8fbf90")
r(64, 17, 29, 7, "#121016")
r(66, 18, 8, 1, "#8fbf90", "led")
r(66, 20, 14, 1, "#d4a574", "led2")
r(66, 22, 6, 1, "#c4b070", "led3")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#d6c7a1">'
    f"&gt; desktop tiled, menu bar on"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)

dest = Path(__file__).resolve().parent / "assets" / "craft-macos.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")

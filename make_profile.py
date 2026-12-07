"""Generates the header artwork for the GitHub profile README ("moonlit lilac garden").

It is written twice, assets/header-dark.svg and assets/header-light.svg; the README
picks one with <picture> to match the viewer's GitHub theme.

Run:  python make_profile.py
Edit NAME below and re-run to change the name.
"""

import math
import os
import random
from xml.sax.saxutils import escape

NAME = "Nethmi Athukorala"

THEMES = {
    "dark": {
        "bg": "#0e0b14", "line": "#3a2f52", "ink": "#efe9f8",
        "glow": "#b9a3e3", "glow_opacity": 0.16, "leaf": "#5f8a6a", "stem": "#4c7357",
        "violet": "#9a83e0", "violet_light": "#c7b8f2", "outline": "#2c2244",
        "wing": ("#5e479c", "#a48ddb", "#e2d8f7"), "spot": "#fbf3dc", "body": "#241b33",
        "mote": "#f4ecff",
    },
    "light": {
        "bg": "#faf7fd", "line": "#dcd0ef", "ink": "#2d2140",
        "glow": "#f2d9a6", "glow_opacity": 0.35, "leaf": "#6f9a78", "stem": "#5d8766",
        "violet": "#8467cf", "violet_light": "#b7a4ea", "outline": "#3d2f5e",
        "wing": ("#6c54ad", "#a993dd", "#e6ddf8"), "spot": "#fffaf0", "body": "#2b2238",
        "mote": "#b9a3e3",
    },
}

SERIF = "Georgia, 'Palatino Linotype', 'Book Antiqua', 'Times New Roman', serif"

# Butterfly seen from above, head toward -y, left wings only (the right side is mirrored).
FOREWING = "M 0 -3 C -9 -26 -38 -42 -50 -33 C -58 -25 -50 -8 -33 0 C -20 5 -7 4 0 2 Z"
HINDWING = "M 0 2 C -14 3 -37 9 -37 23 C -37 36 -21 41 -11 35 C -4 30 0 19 0 8 Z"
VEINS = "M 0 -1 L -42 -30 M 0 0 L -46 -16 M 0 1 L -30 -2 M 0 4 L -30 22 M 0 5 L -16 33"
SPOTS = [(-41, -27, 3.2), (-34, -16, 2.3), (-44, -21, 1.6), (-25, 26, 3.0), (-14, 31, 2.0)]


def css(t):
    return f"""<style>
.flap {{ transform-origin: 0 0; animation: flap 4.2s ease-in-out infinite; }}
/* two slow wingbeats, then a glide with the wings open */
@keyframes flap {{ 0%, 44%, 100% {{ transform: scaleX(1) }} 11% {{ transform: scaleX(0.22) }}
  22% {{ transform: scaleX(1) }} 33% {{ transform: scaleX(0.22) }} }}
.sway {{ animation: sway 7s ease-in-out infinite; }}
@keyframes sway {{ 0%, 100% {{ transform: rotate(-1.5deg) }} 50% {{ transform: rotate(1.5deg) }} }}
.twinkle {{ animation: twinkle 4s ease-in-out infinite; }}
@keyframes twinkle {{ 0%, 100% {{ opacity: 0.15 }} 50% {{ opacity: 0.9 }} }}
.drift {{ animation: drift 14s linear infinite; }}
@keyframes drift {{ from {{ transform: translate(0, 0); opacity: 0 }} 15% {{ opacity: 0.7 }}
  85% {{ opacity: 0.7 }} to {{ transform: translate(30px, -120px); opacity: 0 }} }}
.rise {{ animation: rise 1.8s ease-out both; }}
@keyframes rise {{ from {{ opacity: 0; transform: translateY(10px) }} }}
</style>"""


def defs(t):
    a, b, c = t["wing"]
    return f"""<defs>
<radialGradient id="wing" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="52">
  <stop offset="0" stop-color="{a}"/><stop offset="0.5" stop-color="{b}"/><stop offset="1" stop-color="{c}"/>
</radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{t['glow']}" stop-opacity="{t['glow_opacity']}"/>
  <stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/></radialGradient>
</defs>"""


def butterfly(t, delay=0.0, speed=4.2):
    """A butterfly centred on its body, head toward -y."""
    spots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{t["spot"]}" opacity="0.92"/>' for x, y, r in SPOTS)
    wing = (f'<path d="{HINDWING}" fill="url(#wing)" stroke="{t["outline"]}" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<path d="{FOREWING}" fill="url(#wing)" stroke="{t["outline"]}" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<path d="{VEINS}" stroke="{t["outline"]}" stroke-width="0.6" opacity="0.35" fill="none"/>{spots}')
    timing = f'style="animation-duration:{speed}s;animation-delay:-{delay}s"'
    antenna = (f'<path d="M -1 -9 C -3 -20 -9 -27 -14 -28" stroke="{t["body"]}" stroke-width="1.2" fill="none"/>'
               f'<circle cx="-14" cy="-28" r="1.8" fill="{t["body"]}"/>')
    return (f'<g class="flap" {timing}>{wing}</g>'
            f'<g transform="scale(-1,1)"><g class="flap" {timing}>{wing}</g>{antenna}</g>{antenna}'
            f'<ellipse cx="0" cy="8" rx="2.6" ry="14" fill="{t["body"]}"/>'
            f'<circle cx="0" cy="-7" r="3.4" fill="{t["body"]}"/>')


def violet(t, x, y, r=7, rot=0):
    """Five-petal violet."""
    petals = "".join(
        f'<ellipse cx="0" cy="{-r * 0.62:.1f}" rx="{r * 0.42:.1f}" ry="{r * 0.66:.1f}" '
        f'fill="{t["violet"] if i % 2 else t["violet_light"]}" transform="rotate({i * 72})"/>'
        for i in range(5))
    return (f'<g transform="translate({x},{y}) rotate({rot})">{petals}'
            f'<circle r="{r * 0.22:.1f}" fill="#f6e7a8"/></g>')


def leaf(t, x, y, rot, size=1.0):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{10 * size:.1f}" ry="{4 * size:.1f}" fill="{t["leaf"]}" '
            f'opacity="0.9" transform="rotate({rot} {x} {y})"/>')


def vine(t, flip=False, width=1200):
    """A curling vine with leaves and violets in the bottom-left corner (or bottom-right)."""
    stems = (f'<path d="M -20 360 C 40 320, 30 250, 95 225 S 175 165, 150 120 S 100 95, 118 72" '
             f'stroke="{t["stem"]}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
             f'<path d="M 118 72 c 6 -10 20 -8 20 2 c 0 8 -10 9 -12 3" stroke="{t["stem"]}" '
             f'stroke-width="1.8" fill="none" stroke-linecap="round"/>'
             f'<path d="M 95 225 C 130 230, 160 260, 210 255 c 12 -2 14 -16 4 -18 c -7 -1 -9 7 -3 9" '
             f'stroke="{t["stem"]}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
             f'<path d="M 60 280 C 20 260, 10 220, 30 195 c 8 -9 20 -2 15 7" '
             f'stroke="{t["stem"]}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
    leaves = "".join(leaf(t, *p) for p in [(70, 248, -40), (128, 200, -70, 1.2), (163, 150, -100),
                                            (150, 244, 15), (40, 228, 60, 0.9), (185, 258, -10, 0.8)])
    flowers = "".join(violet(t, *p) for p in [(118, 72, 9, 10), (210, 250, 7, 30), (30, 195, 6, -15),
                                               (160, 118, 6, 40), (75, 300, 7, 0)])
    mirror = f' transform="translate({width},0) scale(-1,1)"' if flip else ""
    return f'<g{mirror}><g class="sway" style="transform-origin: 0px 360px">{stems}{leaves}{flowers}</g></g>'


def svg(t, w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(title)}">\n<title>{escape(title)}</title>\n{css(t)}\n{defs(t)}\n'
            f'<rect width="{w}" height="{h}" rx="18" fill="{t["bg"]}"/>\n{body}\n</svg>\n')


def flying(t, path, dur, begin, scale, flap_speed, flap_delay):
    return (f'<g><animateMotion path="{path}" dur="{dur}s" begin="-{begin}s" rotate="auto" repeatCount="indefinite"/>'
            f'<g transform="rotate(90) scale({scale})">{butterfly(t, delay=flap_delay, speed=flap_speed)}</g></g>')


def header(t, dark):
    w, h = 1200, 360
    rnd = random.Random(7)
    sky = []
    if dark:
        for _ in range(60):
            x, y, r = rnd.uniform(20, w - 20), rnd.uniform(15, h - 60), rnd.uniform(0.6, 1.6)
            sky.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{t["mote"]}" class="twinkle" '
                       f'style="animation-delay:-{rnd.uniform(0, 4):.1f}s;animation-duration:{rnd.uniform(3, 6):.1f}s"/>')
    else:
        for _ in range(28):
            x, y, r = rnd.uniform(80, w - 80), rnd.uniform(140, h), rnd.uniform(1, 2.4)
            sky.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{t["mote"]}" class="drift" '
                       f'style="animation-delay:-{rnd.uniform(0, 14):.1f}s"/>')
    flights = [
        ("M -80 250 C 150 120, 330 330, 520 200 S 820 60, 980 160 S 1180 280, 1300 140", 34, 0, 0.62, 4.2, 0),
        ("M 1290 90 C 1050 180, 960 40, 760 110 S 430 290, 250 170 S 30 90, -90 170", 41, 12, 0.5, 4.8, 1.6),
        ("M 300 400 C 380 250, 520 300, 600 260 S 760 330, 860 230 S 1000 120, 1100 -60", 29, 18, 0.42, 3.8, 2.7),
    ]
    body = f"""<circle cx="{960 if dark else 240}" cy="70" r="260" fill="url(#glow)"/>
{''.join(sky)}
{vine(t)}
{vine(t, flip=True)}
<g class="rise">
<text x="600" y="190" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="72" fill="{t['ink']}">{escape(NAME)}</text>
<path d="M 520 232 H 585 M 615 232 H 680" stroke="{t['line']}" stroke-width="1.2"/>
{violet(t, 600, 232, 7)}
</g>
{''.join(flying(t, *f) for f in flights)}"""
    return svg(t, w, h, body, NAME)


def main():
    os.makedirs("assets", exist_ok=True)
    for theme, t in THEMES.items():
        with open(f"assets/header-{theme}.svg", "w", encoding="utf-8") as f:
            f.write(header(t, theme == "dark"))
    print("wrote assets/header-dark.svg and assets/header-light.svg")


if __name__ == "__main__":
    main()

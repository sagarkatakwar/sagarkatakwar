"""Draws the images for my profile and project READMEs, in dark and light.

Animation is CSS only, because GitHub does not run JavaScript in images.
Usage: python make_art.py
"""
import math
from pathlib import Path

BASE = {
    "dark": dict(ink="#e6edf3", mute="#3d444d", bg="#0d1117"),
    "light": dict(ink="#1f2328", mute="#c4ccd6", bg="#ffffff"),
}
ACCENT = dict(dark="#f0914a", light="#b8500f")  # copper
DESC = ("A sensor signal flows along a circuit trace, under the letters of the name, "
        "into a small neural network whose nodes light up.")


def svg(w, h, css, body, title, desc):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc><style>{css}'
            '@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>' + body + "</svg>\n")


def poly(points):
    return "M" + "L".join(f"{x:g} {y:g}" for x, y in points)


# ------------------------------------------------------------------- banner
# Letters drawn like PCB traces: 45 degree corners, round ends, one line width.
GLYPH = {  # (strokes, x of the pad where the bus connects)
    "S": ([[(64, 16), (48, 0), (16, 0), (0, 16), (0, 34), (16, 50), (48, 50), (64, 66), (64, 84), (48, 100), (16, 100), (0, 84)]], 32),
    "A": ([[(0, 100), (0, 24), (24, 0), (40, 0), (64, 24), (64, 100)], [(0, 62), (64, 62)]], 0),
    "G": ([[(64, 16), (48, 0), (16, 0), (0, 16), (0, 84), (16, 100), (48, 100), (64, 84), (64, 54), (38, 54)]], 32),
    "R": ([[(0, 100), (0, 0), (48, 0), (64, 16), (64, 38), (48, 54), (0, 54)], [(26, 54), (64, 92), (64, 100)]], 0),
    "K": ([[(0, 0), (0, 100)], [(64, 0), (64, 10), (24, 50), (64, 90), (64, 100)], [(0, 50), (24, 50)]], 0),
    "T": ([[(0, 0), (64, 0)], [(32, 0), (32, 100)]], 32),
    "W": ([[(0, 0), (0, 80), (20, 100), (32, 88), (44, 100), (64, 80), (64, 0)], [(32, 88), (32, 44)]], 20),
}


def trace(theme):
    c, a, T = BASE[theme], ACCENT[theme], 5.0
    at = lambda x: 0.10 + (x - 196) / 790 * 0.42       # when the pulse passes x, as a share of the loop
    delay = lambda p: f'style="animation-delay:{(p - 1) * T:.2f}s"'
    css = (f".i{{fill:none;stroke:{c['ink']};stroke-width:11;stroke-linecap:round;stroke-linejoin:round;animation:l {T}s linear infinite}}"
           f".b{{fill:none;stroke:{c['mute']};stroke-width:3;stroke-linejoin:round;stroke-linecap:round}}"
           f".e{{stroke:{c['mute']};stroke-width:2}}.p{{fill:{c['mute']}}}"
           f".w{{fill:none;stroke:{a};stroke-width:5;stroke-linecap:round;stroke-linejoin:round;animation:s 2.5s linear infinite}}"
           f".x{{fill:none;stroke:{a};stroke-width:5;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:70 3000;stroke-dashoffset:71}}"
           f".n{{fill:{c['bg']};stroke:{c['mute']};stroke-width:3}}"
           f".o{{fill:{a};animation:o {T}s linear infinite}}.k{{stroke:{a};stroke-width:3;opacity:0;animation:o {T}s linear infinite}}"
           f"@keyframes l{{0%{{stroke:{a}}}6%{{stroke:{a}}}22%,100%{{stroke:{c['ink']}}}}}"
           "@keyframes s{to{transform:translateX(140px)}}"
           "@keyframes o{0%{opacity:0}3%,16%{opacity:1}34%,100%{opacity:0}}")
    b = []
    # sensor signal, 140 px period
    f = lambda x: 170 - 58 * (0.7 * math.sin(2 * math.pi * x / 140) + 0.42 * math.sin(6 * math.pi * x / 140 + 0.7))
    pts = [(x, round(f(x), 1)) for x in range(-132, 200, 4)]
    b.append(f'<clipPath id="c"><rect x="20" y="60" width="164" height="220"/></clipPath><g clip-path="url(#c)"><path class="w" d="{poly(pts)}"/></g>')
    x0, runs = 250, []
    for row, (word, y) in enumerate((("SAGAR", 36), ("KATAKWAR", 192))):
        bus = y + 124
        for i, ch in enumerate(word):
            x = x0 + i * 88
            strokes, foot = GLYPH[ch]
            b.append(f'<path class="b" d="M{x + foot} {bus}V{y + 100}"/>')
            b.append(f'<path class="i" {delay(at(x + 20))} d="{"".join(poly([(x + px, y + py) for px, py in s]) for s in strokes)}"/>')
            b.append(f'<circle class="p" cx="{x + foot}" cy="{bus}" r="6"/>')
    X = [990, 1078, 1164]
    Y = [[90, 178, 266], [58, 138, 218, 298], [138, 218]]
    runs = [
        [(196, 170), (206, 160), (896, 160), (966, 90), (978, 90)],
        [(196, 170), (206, 160), (914, 160), (932, 178), (978, 178)],
        [(196, 170), (196, 286), (226, 316), (940, 316), (981, 275)],
    ]
    for i, r in enumerate(runs):
        L = sum(math.dist(p, q) for p, q in zip(r, r[1:]))
        b.insert(1, f'<path class="b" d="{poly(r)}"/>')
        css += f"@keyframes r{i}{{0%,10%{{stroke-dashoffset:71}}52%,100%{{stroke-dashoffset:{-L:.0f}}}}}"
        b.append(f'<path class="x" style="animation:r{i} {T}s linear infinite" d="{poly(r)}"/>')
    b.append(f'<circle cx="190" cy="170" r="10" fill="{a}"/>')
    for l in (0, 1):
        for i, y1 in enumerate(Y[l]):
            for j, y2 in enumerate(Y[l + 1]):
                b.append(f'<path class="e" d="M{X[l]} {y1}L{X[l + 1]} {y2}"/>')
                if (i + 2 * j + l) % 3 != 1 and not (l == 1 and j == 1):
                    b.append(f'<path class="k" {delay(0.56 + 0.10 * l)} d="M{X[l]} {y1}L{X[l + 1]} {y2}"/>')
    for l in range(3):
        for j, y in enumerate(Y[l]):
            b.append(f'<circle class="n" cx="{X[l]}" cy="{y}" r="13"/>')
            if not (l == 2 and j == 1):
                b.append(f'<circle class="o" {delay(0.52 + 0.10 * l)} cx="{X[l]}" cy="{y}" r="{13 if l < 2 else 17}"/>')
    return svg(1200, 340, css, "".join(b), "Sagar Katakwar", DESC)


# -------------------------------------------------------------- shared parts
GLYPH.update({
    "O": ([[(16, 0), (48, 0), (64, 16), (64, 84), (48, 100), (16, 100), (0, 84), (0, 16), (16, 0)]], 32),
    "I": ([[(32, 0), (32, 100)]], 32),
    "L": ([[(0, 0), (0, 100), (60, 100)]], 0),
    "H": ([[(0, 0), (0, 100)], [(64, 0), (64, 100)], [(0, 50), (64, 50)]], 0),
    "N": ([[(0, 100), (0, 0), (8, 0), (56, 100), (64, 100), (64, 0)]], 0),
    "D": ([[(0, 0), (44, 0), (64, 20), (64, 80), (44, 100), (0, 100), (0, 0)]], 0),
    "E": ([[(60, 0), (0, 0), (0, 100), (60, 100)], [(0, 50), (48, 50)]], 0),
    "+": ([[(32, 28), (32, 72)], [(10, 50), (54, 50)]], 32),
})
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


class Art:
    """Collects shapes in the banner's style: 45 degree lines, round ends, one accent."""

    def __init__(self, theme, w, h):
        self.c, self.a, self.w, self.h = BASE[theme], ACCENT[theme], w, h
        self.b, self.k = [], 0
        c, a = self.c, self.a
        self.css = (f"path,circle,rect{{fill:none;stroke-linecap:round;stroke-linejoin:round}}"
                    f".i{{stroke:{c['ink']};stroke-width:4.5}}.a{{stroke:{a};stroke-width:4.5}}.m{{stroke:{c['mute']};stroke-width:3.5}}"
                    f".f{{fill:{a}}}.g{{fill:{c['mute']}}}.x{{stroke:{a};stroke-width:4.5}}"
                    f".t{{fill:{c['ink']};font-family:{FONT}}}.z{{animation:z 4s linear infinite}}"
                    "@keyframes z{0%,12%{opacity:1}40%,90%{opacity:.12}100%{opacity:1}}")

    def line(self, pts, cls="i"):
        self.b.append(f'<path class="{cls}" d="{poly(pts)}"/>')

    def dot(self, x, y, r, cls="f"):
        self.b.append(f'<circle class="{cls}" cx="{x}" cy="{y}" r="{r}"/>')

    def words(self, s, x, y, size, anchor="middle", weight=500):
        self.b.append(f'<text class="t" x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')

    def wire(self, pts, start=0.0, dur=4.0):
        """A track with a pulse running along it once per loop, from `start` (share of the loop)."""
        L, k = sum(math.dist(p, q) for p, q in zip(pts, pts[1:])), self.k
        self.k += 1
        end = min(0.98, start + L / 420)
        self.line(pts, "m")
        self.css += (f"@keyframes w{k}{{0%,{100 * start:.0f}%{{stroke-dashoffset:31}}{100 * end:.0f}%,100%{{stroke-dashoffset:{-L:.0f}}}}}")
        self.b.append(f'<path class="x" style="stroke-dasharray:30 3000;stroke-dashoffset:31;animation:w{k} {dur}s linear infinite" d="{poly(pts)}"/>')

    def title(self, word, x, y, s):
        d = ""
        for ch in word:
            slim = 24 if ch == "I" else 0  # an I needs less room than the other letters
            for st in GLYPH.get(ch, ([], 0))[0]:
                d += poly([(round(x + (px - slim) * s, 1), round(y + py * s, 1)) for px, py in st])
            x += (88 - 2 * slim - (28 if ch == " " else 0)) * s
        self.b.append(f'<path class="i" style="stroke-width:{11 * s:.1f}" d="{d}"/>')

    def board(self):
        """Card outline: a PCB edge with four mounting holes."""
        w, h, c = self.w - 3, self.h - 3, 22
        self.line([(3 + c, 3), (w - c, 3), (w, 3 + c), (w, h - c), (w - c, h), (3 + c, h), (3, h - c), (3, 3 + c), (3 + c, 3)], "m")
        for x in (22, self.w - 22):
            for y in (22, self.h - 22):
                self.dot(x, y, 6, "m")

    def out(self, name, desc):
        return svg(self.w, self.h, self.css, "".join(self.b), name, desc)

    # --- drawings, (x, y) is the top left corner
    def plant(self, x, y):
        q = lambda pts: [(x + a, y + b) for a, b in pts]
        self.line(q([(0, 70), (8, 128), (20, 140), (80, 140), (92, 128), (100, 70)]))
        self.line(q([(-6, 70), (106, 70)]))
        self.line(q([(38, 70), (38, 10)]))
        self.line(q([(38, 48), (22, 48), (4, 30), (4, 22), (20, 22), (38, 40)]))
        self.line(q([(38, 26), (52, 26), (68, 10), (68, 2), (54, 2), (38, 18)]))
        self.line(q([(62, 40), (92, 40), (92, 56), (62, 56), (62, 40)]), "a")
        self.line(q([(69, 56), (69, 108)]), "a")
        self.line(q([(85, 56), (85, 108)]), "a")

    def ldr(self, x, y):
        self.dot(x, y, 21, "a")
        self.line([(x - 13, y), (x - 8, y), (x - 8, y - 9), (x, y - 9), (x, y + 9), (x + 8, y + 9), (x + 8, y), (x + 13, y)], "a")
        for d in (0, 16):
            self.line([(x - 40 + d, y - 36), (x - 29 + d, y - 25)], "i")

    def chip(self, x, y, s, label):
        self.line([(x + 10, y), (x + s, y), (x + s, y + s), (x, y + s), (x, y + 10), (x + 10, y)])
        for k in (0.22, 0.5, 0.78):
            self.line([(x - 13, y + k * s), (x, y + k * s)])
            self.line([(x + s, y + k * s), (x + s + 13, y + k * s)])
        self.words(label, x + s / 2, y + s / 2 + 8, 23, weight=700)

    def chart(self, x, y, w, h):
        self.line([(x, y), (x, y + h), (x + w, y + h)])
        pts = [(x + 12 + k * (w - 16), y + h * v) for k, v in
               ((0, .52), (.12, .60), (.22, .68), (.30, .76), (.36, .22), (.50, .32), (.62, .42), (.74, .52), (.84, .62), (.90, .20), (1, .28))]
        L = sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
        self.css += f"@keyframes c{{0%{{stroke-dashoffset:{L:.0f}}}55%,92%{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:0}}}}"
        self.b.append(f'<path class="a" style="stroke-dasharray:{L:.0f};animation:c 8s linear infinite" d="{poly(pts)}"/>')

    def cloud(self, x, y):
        self.line([(x + a, y + b) for a, b in ((18, 70), (0, 52), (0, 38), (16, 22), (32, 22), (48, 4), (76, 4), (96, 24), (112, 24), (126, 38), (126, 54), (110, 70), (18, 70))])

    def wind(self, x, y):
        self.line([(x, y - 9), (x + 26, y - 9), (x + 36, y - 19), (x + 28, y - 27)], "a")
        self.line([(x, y + 3), (x + 42, y + 3)], "a")
        self.line([(x, y + 15), (x + 24, y + 15), (x + 32, y + 23)], "a")

    def drop(self, x, y):
        self.line([(x + 21, y - 25), (x + 38, y + 2), (x + 38, y + 11), (x + 27, y + 22), (x + 15, y + 22), (x + 4, y + 11), (x + 4, y + 2), (x + 21, y - 25)], "a")

    def gauge(self, x, y):
        self.dot(x + 21, y, 22, "a")
        self.line([(x + 21, y), (x + 31, y - 10)], "a")
        self.dot(x + 21, y, 3)

    def tree(self, x, y, route, start):
        kids = {(0, 0): [(-17, 40), (17, 40)], (-17, 40): [(-27, 80), (-9, 80)], (17, 40): [(9, 80), (27, 80)]}
        for (a, b), ch in kids.items():
            for p, q in ch:
                self.line([(x + a, y + b), (x + p, y + q)], "m")
        for p in list(kids) + [q for ch in kids.values() for q in ch]:
            self.b.append(f'<circle cx="{x + p[0]}" cy="{y + p[1]}" r="5.5" style="fill:{self.c["bg"]};stroke:{self.c["ink"]};stroke-width:3.5"/>')
        st = f"animation-delay:{(start - 1) * 4:.2f}s"
        self.b.append(f'<g class="z" style="{st}"><path class="a" d="{poly([(x + a, y + b) for a, b in route])}"/>'
                      + "".join(f'<circle class="f" cx="{x + a}" cy="{y + b}" r="7.5"/>' for a, b in route) + "</g>")

    def thermometer(self, x, y):
        self.line([(x, y + 92), (x, y + 10), (x + 10, y), (x + 20, y), (x + 30, y + 10), (x + 30, y + 92)])
        self.b.append(f'<path class="i" d="M{x} {y + 92}A24 24 0 1 0 {x + 30} {y + 92}"/>')
        self.dot(x + 15, y + 111, 13)
        self.css += "@keyframes h{0%,45%{transform:scaleY(.45)}70%,85%{transform:scaleY(1)}100%{transform:scaleY(.45)}}"
        self.b.append(f'<g transform="translate({x + 15} {y + 104})"><path style="stroke:{self.a};stroke-width:9;animation:h 4s ease-in-out infinite" d="M0 0V-70"/></g>')


def forest(d, x, y):
    """Three decision trees fed from the left, one path lit in each. Returns the exit point."""
    routes = ([(0, 0), (-17, 40), (-9, 80)], [(0, 0), (17, 40), (27, 80)], [(0, 0), (-17, 40), (-27, 80)])
    d.wire([(x, y + 45), (x, y - 4), (x + 16, y - 20), (x + 226, y - 20)], .20)
    for i in range(3):
        d.line([(x + 46 + 90 * i, y - 20), (x + 46 + 90 * i, y)], "m")
    for i, r in enumerate(routes):
        ex = x + 46 + 90 * i + r[-1][0]
        d.line([(ex, y + 80), (ex, y + 105)], "m")
    return routes


def soil_card(theme):
    d = Art(theme, 600, 340)
    d.board(); d.title("SOIL + LIGHT", 46, 44, .40)
    d.wire([(158, 160), (182, 160), (232, 210), (288, 210)], .02)
    d.wire([(243, 146), (258, 146), (271, 159), (288, 159)], .06)
    d.wire([(405, 185), (446, 185)], .36)
    d.plant(62, 112); d.ldr(222, 146); d.chip(301, 139, 91, "ESP32"); d.chart(456, 128, 100, 112)
    d.words("Plant sensor dashboard, now with a demo mode", 46, 304, 21, "start")
    return d.out("Soil and light dashboard", "A soil probe in a plant pot and a light sensor feed an ESP32, which feeds a live chart.")


def weather_card(theme):
    d = Art(theme, 600, 340)
    d.board(); d.title("LONDON WEATHER", 46, 44, .40)
    d.wire([(108, 132), (128, 132), (170, 174), (180, 174)], .0); d.wire([(108, 190), (164, 190), (180, 174)], .03); d.wire([(108, 246), (128, 246), (180, 194), (180, 174)], .06)
    routes = forest(d, 180, 135)
    d.wire([(217, 240), (456, 240), (484, 212), (498, 212)], .52)
    for i, r in enumerate(routes):
        d.tree(226 + 90 * i, 135, r, .40 + .04 * i)
    d.wind(56, 132); d.drop(60, 190); d.gauge(60, 246); d.thermometer(508, 112)
    d.words("A year of data, simple models, one leak fixed", 46, 304, 21, "start")
    return d.out("London weather", "Wind, humidity and pressure readings feed three small decision trees, which estimate a temperature.")


def soil_diagram(theme):
    d = Art(theme, 1000, 250)
    d.wire([(136, 88), (160, 88), (212, 140), (298, 140)], .02)
    d.wire([(241, 70), (262, 70), (281, 89), (298, 89)], .06)
    d.wire([(415, 115), (518, 115)], .34); d.wire([(660, 115), (766, 115)], .60)
    d.plant(40, 40); d.ldr(220, 70); d.chip(311, 69, 91, "ESP32"); d.cloud(526, 74)
    d.line([(776, 40), (960, 40), (960, 188), (776, 188), (776, 40)]); d.line([(776, 66), (960, 66)])
    for x in (791, 807):
        d.dot(x, 53, 3.5, "g")
    d.chart(796, 82, 144, 90)
    for s, x in (("FC-28 + LDR", 150), ("ESP32", 356), ("ThingSpeak", 590), ("web page", 868)):
        d.words(s, x, 230, 26) if s != "ESP32" else d.words("reads + warns", x, 230, 26)
    return d.out("How the dashboard gets its data", "An FC-28 soil probe and an LDR connect to an ESP32. The ESP32 uploads to ThingSpeak and the web page reads it.")


def weather_diagram(theme):
    d = Art(theme, 1000, 250)
    d.wire([(108, 52), (150, 52), (198, 100), (330, 100)], .0); d.wire([(108, 110), (320, 110), (330, 100)], .03); d.wire([(108, 166), (152, 166), (208, 110)], .06)
    routes = forest(d, 330, 61)
    d.wire([(367, 166), (620, 166), (664, 122), (770, 122)], .52)
    for i, r in enumerate(routes):
        d.tree(376 + 90 * i, 61, r, .40 + .04 * i)
    d.wind(56, 52); d.drop(60, 110); d.gauge(60, 166); d.thermometer(790, 34)
    d.words("wind, humidity, pressure", 40, 230, 26, "start"); d.words("Random Forest", 466, 230, 26); d.words("temperature", 805, 230, 26)
    return d.out("What the model does", "Wind, humidity and pressure readings go into a Random Forest, which estimates the temperature at that time.")


if __name__ == "__main__":
    here = Path(__file__).parent
    for name, fn in (("banner", trace), ("card-soil", soil_card), ("card-weather", weather_card),
                     ("diagram-soil", soil_diagram), ("diagram-weather", weather_diagram)):
        for theme in BASE:
            data = fn(theme)
            (here / f"{name}-{theme}.svg").write_text(data, encoding="utf-8", newline="\n")
            print(name, theme, f"{len(data) / 1024:.0f} KB")

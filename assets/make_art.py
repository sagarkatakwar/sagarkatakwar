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
    "M": ([[(0, 100), (0, 0), (8, 0), (32, 40), (56, 0), (64, 0), (64, 100)]], 0),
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


# ------------------------------------------------------------ profile panels
SOFT = dict(dark="#6e7681", light="#8c959f")   # bars that are not the point of the chart
QUIET = dict(dark="#9198a1", light="#59636e")  # secondary text

# One simulated day from simulator.js in the dashboard repo (seed 7, a point every 30 minutes).
SOIL = [34.5, 35.2, 35, 34, 32.6, 33.7, 32.4, 68.8, 67.2, 67.1, 64.7, 66.5, 65.5, 63.8, 63.1, 63, 62.6, 61, 61, 60.2, 59, 59.6, 58.3, 58, 56.8,
        57.2, 57.3, 57.5, 55.8, 56.4, 56.8, 55.8, 55.1, 56.1, 54.2, 54.4, 53.8, 55.4, 69.6, 54.8, 54.5, 53.2, 53.3, 52.5, 51.9, 52.4, 52.5, 52.4, 51.7]
LIGHT = [3.3, 11.1, 21.5, 26.3, 32.6, None, 48.4, 47.8, 55, 64.7, 62.3, 62.5, 63.9, 67.4, 68.2, 65.7, 66, 61.9, None, 53.1, 43.9, 37.8, 33, 26.8, 17.6,
         12.3, 3, 4.3, 5, 3.6, 4.3, 4.3, 2.4, 3.4, 3.5, 4.4, 2.1, 5, 2.6, 4.6, 2.4, 3.6, 2.6, 2.6, 3.8, 4.6, 2.5, 2.6, 3.4]
# Weekly mean temperature, from weather_london_cleaned.csv in the weather repo.
TEMP = [3.4, 4.4, 7.1, 4.9, 7.1, 2.6, 6.1, 11.8, 7.0, 6.9, 9.1, 9.6, 13.4, 7.5, 7.9, 11.2, 11.0, 10.1, 14.0, 12.7, 12.6, 19.5, 19.7, 22.2, 15.5, 18.0,
        19.0, 19.3, 25.6, 20.1, 18.0, 18.6, 19.1, 18.8, 17.0, 22.0, 18.9, 18.4, 16.4, 14.5, 14.2, 14.3, 13.8, 10.5, 11.4, 11.0, 7.9, 5.6, 6.5, 10.5, 6.6, 10.9]
# Average error on the random 20% test split, from notebook 3 in the weather repo.
ERRORS = [("Decision tree", 5.44), ("Always guess the average", 5.17), ("Linear regression", 4.63), ("KNN", 4.36), ("Random forest", 3.83)]


class Panel(Art):
    def __init__(self, theme, w, h):
        super().__init__(theme, w, h)
        self.css += (f".u{{fill:{QUIET[theme]};font-family:{FONT}}}.h{{stroke:{self.c['mute']};stroke-width:1}}"
                     f".y{{stroke:{self.a};stroke-width:2.5}}.v{{fill:{SOFT[theme]}}}")
        self.board()

    def note(self, s, x, y, size=17, anchor="start"):
        self.b.append(f'<text class="u" x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{s}</text>')

    def series(self, values, x, y, w, h, lo, hi, ticks, xticks, loop=12):
        """Line chart that draws itself once per loop. Missing values leave a gap."""
        py_ = lambda v: round(y + h - (v - lo) / (hi - lo) * h, 1)
        px_ = lambda i: round(x + i / (len(values) - 1) * w, 1)
        for v in ticks:
            self.b.append(f'<path class="h" d="M{x} {py_(v)}H{x + w}"/>')
            self.note(f"{v}", x - 8, py_(v) + 6, 16, "end")
        for i, s, anchor in xticks:
            self.note(s, px_(i), y + h + 21, 16, anchor)
        runs, cur = [], []
        for i, v in enumerate(values):
            if v is None:
                runs.append(cur)
                cur = []
            else:
                cur.append((px_(i), py_(v)))
        for r in runs + [cur]:
            k, L = self.k, sum(math.dist(p, q) for p, q in zip(r, r[1:]))
            self.k += 1
            a, b = (60 * (p[0] - x) / w for p in (r[0], r[-1]))
            self.css += (f"@keyframes d{k}{{0%,{a:.1f}%{{stroke-dashoffset:{L + 4:.0f};opacity:1}}{b:.1f}%,95%{{stroke-dashoffset:0;opacity:1}}"
                         f"99%{{stroke-dashoffset:0;opacity:0}}100%{{stroke-dashoffset:{L + 4:.0f};opacity:0}}}}")
            self.b.append(f'<path class="y" opacity=".35" d="{poly(r)}"/>')  # the chart is never empty
            self.b.append(f'<path class="y" style="stroke-dasharray:{L + 4:.0f};animation:d{k} {loop}s linear infinite" d="{poly(r)}"/>')
        return px_, py_


def soil_panel(theme):
    d = Panel(theme, 840, 340)
    d.wire([(136, 178), (160, 178), (210, 228), (246, 228)], .02)
    d.wire([(203, 128), (216, 128), (232, 144), (232, 177), (246, 177)], .06)
    d.wire([(363, 202), (398, 202)], .30)
    d.plant(40, 130); d.ldr(182, 128); d.chip(259, 157, 91, "ESP32")
    d.words("Soil moisture, %", 446, 48, 20, "start", 600)
    d.series(SOIL, 446, 64, 350, 78, 0, 100, (0, 50, 100), ())
    d.words("Light, %", 446, 184, 20, "start", 600)
    d.series(LIGHT, 446, 200, 350, 78, 0, 100, (0, 50, 100), ((0, "6 am", "start"), (24, "6 pm", "middle"), (48, "6 am", "end")))
    d.note("Simulated data", 40, 312)
    return d.out("Soil and light dashboard", "A soil probe and a light sensor feed an ESP32. Two charts show one simulated day: "
                 "soil moisture jumps when the plant is watered and then dries, and light rises and falls with the sun.")


def weather_panel(theme):
    d = Panel(theme, 840, 340)
    d.words("London 2021, weekly mean °C", 66, 48, 20, "start", 600)
    d.series(TEMP, 66, 70, 316, 200, 0, 30, (0, 10, 20, 30), ((0, "Jan", "start"), (26, "Jul", "middle"), (51, "Dec", "end")))
    d.wire([(394, 120), (430, 120), (440, 130)], .30)
    d.tree(444, 134, [(0, 0), (17, 40), (9, 80)], .52)
    d.wire([(453, 222), (453, 238), (470, 255), (486, 255)], .62)
    d.words("Average error, °C", 510, 48, 20, "start", 600)
    for i, (name, v) in enumerate(ERRORS):
        y, w = 78 + 46 * i, v / 6 * 250
        best = v == min(e for _, e in ERRORS)
        (d.words if best else d.note)(name, 510, y, 17, "start")
        d.b.append(f'<path class="{"f" if best else "v"}" d="M510 {y + 8}h{w - 4:.1f}a4 4 0 0 1 4 4v2a4 4 0 0 1 -4 4H510z"/>')
        d.words(f"{v:.2f}", round(510 + w + 9), y + 19, 17, "start", 700 if best else 500)
    d.note("Shorter is better. Random 20% test split.", 510, 312, 16)
    return d.out("London weather", "A line chart of weekly mean temperature in London through 2021, and bars of average error: "
                 + ", ".join(f"{n.lower()} {v:.2f}" for n, v in ERRORS) + " degrees Celsius.")


def bus_parts(d, y):
    """GPS module and SIM800L on an ESP32, then the cloud, then the phone app."""
    d.wire([(96, y + 24), (118, y + 24), (138, y + 44), (163, y + 44)], .02)
    d.wire([(281, y + 70), (306, y + 70), (322, y + 54), (340, y + 54)], .28)
    d.wire([(470, y + 54), (548, y + 54)], .52)
    # GPS module: antenna square with signal arcs
    d.line([(44, y + 4), (92, y + 4), (92, y + 48), (44, y + 48), (44, y + 4)], "a")
    d.dot(68, y + 26, 9, "a")
    for r in (12, 24):
        d.line([(68 - r, y - 8 - r * .6), (68 - r + 6, y - 14 - r * .6), (68 + r - 6, y - 14 - r * .6), (68 + r, y - 8 - r * .6)])
    d.chip(176, y + 18, 92, "ESP32")
    d.cloud(342, y + 16)


def phone_map(d, x, y, w, h):
    """Phone with a map: a route, its stops and a bus driving along it."""
    d.line([(x + 12, y), (x + w - 12, y), (x + w, y + 12), (x + w, y + h - 12), (x + w - 12, y + h), (x + 12, y + h), (x, y + h - 12), (x, y + 12), (x + 12, y)])
    route = [(x + 24, y + 52), (x + 56, y + 30), (x + 104, y + 30), (x + 128, y + 54), (x + 92, y + 84), (x + 128, y + 116), (x + 128, y + h - 58)]
    d.line(route, "m")
    for p in route[::2] + [route[1]]:
        d.b.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="6" style="fill:{d.c["bg"]};stroke:{d.c["ink"]};stroke-width:3"/>')
    legs = [math.dist(p, q) for p, q in zip(route, route[1:])]
    done, frames = 0, []
    for i, p in enumerate(route):
        frames.append(f"{8 + 82 * done / sum(legs):.1f}%{{transform:translate({p[0]}px,{p[1]}px)}}")
        done += legs[i] if i < len(legs) else 0
    d.css += (f"@keyframes bus{{0%{{transform:translate({route[0][0]}px,{route[0][1]}px)}}" + "".join(frames)
              + f"100%{{transform:translate({route[-1][0]}px,{route[-1][1]}px)}}}}")
    d.b.append(f'<g transform="translate({route[3][0]} {route[3][1]})" style="animation:bus 12s linear infinite"><circle class="f" r="15"/>'
               f'<path d="M-7 -7H7V5H-7zM-7 -1H7" style="stroke:{d.c["bg"]};stroke-width:2.5"/></g>')
    d.line([(x + 20, y + h - 34), (x + 84, y + h - 34)])
    d.line([(x + 20, y + h - 18), (x + 58, y + h - 18)], "m")


def bus_panel(theme):
    d = Panel(theme, 840, 340)
    bus_parts(d, 116)
    d.words("GPS", 68, 200, 19); d.note("NEO-6M", 68, 222, 16, "middle")
    d.words("GSM link", 222, 260, 19); d.note("SIM800L", 222, 282, 16, "middle")
    d.words("Supabase", 406, 232, 19)
    d.words("Flutter app", 638, 316, 19)
    phone_map(d, 562, 34, 152, 250)
    return d.out("College bus tracker", "A GPS module and an ESP32 with a GSM link send the bus position to Supabase. "
                 "A phone app shows the bus moving along its route.")


def tools_chip(theme):
    d = Panel(theme, 840, 346)
    left = ("ESP32 + Arduino", "Raspberry Pi", "PCB design, EasyEDA", "GPS, GSM, sensors", "ThingSpeak")
    right = ("Python + C", "pandas + scikit-learn", "Flutter", "Supabase", "Power BI + Grafana")
    X0, X1 = 318, 522
    for i in range(5):
        y = 84 + 46 * i
        d.wire([(250, y), (X0 - 4, y)], .04 + .06 * i); d.wire([(X1 + 4, y), (590, y)], .42 + .06 * i)
        d.dot(250, y, 6); d.dot(590, y, 6)
        d.words(left[i], 234, y + 7, 20, "end"); d.words(right[i], 606, y + 7, 20, "start")
        d.note(str(i + 1), X0 + 12, y + 6, 15); d.note(str(10 - i), X1 - 12, y + 6, 15, "end")
    d.line([(X0 + 14, 50), (400, 50), (408, 60), (432, 60), (440, 50), (X1, 50), (X1, 302), (X0, 302), (X0, 64), (X0 + 14, 50)])
    d.title("IOT", 384, 118, .32); d.title("+", 406, 160, .32); d.title("ML", 392, 202, .32)
    return d.out("Tools I use", "Drawn as a chip. Left pins: " + ", ".join(left) + ". Right pins: " + ", ".join(right) + ".")


def button(label, width, main):
    def draw(theme):
        c, a, w = BASE[theme], ACCENT[theme], width
        fill, ink = (a, "#0d1117" if theme == "dark" else "#ffffff") if main else ("none", c["ink"])
        edge = poly([(12, 2), (w - 2, 2), (w - 2, 32), (w - 12, 42), (2, 42), (2, 12), (12, 2)]) + "z"
        body = (f'<path d="{edge}" fill="{fill}" stroke="{a if main else c["mute"]}" stroke-width="2.5" stroke-linejoin="round"/>'
                f'<circle cx="20" cy="22" r="4.5" fill="{ink if main else a}"/>'
                f'<text x="34" y="27.5" font-family="{FONT}" font-size="16" font-weight="600" fill="{ink}">{label}</text>')
        return svg(w, 44, "", body, label, f"Link: {label}")
    return draw


IMAGES = {
    "banner": trace, "panel-bus": bus_panel, "panel-soil": soil_panel, "panel-weather": weather_panel, "tools": tools_chip,
    "button-live": button("Open live dashboard", 208, True), "button-demo": button("Open live demo", 170, True), "button-results": button("View results", 146, True),
    "button-code": button("View code", 130, False), "button-linkedin": button("LinkedIn", 118, False),
    # used in the README of each project repo
    "diagram-soil": soil_diagram, "diagram-weather": weather_diagram,
}

if __name__ == "__main__":
    here = Path(__file__).parent
    for name, fn in IMAGES.items():
        for theme in BASE:
            data = fn(theme)
            (here / f"{name}-{theme}.svg").write_text(data, encoding="utf-8", newline="\n")
            print(name, theme, f"{len(data) / 1024:.0f} KB")

"""Draws the images for my profile README, in dark and light.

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

    def out(self, name, desc):
        return svg(self.w, self.h, self.css, "".join(self.b), name, desc)


QUIET = dict(dark="#9198a1", light="#59636e")  # secondary text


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


def tile(label, line, action, icon):
    """Shortcut: an animated icon, the project name, what it's made of and what a click does."""
    def draw(theme):
        c, a = BASE[theme], ACCENT[theme]
        d = Art(theme, 400, 104)
        edge = [(14, 2), (398, 2), (398, 90), (386, 102), (2, 102), (2, 14), (14, 2)]
        L = sum(math.dist(p, q) for p, q in zip(edge, edge[1:]))
        d.css += (".i,.a{stroke-width:3}.m{stroke-width:2.5}"
                  f"@keyframes edge{{0%{{stroke-dashoffset:70}}70%,100%{{stroke-dashoffset:{-L:.0f}}}}}"
                  "@keyframes nudge{0%,70%,100%{transform:none}85%{transform:translateX(5px)}}")
        d.line(edge, "m")
        d.b.append(f'<path class="a" style="stroke-dasharray:70 3000;stroke-dashoffset:70;animation:edge 8s linear infinite" d="{poly(edge)}"/>')
        d.b.append('<g transform="translate(4 4)">'); icon(d); d.b.append("</g>")
        d.words(label, 108, 37, 20, "start", 600)
        text = lambda s, y, fill, w: d.b.append(f'<text x="108" y="{y}" font-family="{FONT}" font-size="16" font-weight="{w}" fill="{fill}">{s}</text>')
        text(line, 60, QUIET[theme], 400)
        text(action, 85, a, 600)
        x = 232 if action == "Open live demo" else 204
        d.b.append(f'<g style="animation:nudge 3.5s ease-in-out infinite"><path class="a" style="stroke-width:2.2" d="M{x} 80h13m-5 -5l5 5l-5 5"/></g>')
        return d.out(f"{label}: {action}", f"{line}. Shortcut to the {label.lower()}")
    return draw


def bus_icon(d):
    d.css += "@keyframes road{to{stroke-dashoffset:-32}}@keyframes hop{0%,100%{transform:none}50%{transform:translateY(-1.5px)}}"
    d.b.append('<g style="animation:hop .9s ease-in-out infinite">')
    d.line([(24, 28), (72, 28), (78, 34), (78, 62), (22, 62), (22, 30), (24, 28)])
    d.line([(22, 46), (78, 46)]); d.line([(40, 28), (40, 46)]); d.line([(59, 28), (59, 46)])
    d.b.append("</g>")
    for x in (36, 64):
        d.b.append(f'<circle cx="{x}" cy="63" r="6" style="fill:{d.c["bg"]};stroke:{d.a};stroke-width:3"/>')
    d.b.append('<path class="m" style="stroke-dasharray:18 14;animation:road 1.6s linear infinite" d="M20 77H80"/>')


def plant_icon(d):
    d.css += "@keyframes fall{0%,20%{transform:translateY(-10px);opacity:0}35%{opacity:1}75%{transform:translateY(16px);opacity:1}90%,100%{transform:translateY(20px);opacity:0}}"
    d.line([(28, 56), (32, 77), (62, 77), (66, 56)]); d.line([(24, 56), (70, 56)])
    d.line([(47, 56), (47, 24)])
    d.line([(47, 46), (38, 46), (27, 35), (27, 30), (36, 30), (47, 41)])
    d.line([(47, 34), (54, 34), (63, 25), (63, 20), (56, 20), (47, 29)])
    d.b.append('<g style="animation:fall 3.5s ease-in infinite">')
    d.line([(77, 28), (82, 36), (82, 39), (79, 42), (75, 42), (72, 39), (72, 36), (77, 28)], "a")
    d.b.append("</g>")


def heat_icon(d):
    d.css += "@keyframes rise{0%,15%{transform:scaleY(.35)}60%,80%{transform:scaleY(1)}100%{transform:scaleY(.35)}}@keyframes warn{0%,52%,88%,100%{opacity:0}58%,82%{opacity:1}}"
    d.b.append('<path class="i" d="M34 58V26L39 20H45L50 26V58A13 13 0 1 1 34 58Z"/>')
    d.b.append(f'<circle class="f" cx="42" cy="68" r="6"/><g transform="translate(42 66)"><path style="stroke:{d.a};stroke-width:5;animation:rise 5s ease-in-out infinite" d="M0 0V-34"/></g>')
    d.b.append('<g style="animation:warn 5s linear infinite">')
    d.line([(64, 34), (69, 29)], "a"); d.line([(66, 44), (74, 44)], "a"); d.line([(64, 54), (69, 59)], "a")
    d.b.append("</g>")


def chart_icon(d):
    d.line([(22, 22), (22, 76), (82, 76)])
    pts = [(30, 66), (38, 54), (45, 60), (54, 38), (61, 46), (69, 28), (78, 40)]
    L = sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
    d.css += f"@keyframes plot{{0%{{stroke-dashoffset:{L:.0f}}}50%,100%{{stroke-dashoffset:0}}}}"
    d.b.append(f'<path class="a" opacity=".35" d="{poly(pts)}"/><path class="a" style="stroke-dasharray:{L:.0f};animation:plot 5s ease-out infinite" d="{poly(pts)}"/>')


def small_banner(theme):
    """The name on one line: a sensor signal runs under it into a small neural network."""
    d = Art(theme, 840, 104)
    d.css += ".i{stroke-width:4}.m{stroke-width:2.5}.x{stroke-width:3}@keyframes wave{to{transform:translateX(-52px)}}@keyframes on{0%,72%{opacity:0}80%,94%{opacity:1}100%{opacity:0}}"
    wave = poly([(8 + x, round(46 - 15 * math.sin(x / 26 * math.pi), 1)) for x in range(0, 157, 2)])
    d.b.append('<clipPath id="c"><rect x="14" y="10" width="84" height="76"/></clipPath>'
               f'<g clip-path="url(#c)"><path class="a" style="stroke-width:3;animation:wave 2.4s linear infinite" d="{wave}"/></g>')
    d.wire([(104, 46), (116, 46), (116, 78), (128, 90), (730, 90), (756, 64), (756, 50)], .0, 5)
    d.dot(104, 46, 5)
    d.title("SAGAR KATAKWAR", 134, 20, .5)
    left, right = [(756, 22), (756, 50)], [(790, 12), (790, 36), (790, 60)]
    for g, cls, st in ((left, "m", ""), (left, "x", "animation:on 5s linear infinite")):
        for a in g:
            for b in right:
                d.b.append(f'<path class="{cls}" style="stroke-width:1.8;{st}" d="{poly([a, b])}"/>')
    for b in right:
        d.b.append(f'<path class="m" style="stroke-width:1.8" d="{poly([b, (824, 36)])}"/>')
    for x, y in left + right + [(824, 36)]:
        d.b.append(f'<circle cx="{x}" cy="{y}" r="6" style="fill:{d.c["bg"]};stroke:{d.c["mute"]};stroke-width:2.5"/>'
                   f'<circle class="f" cx="{x}" cy="{y}" r="6" style="animation:on 5s linear infinite"/>')
    return d.out("Sagar Katakwar", "The name drawn as circuit-board tracks. A sensor signal runs under it into a small neural network.")


STEP = {"dark": ("#58a6ff", "#3fc1a5", "#e3b341", "#c297ff"), "light": ("#0969da", "#0f766e", "#9a6700", "#8250df")}
ICON = {  # drawn around (0, 0)
    "pin": "M0 17L-11 1V-8L-5 -15H5L11 -8V1ZM-3 -5A3 3 0 1 0 3 -5A3 3 0 1 0 -3 -5",
    "chip": "M-11 -11H11V11H-11ZM-4 -4H4V4H-4ZM-6 -17V-11M6 -17V-11M-6 11V17M6 11V17M-17 -6H-11M-17 6H-11M11 -6H17M11 6H17",
    "cloud": "M-10 11L-17 5V-1L-11 -6H-7L-2 -12H6L11 -6H13L18 -1V5L12 11Z",
    "phone": "M-7 -17H7L10 -14V14L7 17H-7L-10 14V-14ZM-3 11H3",
    "drop": "M0 -16L11 1V8L5 15H-5L-11 8V1ZM-5 5L-1 9",
    "screen": "M-16 -13H16V9H-16ZM-6 16H6M0 9V16M-10 3L-4 -4L2 0L10 -8",
    "globe": "M-16 0L-11 -11L0 -16L11 -11L16 0L11 11L0 16L-11 11ZM-16 0H16M0 -16L-6 -6V6L0 16M0 -16L6 -6V6L0 16",
    "filter": "M-15 -13H15L4 1V14L-4 10V1Z",
    "tree": "M0 -12L-9 2M0 -12L9 2M-9 2L-14 14M-9 2L-4 14M9 2L4 14M9 2L14 14",
    "bars": "M-15 -15V15H15M-7 9V0M1 9V-6M9 9V-12",
    "heat": "M-4 4V-12L0 -16L4 -12V4L8 9L4 16H-4L-8 9ZM0 9V-6",
    "limit": "M-16 -4H-9M-4 -4H4M9 -4H16M-15 12L-6 5L2 8L12 -13",
    "bell": "M-12 9L-9 5V-5L-4 -12H4L9 -5V5L12 9ZM-3 14H3",
}


def pipeline(name, steps):
    """Steps light up one after another, each in its own colour, with a short caption."""
    def draw(theme):
        c, n, col = BASE[theme], len(steps), STEP[theme]
        T, share = 2.6 * n + 1, 100 * 2.6 / (2.6 * n + 1)  # seconds in a loop, percent of it per step
        gap = 640 / n
        X, y, r = [gap * (i + .5) for i in range(n)], 48, 33
        css = "path,circle{fill:none;stroke-linecap:round;stroke-linejoin:round}g,path,circle{animation-timing-function:linear}"
        body = "".join(f'<path d="M{a + r} {y}H{b - r}" stroke="{c["mute"]}" stroke-width="5"/>' for a, b in zip(X, X[1:]))
        for i, (icon, label, caption) in enumerate(steps):
            at = share * i
            on = f"{at + 1.5:.1f}%"
            css += f"@keyframes s{i}{{0%,{max(at - .1, 0):.1f}%{{opacity:0}}{on},97%{{opacity:1}}100%{{opacity:0}}}}"
            stop = 97 if i == n - 1 else at + share - 1
            css += f"@keyframes c{i}{{0%,{max(at - .1, 0):.1f}%{{opacity:0}}{on},{stop:.1f}%{{opacity:1}}{min(stop + 1.5, 100):.1f}%,100%{{opacity:0}}}}"
            if i:
                L = gap - 2 * r
                css += f"@keyframes p{i}{{0%,{at - 7:.1f}%{{stroke-dashoffset:{L:.0f};opacity:1}}{at:.1f}%,97%{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:0}}}}"
                body += (f'<path d="M{X[i - 1] + r} {y}H{X[i] - r}" stroke="{col[i]}" stroke-width="5" stroke-linecap="butt" '
                         f'style="stroke-linecap:butt;stroke-dasharray:{L:.0f} 999;animation:p{i} {T:.1f}s infinite"/>')
            shape = lambda k: (f'<circle cx="{X[i]:g}" cy="{y}" r="{r - 3}" stroke="{k}" stroke-width="3.5"/>'
                               f'<path transform="translate({X[i]:g} {y})" d="{ICON[icon]}" stroke="{k}" stroke-width="2.8"/>')
            body += shape(c["mute"]) + f'<g style="animation:s{i} {T:.1f}s infinite">{shape(col[i])}</g>'
            body += f'<text x="{X[i]:g}" y="112" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="600" fill="{c["ink"]}">{label}</text>'
            rest = "" if i == n - 1 else "opacity:0;"  # still picture shows the last caption
            body += (f'<text x="320" y="158" text-anchor="middle" font-family="{FONT}" font-size="20" fill="{c["ink"]}" style="{rest}animation:c{i} {T:.1f}s infinite">'
                     f'<tspan font-weight="700" fill="{col[i]}">Step {i + 1}: </tspan>{caption}</text>')
        return svg(640, 176, css, body, f"How the {name} works", " ".join(f"Step {i + 1}: {s[2]}." for i, s in enumerate(steps)))
    return draw


STAGES = (("chip", "Build", "ESP32, Arduino, Raspberry Pi, C, PCBs in EasyEDA"),
          ("pin", "Sense", "GPS, soil, light and temperature sensors"),
          ("cloud", "Send", "GSM, Supabase, ThingSpeak"),
          ("tree", "Learn", "Python, pandas, scikit-learn, Kalman filters"),
          ("screen", "Show", "Flutter, JavaScript, Power BI, Grafana"))


def tools_path(theme):
    """My tools in the order the data meets them. A pulse runs down the line and lights each stage."""
    c, cols = BASE[theme], STEP[theme] + ({"dark": "#ff8fb1", "light": "#bf3989"}[theme],)
    row, x, r, T = 66, 40, 25, 10
    y = [36 + row * i for i in range(5)]
    css = ("path,circle{fill:none;stroke-linecap:round;stroke-linejoin:round}"
           f"@keyframes down{{0%{{transform:translateY({y[0]}px);opacity:0}}4%{{opacity:1}}76%{{transform:translateY({y[4]}px);opacity:1}}80%,100%{{transform:translateY({y[4]}px);opacity:0}}}}")
    body = f'<path d="M{x} {y[0]}V{y[4]}" stroke="{c["mute"]}" stroke-width="4"/>'
    body += f'<g style="animation:down {T}s linear infinite"><path d="M{x} -14V14" stroke="{c["ink"]}" stroke-width="4"/></g>'
    for i, (icon, stage, tools) in enumerate(STAGES):
        at = 76 * i / 4
        css += (f"@keyframes g{i}{{0%,{max(at - 3, 0):.1f}%{{transform:none}}{at + 2:.1f}%{{transform:scale(1.14)}}{at + 9:.1f}%,100%{{transform:none}}}}")
        body += (f'<g transform="translate({x} {y[i]})"><g style="animation:g{i} {T}s ease-in-out infinite">'
                 f'<circle r="{r}" style="fill:{c["bg"]}" stroke="{cols[i]}" stroke-width="3"/><path transform="scale(.82)" d="{ICON[icon]}" stroke="{cols[i]}" stroke-width="3"/></g></g>'
                 f'<text x="86" y="{y[i] + 7}" font-family="{FONT}" font-size="20" font-weight="700" fill="{cols[i]}">{stage}</text>'
                 f'<text x="156" y="{y[i] + 7}" font-family="{FONT}" font-size="19" fill="{c["ink"]}">{tools}</text>')
    return svg(640, 336, css, body, "Tools I use, from sensor to screen", " ".join(f"{s}: {t}." for _, s, t in STAGES))


IMAGES = {
    "steps-bus": pipeline("bus tracker", (("pin", "GPS", "GPS finds where the bus is"), ("chip", "ESP32", "ESP32 sends it over the mobile network"),
                                          ("limit", "Filter", "A Kalman filter fills the gaps when GPS drops"), ("phone", "Phone app", "The app shows the bus and its arrival time"))),
    "steps-soil": pipeline("soil dashboard", (("drop", "Sensors", "Sensors read soil moisture and light"), ("chip", "ESP32", "ESP32 checks if either is too high"),
                                              ("cloud", "ThingSpeak", "ThingSpeak stores the readings"), ("screen", "Dashboard", "The page shows charts and warnings"))),
    "steps-weather": pipeline("weather forecast", (("globe", "Collect", "Collect 10 years of hourly weather"), ("filter", "Compare", "Work out how unusual the weather is now"),
                                                   ("tree", "Train", "Train one small model for each time ahead"), ("bars", "Test", "Test on two years the models never saw"))),
    "steps-lab": pipeline("lab monitor", (("heat", "Measure", "Measure the lab temperature"), ("limit", "Check", "Check it against a set limit"),
                                          ("bell", "Alert", "Too hot? Send app and SMS alerts, sound a buzzer"))),
    "tile-bus": tile("Bus tracker", "Follows the bus when GPS drops", "Open live demo", bus_icon),
    "tile-weather": tile("Weather forecast", "Off by 1.7 °C a day ahead", "View results", chart_icon),
    "tile-lab": tile("Lab temperature", "Alerts by app, SMS and buzzer", "Open live demo", heat_icon),
    "tile-soil": tile("Soil and light", "Warns about too much water", "Open live demo", plant_icon),
    "banner": small_banner, "tools": tools_path,
    "button-live": button("Open live dashboard", 208, True), "button-demo": button("Open live demo", 170, True), "button-results": button("View results", 146, True),
    "button-portfolio": button("Portfolio", 122, True), "button-code": button("View code", 130, False), "button-linkedin": button("LinkedIn", 118, False),
}

if __name__ == "__main__":
    here = Path(__file__).parent
    for name, fn in IMAGES.items():
        for theme in BASE:
            data = fn(theme)
            (here / f"{name}-{theme}.svg").write_text(data, encoding="utf-8", newline="\n")
            print(name, theme, f"{len(data) / 1024:.0f} KB")

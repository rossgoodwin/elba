"""A tiny painterly SVG kit: flat shapes plus many small tapered brush strokes.

Godot rasterizes these SVGs at 1:1 when it imports them, and the palette shader
then dithers the result down to a 16-bit-style palette. SVG filters are not
supported by Godot's importer, so all texture comes from overlapping strokes.
"""
import math
import random


def hx(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def to_hex(rgb):
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(round(v)))) for v in rgb)


def mix(a, b, t):
    a, b = hx(a), hx(b)
    return to_hex([a[i] + (b[i] - a[i]) * t for i in range(3)])


def shade(c, f):
    """f > 0 lightens toward white, f < 0 darkens toward black."""
    return mix(c, "#ffffff", f) if f >= 0 else mix(c, "#000000", -f)


def in_poly(x, y, pts):
    inside = False
    j = len(pts) - 1
    for i in range(len(pts)):
        xi, yi = pts[i]
        xj, yj = pts[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi:
            inside = not inside
        j = i
    return inside


def rect_pts(x, y, w, h):
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def f(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")


class Canvas:
    def __init__(self, w, h, seed=1):
        self.w, self.h = w, h
        self.el = []
        self.defs = []
        self.r = random.Random(seed)
        self.n = 0

    # ---------------------------------------------------------- primitives
    def _op(self, op):
        return "" if op >= 0.999 else ' fill-opacity="%s"' % f(op)

    def grad(self, stops, x1, y1, x2, y2):
        self.n += 1
        gid = "g%d" % self.n
        s = "".join('<stop offset="%s" stop-color="%s"/>' % (f(o), c) for o, c in stops)
        self.defs.append('<linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="%s" y1="%s" x2="%s" y2="%s">%s</linearGradient>'
                         % (gid, f(x1), f(y1), f(x2), f(y2), s))
        return "url(#%s)" % gid

    def rect(self, x, y, w, h, fill, op=1.0):
        self.el.append('<rect x="%s" y="%s" width="%s" height="%s" fill="%s"%s/>' % (f(x), f(y), f(w), f(h), fill, self._op(op)))

    def poly(self, pts, fill, op=1.0):
        d = " ".join("%s,%s" % (f(x), f(y)) for x, y in pts)
        self.el.append('<polygon points="%s" fill="%s"%s/>' % (d, fill, self._op(op)))

    def ellipse(self, cx, cy, rx, ry, fill, op=1.0):
        self.el.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"%s/>' % (f(cx), f(cy), f(rx), f(ry), fill, self._op(op)))

    def path(self, d, fill="none", op=1.0, stroke=None, sw=1.0, cap="round"):
        s = ' stroke="%s" stroke-width="%s" stroke-linecap="%s" stroke-linejoin="round"' % (stroke, f(sw), cap) if stroke else ""
        self.el.append('<path d="%s" fill="%s"%s%s/>' % (d, fill, self._op(op), s))

    def line(self, x1, y1, x2, y2, color, sw=1.0, op=1.0):
        o = "" if op >= 0.999 else ' stroke-opacity="%s"' % f(op)
        self.el.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>'
                       % (f(x1), f(y1), f(x2), f(y2), color, f(sw), o))

    # ---------------------------------------------------------- brushwork
    def brush(self, x, y, length, ang, width, color, op=0.7):
        """One tapered stroke: a leaf shape with a slight bend."""
        dx, dy = math.cos(ang), math.sin(ang)
        nx, ny = -dy, dx
        bend = self.r.uniform(-0.35, 0.35) * width
        x0, y0 = x - dx * length / 2, y - dy * length / 2
        x1, y1 = x + dx * length / 2, y + dy * length / 2
        cx, cy = x + nx * bend, y + ny * bend
        d = "M%s %sQ%s %s %s %sQ%s %s %s %sZ" % (
            f(x0), f(y0),
            f(cx + nx * width), f(cy + ny * width), f(x1), f(y1),
            f(cx - nx * width), f(cy - ny * width), f(x0), f(y0))
        self.path(d, color, op)

    def strokes(self, region, colors, n, ang=0.0, jitter=0.25, length=(4, 9), width=(0.6, 1.4), op=(0.35, 0.8)):
        """Scatter n strokes whose centers fall inside region (list of points)."""
        xs = [p[0] for p in region]
        ys = [p[1] for p in region]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        placed = tries = 0
        while placed < n and tries < n * 12:
            tries += 1
            x = self.r.uniform(x0, x1)
            y = self.r.uniform(y0, y1)
            if not in_poly(x, y, region):
                continue
            self.brush(x, y, self.r.uniform(*length), ang + self.r.uniform(-jitter, jitter),
                       self.r.uniform(*width) / 2, self.r.choice(colors), self.r.uniform(*op))
            placed += 1

    def painted(self, region, base, spread=0.12, n=None, ang=0.0, jitter=0.3, length=(4, 9), width=(0.8, 1.8), light=None):
        """Flat fill plus strokes in nearby tones. `light` = (color, fraction) for a lit side."""
        self.poly(region, base)
        xs = [p[0] for p in region]
        ys = [p[1] for p in region]
        area = (max(xs) - min(xs)) * (max(ys) - min(ys))
        if n is None:
            n = int(area / 14) + 4
        cols = [shade(base, spread), shade(base, -spread), shade(base, spread * 0.5), shade(base, -spread * 0.5), base]
        self.strokes(region, cols, n, ang, jitter, length, width)
        if light:
            lc, frac = light
            self.strokes(region, [lc, shade(lc, 0.1)], int(n * frac), ang, jitter, length, width, op=(0.2, 0.5))

    def save(self, path):
        body = "\n".join(self.el)
        defs = "<defs>%s</defs>\n" % "".join(self.defs) if self.defs else ""
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">\n%s%s\n</svg>\n'
               % (self.w, self.h, self.w, self.h, defs, body))
        with open(path, "w") as fh:
            fh.write(svg)

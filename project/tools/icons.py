"""Inventory icons, 28x18, plus the title and ending paintings."""
import math
from paint import Canvas, shade, rect_pts
import rooms


def _icon(seed):
    return Canvas(28, 18, seed=seed)


def spade():
    c = _icon(1)
    c.line(4, 9, 18, 9, "#8e6a44", 2)
    c.line(3, 6, 3, 12, "#8e6a44", 2)
    c.path("M17 4.5 L26 6 Q27.5 9 26 12 L17 13.5Z", "#8a8c90")
    c.line(19, 6.5, 24.5, 7.2, "#c6c8cc", 0.7)
    return c


def key():
    c = _icon(2)
    c.ellipse(7, 9, 4.6, 4.6, "#5a5660")
    c.ellipse(7, 9, 2.2, 2.2, "#1d1620")
    c.rect(11, 8, 14, 2.4, "#5a5660")
    c.rect(20, 10, 2, 3.4, "#5a5660")
    c.rect(24, 10, 2, 4.4, "#5a5660")
    c.line(12, 8.4, 24, 8.4, "#8a8690", 0.6)
    c.path("M5 6 L7 4 L9 6", stroke="#3a3028", sw=0.6)
    return c


def gold():
    c = _icon(3)
    c.path("M7 16 Q4 9 10 6 L18 6 Q24 9 21 16Z", "#8a6a3e")
    c.strokes([(7, 16), (10, 6), (18, 6), (21, 16)], ["#a4804c", "#6e5230"], 14, 1.2, 0.5, (2, 5), (0.6, 1.2))
    c.path("M10 6 Q14 3 18 6", stroke="#5a3e24", sw=1.2)
    for cx, cy in ((19, 14), (23, 15.5), (21.5, 12.5)):
        c.ellipse(cx, cy, 2.6, 1.6, "#e6c04a")
        c.ellipse(cx - 0.5, cy - 0.4, 1.2, 0.6, "#fbe9a0")
    return c


def wine():
    c = _icon(4)
    c.rect(4, 7, 16, 6.5, "#5a2a3a")
    c.rect(20, 8.4, 6, 3.6, "#5a2a3a")
    c.rect(24.6, 8.2, 2.2, 4, "#d9c08a")
    c.rect(8, 7.4, 7, 5.6, "#efe1bd")
    c.line(5, 8.4, 19, 8.4, "#9a5a6a", 0.7)
    return c


def spyglass():
    c = _icon(5)
    c.path("M2 7.5 L24 5 L24 13 L2 10.5Z", "#c99a3a")
    c.rect(18, 4.2, 6.5, 9.6, "#a87c2a")
    c.rect(8, 6.4, 1.4, 5.2, "#8a6420")
    c.line(3, 8.2, 17, 6.6, "#f6dc8a", 0.7)
    return c


def letter():
    c = _icon(6)
    c.poly([(3, 4), (24, 2), (25.5, 14), (4.5, 16)], "#f2ead6")
    for y in (6, 8.5, 11):
        c.line(6, y, 20, y - 1.4, "#8a7a6a", 0.6)
    c.ellipse(21, 12.5, 2.2, 1.8, "#b0302c")
    return c


def bicorne():
    c = _icon(7)
    c.path("M1 14 Q14 -2 27 14 Q14 9 1 14Z", "#141218")
    c.ellipse(14, 11.5, 10, 3, "#141218")
    c.path("M5 11 Q14 4 23 11", stroke="#3a3540", sw=0.6)
    c.ellipse(20, 8.5, 2, 2, "#2a3f8f")
    c.ellipse(20, 8.5, 1.3, 1.3, "#f2efe6")
    c.ellipse(20, 8.5, 0.6, 0.6, "#c83030")
    return c


def beeflag():
    c = _icon(8)
    c.line(3, 1, 3, 17, "#8e6a44", 1.4)
    c.path("M3.5 2 L25 2.5 Q23 7 25 12.5 L3.5 12Z", "#f2efe6")
    c.poly([(3.5, 12), (7, 12), (25, 2.5), (21.5, 2.3)], "#c83a30")
    for bx, by in ((9, 5), (14, 7.2), (19, 9.4)):
        c.ellipse(bx, by, 1.4, 1.0, "#d4a640")
        c.line(bx - 0.6, by - 0.8, bx - 0.6, by + 0.8, "#4a3a20", 0.4)
    return c


def cannonball():
    c = _icon(9)
    c.ellipse(14, 9.5, 7.5, 7.5, "#2a2628")
    c.ellipse(11.5, 7, 2.6, 2, "#6a6466")
    c.ellipse(16, 13, 3, 1.4, "#1a1618", 0.6)
    return c


def biscuit():
    c = _icon(10)
    c.path("M5 4 L23 3.5 Q25 9 23 14.5 L5 15 Q3 9 5 4Z", "#d8bc82")
    c.strokes([(5, 4), (23, 3.5), (23, 14.5), (5, 15)], ["#c4a66a", "#e8d098"], 16, 0.0, 1.0, (2, 4), (0.6, 1.2))
    for x, y in ((9, 7), (14, 7), (19, 7), (9, 11.5), (14, 11.5), (19, 11.5)):
        c.ellipse(x, y, 0.7, 0.7, "#8a6a3a")
    return c


ICONS = dict(spade=spade, key=key, gold=gold, wine=wine, spyglass=spyglass, letter=letter,
             bicorne=bicorne, beeflag=beeflag, cannonball=cannonball, biscuit=biscuit)


# ---------------------------------------------------------------- title and ending

def island(c, cx, base_y, w, h, col="#4f6a46"):
    pts = [(cx - w / 2, base_y)]
    for i in range(1, 12):
        t = i / 12
        bump = math.sin(t * math.pi) * h * (0.8 + 0.25 * math.sin(t * 13))
        pts.append((cx - w / 2 + w * t, base_y - bump))
    pts.append((cx + w / 2, base_y))
    c.painted(pts, col, 0.12, None, 0.3, 0.6, (3, 7), (0.8, 1.8))


def title():
    c = Canvas(320, 200, seed=900)
    c.rect(0, 0, 320, 120, c.grad([(0, "#2a2a5a"), (0.45, "#b0587a"), (0.8, "#f0a060"), (1, "#f8d890")], 0, 0, 0, 120))
    c.strokes(rect_pts(0, 0, 320, 120), ["#f0a070", "#c86a80", "#f8c888", "#7a4a7a"], 260, 0.0, 0.1, (8, 20), (1, 2.4), (0.15, 0.4))
    c.ellipse(230, 112, 18, 18, "#ffe6a0")
    c.ellipse(230, 112, 24, 24, "#ffe6a0", 0.25)
    c.rect(0, 112, 320, 88, c.grad([(0, "#f0a060"), (0.15, "#6a4a7a"), (1, "#1e2a4a")], 0, 112, 0, 200))
    c.strokes(rect_pts(0, 112, 320, 88), ["#f8c070", "#8a5a7a", "#3a4a6a", "#f0a060"], 420, 0.0, 0.05, (4, 14), (0.5, 1.3), (0.3, 0.8))
    for i in range(40):
        y = 114 + i * 1.6
        c.brush(230 + c.r.uniform(-6, 6) * (1 + i * 0.08), y, c.r.uniform(6, 16), 0, 0.6, "#ffe6a0", 0.6)
    island(c, 90, 118, 170, 34, "#3a3450")
    island(c, 40, 118, 70, 14, "#4a3a58")
    # the brig, small, already waiting
    c.path("M172 128 L196 128 L193 132 L175 132Z", "#1a1420")
    c.line(180, 112, 180, 128, "#1a1420", 0.8)
    c.line(189, 110, 189, 128, "#1a1420", 0.8)
    c.path("M176 114 L184 114 L183.5 126 L176.5 126Z", "#e8c8a0")
    c.path("M185 112 L193 112 L192.5 126 L185.5 126Z", "#e8c8a0")
    return c


def ending():
    c = Canvas(320, 200, seed=901)
    c.rect(0, 0, 320, 110, c.grad([(0, "#1e1e46"), (0.5, "#7a4a7a"), (0.85, "#e88a5a"), (1, "#f6c87a")], 0, 0, 0, 110))
    c.strokes(rect_pts(0, 0, 320, 110), ["#e88a6a", "#a05a7a", "#f6b880", "#4a3a6a"], 240, 0.0, 0.1, (8, 20), (1, 2.4), (0.15, 0.4))
    for i in range(30):
        c.ellipse(c.r.uniform(0, 320), c.r.uniform(2, 40), 0.5, 0.5, "#fff6e0", c.r.uniform(0.4, 0.9))
    c.rect(0, 106, 320, 94, c.grad([(0, "#e88a5a"), (0.2, "#5a3a6a"), (1, "#141c34")], 0, 106, 0, 200))
    c.strokes(rect_pts(0, 106, 320, 94), ["#f6b870", "#7a4a6a", "#2a3a5a", "#e88a5a"], 420, 0.0, 0.05, (4, 14), (0.5, 1.3), (0.3, 0.8))
    island(c, 280, 108, 110, 22, "#2e2840")   # Elba, behind him
    return c


def ship():
    c = Canvas(90, 80, seed=902)
    c.path("M6 58 L84 56 L76 70 L14 72Z", "#1a1220")
    c.rect(10, 57, 72, 2, "#c9a060")
    for mx, top in ((30, 6), (58, 2)):
        c.line(mx, top, mx, 58, "#1a1220", 1.6)
        c.path("M%s %s Q%s %s %s %s L%s %s Q%s %s %s %sZ" % (mx - 15, top + 10, mx, top + 14, mx + 15, top + 10, mx + 13, top + 32, mx, top + 35, mx - 13, top + 32), "#f0d0a8")
        c.strokes([(mx - 15, top + 10), (mx + 15, top + 10), (mx + 13, top + 32), (mx - 13, top + 32)], ["#f8e0b8", "#d8a880"], 14, math.pi / 2, 0.3, (4, 8), (0.8, 1.6))
        c.path("M%s %s Q%s %s %s %s L%s %s Q%s %s %s %sZ" % (mx - 11, top + 36, mx, top + 39, mx + 11, top + 36, mx + 10, top + 50, mx, top + 52, mx - 10, top + 50), "#e8c098")
    c.line(6, 58, -2, 40, "#1a1220", 1.0)
    c.path("M30 6 L-2 40", stroke="#1a1220", sw=0.4)
    c.rect(78, 44, 10, 6, "#f2efe6")
    c.poly([(78, 50), (80, 50), (88, 44), (86, 44)], "#c83a30")
    c.line(78, 44, 78, 57, "#1a1220", 0.6)
    # a small grey figure in a sideways hat at the stern
    c.rect(68, 50, 4, 6, "#6f737c")
    c.ellipse(70, 48.6, 1.6, 1.6, "#e8c2a0")
    c.path("M66.5 47.8 Q70 44 73.5 47.8Z", "#141218")
    c.path("M10 73 Q45 76 80 72", stroke="#f6c87a", sw=0.8, op=0.6)
    return c

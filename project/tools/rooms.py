"""Room paintings (320x144) plus the overlay sprites that change with the story."""
import math
from paint import Canvas, shade, mix, rect_pts

W, H = 320, 144

SKY_TOP, SKY_LOW = "#6b9fcc", "#eadcbc"
SEA, SEA_DEEP, SEA_LIGHT = "#2f7fa6", "#225f80", "#79b8cc"
PLASTER, WOOD, WOOD_DARK = "#cfa468", "#6b4226", "#432818"
STONE, STONE_DARK, STONE_LIGHT = "#9a9184", "#6a6359", "#c4bba7"
GREEN, GREEN_DARK, GREEN_LIGHT = "#4c6c33", "#2d4628", "#829e4c"
TERRA, CREAM = "#b4583c", "#efe1bd"


def sky(c, y1, top=SKY_TOP, low=SKY_LOW, clouds=True):
    c.rect(0, 0, W, y1, c.grad([(0, top), (1, low)], 0, 0, 0, y1))
    c.strokes(rect_pts(0, 0, W, y1), [shade(top, 0.15), shade(low, 0.1), mix(top, low, 0.5)], int(W * y1 / 60), 0.0, 0.12, (8, 18), (1, 2.2), (0.15, 0.4))
    if clouds:
        for cx, cy, s in ((60, y1 * 0.3, 1.0), (210, y1 * 0.18, 1.3), (285, y1 * 0.42, 0.8)):
            for i in range(14):
                c.brush(cx + c.r.uniform(-18, 18) * s, cy + c.r.uniform(-3, 3) * s, c.r.uniform(8, 16) * s, c.r.uniform(-0.1, 0.1),
                        c.r.uniform(1.0, 2.4) * s, c.r.choice(["#fbf4e4", "#efe3cc", "#ffffff"]), c.r.uniform(0.3, 0.7))


def sea(c, x0, y0, x1, y1):
    c.rect(x0, y0, x1 - x0, y1 - y0, c.grad([(0, SEA_DEEP), (0.4, SEA), (1, shade(SEA, 0.12))], 0, y0, 0, y1))
    c.strokes(rect_pts(x0, y0, x1 - x0, y1 - y0), [SEA_LIGHT, shade(SEA, 0.25), SEA_DEEP, "#e0f0f0"], int((x1 - x0) * (y1 - y0) / 18),
              0.0, 0.06, (3, 10), (0.5, 1.2), (0.25, 0.7))
    c.rect(x0, y0, x1 - x0, 0.8, shade(SEA_LIGHT, 0.3), 0.6)


def wall(c, x, y, w, h, base, n=None, ang=math.pi / 2):
    c.painted(rect_pts(x, y, w, h), base, 0.1, n, ang, 0.5, (3, 7), (1.0, 2.2))


def floor_planks(c, y0, base=WOOD):
    c.painted(rect_pts(0, y0, W, H - y0), base, 0.12, None, 0.0, 0.05, (8, 20), (1.0, 2.0))
    for i, yy in enumerate(range(int(y0) + 6, H, 7)):
        c.line(0, yy + (i % 2) * 0.5, W, yy, shade(base, -0.35), 0.6, 0.7)
    c.rect(0, y0, W, 1.2, shade(base, -0.45))


def cobbles(c, y0, base="#a3978a"):
    c.rect(0, y0, W, H - y0, base)
    for row, yy in enumerate(range(int(y0), H + 4, 5)):
        off = (row % 2) * 4
        for xx in range(-off, W, 8):
            col = shade(base, c.r.uniform(-0.18, 0.15))
            c.ellipse(xx + 4 + c.r.uniform(-0.6, 0.6), yy + 2.5, 3.4, 2.0, col)
            c.brush(xx + 3, yy + 1.6, 3, 0, 0.5, shade(col, 0.25), 0.5)


def window(c, x, y, w, h, frame="#4a2e1c"):
    c.rect(x - 3, y - 3, w + 6, h + 6, frame)
    c.rect(x, y, w, h * 0.55, c.grad([(0, SKY_TOP), (1, SKY_LOW)], 0, y, 0, y + h * 0.55))
    sea(c, x, y + h * 0.55, x + w, y + h)
    c.rect(x + w / 2 - 1, y, 2, h, frame)
    c.rect(x, y + h * 0.45, w, 2, frame)
    c.rect(x - 4, y + h + 2, w + 8, 3, shade(frame, 0.2))


def door(c, x, y, w, h, color, frame="#3a2416"):
    c.rect(x - 2, y - 2, w + 4, h + 2, frame)
    c.painted(rect_pts(x, y, w, h), color, 0.1, None, math.pi / 2, 0.15, (5, 12), (0.8, 1.6))
    c.rect(x + 3, y + 4, w - 6, h * 0.4, shade(color, -0.15), 0.6)
    c.rect(x + 3, y + h * 0.52, w - 6, h * 0.4, shade(color, -0.15), 0.6)
    c.ellipse(x + w - 4, y + h * 0.5, 1.2, 1.2, "#d4a640")


def shadow(c, cx, cy, rx, ry=2.2, op=0.35):
    c.ellipse(cx, cy, rx, ry, "#1a1014", op)


# =================================================================== study

def study():
    c = Canvas(W, H, seed=101)
    wall(c, 0, 0, W, 104, PLASTER)
    c.strokes(rect_pts(0, 0, 120, 104), ["#f0d49a", "#e8c888"], 60, math.pi / 2, 0.6, (4, 9), (1, 2), (0.15, 0.35))  # window light
    c.rect(0, 0, W, 8, WOOD_DARK)
    for bx in range(10, W, 46):
        c.rect(bx, 0, 6, 10, shade(WOOD_DARK, -0.2))
    c.painted(rect_pts(0, 84, W, 20), "#7a4a2a", 0.12, None, 0.0, 0.05, (6, 14), (1, 1.8))
    c.rect(0, 84, W, 1.5, "#4a2c1a")
    floor_planks(c, 104)
    window(c, 18, 20, 50, 54)
    # light falling through the window onto the floor
    c.poly([(20, 104), (66, 104), (120, 140), (52, 140)], "#ffe9b0", 0.07)
    # map of France
    c.rect(90, 20, 62, 42, "#5a3a22")
    c.painted(rect_pts(93, 23, 56, 36), "#dcc590", 0.08, 40, 0.0, 0.6, (3, 6), (0.8, 1.4))
    france = [(110, 26), (122, 25), (134, 30), (141, 38), (137, 48), (140, 55), (128, 57), (118, 55), (107, 57), (104, 48), (99, 42), (104, 35), (103, 29)]
    c.poly(france, "#9caf6a")
    c.strokes(france, ["#7f9550", "#b6c27e", "#8aa05a"], 30, 0.4, 0.8, (2, 5), (0.6, 1.2))
    c.ellipse(121, 34, 1.4, 1.4, "#a8302c")  # Paris
    c.path("M121 34 Q126 44 130 54", stroke="#8a2a22", sw=0.6)   # the road south
    c.ellipse(146, 60, 1.6, 1.0, "#6b8a4a")  # Elba, off the corner
    # bust on a pedestal
    c.painted(rect_pts(156, 70, 16, 34), "#b9b2a6", 0.1, 20, math.pi / 2, 0.2)
    c.rect(154, 68, 20, 3, "#d6d0c4")
    c.rect(154, 101, 20, 3, "#8e877c")
    c.poly([(157, 68), (171, 68), (168, 60), (160, 60)], "#e6e2da")
    c.ellipse(164, 54, 5, 6, "#ece8e0")
    c.ellipse(165.5, 55, 2, 4, "#cfc9bf", 0.7)
    c.path("M158 50 Q164 44 170 50 Q164 48 158 50Z", "#d8d3ca")   # little marble bicorne
    shadow(c, 164, 105, 12)
    # hat stand
    c.rect(81, 46, 3, 58, "#4a2c1a")
    c.poly([(74, 104), (91, 104), (86, 100), (79, 100)], "#3a2214")
    c.line(82.5, 48, 75, 53, "#4a2c1a", 1.4)
    c.line(82.5, 48, 90, 53, "#4a2c1a", 1.4)
    shadow(c, 82, 105, 10)
    # linen chest (the flag sits on it as an overlay)
    c.painted(rect_pts(102, 92, 34, 14), "#7a4a2a", 0.12, 24, 0.0, 0.1)
    c.rect(101, 90, 36, 3, "#8e5c34")
    c.rect(116, 96, 6, 4, "#c9a040")
    shadow(c, 119, 107, 18)
    # desk
    c.painted(rect_pts(178, 78, 76, 6), "#5a3420", 0.12, 20, 0.0, 0.05, (6, 12))
    c.rect(178, 78, 76, 1.2, "#8e5c34")
    c.painted(rect_pts(182, 84, 22, 22), "#4f2e1c", 0.1, 16)
    c.painted(rect_pts(228, 84, 22, 22), "#4f2e1c", 0.1, 16)
    c.rect(185, 88, 16, 6, "#6b3e24")
    c.rect(231, 88, 16, 6, "#6b3e24")
    c.ellipse(193, 91, 1, 1, "#d4a640")
    c.ellipse(239, 91, 1, 1, "#d4a640")
    c.rect(206, 84, 20, 3, "#4f2e1c")
    # inkwell and quill
    c.rect(238, 72, 6, 6, "#1c1418")
    c.path("M241 72 Q246 62 251 58", stroke="#f2efe6", sw=1.2)
    # candle
    c.rect(186, 70, 3, 8, "#efe6cc")
    c.ellipse(187.5, 68.5, 1, 1.8, "#ffcc55")
    shadow(c, 216, 107, 40, 2.5)
    # strongbox (closed); the open version is an overlay
    c.painted(rect_pts(258, 102, 28, 16), "#4a3a2c", 0.12, 20)
    c.path("M258 102 Q272 94 286 102Z", "#5a4634")
    for xx in (262, 281):
        c.rect(xx, 98, 2, 20, "#2a2420")
    c.rect(270, 104, 4, 5, "#c9a040")
    shadow(c, 272, 119, 16)
    # door to the garden
    door(c, 292, 28, 24, 76, "#3f6a48")
    c.rect(292, 104, 26, 2, "#2a1a10")
    return c


# =================================================================== garden

def garden():
    c = Canvas(W, H, seed=202)
    sky(c, 62)
    # distant hills and Portoferraio's headland on the right
    c.painted([(170, 62), (205, 44), (240, 38), (280, 46), (320, 40), (320, 80), (170, 80)], "#7d8f6a", 0.1, None, 0.2, 0.4, (4, 9), (1, 2))
    c.painted([(230, 70), (270, 56), (320, 58), (320, 82), (230, 82)], "#6a7e56", 0.1)
    sea(c, 0, 62, 240, 82)
    # balustrade
    c.painted(rect_pts(0, 80, W, 4), CREAM, 0.06, 30, 0.0, 0.1)
    for bx in range(4, W, 9):
        c.ellipse(bx + 2, 88, 2.2, 3.6, shade(CREAM, -0.05))
        c.rect(bx + 1, 91, 2.2, 2, shade(CREAM, -0.18))
    c.painted(rect_pts(0, 92, W, 4), shade(CREAM, -0.1), 0.06, 30, 0.0, 0.1)
    # lawn and path
    c.painted(rect_pts(0, 96, W, 48), GREEN, 0.14, None, 0.0, 0.6, (3, 6), (0.8, 1.6), light=(GREEN_LIGHT, 0.3))
    c.painted([(0, 104), (W, 104), (W, 144), (0, 144)], "#c9b48c", 0.12, None, 0.0, 0.2, (4, 9), (0.8, 1.6))
    c.rect(0, 103, W, 1.4, shade("#c9b48c", -0.3))
    # villa wall on the right with the door
    wall(c, 292, 18, 28, 86, "#e3c7a0")
    c.poly([(286, 18), (320, 10), (320, 22), (292, 24)], TERRA)
    door(c, 298, 40, 20, 64, "#3f6a48")
    # gate on the left
    c.painted(rect_pts(0, 64, 4, 40), STONE, 0.1, 6)
    c.painted(rect_pts(18, 64, 5, 40), STONE, 0.1, 6)
    for gx in range(5, 18, 3):
        c.line(gx, 70, gx, 104, "#2a2626", 0.9)
    c.path("M4 70 Q11 62 18 70", stroke="#2a2626", sw=1)
    # orange tree
    c.poly([(80, 60), (86, 60), (88, 104), (78, 104)], "#5a3e2a")
    c.strokes([(80, 60), (86, 60), (88, 104), (78, 104)], ["#3a2818", "#7a5a3c"], 20, math.pi / 2, 0.2, (4, 9), (0.6, 1.2))
    for i in range(160):
        a = c.r.uniform(0, math.tau)
        rr = math.sqrt(c.r.random())
        x = 83 + math.cos(a) * 30 * rr
        y = 44 + math.sin(a) * 25 * rr
        col = c.r.choice([GREEN_DARK, GREEN, "#3a5a2c", GREEN_LIGHT if y < 40 else GREEN_DARK])
        c.brush(x, y, c.r.uniform(3, 7), c.r.uniform(0, math.pi), c.r.uniform(0.8, 1.8), col, c.r.uniform(0.6, 0.95))
    for i in range(16):
        a = c.r.uniform(0, math.tau)
        rr = math.sqrt(c.r.random()) * 0.85
        c.ellipse(83 + math.cos(a) * 28 * rr, 46 + math.sin(a) * 22 * rr, 1.7, 1.7, "#ea8a28")
    c.ellipse(80, 104, 12, 2.6, "#5a4630", 0.6)
    # beehive (straw skep)
    c.rect(128, 100, 20, 4, "#6a4a2c")
    c.path("M130 100 Q130 84 138 82 Q146 84 146 100Z", "#c99a3c")
    for yy in (86, 90, 94, 98):
        c.path("M%s %s Q138 %s %s %s" % (131 if yy > 88 else 133, yy, yy + 1.5, 145 if yy > 88 else 143, yy), stroke="#9a7228", sw=0.7)
    c.rect(136.5, 96, 3, 4, "#3a2818")
    for i in range(7):
        c.ellipse(c.r.uniform(126, 152), c.r.uniform(78, 98), 0.8, 0.6, "#2a2018")
    shadow(c, 138, 104, 11)
    # bench
    c.rect(162, 92, 38, 3, "#8e6a44")
    c.rect(162, 86, 38, 2, "#8e6a44")
    c.rect(164, 95, 3, 9, "#5a3e2a")
    c.rect(195, 95, 3, 9, "#5a3e2a")
    shadow(c, 181, 104, 20)
    # garden shed
    c.poly([(224, 52), (250, 40), (276, 52)], "#8e3e2a")
    c.strokes([(224, 52), (250, 40), (276, 52)], ["#a84a32", "#6e2e20"], 20, 0.0, 0.3, (3, 6), (0.6, 1.2))
    c.painted(rect_pts(228, 52, 44, 52), "#8a6a46", 0.12, None, math.pi / 2, 0.1, (5, 10))
    for sx in range(231, 272, 5):
        c.line(sx, 53, sx, 104, "#5e4630", 0.6, 0.7)
    c.painted(rect_pts(242, 66, 16, 38), "#6a4e34", 0.1, 16, math.pi / 2, 0.1)
    c.ellipse(255, 86, 1, 1, "#2a2018")
    shadow(c, 250, 105, 26)
    return c


def hole():
    c = Canvas(24, 8, seed=7)
    c.ellipse(12, 4, 11, 3.4, "#6b5034")
    c.ellipse(12, 4.2, 8, 2.3, "#2a1c12")
    for i in range(6):
        c.ellipse(c.r.uniform(2, 22), c.r.uniform(1, 7), 1.4, 0.9, "#7a5e40")
    return c


def spade_room():
    c = Canvas(10, 30, seed=8)
    c.line(5, 1, 5, 20, "#8e6a44", 1.6)
    c.line(2.5, 1.5, 7.5, 1.5, "#8e6a44", 1.6)
    c.path("M2 19 L8 19 L7.4 28 Q5 30 2.6 28Z", "#8a8c90")
    c.line(3, 20, 3, 27, "#b6b8bc", 0.6)
    return c


# =================================================================== town

def town():
    c = Canvas(W, H, seed=303)
    sky(c, 40, clouds=False)
    # tavern building on the left
    wall(c, 0, 8, 122, 98, "#d99a76")
    c.poly([(0, 8), (122, 8), (126, 2), (0, 2)], TERRA)
    c.rect(0, 0, 126, 3, shade(TERRA, -0.2))
    door(c, 40, 70, 22, 34, "#5a3824")
    c.rect(36, 66, 30, 4, "#a4644a")
    for wx in (10, 84):
        c.rect(wx, 30, 16, 20, "#2a1e1c")
        c.rect(wx - 4, 30, 4, 20, "#3e6e4c")
        c.rect(wx + 16, 30, 4, 20, "#3e6e4c")
    c.rect(10, 76, 18, 14, "#2a1e1c")
    c.rect(10, 76, 18, 2, "#f0d290", 0.6)
    # sign bracket (the sign itself is a hotspot on the bracket)
    c.line(68, 52, 90, 52, "#2a2626", 1.2)
    c.rect(70, 54, 18, 13, "#d9c08a")
    c.rect(70, 54, 18, 13, "#5a3824", 0.0)
    c.path("M73 61 Q79 56 85 61 Q79 65 73 61Z", "#6f8aa0")
    c.path("M85 61 L88 58 L88 64Z", "#6f8aa0")
    c.path("M76 57 L77 54.5 L78.5 56.5 L80 54.5 L81 57Z", "#d4a640")
    c.line(72, 52, 72, 54, "#2a2626", 0.6)
    c.line(86, 52, 86, 54, "#2a2626", 0.6)
    # wine crate
    c.painted(rect_pts(68, 94, 28, 12), "#8a6a46", 0.12, 20, 0.0, 0.1)
    for bx in range(71, 94, 4):
        c.rect(bx, 89, 2.6, 6, "#3a5a2a")
        c.rect(bx + 0.6, 87, 1.4, 2.4, "#2a3a1e")
    shadow(c, 82, 107, 16)
    # middle building
    wall(c, 122, 16, 66, 90, "#e6cc8a")
    c.poly([(120, 16), (190, 16), (186, 10), (124, 10)], TERRA)
    for wx in (132, 162):
        for wy in (28, 58):
            c.rect(wx, wy, 12, 18, "#2a1e1c")
            c.rect(wx - 3, wy, 3, 18, "#3e6e4c")
            c.rect(wx + 12, wy, 3, 18, "#3e6e4c")
    c.rect(160, 76, 16, 2, "#5a3824")
    for px in (162, 167, 172):
        c.ellipse(px, 75, 2.2, 2, "#c84a4a")
    # Porta a Mare: the arch with the harbor beyond
    wall(c, 188, 22, 52, 84, STONE_LIGHT)
    c.rect(186, 20, 56, 4, STONE)
    c.path("M198 106 L198 60 Q214 40 230 60 L230 106Z", SEA)
    c.rect(198, 60, 32, 22, c.grad([(0, SKY_TOP), (1, SKY_LOW)], 0, 50, 0, 82))
    sea(c, 198, 80, 230, 106)
    c.path("M198 106 L198 60 Q214 40 230 60 L230 106 L232 106 L232 59 Q214 36 196 59 L196 106Z", STONE_DARK)
    c.path("M210 66 L210 80 L224 80", stroke="#3a2a22", sw=1.6)   # a mast through the arch
    c.line(216, 64, 216, 82, "#3a2a22", 1.0)
    # building on the right
    wall(c, 240, 12, 52, 94, "#d8b48e")
    c.poly([(238, 12), (294, 12), (290, 6), (242, 6)], TERRA)
    c.rect(252, 30, 14, 20, "#2a1e1c")
    c.rect(249, 30, 3, 20, "#3e6e4c")
    c.rect(266, 30, 3, 20, "#3e6e4c")
    # steps up to the fort
    wall(c, 292, 30, 28, 76, STONE)
    for i, sy in enumerate(range(104, 40, -8)):
        c.rect(292 + i * 1.5, sy - 2, 28, 2.4, STONE_LIGHT)
        c.rect(292 + i * 1.5, sy, 28, 1.2, STONE_DARK)
    cobbles(c, 106)
    c.rect(0, 106, W, 1.4, "#5a5048")
    # café table and chair
    c.ellipse(147, 92, 10, 2.6, "#e9e2d2")
    c.rect(146, 93, 2, 13, "#3a2a22")
    c.rect(141, 105, 12, 1.5, "#3a2a22")
    c.rect(125, 92, 10, 2, "#8e6a44")
    c.rect(125, 82, 2, 24, "#5a3e2a")
    c.rect(133, 94, 2, 12, "#5a3e2a")
    c.rect(143, 88, 4, 3, "#f2efe6")   # a coffee cup
    shadow(c, 145, 107, 16)
    return c


def wine_bottle():
    c = Canvas(8, 16, seed=9)
    c.rect(2, 5, 4, 10, "#5a2a3a")
    c.rect(2.6, 1, 2.8, 5, "#5a2a3a")
    c.rect(2.6, 0.5, 2.8, 1.6, "#d9c08a")
    c.rect(2.2, 8, 3.6, 4, "#efe1bd")
    c.line(3, 6, 3, 14, "#9a5a6a", 0.6)
    return c


# =================================================================== fort

def fort():
    c = Canvas(W, H, seed=404)
    sky(c, 74, top="#5e95c8")
    sea(c, 0, 74, W, 98)
    c.painted([(0, 74), (30, 68), (60, 72), (70, 74)], "#7f8f9a", 0.05, 10)   # Corsica, far off
    # lighthouse
    c.painted([(250, 100), (254, 20), (276, 20), (280, 100)], "#ece4d2", 0.08, None, math.pi / 2, 0.2, light=("#fff6e0", 0.3))
    for sy in (40, 64, 86):
        c.poly([(252.5, sy), (277.5, sy), (277.8, sy + 5), (252.2, sy + 5)], "#b4583c")
    c.rect(252, 12, 26, 9, "#3a3436")
    c.rect(256, 4, 18, 9, "#f6e6a0")
    c.ellipse(265, 8.5, 5, 3.5, "#fff6c8")
    c.poly([(254, 4), (276, 4), (265, -2)], "#3a3436")
    c.rect(261, 80, 8, 20, "#5a3a24")
    # parapet
    c.painted(rect_pts(0, 96, W, 18), STONE, 0.12, None, 0.0, 0.3, (3, 8), (1, 2), light=(STONE_LIGHT, 0.3))
    for mx in range(0, W, 26):
        c.painted(rect_pts(mx, 90, 16, 8), STONE, 0.1, 8)
        c.rect(mx, 90, 16, 1.2, STONE_LIGHT)
    c.rect(0, 112, W, 2, STONE_DARK)
    # paving
    c.painted(rect_pts(0, 114, W, 30), "#b2a790", 0.12, None, 0.0, 0.2, (5, 12), (1, 2))
    for yy in range(118, H, 8):
        c.line(0, yy, W, yy, "#8a806e", 0.5, 0.6)
    # stairs down on the left
    c.painted([(0, 104), (14, 104), (16, 144), (0, 144)], STONE_DARK, 0.1, 12)
    for sy in range(108, 144, 6):
        c.rect(0, sy, 15, 1.4, STONE_LIGHT)
    # cannonball pyramid
    balls = [(34, 112), (41, 112), (48, 112), (55, 112), (37.5, 106.5), (44.5, 106.5), (51.5, 106.5), (41, 101), (48, 101), (44.5, 95.5)]
    for bx, by in balls:
        c.ellipse(bx, by, 3.6, 3.4, "#2a2628")
        c.ellipse(bx - 1, by - 1.2, 1.2, 0.9, "#6a6466")
    shadow(c, 45, 116, 16)
    # cannon on its carriage, nose to the sea
    c.painted(rect_pts(86, 104, 30, 8), "#6a4a2c", 0.1, 12)
    c.ellipse(92, 112, 4.5, 4.5, "#3a2a1c")
    c.ellipse(110, 112, 4.5, 4.5, "#3a2a1c")
    c.ellipse(92, 112, 1.4, 1.4, "#8a6a44")
    c.ellipse(110, 112, 1.4, 1.4, "#8a6a44")
    c.path("M74 99 L114 100 Q118 103 114 106 L76 104Z", "#2c2a2e")
    c.ellipse(74, 101.5, 2, 2.6, "#1a181c")
    c.line(80, 100.5, 112, 101.5, "#5a5660", 0.6)
    shadow(c, 101, 117, 20)
    return c


def partridge():
    c = Canvas(26, 16, seed=12)
    c.path("M2 11 L24 11 L21 15 L5 15Z", "#2a2226")
    c.line(9, 2, 9, 11, "#3a3034", 0.8)
    c.line(17, 1, 17, 11, "#3a3034", 0.8)
    c.path("M5 4 L13 4 L12.5 9.5 L5.5 9.5Z", "#efe9dc")
    c.path("M13 3 L21 3 L20.5 9.5 L13.5 9.5Z", "#e6e0d0")
    c.path("M17 1 L21 0 L17 0.4Z", "#c83a30")
    return c


def spyglass_room():
    c = Canvas(16, 6, seed=13)
    c.path("M1 2 L14 1 L14 5 L1 4Z", "#c99a3a")
    c.rect(11, 0.6, 3.6, 4.8, "#a87c2a")
    c.line(2, 2.6, 10, 2.1, "#f0d68a", 0.6)
    return c


# =================================================================== harbor

def harbor():
    c = Canvas(W, H, seed=505)
    sky(c, 56)
    c.painted([(240, 56), (270, 44), (300, 46), (320, 40), (320, 60), (240, 60)], "#7d8f6a", 0.1)
    sea(c, 0, 56, W, H)
    # the Inconstant
    hull = [(136, 76), (316, 74), (308, 104), (150, 106)]
    c.painted(hull, "#3a2a22", 0.12, None, 0.0, 0.1, (6, 14), (1, 2))
    c.poly([(138, 82), (314, 80), (313, 84), (139, 86)], "#d8c48a")
    for gx in range(156, 304, 16):
        c.rect(gx, 86, 6, 4, "#1a1214")
    c.poly([(136, 76), (316, 74), (316, 72), (134, 74)], "#5a4030")
    c.rect(150, 104, 158, 3, "#1a2a34", 0.5)
    for mx, top in ((190, 4), (262, 0)):
        c.line(mx, top, mx, 76, "#4a3426", 2.2)
        c.line(mx - 22, top + 18, mx + 22, top + 18, "#4a3426", 1.1)
        c.line(mx - 18, top + 42, mx + 18, top + 42, "#4a3426", 1.1)
        c.path("M%s %s Q%s %s %s %s L%s %s Q%s %s %s %sZ" % (mx - 20, top + 19, mx, top + 23, mx + 20, top + 19, mx + 17, top + 41, mx, top + 44, mx - 17, top + 41), "#ece3cc", 0.95)
        c.strokes([(mx - 20, top + 19), (mx + 20, top + 19), (mx + 17, top + 41), (mx - 17, top + 41)], ["#d8cdb2", "#fffaf0"], 18, math.pi / 2, 0.3, (4, 8), (0.8, 1.6))
    c.line(136, 76, 110, 50, "#4a3426", 1.2)   # bowsprit
    for a, b in (((110, 50), (190, 4)), ((190, 4), (262, 0)), ((262, 0), (316, 70)), ((190, 22), (136, 76))):
        c.line(a[0], a[1], b[0], b[1], "#3a2a22", 0.5, 0.8)
    # Elban flag at the stern: white, red stripe, three bees
    c.rect(296, 54, 16, 10, "#f2efe6")
    c.poly([(296, 64), (298.5, 64), (312, 54), (309.5, 54)], "#c83a30")
    for bx, by in ((300, 57), (304, 59.5), (308, 62)):
        c.ellipse(bx, by, 0.9, 0.7, "#d4a640")
    c.line(296, 54, 296, 76, "#4a3426", 0.8)
    # quay
    c.painted([(0, 104), (256, 104), (260, 144), (0, 144)], "#b4a68c", 0.12, None, 0.0, 0.2, (5, 12), (1, 2))
    c.rect(0, 104, 258, 2, STONE_LIGHT)
    c.poly([(256, 104), (260, 104), (264, 144), (260, 144)], STONE_DARK)
    for yy in range(112, H, 8):
        c.line(0, yy, 258, yy, "#8e826c", 0.5, 0.6)
    # gangplank up to the ship
    c.poly([(196, 112), (212, 112), (232, 92), (222, 90)], "#8a6a44")
    for t in range(1, 6):
        x = 196 + (222 - 196) * t / 6
        y = 112 + (90 - 112) * t / 6
        c.line(x, y, x + 12, y + 1, "#5a3e2a", 0.6)
    # town wall and arch on the left
    wall(c, 0, 30, 30, 76, "#d8b48e")
    c.path("M4 106 L4 72 Q14 60 24 72 L24 106Z", "#3a2a22")
    c.rect(0, 26, 32, 5, TERRA)
    # bollard with rope
    c.rect(86, 98, 8, 10, "#3a3436")
    c.ellipse(90, 98, 4.6, 1.8, "#4a4446")
    c.path("M86 101 Q90 103 94 101 M94 102 Q120 96 140 80", stroke="#b8a070", sw=0.9)
    # biscuit barrel
    c.painted(rect_pts(36, 88, 20, 20), "#8a6040", 0.12, 20, math.pi / 2, 0.1)
    c.ellipse(46, 88, 10, 2.4, "#6a4a30")
    for by in (91, 104):
        c.rect(36, by, 20, 1.6, "#3a3436")
    for bx in (42, 47, 51):
        c.ellipse(bx, 87.5, 2.2, 1.0, "#d8bc82")
    shadow(c, 46, 109, 13)
    # gulls on mooring posts
    for px in (60, 70):
        c.rect(px, 94, 3, 14, "#5a3e2a")
    for gx, gy in ((61.5, 91), (71.5, 90)):
        c.ellipse(gx, gy, 3.2, 2, "#f2efe6")
        c.ellipse(gx + 2.5, gy - 1.8, 1.4, 1.3, "#f2efe6")
        c.path("M%s %s l2.2 0.4 l-2 0.6Z" % (gx + 3.6, gy - 1.8), "#e0a030")
        c.path("M%s %s l-3 -1 l1.4 2Z" % (gx - 2.8, gy), "#8a8e96")
    for gx, gy in ((40, 30), (120, 22)):
        c.path("M%s %s q3 -3 6 0 q3 -3 6 0" % (gx, gy), stroke="#f6f2ea", sw=0.9)
    return c


# =================================================================== strongbox open

def box_open():
    c = Canvas(30, 26, seed=14)
    c.painted(rect_pts(1, 10, 28, 15), "#4a3a2c", 0.12, 16)
    c.ellipse(15, 11, 12.5, 2.4, "#2a1e14")
    for i in range(9):
        c.ellipse(c.r.uniform(6, 24), c.r.uniform(9.5, 12), 1.5, 0.9, c.r.choice(["#e6c04a", "#f6dc78", "#c99a2a"]))
    c.path("M2 10 L4 0 L26 0 L28 10Z", "#5a4634")
    c.rect(5, 0, 2, 10, "#2a2420")
    c.rect(23, 0, 2, 10, "#2a2420")
    for xx in (4, 24):
        c.rect(xx, 10, 2, 15, "#2a2420")
    return c


# =================================================================== small items left in rooms

def letter_room():
    c = Canvas(14, 8, seed=15)
    c.poly([(1, 2), (12, 0.5), (13, 6), (2, 7.5)], "#f2ead6")
    c.line(3, 3, 10, 2, "#8a7a6a", 0.4)
    c.line(3, 4.5, 10, 3.6, "#8a7a6a", 0.4)
    c.ellipse(10, 5.4, 1.2, 1.0, "#b0302c")
    return c


def bicorne_room():
    c = Canvas(22, 10, seed=16)
    c.path("M1 8 Q11 -1.5 21 8 Q11 5 1 8Z", "#141218")
    c.ellipse(11, 6.4, 7.5, 2.2, "#141218")
    c.ellipse(16, 4.5, 1.3, 1.3, "#2a3f8f")
    c.ellipse(16, 4.5, 0.6, 0.6, "#c83030")
    return c


def beeflag_room():
    c = Canvas(26, 8, seed=17)
    c.rect(1, 1, 24, 6.5, "#f2efe6")
    c.rect(1, 6, 24, 1.5, "#d8d2c4")
    c.poly([(8, 1), (11, 1), (17, 7.5), (14, 7.5)], "#c83a30")
    c.ellipse(5, 3.5, 1, 0.8, "#d4a640")
    c.ellipse(20, 4, 1, 0.8, "#d4a640")
    return c

"""Character sprites. Each is 28x54 with the feet at (14, 53)."""
from paint import Canvas, shade

SKIN = "#e8c2a0"
OUTLINE = "#1c1418"


def _legs(c, step, breeches, boots, spread=0):
    # step in -1..1: left leg forward when positive
    lx = 11 - step * 2.5
    rx = 17 + step * 2.5
    for x, back in ((lx, step < 0), (rx, step > 0)):
        col = shade(breeches, -0.12) if back else breeches
        bcol = shade(boots, -0.1) if back else boots
        c.poly([(x - 2.4, 31), (x + 2.4, 31), (x + 2.1, 41), (x - 2.1, 41)], col)
        c.poly([(x - 2.3, 40), (x + 2.3, 40), (x + 2.2, 51), (x + 3.4, 51.5), (x + 3.4, 53), (x - 2.4, 53)], bcol)
        c.line(x - 1.2, 42, x - 1.2, 50, shade(bcol, 0.25), 0.6, 0.6)


def napoleon(step=0.0, bob=0.0):
    c = Canvas(28, 54, seed=11)
    y = bob
    _legs(c, step, "#ece6d6", "#17141a")
    coat = "#6f737c"
    # grey redingote, open at the front
    c.poly([(6, 18 + y), (22, 18 + y), (24, 41), (17.5, 40), (14, 30 + y), (10.5, 40), (4, 41)], coat)
    c.strokes([(6, 18), (22, 18), (24, 41), (4, 41)], [shade(coat, 0.18), shade(coat, -0.2), "#8a8e96"], 26, 1.5, 0.3, (3, 7), (0.5, 1.1))
    # green chasseur coat and white waistcoat underneath
    c.poly([(10.5, 19 + y), (17.5, 19 + y), (16.8, 31 + y), (11.2, 31 + y)], "#2f5136")
    c.poly([(12, 19 + y), (16, 19 + y), (15.6, 30 + y), (12.4, 30 + y)], "#efe9da")
    c.line(14, 21 + y, 14, 29 + y, "#c9c2b0", 0.5)
    # the famous hand in the waistcoat
    c.poly([(8.5, 19 + y), (11.5, 20 + y), (14.2, 24.5 + y), (12.8, 26 + y), (8, 22.5 + y)], shade(coat, -0.08))
    c.ellipse(13.4, 25 + y, 1.3, 1.1, SKIN)
    # far arm behind the back
    c.poly([(19, 19 + y), (22.5, 20 + y), (23, 30 + y), (20.5, 31 + y)], shade(coat, -0.2))
    # collar and epaulette hint
    c.poly([(9.5, 16.5 + y), (18.5, 16.5 + y), (17.5, 19.5 + y), (10.5, 19.5 + y)], "#2f5136")
    c.rect(20, 18 + y, 3, 1.4, "#d4a640")
    # head
    c.ellipse(14, 11.5 + y, 4.4, 5.0, SKIN)
    c.ellipse(15.6, 12.5 + y, 1.6, 2.6, shade(SKIN, -0.08), 0.6)
    c.rect(16.3, 11 + y, 1.2, 0.8, OUTLINE)          # eye
    c.line(15, 15 + y, 17.2, 15 + y, "#a8665a", 0.6)  # mouth
    c.path("M9.6 9.5 Q10 7.5 12.5 8 L11.2 12 Q9.6 12 9.6 9.5Z", "#3a2a22")  # hair
    # bicorne, worn sideways (en bataille)
    c.path("M1.5 %.1f Q14 %.1f 26.5 %.1f Q14 %.1f 1.5 %.1fZ" % (8.6 + y, -1.8 + y, 8.6 + y, 5 + y, 8.6 + y), "#141218")
    c.ellipse(14, 6.5 + y, 9, 2.6, "#141218")
    c.path("M5 %.1f Q14 %.1f 23 %.1f" % (6.8 + y, 3.4 + y, 6.8 + y), stroke="#3a3540", sw=0.5)
    c.ellipse(20.5, 5.2 + y, 1.4, 1.4, "#2a3f8f")
    c.ellipse(20.5, 5.2 + y, 0.9, 0.9, "#f2efe6")
    c.ellipse(20.5, 5.2 + y, 0.45, 0.45, "#c83030")
    return c


def campbell():
    c = Canvas(28, 54, seed=21)
    _legs(c, 0.25, "#8e8c88", "#17141a")
    red = "#b3302c"
    c.poly([(7, 18), (21, 18), (22, 38), (6, 38)], red)
    c.strokes([(7, 18), (21, 18), (22, 38), (6, 38)], [shade(red, 0.18), shade(red, -0.2)], 22, 1.5, 0.3, (3, 6), (0.5, 1.0))
    c.line(8, 19, 20, 33, "#efe9da", 1.3)   # crossbelt
    c.rect(7, 30, 14, 1.6, "#d9c27a")       # sash
    c.rect(7, 17, 3.2, 1.6, "#d9b240")
    c.rect(18, 17, 3.2, 1.6, "#d9b240")
    c.poly([(10, 16), (18, 16), (17.5, 19), (10.5, 19)], "#1f2a52")
    # arms behind back
    c.poly([(5.6, 19), (8, 19), (8.6, 31), (6, 31)], shade(red, -0.15))
    c.poly([(20, 19), (22.4, 19), (22, 31), (19.4, 31)], shade(red, -0.15))
    # head with ginger side-whiskers, leaning one good ear toward you
    c.ellipse(14, 11.5, 4.4, 5.0, "#eab89a")
    c.path("M9.7 9 Q9.4 15 11.2 15.5 L11.6 10Z", "#b8662e")
    c.path("M18.3 9 Q18.6 15 16.8 15.5 L16.4 10Z", "#b8662e")
    c.rect(12, 11, 1.1, 0.8, OUTLINE)
    c.rect(15.3, 11, 1.1, 0.8, OUTLINE)
    c.line(12.6, 14.6, 15.4, 14.6, "#9a5a4c", 0.6)
    c.ellipse(9.4, 12, 1.1, 1.6, "#e2a88a")
    # bicorne worn fore-and-aft, with a white-over-red plume
    c.path("M8.5 8 Q14 -2 19.5 8Z", "#141218")
    c.path("M14 1.5 Q15.5 -1 17 0.2", stroke="#efe9da", sw=1.4)
    return c


def sentry():
    c = Canvas(28, 54, seed=31)
    _legs(c, 0.0, "#e6e0d0", "#17141a")
    blue = "#2c4a8c"
    c.poly([(8, 18), (20, 18), (21, 37), (7, 37)], blue)
    c.strokes([(8, 18), (20, 18), (21, 37), (7, 37)], [shade(blue, 0.18), shade(blue, -0.2)], 20, 1.5, 0.3, (3, 6), (0.5, 1.0))
    c.line(8.5, 19, 19.5, 33, "#efe9da", 1.2)
    c.line(19.5, 19, 8.5, 33, "#efe9da", 1.2)
    c.rect(8, 17, 3, 1.5, "#c83a30")
    c.rect(17, 17, 3, 1.5, "#c83a30")
    # arm raised, spyglass to the eye
    c.poly([(18.5, 19), (21.5, 19.5), (22.5, 13), (20, 12)], shade(blue, -0.1))
    c.ellipse(13.5, 12, 4.2, 4.8, "#e0b592")
    c.rect(11.5, 11.2, 1.1, 0.8, OUTLINE)
    c.path("M10.5 15 Q13 17.5 16 15.4", stroke="#3a2a22", sw=0.8)   # moustache
    c.poly([(15.5, 10.6), (26.5, 9.2), (26.5, 12.2), (15.5, 12.6)], "#c99a3a")
    c.rect(24.5, 8.8, 2.4, 3.8, "#a87c2a")
    # shako
    c.poly([(9.3, 1.5), (17.7, 1.5), (17.8, 9), (9.2, 9)], "#141218")
    c.rect(9, 8.3, 9, 1.4, "#2a2026")
    c.ellipse(13.5, 3.2, 1.2, 1.2, "#c83a30")
    return c


def sentry_asleep():
    c = Canvas(44, 30, seed=32)
    blue = "#2c4a8c"
    # legs stretched out
    c.poly([(18, 20), (38, 22), (38, 26), (18, 26)], "#e6e0d0")
    c.poly([(34, 20.5), (42, 21), (42, 27), (34, 27)], "#17141a")
    # body slumped against the wall
    c.poly([(8, 8), (20, 9), (22, 27), (6, 27)], blue)
    c.strokes([(8, 8), (20, 9), (22, 27), (6, 27)], [shade(blue, 0.18), shade(blue, -0.2)], 16, 1.4, 0.4, (3, 6), (0.5, 1.0))
    c.line(9, 10, 19, 22, "#efe9da", 1.2)
    c.ellipse(13, 5.5, 4.0, 4.4, "#e0b592")
    c.line(11, 5.2, 12.6, 5.6, OUTLINE, 0.6)
    c.path("M10 8.4 Q12.5 10 15 8.4", stroke="#3a2a22", sw=0.8)
    # shako tipped over the eyes
    c.poly([(7.5, 0.5), (15.5, -0.8), (17.5, 5.8), (9, 6.8)], "#141218")
    # bottle on its side
    c.poly([(23, 24.5), (31, 23.5), (31.3, 26.2), (23.3, 27.2)], "#3a5a2a")
    c.rect(31, 24.1, 2.6, 1.6, "#3a5a2a")
    # z z z
    for i, (x, y, s) in enumerate(((22, 9, 2.2), (26, 5, 2.8), (31, 0.8, 3.3))):
        c.path("M%s %s h%s l-%s %s h%s" % (x, y, s, s, s, s), stroke="#f2efe6", sw=0.7)
    return c


def boatswain():
    c = Canvas(28, 54, seed=41)
    _legs(c, -0.2, "#6b5034", "#2a1e16")
    c.poly([(7.5, 18), (20.5, 18), (21, 34), (7, 34)], "#efe9da")
    for yy in range(19, 34, 3):
        c.rect(7.3, yy, 13.6, 1.3, "#2f4e8a")
    c.rect(7, 32.5, 14, 2, "#7a2a22")
    # bare forearms, arms folded
    c.poly([(6, 19), (9, 19), (10, 27), (6.5, 27.5)], "#efe9da")
    c.poly([(19, 19), (22, 19), (21.5, 27.5), (18, 27)], "#efe9da")
    c.poly([(8, 25), (20, 24.5), (20, 28), (8, 28.4)], "#c9926a")
    c.ellipse(14, 11.5, 4.5, 5.0, "#c9926a")
    c.path("M9.6 12 Q10 18.5 14 18.6 Q18 18.5 18.4 12 Q14 15 9.6 12Z", "#4a3426")
    c.rect(12, 10.6, 1.1, 0.8, OUTLINE)
    c.rect(15.2, 10.6, 1.1, 0.8, OUTLINE)
    # red stocking cap
    c.path("M9 8.5 Q10 2.5 15 3 Q20 3.5 22.5 7.5 L19 8.6Z", "#b3302c")
    c.rect(9, 7.6, 10.2, 2, "#8e2622")
    return c

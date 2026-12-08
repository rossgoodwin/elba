"""Paints every SVG and writes the room scenes so art and hotspots line up.

Run from the project folder:  python3 tools/build.py
WARNING: rerunning overwrites art/ and scenes/rooms/. Once you start editing
those in Godot or Inkscape, treat them as the source and stop running this.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import rooms
import characters
import icons

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def out(*p):
    path = os.path.join(ROOT, *p)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    return path


def feet(x, y):
    """Top-left for a 28x54 character sprite whose feet stand at (x, y)."""
    return (x - 14, y - 53)


# Hotspot: id, (x, y, w, h), walk_to, default verb, extra fields
def H(id, rect, walk, verb="look", face="auto", exit="", vis=""):
    return dict(id=id, rect=rect, walk=walk, verb=verb, face=face, exit=exit, vis=vis)


ROOMS = {
    "study": dict(
        paint=rooms.study,
        walk=[(8, 109), (312, 109), (318, 142), (2, 142)],
        entries={"start": ((150, 126), "right"), "garden": ((292, 118), "left")},
        overlays=[
            ("letter", "letter_room", (202, 72), "!flag:took_letter"),
            ("bicorne", "bicorne_room", (72, 40), "!flag:took_bicorne"),
            ("beeflag", "beeflag_room", (106, 84), "!flag:took_beeflag"),
            ("box_open", "box_open", (257, 94), "flag:box_open"),
        ],
        hotspots=[
            H("window", (15, 17, 56, 60), (46, 114)),
            H("map", (90, 20, 62, 42), (121, 114)),
            H("bust", (154, 44, 20, 60), (182, 114)),
            H("hatstand", (73, 50, 19, 55), (84, 114)),
            H("bicorne", (70, 38, 25, 13), (84, 114), vis="!flag:took_bicorne"),
            H("chest", (101, 92, 36, 15), (119, 114)),
            H("beeflag", (104, 82, 30, 11), (119, 114), vis="!flag:took_beeflag"),
            H("desk", (178, 66, 76, 41), (214, 114)),
            H("letter", (199, 69, 20, 11), (208, 114), vis="!flag:took_letter"),
            H("strongbox", (256, 93, 32, 27), (268, 124)),
            H("study_door", (290, 26, 28, 80), (300, 114), verb="walk", exit="garden"),
        ]),
    "garden": dict(
        paint=rooms.garden,
        walk=[(0, 107), (320, 107), (320, 142), (0, 142)],
        entries={"study": ((300, 118), "left"), "town": ((14, 120), "right"), "start": ((150, 124), "right")},
        overlays=[
            ("hole", "hole", (70, 102), "flag:dug"),
            ("spade", "spade_room", (274, 76), "!flag:took_spade"),
        ],
        hotspots=[
            H("sea_garden", (0, 56, 240, 26), (120, 112)),
            H("garden_gate", (0, 62, 24, 46), (8, 116), verb="walk", exit="town"),
            H("orange_tree", (52, 18, 62, 88), (98, 114)),
            H("hole", (68, 100, 26, 10), (98, 114), vis="flag:dug"),
            H("beehive", (126, 80, 24, 25), (140, 114)),
            H("bench", (160, 84, 42, 21), (180, 114)),
            H("shed", (224, 40, 50, 65), (250, 114)),
            H("spade", (272, 75, 13, 31), (276, 114), vis="!flag:took_spade"),
            H("villa_door", (294, 36, 26, 70), (304, 114), verb="walk", exit="study"),
        ]),
    "town": dict(
        paint=rooms.town,
        walk=[(0, 109), (320, 109), (320, 142), (0, 142)],
        entries={"garden": ((14, 122), "right"), "harbor": ((214, 114), "left"), "fort": ((300, 118), "left"), "start": ((150, 124), "right")},
        overlays=[
            ("campbell", "campbell", feet(166, 106), "!flag:campbell_gone"),
            ("wine", "wine_bottle", (83, 80), "!flag:took_wine"),
        ],
        hotspots=[
            H("tavern", (0, 10, 66, 96), (40, 116)),
            H("tavern_sign", (68, 52, 22, 16), (79, 116)),
            H("wine", (67, 80, 30, 27), (82, 116)),
            H("cafe_table", (122, 80, 36, 27), (146, 118)),
            H("campbell", (155, 53, 22, 54), (186, 118), verb="talk", face="left", vis="!flag:campbell_gone"),
            H("porta", (196, 44, 36, 62), (214, 112), verb="walk", exit="harbor"),
            H("fort_stairs", (292, 34, 28, 74), (306, 114), verb="walk", exit="fort"),
            H("town_path", (0, 106, 10, 38), (6, 122), verb="walk", exit="garden"),
        ]),
    "fort": dict(
        paint=rooms.fort,
        walk=[(14, 115), (300, 115), (300, 142), (14, 142)],
        entries={"town": ((22, 126), "right"), "start": ((150, 126), "right")},
        overlays=[
            ("partridge", "partridge", (150, 62), "!flag:campbell_gone"),
            ("sentry", "sentry", feet(176, 114), "!flag:sentry_asleep"),
            ("sentry_asleep", "sentry_asleep", (168, 90), "flag:sentry_asleep"),
            ("spyglass", "spyglass_room", (212, 110), "flag:sentry_asleep !flag:took_spyglass"),
        ],
        hotspots=[
            H("sea_fort", (0, 40, 320, 50), (140, 120)),
            H("partridge", (146, 58, 34, 22), (150, 120), vis="!flag:campbell_gone"),
            H("lighthouse", (248, 0, 34, 100), (262, 120)),
            H("cannonballs", (28, 90, 32, 26), (46, 122)),
            H("cannon", (70, 96, 50, 22), (100, 122)),
            H("sentry", (164, 60, 24, 56), (198, 122), verb="talk", face="left"),
            H("spyglass", (210, 106, 20, 10), (220, 122), vis="flag:sentry_asleep !flag:took_spyglass"),
            H("fort_stairs_down", (0, 102, 16, 42), (14, 126), verb="walk", exit="town"),
        ]),
    "harbor": dict(
        paint=rooms.harbor,
        walk=[(8, 109), (252, 109), (256, 142), (8, 142)],
        entries={"town": ((20, 120), "right"), "start": ((150, 124), "right")},
        overlays=[
            ("boatswain", "boatswain", feet(112, 112), ""),
        ],
        hotspots=[
            H("sea_harbor", (0, 56, 320, 88), (200, 128)),
            H("inconstant", (110, 0, 210, 106), (186, 118)),
            H("gangplank", (194, 88, 40, 25), (204, 114), verb="use"),
            H("boatswain", (101, 59, 22, 54), (132, 120), verb="talk", face="left"),
            H("bollard", (84, 94, 12, 15), (92, 116)),
            H("biscuits", (34, 84, 24, 26), (46, 116)),
            H("gulls", (54, 84, 22, 24), (66, 116)),
            H("harbor_arch", (0, 60, 28, 48), (12, 116), verb="walk", exit="town"),
        ]),
}


SPRITES = {
    "letter_room": rooms.letter_room, "bicorne_room": rooms.bicorne_room, "beeflag_room": rooms.beeflag_room,
    "box_open": rooms.box_open, "hole": rooms.hole, "spade_room": rooms.spade_room, "wine_bottle": rooms.wine_bottle,
    "partridge": rooms.partridge, "spyglass_room": rooms.spyglass_room,
    "campbell": characters.campbell, "sentry": characters.sentry, "sentry_asleep": characters.sentry_asleep,
    "boatswain": characters.boatswain, "ship": icons.ship,
}

NAP_FRAMES = {
    "idle": characters.napoleon(0.0, 0.0),
    "walk1": characters.napoleon(1.0, 0.0),
    "walk2": characters.napoleon(0.0, -0.6),
    "walk3": characters.napoleon(-1.0, 0.0),
    "walk4": characters.napoleon(0.0, -0.6),
}


def v2(p):
    return "Vector2(%s, %s)" % (p[0], p[1])


def room_tscn(rid, spec):
    ext = ['[ext_resource type="Script" path="res://engine/room.gd" id="room"]',
           '[ext_resource type="Script" path="res://engine/hotspot.gd" id="hot"]',
           '[ext_resource type="Script" path="res://engine/cond_sprite.gd" id="cond"]',
           '[ext_resource type="Texture2D" path="res://art/rooms/%s.svg" id="bg"]' % rid]
    for name, sprite, pos, vis in spec["overlays"]:
        ext.append('[ext_resource type="Texture2D" path="res://art/sprites/%s.svg" id="t_%s"]' % (sprite, name))
    subs, nodes = [], []
    nodes.append('[node name="%s" type="Node2D"]\nscript = ExtResource("room")\nroom_id = "%s"' % (rid.capitalize(), rid))
    nodes.append('[node name="Background" type="Sprite2D" parent="."]\ntexture = ExtResource("bg")\ncentered = false')
    nodes.append('[node name="Overlays" type="Node2D" parent="."]')
    for name, sprite, pos, vis in spec["overlays"]:
        nodes.append('[node name="%s" type="Sprite2D" parent="Overlays"]\nposition = %s\ntexture = ExtResource("t_%s")\ncentered = false\nscript = ExtResource("cond")\nvisible_if = "%s"'
                     % (name, v2(pos), name, vis))
    nodes.append('[node name="Hotspots" type="Node2D" parent="."]')
    for h in spec["hotspots"]:
        x, y, w, hh = h["rect"]
        sid = "shape_" + h["id"]
        subs.append('[sub_resource type="RectangleShape2D" id="%s"]\nsize = Vector2(%s, %s)' % (sid, w, hh))
        lines = ['[node name="%s" type="Area2D" parent="Hotspots"]' % h["id"],
                 "position = %s" % v2((x, y)),
                 "monitoring = false", "monitorable = false",
                 'script = ExtResource("hot")',
                 'hotspot_id = "%s"' % h["id"],
                 'default_verb = "%s"' % h["verb"],
                 "walk_to = %s" % v2(h["walk"]),
                 'face = "%s"' % h["face"]]
        if h["exit"]:
            lines.append('exit_to = "%s"' % h["exit"])
        if h["vis"]:
            lines.append('visible_if = "%s"' % h["vis"])
        nodes.append("\n".join(lines))
        nodes.append('[node name="Shape" type="CollisionShape2D" parent="Hotspots/%s"]\nposition = %s\nshape = SubResource("%s")'
                     % (h["id"], v2((w / 2, hh / 2)), sid))
    pts = ", ".join("%s, %s" % p for p in spec["walk"])
    nodes.append('[node name="WalkArea" type="Polygon2D" parent="."]\ncolor = Color(0.3, 1, 0.5, 0.3)\npolygon = PackedVector2Array(%s)' % pts)
    nodes.append('[node name="Entries" type="Node2D" parent="."]')
    for name, (pos, face) in spec["entries"].items():
        nodes.append('[node name="entry_%s" type="Marker2D" parent="Entries"]\nposition = %s\nmetadata/face = "%s"' % (name, v2(pos), face))
    head = "[gd_scene load_steps=%d format=3]" % (len(ext) + len(subs) + 1)
    return "\n\n".join([head] + ext + subs + nodes) + "\n"


def main():
    for rid, spec in ROOMS.items():
        spec["paint"]().save(out("art", "rooms", rid + ".svg"))
        with open(out("scenes", "rooms", rid + ".tscn"), "w") as fh:
            fh.write(room_tscn(rid, spec))
    for name, fn in SPRITES.items():
        fn().save(out("art", "sprites", name + ".svg"))
    for name, c in NAP_FRAMES.items():
        c.save(out("art", "sprites", "napoleon_%s.svg" % name))
    for name, fn in icons.ICONS.items():
        fn().save(out("art", "icons", name + ".svg"))
    icons.title().save(out("art", "rooms", "title.svg"))
    icons.ending().save(out("art", "rooms", "ending.svg"))
    print("built", len(ROOMS), "rooms,", len(SPRITES) + len(NAP_FRAMES), "sprites,", len(icons.ICONS), "icons")


if __name__ == "__main__":
    main()

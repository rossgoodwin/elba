class_name Room
extends Node2D
## One screen. Children:
##   Background   the painted SVG
##   Overlays     CondSprites that change with the story
##   Hotspots     Hotspot areas, later ones on top
##   WalkArea     Polygon2D: where Napoleon may stand (keep it convex)
##   Entries      Marker2D "entry_<room>" for arriving from <room>, "entry_start" otherwise

@export var room_id := ""
## Napoleon's scale at the back and the front of the walk area.
@export var scale_far := 0.86
@export var scale_near := 1.0


func _ready() -> void:
	if has_node("WalkArea"):
		$WalkArea.visible = false


func hotspots() -> Array:
	return $Hotspots.get_children() if has_node("Hotspots") else []


func hotspot_at(p: Vector2) -> Hotspot:
	var list := hotspots()
	list.reverse()
	for h in list:
		if h is Hotspot and h.contains(p):
			return h
	return null


func find_hotspot(id: String) -> Hotspot:
	for h in hotspots():
		if h is Hotspot and h.hotspot_id == id:
			return h
	return null


func walk_polygon() -> PackedVector2Array:
	var out := PackedVector2Array()
	var poly: Polygon2D = $WalkArea
	for v in poly.polygon:
		out.append(poly.position + v)
	return out


func clamp_to_walk(p: Vector2) -> Vector2:
	var poly := walk_polygon()
	if poly.is_empty() or Geometry2D.is_point_in_polygon(p, poly):
		return p
	var best := p
	var best_d := INF
	for i in poly.size():
		var q := Geometry2D.get_closest_point_to_segment(p, poly[i], poly[(i + 1) % poly.size()])
		var d := q.distance_squared_to(p)
		if d < best_d:
			best_d = d
			best = q
	# nudge inside so the next test passes
	var c := Vector2.ZERO
	for v in poly:
		c += v
	c /= poly.size()
	return best.move_toward(c, 0.5)


func depth_scale(y: float) -> float:
	var poly := walk_polygon()
	if poly.is_empty():
		return scale_near
	var top := INF
	var bottom := -INF
	for v in poly:
		top = min(top, v.y)
		bottom = max(bottom, v.y)
	var t := clampf((y - top) / max(1.0, bottom - top), 0.0, 1.0)
	return lerpf(scale_far, scale_near, t)


func entry_for(from_room: String) -> Marker2D:
	var m := get_node_or_null("Entries/entry_" + from_room)
	if m == null:
		m = get_node_or_null("Entries/entry_start")
	return m

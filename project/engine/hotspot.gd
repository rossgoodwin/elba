class_name Hotspot
extends Area2D
## Something in a room you can point at. Its words live in data/interactions.json
## under the same id. Shape: the RectangleShape2D child. Walk target: walk_to.

@export var hotspot_id := ""
## What a plain left click does when no verb is selected.
@export_enum("look", "talk", "use", "walk") var default_verb := "look"
## Where Napoleon stands to interact (room coordinates).
@export var walk_to := Vector2.ZERO
## Which way he faces once he gets there ("auto" faces the hotspot).
@export_enum("auto", "left", "right") var face := "auto"
## For exits: the room to go to.
@export var exit_to := ""
## Only clickable and visible while this condition holds (see game.gd).
@export var visible_if := ""


func _ready() -> void:
	input_pickable = false
	Game.state_changed.connect(refresh)
	refresh()


func refresh() -> void:
	visible = Game.check(visible_if)


func get_rect() -> Rect2:
	for c in get_children():
		if c is CollisionShape2D and c.shape is RectangleShape2D:
			var size: Vector2 = c.shape.size
			return Rect2(global_position + c.position - size / 2.0, size)
	return Rect2(global_position, Vector2.ZERO)


func contains(p: Vector2) -> bool:
	return visible and get_rect().has_point(p)


## Where speech from this character should appear.
func speech_anchor() -> Vector2:
	var r := get_rect()
	return Vector2(r.position.x + r.size.x / 2.0, r.position.y - 2.0)

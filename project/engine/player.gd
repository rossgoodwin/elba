class_name Player
extends Node2D
## Napoleon. Walks in straight lines (rooms keep their walk areas convex).

signal arrived

@export var speed := 62.0
@export var height := 50.0

var target := Vector2.ZERO
var walking := false
var room: Room

@onready var sprite: AnimatedSprite2D = $Sprite


func place(p: Vector2, facing_left := false) -> void:
	position = p
	target = p
	walking = false
	sprite.flip_h = facing_left
	sprite.play("idle")
	_rescale()


func walk_to(p: Vector2) -> void:
	if room:
		p = room.clamp_to_walk(p)
	target = p
	if position.distance_to(p) < 1.0:
		walking = false
		sprite.play("idle")
		arrived.emit.call_deferred()
		return
	walking = true
	sprite.flip_h = p.x < position.x
	sprite.play("walk")


func stop() -> void:
	walking = false
	target = position
	sprite.play("idle")


func face_toward(x: float) -> void:
	if abs(x - position.x) > 2.0:
		sprite.flip_h = x < position.x


func _process(delta: float) -> void:
	if not walking:
		return
	var step := speed * delta * scale.x
	if position.distance_to(target) <= step:
		position = target
		walking = false
		sprite.play("idle")
		_rescale()
		arrived.emit()
		return
	position = position.move_toward(target, step)
	if abs(target.x - position.x) > 1.0:
		sprite.flip_h = target.x < position.x
	_rescale()


func _rescale() -> void:
	var s := room.depth_scale(position.y) if room else 1.0
	scale = Vector2(s, s)


func speech_anchor() -> Vector2:
	return position + Vector2(0, -height * scale.y - 3.0)


func get_rect() -> Rect2:
	var w := 18.0 * scale.x
	var h := height * scale.y
	return Rect2(position.x - w / 2.0, position.y - h, w, h)

class_name CondSprite
extends Sprite2D
## A picture that appears or disappears with the story (an open strongbox,
## a dug hole, a sleeping sentry). Fades when its condition changes.

@export var visible_if := ""
@export var fade_time := 0.6

var _shown := true


func _ready() -> void:
	Game.state_changed.connect(refresh)
	_shown = Game.check(visible_if)
	visible = _shown
	modulate.a = 1.0


func refresh() -> void:
	var want := Game.check(visible_if)
	if want == _shown:
		return
	_shown = want
	var tw := create_tween()
	if want:
		visible = true
		modulate.a = 0.0
		tw.tween_property(self, "modulate:a", 1.0, fade_time)
	else:
		tw.tween_property(self, "modulate:a", 0.0, fade_time)
		tw.tween_callback(func(): visible = false)

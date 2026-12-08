extends Node2D
## Title card. Click to begin.

var _started := false


func _ready() -> void:
	var f: FontFile = load("res://fonts/Jersey10-Regular.ttf")
	$Title.add_theme_font_override("font", f)
	$Sub.add_theme_font_override("font", f)
	$Prompt.add_theme_font_override("font", f)
	var tw := create_tween().set_loops()
	tw.tween_property($Prompt, "modulate:a", 0.25, 0.9)
	tw.tween_property($Prompt, "modulate:a", 1.0, 0.9)


func _unhandled_input(event: InputEvent) -> void:
	if _started:
		return
	if (event is InputEventMouseButton and event.pressed) or (event is InputEventKey and event.pressed):
		_started = true
		Game.reset()
		var tw := create_tween()
		tw.tween_property($Fade, "color:a", 1.0, 0.6)
		await tw.finished
		get_tree().change_scene_to_file("res://scenes/main.tscn")

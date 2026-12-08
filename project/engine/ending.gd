extends Node2D
## He sails away. Captions, then the end.

const CAPTIONS := [
	"26 February 1815.",
	"The Inconstant slipped out of Portoferraio after dark, with Napoleon and about a thousand men behind her.",
	"Colonel Campbell came back from Florence two days later and found the island short one emperor.",
	"On 1 March Napoleon landed in France. On 20 March he was in Paris.",
	"It lasted a hundred days. But that is another game.",
]

var _done := false
var _skip := false


func _ready() -> void:
	var f: FontFile = load("res://fonts/Jersey10-Regular.ttf")
	for n in [$Caption, $End, $Prompt]:
		n.add_theme_font_override("font", f)
	$End.modulate.a = 0.0
	$Prompt.modulate.a = 0.0
	$Caption.text = ""
	$Fade.color.a = 1.0
	create_tween().tween_property($Fade, "color:a", 0.0, 1.5)
	var ship := $Ship
	var tw := create_tween()
	tw.tween_property(ship, "position:x", -90.0, 40.0).from(250.0)
	create_tween().set_loops().tween_method(func(t): ship.rotation = sin(t) * 0.025, 0.0, TAU, 3.0)
	for c in CAPTIONS:
		await _show(c)
	var t2 := create_tween()
	t2.tween_property($End, "modulate:a", 1.0, 1.5)
	t2.tween_property($Prompt, "modulate:a", 1.0, 1.0)
	_done = true


func _show(text: String) -> void:
	$Caption.text = text
	$Caption.modulate.a = 0.0
	var tw := create_tween()
	tw.tween_property($Caption, "modulate:a", 1.0, 0.7)
	await tw.finished
	var t := 2.0 + text.length() * 0.045
	_skip = false
	while t > 0.0 and not _skip:
		await get_tree().process_frame
		t -= get_process_delta_time()
	var tw2 := create_tween()
	tw2.tween_property($Caption, "modulate:a", 0.0, 0.5)
	await tw2.finished


func _unhandled_input(event: InputEvent) -> void:
	if not (event is InputEventMouseButton and event.pressed):
		return
	if _done:
		get_tree().change_scene_to_file("res://scenes/title.tscn")
	else:
		_skip = true

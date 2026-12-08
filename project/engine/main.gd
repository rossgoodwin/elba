extends Node2D
## The playing screen: current room, Napoleon, verb bar, inventory,
## speech and dialogue. Rooms live in res://scenes/rooms/<id>.tscn.

const W := 320
const ROOM_H := 144
const H := 200
const VERB_LABELS := {"look": "Look at", "take": "Pick up", "use": "Use", "open": "Open", "talk": "Talk to", "give": "Give"}
const VERB_ORDER := ["look", "take", "use", "open", "talk", "give"]
const SPEAKER_COLORS := {
	"napoleon": Color("f6e7b8"),
	"campbell": Color("ff9c86"),
	"sentry": Color("9cc8ff"),
	"boatswain": Color("a8eaa2"),
}
const UI_BG := Color("1d1620")
const UI_TEXT := Color("8a7a92")
const UI_HOT := Color("f4d27a")

enum Mode { PLAY, BUSY, DIALOGUE, ENDING }

var mode := Mode.PLAY
var verb := "walk"
var held_item := ""
var room: Room
var talking_to := ""
var _skip := false
var _walk_token := 0
var _hover_id := ""
var _page := 0

@onready var room_holder: Node2D = $RoomHolder
@onready var player: Player = $Player

var ui: CanvasLayer
var font: FontFile
var sentence: Label
var speech: Label
var verb_labels := {}
var slots: Array = []
var dialogue_box: VBoxContainer
var fade: ColorRect


func _ready() -> void:
	_build_ui()
	Game.state_changed.connect(_refresh_inventory)
	await change_room(Game.current_room, "", false)
	_refresh_inventory()
	fade.color.a = 1.0
	create_tween().tween_property(fade, "color:a", 0.0, 0.8)


# ================================================================ UI

func _build_ui() -> void:
	font = load("res://fonts/Jersey10-Regular.ttf")
	ui = CanvasLayer.new()
	ui.layer = 1
	add_child(ui)

	var panel := ColorRect.new()
	panel.color = UI_BG
	panel.position = Vector2(0, ROOM_H)
	panel.size = Vector2(W, H - ROOM_H)
	panel.mouse_filter = Control.MOUSE_FILTER_STOP
	ui.add_child(panel)

	sentence = _label(Color("c8b6e0"))
	sentence.position = Vector2(0, ROOM_H + 1)
	sentence.size = Vector2(W, 11)
	sentence.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	ui.add_child(sentence)

	for i in VERB_ORDER.size():
		var v: String = VERB_ORDER[i]
		var l := _label(UI_TEXT)
		l.text = VERB_LABELS[v]
		l.position = Vector2(4 + (i % 3) * 40, ROOM_H + 15 + (i / 3) * 18)
		l.size = Vector2(39, 16)
		l.mouse_filter = Control.MOUSE_FILTER_STOP
		l.mouse_entered.connect(func(): if verb != v: l.add_theme_color_override("font_color", Color("d8c8ea")))
		l.mouse_exited.connect(func(): _paint_verbs())
		l.gui_input.connect(func(e): _on_verb_input(e, v))
		ui.add_child(l)
		verb_labels[v] = l

	for i in 12:
		var slot := TextureRect.new()
		slot.position = Vector2(126 + (i % 6) * 32, ROOM_H + 13 + (i / 6) * 21)
		slot.size = Vector2(30, 20)
		slot.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		slot.stretch_mode = TextureRect.STRETCH_KEEP_CENTERED
		slot.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		slot.mouse_filter = Control.MOUSE_FILTER_STOP
		var bg := ColorRect.new()
		bg.color = Color("2b2230")
		bg.size = slot.size
		bg.mouse_filter = Control.MOUSE_FILTER_IGNORE
		bg.show_behind_parent = true
		slot.add_child(bg)
		var idx := i
		slot.gui_input.connect(func(e): _on_slot_input(e, idx))
		slot.mouse_entered.connect(func(): _hover_id = _slot_item(idx); _update_sentence())
		slot.mouse_exited.connect(func(): _hover_id = ""; _update_sentence())
		ui.add_child(slot)
		slots.append(slot)

	dialogue_box = VBoxContainer.new()
	dialogue_box.position = Vector2(6, ROOM_H + 3)
	dialogue_box.size = Vector2(W - 12, H - ROOM_H - 4)
	dialogue_box.add_theme_constant_override("separation", -2)
	dialogue_box.visible = false
	ui.add_child(dialogue_box)

	speech = _label(SPEAKER_COLORS["napoleon"])
	speech.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	speech.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	speech.vertical_alignment = VERTICAL_ALIGNMENT_BOTTOM
	speech.size = Vector2(190, 10)
	speech.add_theme_constant_override("outline_size", 3)
	speech.add_theme_color_override("font_outline_color", Color("120c14"))
	speech.add_theme_constant_override("line_spacing", -2)
	speech.visible = false
	speech.mouse_filter = Control.MOUSE_FILTER_IGNORE
	ui.add_child(speech)

	fade = ColorRect.new()
	fade.color = Color(0, 0, 0, 0)
	fade.size = Vector2(W, H)
	fade.mouse_filter = Control.MOUSE_FILTER_IGNORE
	ui.add_child(fade)
	_paint_verbs()


func _label(color: Color) -> Label:
	var l := Label.new()
	l.add_theme_font_override("font", font)
	l.add_theme_font_size_override("font_size", 10)
	l.add_theme_color_override("font_color", color)
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return l


func _paint_verbs() -> void:
	for v in verb_labels:
		verb_labels[v].add_theme_color_override("font_color", UI_HOT if v == verb else UI_TEXT)


func _refresh_inventory() -> void:
	for i in slots.size():
		var id := _slot_item(i)
		slots[i].texture = load(Game.items[id]["icon"]) if id != "" else null
		slots[i].modulate = Color(1.4, 1.3, 0.9) if id != "" and id == held_item else Color.WHITE


func _slot_item(i: int) -> String:
	return Game.inventory[i] if i < Game.inventory.size() else ""


func _update_sentence() -> void:
	if mode == Mode.DIALOGUE or mode == Mode.ENDING:
		sentence.text = ""
		return
	var target := Game.display_name(_hover_id) if _hover_id != "" else ""
	var s := ""
	match verb:
		"walk":
			s = "Walk to " + target if target != "" else ""
		"use":
			s = "Use " + (Game.display_name(held_item) + " with " if held_item != "" else "") + target
		"give":
			s = "Give " + (Game.display_name(held_item) + " to " + target if held_item != "" else target)
		_:
			s = VERB_LABELS[verb] + " " + target
	sentence.text = s


func _set_verb(v: String) -> void:
	verb = v
	held_item = ""
	_paint_verbs()
	_refresh_inventory()
	_update_sentence()


# ================================================================ input

func _process(_delta: float) -> void:
	if mode != Mode.PLAY or room == null:
		return
	var m := get_global_mouse_position()
	if m.y >= ROOM_H:
		return
	var h := _thing_at(m)
	if h != _hover_id:
		_hover_id = h
		_update_sentence()


func _thing_at(p: Vector2) -> String:
	if player.get_rect().has_point(p):
		return "napoleon"
	var h := room.hotspot_at(p)
	return h.hotspot_id if h else ""


func _unhandled_input(event: InputEvent) -> void:
	if not (event is InputEventMouseButton and event.pressed):
		return
	if mode == Mode.BUSY:
		_skip = true
		get_viewport().set_input_as_handled()
		return
	if mode != Mode.PLAY:
		return
	var p := get_global_mouse_position()
	if p.y >= ROOM_H:
		return
	get_viewport().set_input_as_handled()
	var id := _thing_at(p)
	if event.button_index == MOUSE_BUTTON_RIGHT:
		if id != "":
			_do(id, "look")
		return
	if event.button_index != MOUSE_BUTTON_LEFT:
		return
	if id == "":
		_walk_token += 1
		player.walk_to(p)
		if verb != "walk" and held_item == "":
			_set_verb("walk")
		return
	_click_thing(id)


func _on_verb_input(e: InputEvent, v: String) -> void:
	if e is InputEventMouseButton and e.pressed and mode == Mode.PLAY:
		_set_verb(v)


func _on_slot_input(e: InputEvent, i: int) -> void:
	if not (e is InputEventMouseButton and e.pressed):
		return
	if mode == Mode.BUSY:
		_skip = true
		return
	if mode != Mode.PLAY:
		return
	var id := _slot_item(i)
	if id == "":
		return
	if e.button_index == MOUSE_BUTTON_RIGHT:
		_run_events(Game.interact("look", id))
		return
	if (verb == "use" or verb == "give") and held_item == "":
		held_item = id
		_refresh_inventory()
		_update_sentence()
		return
	var v := "look" if verb == "walk" else verb
	var item := held_item
	_set_verb("walk")
	_run_events(Game.interact(v, id, item))


func _click_thing(id: String) -> void:
	if id == "napoleon":
		var v := "look" if verb == "walk" else verb
		var item := held_item
		_set_verb("walk")
		_run_events(Game.interact(v, "napoleon", item))
		return
	var h := room.find_hotspot(id)
	var v := verb
	var item := held_item
	if v == "walk":
		v = h.default_verb
	if v == "give" and item == "":
		_set_verb("walk")
		_run_events([{"type": "say", "who": "napoleon", "text": "Give what? Choose something from my pockets first."}])
		return
	_set_verb("walk")
	_do(id, v, item)


func _do(id: String, v: String, item := "") -> void:
	var h := room.find_hotspot(id)
	_walk_token += 1
	var token := _walk_token
	if h:
		player.walk_to(h.walk_to)
		await player.arrived
		if token != _walk_token:
			return
		if h.face == "auto":
			player.face_toward(h.get_rect().get_center().x)
		else:
			player.sprite.flip_h = h.face == "left"
		if v == "walk":
			if h.exit_to != "":
				await change_room(h.exit_to, room.room_id)
			return
	await _run_events(Game.interact(v, id, item))


# ================================================================ events

## Plays events from Game. Returns true if the conversation should close.
func _run_events(events: Array) -> bool:
	var prev := mode
	mode = Mode.BUSY
	sentence.text = ""
	var close := false
	for e in events:
		match e["type"]:
			"say":
				await say(e["who"], e["text"])
			"goto":
				await change_room(e["room"], room.room_id)
			"talk":
				mode = prev
				await start_dialogue(e["who"])
				return close
			"end_dialogue":
				close = true
			"end_game":
				await end_game()
				return true
	if prev == Mode.DIALOGUE and not close:
		mode = Mode.DIALOGUE
	else:
		mode = Mode.PLAY
	_update_sentence()
	return close


func say(who: String, text: String) -> void:
	speech.text = text
	speech.add_theme_color_override("font_color", SPEAKER_COLORS.get(who, Color.WHITE))
	var anchor: Vector2
	if who == "napoleon":
		anchor = player.speech_anchor()
	else:
		var h := room.find_hotspot(who)
		anchor = h.speech_anchor() if h else Vector2(W / 2.0, 30)
	var tsize := font.get_multiline_string_size(text, HORIZONTAL_ALIGNMENT_CENTER, 186.0, 10)
	var nlines: int = maxi(1, roundi(tsize.y / font.get_height(10)))
	var hgt: float = nlines * (font.get_height(10) - 2.0) + 6.0
	speech.size = Vector2(190, hgt)
	var x := clampf(anchor.x - 95.0, 2.0, W - 192.0)
	var y := clampf(anchor.y - hgt, 1.0, max(1.0, ROOM_H - hgt))
	speech.position = Vector2(x, y)
	speech.visible = true
	_skip = false
	var t := clampf(1.0 + text.length() * 0.055, 1.6, 7.0)
	while t > 0.0 and not _skip:
		await get_tree().process_frame
		t -= get_process_delta_time()
	_skip = false
	speech.visible = false
	await get_tree().process_frame


func start_dialogue(who: String) -> void:
	talking_to = who
	_page = 0
	mode = Mode.DIALOGUE
	var close := await _run_events(Game.greet(who))
	if close or Game.flags.get("game_over", false):
		return
	_show_options()


func _show_options() -> void:
	mode = Mode.DIALOGUE
	sentence.text = ""
	for c in dialogue_box.get_children():
		c.queue_free()
	_set_bar_visible(false)
	dialogue_box.visible = true
	var opts := Game.dialogue_options(talking_to)
	var per_page := 4
	var pages: int = maxi(1, ceili(float(opts.size()) / per_page)) if opts.size() > 5 else 1
	_page = _page % pages
	var shown: Array = opts if pages == 1 else opts.slice(_page * per_page, _page * per_page + per_page)
	if pages > 1:
		shown.append({"id": "__more", "text": "(more...)"})
	for o in shown:
		var l := _label(Color("b9a6d0"))
		l.text = o["text"]
		l.mouse_filter = Control.MOUSE_FILTER_STOP
		l.custom_minimum_size = Vector2(W - 12, 9)
		l.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
		l.mouse_entered.connect(func(): l.add_theme_color_override("font_color", UI_HOT))
		l.mouse_exited.connect(func(): l.add_theme_color_override("font_color", Color("b9a6d0")))
		var oid: String = o["id"]
		l.gui_input.connect(func(e): if e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT: _choose(oid))
		dialogue_box.add_child(l)


func _choose(option_id: String) -> void:
	if mode != Mode.DIALOGUE:
		return
	if option_id == "__more":
		_page += 1
		_show_options()
		return
	_page = 0
	dialogue_box.visible = false
	var close := await _run_events(Game.choose(talking_to, option_id))
	if Game.flags.get("game_over", false):
		return
	if close:
		talking_to = ""
		mode = Mode.PLAY
		_set_bar_visible(true)
		_update_sentence()
	else:
		_show_options()


func _set_bar_visible(on: bool) -> void:
	for v in verb_labels:
		verb_labels[v].visible = on
	for s in slots:
		s.visible = on


# ================================================================ rooms

func change_room(id: String, from_room := "", with_fade := true) -> void:
	var prev := mode
	mode = Mode.BUSY
	if with_fade:
		var tw := create_tween()
		tw.tween_property(fade, "color:a", 1.0, 0.25)
		await tw.finished
	if room:
		room.queue_free()
	var scene: PackedScene = load("res://scenes/rooms/%s.tscn" % id)
	room = scene.instantiate()
	room_holder.add_child(room)
	Game.current_room = id
	player.room = room
	var m := room.entry_for(from_room)
	var left: bool = m != null and str(m.get_meta("face", "right")) == "left"
	player.place(m.position if m else Vector2(W / 2.0, 126), left)
	_hover_id = ""
	if with_fade:
		var tw2 := create_tween()
		tw2.tween_property(fade, "color:a", 0.0, 0.3)
		await tw2.finished
	mode = Mode.PLAY if prev != Mode.DIALOGUE else prev
	_update_sentence()


func end_game() -> void:
	mode = Mode.ENDING
	speech.visible = false
	var tw := create_tween()
	tw.tween_property(fade, "color:a", 1.0, 1.2)
	await tw.finished
	get_tree().change_scene_to_file("res://scenes/ending.tscn")

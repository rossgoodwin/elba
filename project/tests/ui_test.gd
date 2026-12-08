extends Node
## Drives the real playing screen (walking, verbs, exits, dialogue) end to end.
## godot --headless --path . res://tests/ui_test.tscn

var m: Node
var fails := 0

func ok(c: bool, msg: String) -> void:
	if not c:
		fails += 1
		printerr("FAIL: ", msg)

func idle() -> void:
	# wait until the screen is ready for input again
	for i in 3000:
		await get_tree().process_frame
		if m.mode == m.Mode.BUSY:
			m._skip = true
		elif not m.player.walking and m.mode != m.Mode.BUSY:
			break
	await get_tree().process_frame

func click(verb: String, id: String, item := "") -> void:
	m._set_verb(verb)
	if item != "":
		m.held_item = item
	m._click_thing(id)
	await idle()
	await get_tree().create_timer(0.05).timeout
	await idle()

func pick(opt: String) -> void:
	ok(m.mode == m.Mode.DIALOGUE, "in dialogue before " + opt)
	m._choose(opt)
	await idle()
	await get_tree().create_timer(0.05).timeout
	await idle()

func go(exit_id: String, room: String) -> void:
	await click("walk", exit_id)
	await get_tree().create_timer(0.8).timeout
	await idle()
	ok(Game.current_room == room, "now in " + room + " (in " + Game.current_room + ")")

func _ready() -> void:
	Game.reset()
	m = load("res://scenes/main.tscn").instantiate()
	get_tree().root.add_child.call_deferred(m)
	await get_tree().process_frame
	get_tree().current_scene = m
	await get_tree().create_timer(1.0).timeout
	await idle()
	await click("take", "letter")
	ok(Game.is_held("letter"), "took letter by clicking")
	await click("look", "map")
	await go("study_door", "garden")
	await click("take", "spade")
	await click("use", "orange_tree", "spade")
	ok(Game.is_held("key"), "dug key")
	await go("villa_door", "study")
	await click("open", "strongbox")
	ok(Game.is_held("gold"), "opened box")
	await go("study_door", "garden")
	await go("garden_gate", "town")
	await click("take", "wine")
	await click("walk", "campbell")
	await pick("wife"); await pick("florence"); await pick("garden"); await pick("go")
	ok(Game.flags.get("campbell_gone", false) and m.mode == m.Mode.PLAY, "Campbell left, back to play")
	await go("fort_stairs", "fort")
	await click("give", "sentry", "wine")
	await click("take", "spyglass")
	await click("use", "sea_fort", "spyglass")
	ok(Game.flags.get("horizon_clear", false), "horizon clear")
	await go("fort_stairs_down", "town")
	await go("porta", "harbor")
	await click("walk", "boatswain")
	await pick("pay")
	await pick("sail")
	await get_tree().create_timer(2.0).timeout
	ok(Game.flags.get("game_over", false), "game over")
	await get_tree().create_timer(0.5).timeout
	ok(get_tree().current_scene != null and get_tree().current_scene.name == "Ending", "ending scene loaded")
	print("UI RESULT: ", "PASS" if fails == 0 else "%d FAILURES" % fails)
	get_tree().quit()

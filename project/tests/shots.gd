extends Node
## Saves screenshots of every room (and a few story states) to user://shots/.

func snap(name: String) -> void:
	await get_tree().process_frame
	await get_tree().process_frame
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	DirAccess.make_dir_recursive_absolute("user://shots")
	img.save_png("user://shots/%s.png" % name)
	print("shot ", name, " ", img.get_size())


func _ready() -> void:
	var t: Node = load("res://scenes/title.tscn").instantiate()
	add_child(t)
	await get_tree().create_timer(0.5).timeout
	await snap("00_title")
	t.queue_free()
	Game.reset()
	var m: Node = load("res://scenes/main.tscn").instantiate()
	add_child(m)
	await get_tree().create_timer(1.2).timeout
	await snap("01_study")
	m.say("napoleon", "France. From here she looks so small. Everything I love looks small from Elba.")
	await get_tree().create_timer(0.2).timeout
	await snap("02_study_say")
	m._skip = true
	await get_tree().create_timer(0.3).timeout
	for id in ["letter", "bicorne", "beeflag", "spade", "wine"]:
		Game.inventory.append(id)
	Game.flags["dug"] = true
	Game.state_changed.emit()
	for r in ["garden", "town", "fort", "harbor"]:
		await m.change_room(r, "start", false)
		await get_tree().create_timer(0.3).timeout
		await snap("03_" + r)
	await m.change_room("town", "garden", false)
	m.start_dialogue("campbell")
	await get_tree().create_timer(0.3).timeout
	await snap("04_campbell_greet")
	m._skip = true
	await get_tree().create_timer(0.4).timeout
	await snap("05_campbell_options")
	Game.flags["sentry_asleep"] = true
	Game.flags["campbell_gone"] = true
	Game.flags["box_open"] = true
	Game.state_changed.emit()
	m.mode = m.Mode.PLAY
	await m.change_room("fort", "town", false)
	await get_tree().create_timer(1.0).timeout
	await snap("06_fort_after")
	await m.change_room("study", "garden", false)
	await get_tree().create_timer(1.0).timeout
	await snap("07_study_after")
	m.queue_free()
	var e: Node = load("res://scenes/ending.tscn").instantiate()
	add_child(e)
	await get_tree().create_timer(2.6).timeout
	await snap("08_ending")
	get_tree().quit()

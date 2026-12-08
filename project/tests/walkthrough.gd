extends Node
## Plays the whole game through Game's API, then tries every verb on every
## hotspot with and without every item. Run headless:
##   godot --headless --path . res://tests/walkthrough.tscn

var fails := 0


func ok(cond: bool, msg: String) -> void:
	if not cond:
		fails += 1
		printerr("FAIL: ", msg)


func lines(events: Array) -> String:
	var out := []
	for e in events:
		if e["type"] == "say":
			out.append(("" if e["who"] == "napoleon" else e["who"] + ": ") + e["text"])
	return " | ".join(out)


func act(verb: String, target: String, item := "") -> Array:
	var ev := Game.interact(verb, target, item)
	print("> ", verb, " ", target, (" + " + item) if item != "" else "", "\n    ", lines(ev))
	return ev


func say_opt(who: String, id: String) -> Array:
	var ids := Game.dialogue_options(who).map(func(o): return o["id"])
	ok(ids.has(id), "option %s:%s should be available (have %s)" % [who, id, ids])
	var ev := Game.choose(who, id)
	print("> [", who, "] ", id, "\n    ", lines(ev))
	return ev


func has_event(ev: Array, t: String) -> bool:
	return ev.any(func(e): return e["type"] == t)


func _ready() -> void:
	Game.reset()
	# --- study
	act("take", "letter"); act("take", "bicorne"); act("take", "beeflag")
	act("open", "strongbox")
	ok(not Game.is_held("gold"), "box locked without key")
	# --- garden
	act("take", "spade")
	act("use", "orange_tree", "spade")
	ok(Game.is_held("key"), "dug up key")
	# --- study
	act("use", "strongbox", "key")
	ok(Game.is_held("gold") and not Game.is_held("key"), "gold from box")
	# --- town
	act("take", "wine")
	ok(has_event(act("talk", "campbell"), "talk"), "talking opens dialogue")
	print(lines(Game.greet("campbell")))
	ok(Game.dialogue_options("campbell").filter(func(o): return o["id"] == "go").is_empty(), "go hidden early")
	say_opt("campbell", "weather"); say_opt("campbell", "weather")
	say_opt("campbell", "wife")
	say_opt("campbell", "florence")
	ok(Game.dialogue_options("campbell").filter(func(o): return o["id"] == "florence").is_empty(), "florence option gone after use")
	say_opt("campbell", "go")
	ok(not Game.flags.get("campbell_gone", false), "Campbell refuses without the gardening news")
	say_opt("campbell", "garden")
	say_opt("campbell", "flag"); say_opt("campbell", "hat")
	var ev := say_opt("campbell", "go")
	ok(Game.flags.get("campbell_gone", false) and has_event(ev, "end_dialogue"), "Campbell leaves for Florence")
	# --- fort
	act("look", "sea_fort")
	act("use", "sea_fort", "spyglass")
	ok(not Game.flags.get("horizon_clear", false), "no spyglass yet")
	ok(has_event(act("talk", "sentry"), "talk"), "sentry talk")
	say_opt("sentry", "sleep")
	act("give", "sentry", "wine")
	ok(Game.flags.get("sentry_asleep", false) and not Game.is_held("wine"), "sentry asleep")
	act("take", "spyglass"); act("take", "cannonballs"); act("take", "cannonballs")
	act("use", "sea_fort", "spyglass")
	ok(Game.flags.get("horizon_clear", false), "horizon clear")
	# --- harbor
	act("take", "biscuits")
	act("use", "gangplank")
	ok(not Game.flags.get("game_over", false), "crew must be paid first")
	act("give", "boatswain", "gold")
	ok(Game.flags.get("crew_paid", false), "crew paid")
	ok(Game.dialogue_options("boatswain").any(func(o): return o["id"] == "sail"), "sail option unlocked")
	ev = act("use", "gangplank")
	ok(has_event(ev, "end_game") and Game.flags.get("game_over", false), "sails away")
	ok(Game.inventory.size() == 7, "inventory at end: %s" % [Game.inventory])

	# --- every verb, every hotspot, every item: never silent, never unfilled
	var ids: Array = Game.interactions.keys()
	var all_items: Array = Game.items.keys()
	var count := 0
	for st in 2:
		Game.reset()
		if st == 1:
			for k in all_items:
				Game.inventory.append(k)
		for t in ids + (all_items if st == 1 else []):
			for v in Game.VERBS:
				if v == "give":
					continue
				var e := Game.interact(v, t)
				_check(e, v, t, "")
				count += 1
			for it in all_items:
				for v in ["use", "give"]:
					var e := Game.interact(v, t, it)
					_check(e, v, t, it)
					count += 1
	print("sweep: ", count, " combinations")
	print("RESULT: ", "PASS" if fails == 0 else "%d FAILURES" % fails)
	get_tree().quit(1 if fails else 0)


func _check(e: Array, v: String, t: String, it: String) -> void:
	var said := e.filter(func(x): return x["type"] == "say")
	var other := e.filter(func(x): return x["type"] != "say")
	ok(not said.is_empty() or not other.is_empty(), "silent: %s %s %s" % [v, t, it])
	for s in said:
		ok(s["text"].find("{") == -1 and s["text"].strip_edges() != "", "unfilled: %s %s %s -> %s" % [v, t, it, s["text"]])

extends Node
## Game state and the little scripting language behind every interaction.
## Autoloaded as "Game". All writing lives in res://data/*.json.
##
## Action forms (used in interactions.json and dialogue.json):
##   "text"                         a line Napoleon says
##   "@campbell text"               a line another character says
##   [a, b, c]                      run each in turn
##   {"say": A, "do": [cmds]}       say A, then run commands
##   {"if": "cond", "then": A, "else": B}
##   {"cycle": [A, B, C]}           a different one each time, looping
## Conditions: space-separated, all must hold: has:item  flag:name  !has:item  !flag:name
## Commands: add:item  remove:item  set:flag  unset:flag  goto:room  talk:character
##           end_dialogue  end_game

signal state_changed

const VERBS := ["look", "take", "use", "open", "talk", "give"]

var flags := {}
var inventory: Array[String] = []
var counters := {}
var current_room := "study"

var items := {}
var interactions := {}
var dialogues := {}
var fallbacks := {}


func _ready() -> void:
	items = _load_json("res://data/items.json")
	interactions = _load_json("res://data/interactions.json")
	dialogues = _load_json("res://data/dialogue.json")
	fallbacks = _load_json("res://data/fallbacks.json")


func reset() -> void:
	flags.clear()
	inventory.clear()
	counters.clear()
	current_room = "study"
	state_changed.emit()


func _load_json(path: String) -> Dictionary:
	var f := FileAccess.open(path, FileAccess.READ)
	if f == null:
		push_error("Missing data file: " + path)
		return {}
	var parsed = JSON.parse_string(f.get_as_text())
	if parsed == null:
		push_error("Bad JSON in " + path)
		return {}
	return parsed


# ---------------------------------------------------------------- names

func display_name(id: String) -> String:
	if items.has(id) and is_held(id):
		return items[id].get("name", id)
	if interactions.has(id):
		return interactions[id].get("name", id)
	if items.has(id):
		return items[id].get("name", id)
	return id


func with_article(id: String) -> String:
	var entry: Dictionary = {}
	if interactions.has(id) and not is_held(id):
		entry = interactions[id]
	elif items.has(id):
		entry = items[id]
	var art: String = entry.get("article", "the")
	var n := display_name(id)
	return n if art == "" else art + " " + n


func is_held(id: String) -> bool:
	return inventory.has(id)


# ---------------------------------------------------------------- conditions

func check(cond: String) -> bool:
	for tok in cond.split(" ", false):
		var neg := tok.begins_with("!")
		if neg:
			tok = tok.substr(1)
		var kind := tok.get_slice(":", 0)
		var arg := tok.get_slice(":", 1)
		var v := false
		match kind:
			"has": v = inventory.has(arg)
			"flag": v = bool(flags.get(arg, false))
			_: push_warning("Unknown condition: " + tok)
		if v == neg:
			return false
	return true


# ---------------------------------------------------------------- actions

## Runs an action and returns a list of events for the UI to play:
## {type:"say", who, text} {type:"goto", room} {type:"talk", who}
## {type:"end_dialogue"} {type:"end_game"}
func run(action, ctx := {}, key := "") -> Array:
	var out: Array = []
	_run(action, ctx, key, out)
	return out


func _run(action, ctx: Dictionary, key: String, out: Array) -> void:
	if action == null:
		return
	if action is String:
		out.append(_say_event(action, ctx))
	elif action is Array:
		for a in action:
			_run(a, ctx, key, out)
	elif action is Dictionary:
		if action.has("if"):
			if check(action["if"]):
				_run(action.get("then"), ctx, key + "/t", out)
			else:
				_run(action.get("else"), ctx, key + "/e", out)
			return
		if action.has("cycle"):
			var list: Array = action["cycle"]
			var n: int = counters.get(key, 0)
			counters[key] = n + 1
			_run(list[n % list.size()], ctx, key + "/c", out)
			return
		if action.has("say"):
			_run(action["say"], ctx, key, out)
		for cmd in action.get("do", []):
			_command(cmd, out)


func _command(cmd: String, out: Array) -> void:
	var op := cmd.get_slice(":", 0)
	var arg := cmd.get_slice(":", 1)
	match op:
		"add":
			if not inventory.has(arg):
				inventory.append(arg)
		"remove":
			inventory.erase(arg)
		"set":
			flags[arg] = true
		"unset":
			flags.erase(arg)
		"goto":
			out.append({"type": "goto", "room": arg})
		"talk":
			out.append({"type": "talk", "who": arg})
		"end_dialogue":
			out.append({"type": "end_dialogue"})
		"end_game":
			flags["game_over"] = true
			out.append({"type": "end_game"})
		_:
			push_warning("Unknown command: " + cmd)
	state_changed.emit()


func _say_event(line: String, ctx: Dictionary) -> Dictionary:
	var who := "napoleon"
	var text := line
	if line.begins_with("@"):
		var sp := line.find(" ")
		who = line.substr(1, sp - 1)
		text = line.substr(sp + 1)
	for k in ctx:
		text = text.replace("{" + k + "}", ctx[k])
		text = text.replace("{" + _cap(k) + "}", _cap(ctx[k]))
	return {"type": "say", "who": who, "text": text}


static func _cap(s: String) -> String:
	return s if s.is_empty() else s[0].to_upper() + s.substr(1)


# ---------------------------------------------------------------- verbs

## The heart of the game: what happens when the player does verb (with item) to target.
func interact(verb: String, target: String, item := "") -> Array:
	var ctx := {"the_target": with_article(target), "target": display_name(target)}
	if item != "":
		ctx["the_item"] = with_article(item)
		ctx["item"] = display_name(item)
	var entry: Dictionary = {}
	if is_held(target):
		entry = items.get(target, {})
	else:
		entry = interactions.get(target, {})
	var k := target + ":" + verb + ":" + item

	if item != "":
		if not is_held(item):
			return run("I do not have " + with_article(item) + ".", ctx, k)
		if item == target:
			return run(_pool("same_item", k), ctx, k)
		var prefix := "give:" if verb == "give" else "use:"
		if entry.has(prefix + item):
			return run(entry[prefix + item], ctx, k)
		if entry.has(prefix + "*"):
			return run(entry[prefix + "*"], ctx, k)
		# an item used on a held item might be written the other way round
		if is_held(target) and items.get(item, {}).has("use:" + target):
			return run(items[item]["use:" + target], ctx, k)
		var pool := "give_item" if verb == "give" else "use_item"
		if verb != "give" and fallbacks.has("item:" + item) and _coin(k):
			pool = "item:" + item
		elif verb == "give" and not _is_character(target) and fallbacks.has("item:" + item):
			pool = "item:" + item
		return run(_pool(pool, k), ctx, k)

	if verb == "take" and is_held(target):
		return run(_pool("take_held", k), ctx, k)
	if entry.has(verb):
		return run(entry[verb], ctx, k)
	if verb == "look" and is_held(target):
		return run(items[target].get("look", "My " + display_name(target) + "."), ctx, k)
	return run(_pool(verb, k), ctx, k)


func _is_character(id: String) -> bool:
	return dialogues.has(id)


func _coin(k: String) -> bool:
	var n: int = counters.get(k + "#coin", 0)
	counters[k + "#coin"] = n + 1
	return n % 2 == 0


## A line from a fallback pool, rotating so the same joke doesn't repeat back to back.
func _pool(name: String, k: String) -> String:
	var list: Array = fallbacks.get(name, ["Hm."])
	var n: int = counters.get("pool:" + name, abs(k.hash()) % list.size())
	counters["pool:" + name] = n + 1
	return list[n % list.size()]


# ---------------------------------------------------------------- dialogue

func greet(who: String) -> Array:
	return run(dialogues[who].get("greet"), {}, who + ":greet")


func dialogue_options(who: String) -> Array:
	var out: Array = []
	for o in dialogues[who]["options"]:
		if check(o.get("if", "")):
			out.append(o)
	return out


func choose(who: String, option_id: String) -> Array:
	for o in dialogues[who]["options"]:
		if o["id"] == option_id:
			var events: Array = [{"type": "say", "who": "napoleon", "text": o["text"]}]
			events.append_array(run(o.get("then"), {}, who + ":" + option_id))
			return events
	return []

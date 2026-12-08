# Exit from Elba

A point-and-click adventure for Godot 4.7. It's February 1815, you are Napoleon, and you need to get off Elba.

## Opening it

1. Install Godot 4.7 (the standard edition, not .NET) from godotengine.org.
2. Open Godot, click **Import**, and pick `project.godot` in this folder.
3. Press **F5** (or the play arrow) to play. The first time you open it, Godot spends a few seconds importing the art.

## Playing

- Pick a verb at the bottom (Look at, Pick up, Use, Open, Talk to, Give), then click something.
- To use or give an item, click the verb, then the item in your pockets, then the thing you want it used on.
- Left-click with no verb selected does the obvious thing. Right-click always looks.
- Click to skip a line of speech.

## Solution (spoilers)

<details>
<summary>Show</summary>

1. Study: open the strongbox (it's locked) and pick up the letter.
2. Garden: pick up the spade and use it on the orange tree. You'll find the key.
3. Study: use the key on the strongbox to get the gold.
4. Town: pick up the wine. Talk to Campbell, ask about your wife, then about Florence. Tell him you've taken up gardening, then tell him to go to Florence.
5. Fort: give the wine to Fabri, pick up his spyglass and use it on the sea.
6. Harbor: give the gold to Mattei, then use the gangplank.

</details>

## How it's put together

| Where | What |
|---|---|
| `data/interactions.json` | Everything Napoleon says about every object, and what each action does |
| `data/dialogue.json` | Conversations with Campbell, Fabri and Mattei, including options that only show up once you've unlocked them |
| `data/items.json` | The 10 inventory items |
| `data/fallbacks.json` | The jokes for things that make no sense, like using the cannonball on the beehive |
| `scenes/rooms/*.tscn` | The five rooms. Open one in Godot to move hotspots, walk areas and entry points |
| `art/` | Every picture as an SVG. Edit them in Inkscape or any text editor and Godot reimports them |
| `shaders/palette.gdshader` | Gives the 16-bit dithered look. Lower `levels` for a cruder palette |
| `engine/` | The GDScript that runs everything |

The writing uses a small scripting format, documented at the top of `engine/game.gd`. For example:

```json
"use:spade": {"if": "flag:dug",
  "then": "I have dug enough.",
  "else": {"say": "Something clinks.", "do": ["add:key", "set:dug"]}}
```

`tools/` holds the Python script that first drew the SVGs and laid out the rooms. If you run it again, it overwrites `art/` and `scenes/rooms/`, so once you've started editing those by hand, leave it alone.

`tests/` contains a full automatic playthrough, plus a sweep that tries every verb and item on every object and checks the game always says something. Run either test as a scene.

## Credits

Font: Jersey 10 by The Soft Type Project Authors, SIL Open Font License (`fonts/OFL.txt`).

# Exit from Elba

A short point-and-click adventure in the style of the classic 16-bit adventure games.

It's February 1815. Napoleon has spent ten months as Emperor of Elba, a small island off the coast of Italy, and he would like to leave. Colonel Campbell, the British commissioner, keeps a close watch on him, and an English warship sits on the horizon. Explore Portoferraio, pick things up, try them on everything, and talk your way off the island. The game ends when Napoleon sails away.

**[Play it in your browser](https://rossgoodwin.com/7f3c9e2a-41d8-4b6e-a95f-0c2e8d71b4a3/)**

## How to play

- Pick a verb from the bar at the bottom (Look at, Pick up, Use, Open, Talk to, Give), then click something in the scene.
- To use or give an item, click the verb, then the item in your inventory, then the person or thing it's for.
- Left-click with no verb selected walks, looks, or talks, whichever makes sense. Right-click always looks.
- Click to skip a line of dialogue.
- Napoleon has something to say about almost anything, including combinations that make no sense.

The game has five locations, ten items and a few people to talk to. A playthrough should take about half an hour.

## Running it in Godot

The full project is in [`project/`](project/) and opens in [Godot 4.7](https://godotengine.org) (the standard edition). In Godot, click **Import**, choose `project/project.godot`, then press **F5**. All the writing lives in plain JSON files, and all the art is in SVG files, so both are easy to change. [`project/README.md`](project/README.md) explains how the project is organized. That README also has a walkthrough, hidden behind a spoiler fold.

## What's in this repo

| Path | Contents |
|---|---|
| `index.html`, `index.*` | The web build that GitHub Pages serves (Godot's single-threaded web export) |
| `project/` | The Godot project: scenes, scripts, data, SVG art and tests |

## Credits

Built with Godot 4.7, with the code, writing and art made by Claude (Anthropic). The font is Jersey 10 by The Soft Type Project Authors, used under the SIL Open Font License.

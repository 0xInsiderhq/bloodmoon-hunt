# Bloodmoon Hunt

A dark fantasy monster hunt in one browser tab. Three children are gone since the moon turned red. You take the contract. Built with Claude and three.js.

**[Play it in your browser](https://claude.ai/artifact/MhMaUfnbF2wK1YDPD2bmFi)** · desktop and phone · follow the build on X [@0xInsiderf5](https://x.com/0xInsiderf5)

[![Gameplay](media/preview.webp)](https://claude.ai/artifact/MhMaUfnbF2wK1YDPD2bmFi)

Full trailer with sound: [media/trailer.mp4](media/trailer.mp4)

| | | | |
|---|---|---|---|
| ![Talking to Elder Bram](media/01_elder.jpg) | ![Following tracks](media/02_tracks.jpg) | ![A ghoul attacks](media/03_ghoul.jpg) | ![The Crimson Countess](media/04_countess.jpg) |

## What is in it

- A village with people to talk to and choices in the dialogue
- Tracks you only see with hunter's sense
- Sword fights with rolls, a fire sign and a push
- An ambush in the graveyard, a coffin, a book and a boss
- One choice at the end that changes how it finishes

## Controls

| Key | What it does |
|---|---|
| WASD, Ctrl or Shift | walk, run |
| Mouse, left click or J | look, strike |
| Space, C or right click | jump, roll |
| E, R, Q | fire sign, push, hunter's sense |
| F, M | talk, music |

On a phone the same moves are buttons on the screen.

## Run it locally

```bash
python3 -m http.server 8000
# open http://localhost:8000/
```

## Files

- `index.html` the whole game with its models and textures inside, about 15 MB
- `source/src.html` the same page without the packed files, easier to read
- `source/gen_tex.py` draws the stone, wood, ground and moon textures
- `track.mp3` the music

## Make your own

The prompts and scripts behind this kind of game are in [browser-game-kit](https://github.com/0xInsiderhq/browser-game-kit).

## License

Code is MIT, see [LICENSE](LICENSE). Models have their own terms, see [CREDITS.md](CREDITS.md).

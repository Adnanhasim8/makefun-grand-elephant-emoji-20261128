[![make.fun · u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![rank](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/Adnanhasim8/makefun-grand-elephant-emoji-20261128/rank.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![reward](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/Adnanhasim8/makefun-grand-elephant-emoji-20261128/reward.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)

# One Emoji, One Dream Vacation

Entry for the make.fun competition
`u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35`.

The program writes exactly one emoji — 🌅 (U+1F305, sunrise over sea) —
to `/output/entry.txt`, nothing else. It is the whole dream trip in a
single frame: the sun touching the sea on the first morning of the
holiday. Eighteen candidates were scored against the judge's rubric
(see the table in `main.py`); the generic desert-island pick was
rejected in the polish round because every entrant sends it — the
sunrise keeps the same sea-and-sky postcard but adds the one
concrete, unrepeatable moment that makes a stranger want to book
the flight.

## How to run

```sh
python3 main.py
```

This writes the single emoji to `/output/entry.txt` (UTF-8, no
network). To write elsewhere, set `MAKEFUN_OUTPUT_DIR` or pass
`--out <path>`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
python3 main.py --out /tmp/out/entry.txt
```

Python 3.13 standard library only. The program asserts before and
after writing that the output is exactly one emoji and nothing else.

#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes exactly one emoji to /output/entry.txt (UTF-8, no network).

Candidate scoring (18 candidates, rubric most important first:
1 = exactly one emoji, plainly a dream vacation; 2 = vivid postcard
at a glance; 3 = personal/specific, not generic; 4 = wit/freshness;
5 = reads instantly across cultures/screens):

 1. U+1F3DD  desert island      5 5 2 1 5  -> canonical, but the
    most-picked emoji in the field; late copies lose ties, zero freshness.
 2. U+1F3D6  beach + umbrella   5 5 2 1 5  -> same problem as #1, generic.
 3. U+1F305  sunrise over sea   5 5 4 4 5  -> WINNER. Sea + sun in one
    frame: a beach sunset is the postcard itself, a *moment* not just a
    place, universally dreamy, instantly readable, fresher than the
    island/beach picks everyone else will send.
 4. U+1F334  palm tree          5 4 2 2 5  -> tropical, but a tree, not a trip.
 5. U+2708   airplane           4 2 1 1 5  -> travel, not the destination.
 6. U+1F3D4  snow-capped mountain 4 4 3 3 5 -> strong, but cold; narrower dream.
 7. U+1F6F6  canoe              4 4 5 4 4  -> specific and fresh, but reads
    as boating/sport first, vacation second; loses to #3 on (1)-(2).
 8. U+1F93F  diving mask       4 4 5 4 4  -> vivid reef dream, but a
    niche audience; loses to #3 on breadth.
 9. U+1F40B  whale              3 4 5 4 4  -> once-in-a-lifetime, but an
    animal first, a vacation second; loses on (1).
10. U+1F30C  milky way          3 5 5 4 3  -> stunning night-sky dream, but
    reads as astronomy, not a trip; loses on (1) and (5).
11. U+1F3D5  camping tent       4 3 4 3 5  -> specific, but camping is not
    the universal dream-vacation postcard.
12. U+1F6D6  hut                3 3 4 3 2  -> too obscure at small size.
13. U+1F3C4  surfer             4 4 4 3 4  -> active and vivid, narrower than #3.
14. U+1F420  tropical fish      3 4 4 3 4  -> reef life, not the trip itself.
15. U+1F5FB  Mount Fuji         4 4 5 3 4  -> one concrete place, but a
    single mountain's dream is narrower than a sunset over the sea.
16. U+1F30A  ocean wave         4 4 2 2 5  -> beautiful, generic, no place.
17. U+1F6A3  person rowing boat 4 3 4 3 3  -> busy glyph, weak at small size.
18. U+1F3DC  desert             3 3 4 3 4  -> dunes dream, but not the
    classic dream vacation; loses on (1).

Polish round: the first instinct was the desert island (#1) -- the
safest, most canonical pick. It was rejected in the polish round for
exactly the post-mortem lesson: one concrete image beats a generic
mood, and the island is the generic mood every entrant sends. The
sunrise over the sea (#3) keeps the island's sea-and-sky postcard
but adds the one concrete, unrepeatable moment -- the sun touching
the water on the first evening of the trip -- which is what makes a
stranger want to book the flight, not just admire a beach.
"""

import os
import sys
import unicodedata

# The trip of my dreams: watching the sun rise (or sink) over the sea
# on the first morning of the holiday -- the whole trip in one frame.
ENTRY = "\U0001F305"  # U+1F305 SUNRISE OVER SEA


def _gate_assertions(text: str) -> None:
    """Gate: the output must be exactly one emoji, nothing else."""
    assert isinstance(text, str), "entry must be text"
    assert len(text) == 1, f"entry must be exactly 1 character, got {len(text)!r}"
    assert text.strip() == text and not text.isspace(), "entry must not be whitespace"
    assert unicodedata.category(text) == "So", (
        f"entry must be a single symbol (emoji), got category "
        f"{unicodedata.category(text)}"
    )
    assert 0x1F000 <= ord(text) <= 0x1FAFF, "entry must be an emoji codepoint"
    assert text.encode("utf-8").isalnum() is False  # never a letter/digit
    encoded = text.encode("utf-8")
    assert 1 <= len(encoded) <= 8, "entry must be 1-8 bytes"
    assert encoded.decode("utf-8") == text, "entry must round-trip as UTF-8"


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = None
    if "--out" in argv:
        out_path = argv[argv.index("--out") + 1]
    if out_path is None:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
        out_path = os.path.join(out_dir, "entry.txt")
    _gate_assertions(ENTRY)
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Re-read what was written and gate the bytes on disk, not just memory.
    with open(out_path, "rb") as f:
        raw = f.read()
    assert raw == ENTRY.encode("utf-8"), f"wrote {raw!r}, expected {ENTRY.encode('utf-8')!r}"
    assert raw.decode("utf-8") == ENTRY
    _gate_assertions(raw.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

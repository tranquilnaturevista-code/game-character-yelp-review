#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one Yelp-style review line to /output/entry.txt (or
$OUTPUT_DIR/entry.txt for local testing). Deterministic.

The crowded lanes in this field are the brief's own examples -
respawn deaths, AFK abandonment, loot hoarding, skipped cutscenes,
rage quits - so the entry takes a fresher habit and a voice no
protagonist could give: the mount. The player whistles, the horse
gallops across the kingdom, gets ridden off a cliff to save forty
seconds, and is whistled for again as if nothing happened. Two
frosty stars open the verdict, the whistle-gallop-cliff-whistle
rhythm is the whole complaint in one breath, and the closing line
renames the horse as what the player actually treats it as: fast
travel with legs.

Rivals considered and dropped:
- The Chosen One mobbed by a village chicken's extended family
  ("Curiosity: his. Funeral: mine.") - tight, but the voice could
  belong to any hero.
- Three hours sculpting cheekbones in character creation, then
  eighty hours sealed in a bucket helmet - a good split rating,
  but character-creation jokes are a well-trodden lane.
- Force-fed 63 cheese wheels mid-dragon-fight - specific and
  funny, yet cheese-wheel healing is a stock gaming gag.
- A knight who somersaults to breakfast and dodge-rolls through
  doorways - recognisable, but roll-spam lines crowd the field.
- Two days of a three-day prophecy spent fishing for one golden
  carp - clean structure, softer punchline than the horse.

The program validates the line against the gate before writing:
UTF-8 text, 1-199 characters, a single line, not only whitespace,
and free of control, invisible-format, and line-separator
characters that could smuggle a second line past the check.
"""

import os
import sys
import unicodedata

ENTRY = (
    "★★☆☆☆ He whistles, I gallop across the kingdom, he rides "
    "me off a cliff to save forty seconds, then whistles again. "
    "I'm not his horse; I'm fast travel with legs."
)

GATE_MIN = 1
GATE_MAX = 199


def gate_problems(text):
    """Return a list of gate failures for text ([] means it passes)."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if "  " in text:
        problems.append("entry must not contain double spaces")
    # Reject more than ASCII controls: Unicode line/paragraph
    # separators (U+2028/U+2029/U+0085) would break the one-line
    # promise without containing "\n", and format characters
    # (zero-width spaces, bidi overrides, a stray BOM) would be
    # invisible in the review while still counting toward the
    # gate. Lone surrogates cannot be encoded as UTF-8 at all,
    # so catch them here instead of crashing at write time.
    for ch in text:
        category = unicodedata.category(ch)
        if category in ("Cc", "Cf", "Zl", "Zp") or ch == "\ufeff":
            problems.append(
                "entry contains control or invisible characters"
            )
            break
        if 0xD800 <= ord(ch) <= 0xDFFF:
            problems.append("entry contains unpaired surrogates")
            break
    # A Yelp review needs its star rating up front: exactly five
    # star glyphs (filled or empty), then a space, with at least
    # one filled star so the verdict reads at a glance.
    stars = text[:5]
    if len(stars) != 5 or any(ch not in "★☆" for ch in stars):
        problems.append("entry must open with a five-star rating")
    elif text[5:6] != " ":
        problems.append("star rating must be followed by a space")
    elif stars.count("★") == 0:
        problems.append("star rating must fill at least one star")
    return problems


def main():
    problems = gate_problems(ENTRY)
    if problems:
        for problem in problems:
            print("gate failure: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    # Byte-exact read-back so a stray BOM or trailing newline
    # cannot hide behind text-mode translation.
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != ENTRY.encode("utf-8"):
        print("entry on disk differs from the chosen line",
              file=sys.stderr)
        return 1
    try:
        written = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        print("entry on disk is not valid UTF-8", file=sys.stderr)
        return 1
    problems = gate_problems(written)
    if problems:
        for problem in problems:
            print("gate failure on disk: %s" % problem,
                  file=sys.stderr)
        return 1

    print("Wrote entry.txt: %d characters (%d bytes)"
          % (len(written), len(raw)))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())

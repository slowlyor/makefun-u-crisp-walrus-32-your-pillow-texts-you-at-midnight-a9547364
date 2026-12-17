"""Your Pillow Texts You at Midnight.

One short funny line: the 12 a.m. text from the thing you sleep on.
The pillow is not angry, exactly. It is something worse: it kept receipts.
It noticed the drool, the flipping, the punching into shape -- and, worst
of all, the couch cushion. A decorative throw pillow. The betrayal had
fringe on it.

Candidates drafted and weighed for pillow-only voice, a fast twist, and
a clean final beat before the closing period:

  1. "We need to talk: you drooled on me, flipped me for the cold side,
     then called the mattress supportive."
  2. "Stop flipping me for the cold side. Both sides know what you
     did at 11:58."
  3. "You said 'five more minutes' an hour ago. My other side is cold
     and filing for custody of your head."
  4. "You came to bed smelling like the couch's throw pillow. I fluffed
     myself for this."

Candidate 4 won: only a pillow could send it, the jealousy lands in one
breath, and "I fluffed myself for this" is the deadpan last beat -- the
effort, the dignity, the disappointment, all in five words.
"""

import os

# The winning line: a midnight text only your own pillow could send.
LINE = (
    "You came to bed smelling like the couch's throw pillow. "
    "I fluffed myself for this."
)


def validate(line):
    """Check the gate rules locally before writing anything out.

    The sealed gate wants UTF-8 text of 1 to 140 characters, not only
    whitespace; the brief additionally wants one line ending in a
    period. Failing loudly here beats a silent invalid entry there.
    """
    assert isinstance(line, str), "entry must be text"
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, limit is 140"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert line.endswith("."), "entry must end with a period"
    assert "\n" not in line and "\r" not in line, "one short line only"
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def main():
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

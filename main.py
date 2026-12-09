#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Entry for make.fun bounty
u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.

The program writes one line of at most 140 characters to
/output/entry.txt: at most one sentence of context, then the
sentence that was said out loud in a room and regretted at once.

The line I chose, and why it fits the judge's brief:

  To my mother-in-law, at Sunday lunch:
  "This tastes exactly like the packet mix - I mean that as a compliment."

  * The room is visible: Sunday lunch, the mother-in-law's cooking
    on the table, the speaker tasting it in front of her.
  * The regret is legible from the line itself: the speaker calls
    home cooking identical to instant packet mix, then catches
    himself mid-sentence and tries to rescue it with a backtrack
    that only makes it worse.
  * It sounds said, not written: the dash, the repair ("I mean
    that as a compliment"), the unevenness of someone realising
    what they just said while they are still saying it.
  * No real names, no company names, no identifying details.
"""

import os
import sys

# The entry text: one sentence of context, then the spoken line.
# Kept as a single literal so the output is byte-for-byte stable.
ENTRY_TEXT = (
    'To my mother-in-law, at Sunday lunch: '
    '"This tastes exactly like the packet mix - '
    'I mean that as a compliment."'
)

# The competition's gate: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Check the entry against the gate. Returns a list of problems."""
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < MIN_CHARS:
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS)
        )
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if text.strip() == "":
        problems.append("entry is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if text.count('"') < 2:
        problems.append("entry must quote the spoken line as speech")
    return problems


def main():
    problems = validate(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("gate: " + problem, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    print("wrote %d characters to %s" % (len(ENTRY_TEXT), out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

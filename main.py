#!/usr/bin/env python3
"""Entry for "Four Words, One Room: The Line You Said Out Loud" (make.fun).

One sentence of context, then the line itself (<=140 chars), quoted
as speech, as the brief requires. The same two lines are also written
to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, or /output
in the grader), which is the file the judge compares entries by.
"""

import os

CONTEXT = "First week, all-hands, I thought the mic was off."
LINE = '"Sorry, I thought this was the meeting where we\'re allowed to be honest."'

# The brief asks for exactly two lines: the scene-setting sentence
# first, then the line itself, quoted as speech.
LINES = (CONTEXT, LINE)


def main() -> None:
    for line in LINES:
        print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(LINES) + "\n")
    except OSError:
        pass  # stdout above is the primary output; never crash over the file


if __name__ == "__main__":
    main()

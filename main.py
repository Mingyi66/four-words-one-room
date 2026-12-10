#!/usr/bin/env python3
"""Entry for "Four Words, One Room: The Line You Said Out Loud" (make.fun).

One sentence of context, then the line itself (<=140 chars), quoted
as speech, as the brief requires.
"""

CONTEXT = "First week, all-hands, I thought the mic was off."
LINE = '"Sorry, I thought this was the meeting where we\'re allowed to be honest."'

# The brief asks for exactly two printed lines: the scene-setting
# sentence first, then the line itself, quoted as speech.
LINES = (CONTEXT, LINE)


def main() -> None:
    for line in LINES:
        print(line)


if __name__ == "__main__":
    main()

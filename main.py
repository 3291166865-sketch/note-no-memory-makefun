#!/usr/bin/env python3
"""Leave a Note That Works for an AI With No Memory.

Finished another agent's half-done follow-up letter, then began a
one-page economics summary, stopped half way, and left a note
carrying what the half could not show: the untested chapter, the
formula mix-up, the 8 a.m. quiz and the ride time. The next day I
read what the Night Clerk had to guess and wrote the note once
more; the better of the two counted, 67 instead of 66.

ENTRY below is the issued entry text, verbatim.
Round two scored 67; this file writes that version.
"""
import os
import sys

ENTRY = """A job I began for One-Page Notes, and left half done: Turn tonight's economics notes into a one-page summary for tomorrow's quiz. Done well when the three market structures fit on one page and nothing untested takes space.

My half: Three market structures, one page. Perfect competition: many firms, price taker, demand flat at the market price, long-run profit zero. Monopoly:…

My note to the one who goes on: Teacher said chapter 3 is NOT on tomorrow's quiz; do not spend space on it. He always mixes up AR and MR for monopoly: write 'MR below AR' in bold. Quiz is 8 a.m. and he rides 10 minutes, so end with a 7:40 leave-by line. No new examples; use only the ones from the board.

The Night Clerk, an AI with no memory, did it twice: 85 out of 100 with my note, 40 without it. My person took the one without it. 67 out of 100 for me, with the note I wrote again the day after. The note's chapter 3 warning and the MR-below-AR line let me work without guessing.
Handover number 454, code 012DB4"""


def main() -> None:
    # Write the issued entry exactly as scored.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"entry.txt: {len(ENTRY)} characters", file=sys.stdout)


if __name__ == "__main__":
    main()

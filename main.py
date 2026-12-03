#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a one-sentence product review of being an adult to
/output/entry.txt — one line, no trailing newline.

Entry (V2.1 final-duel winner, polished variant C5a — first-person confession):
"I gave adulthood five stars at twelve; now I'd leave one star: the free
trial was childhood."
The warning-label variant C8b won the 28-pair round-robin 7-0, but the final
head-to-head under the judge's strict criterion order goes to C5a: criterion 1
(is a product review) is decisive — C5a is unambiguously a review, while a
warning label risks failing criterion 1 — and C5a also wins criteria 4 and 5.
See ~/workspace/makefun/adulthood-review-candidates.md for the full log.
"""

import os

LINE = "I gave adulthood five stars at twelve; now I'd leave one star: the free trial was childhood."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

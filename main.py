#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — $2 bounty entry.

Writes a DIY Baccarat Rouge 540-style perfume recipe (1-1000 chars)
to /output/entry.txt, including notes, ingredients with amounts,
steps, and safety notes.
No network access, no login, no submission.
"""

import os

ENTRY = "BR540-style home perfume (10 ml): Notes: saffron, jasmine, amberwood, cedar, fir balsam. Mix 6 ml perfumer's alcohol, 2 ml dipropylene glycol, 3 drops saffron accord, 4 drops jasmine absolute, 3 drops amberwood, 2 drops cedarwood, 2 drops fir balsam. Stir, rest 2 weeks in a dark bottle, shake gently daily. Safety: dilute essential oils, never apply undiluted to skin, patch-test first, keep away from light and heat."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

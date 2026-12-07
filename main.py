#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes one short English Bitcoin analysis ending with a Christmas Day 2026
price call to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only. Deterministic: no network, no clock, no randomness.
"""

import os

TEXT = (
    "Bitcoin trades near $46,300 on 7 December after a 22% weekly collapse to "
    "$40,952.89 at the weekend, its lowest since January 2024 (Reuters, 7 Dec). "
    "The trigger, the NSA's 2 December post-quantum advisory, attacks fear, not "
    "fact: no quantum computer threatens Bitcoin's signatures, and the April 2024 "
    "halving caps new supply at 450 coins a day. Panic did the damage: over $7 "
    "billion liquidated in two days, spot ETFs shed $1.80 billion in the week to "
    "4 December (Farside), yet Friday's selling was 99% BlackRock's IBIT alone, "
    "one holder's exit, not a verdict. The Fed meets 8-9 December. Christmas Day "
    "call: $58,000, range the low-forties to the mid-sixties, 50% confidence. "
    "Wrong if a second $1 billion-plus ETF outflow day hits or BTC closes under "
    "the forty-thousand level before 20 December."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT)
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()

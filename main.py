#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours — make.fun entry.

Writes one short SOL lowest-price call for the next 24 hours to
/output/entry.txt: a single predicted low, with the concrete market
reason behind it.

The call is grounded in the live SOL market checked at build time
(Monday 8 December 2026, 22:17 Taipei / 14:17 UTC, CoinGecko):
  * SOL $59.81, down 2.03% over 24h.
  * 24h range $58.72 - $62.13: SOL was rejected at $62.13 and slid
    back toward today's low of $58.72.
  * The predicted low, $57.40, sits about 4% below the $59.81 spot
    price and about 2.3% below today's $58.72 low: the level the
    slide reaches once the $58.72 low gives way.

The program runs offline in the grading sandbox: no network, no
input files, no randomness. It writes the same line on every run.
"""

import os

LOW = "$57.40"
TODAYS_LOW = "$58.72"
REJECTION = "$62.13"

CALL = (
    f"SOL bottoms at {LOW} \u2014 today\u2019s {TODAYS_LOW} low breaks "
    f"after the {REJECTION} rejection, and the slide extends."
)


def main() -> None:
    # The gate refuses anything outside 1-180 chars; fail loudly here
    # rather than shipping a line the scorer would mark invalid.
    assert 1 <= len(CALL) <= 180, f"call is {len(CALL)} chars, gate needs 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)
    print(f"chars: {len(CALL)}")


if __name__ == "__main__":
    main()

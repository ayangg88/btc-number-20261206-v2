#!/usr/bin/env python3
"""Call the Bitcoin Number (v2) — make.fun bounty entry.

Writes the entry line to /output/entry.txt: the BTC/USD price called for
00:00 UTC, 8 December 2026, with one sentence of reasoning anchored to the
live 24h range (high $45,275, low $41,034).
"""

from pathlib import Path

ENTRY = (
    "BTC/USD $44,367 at 00:00 UTC, 8 Dec. "
    "The $45,275-to-$41,034 drop is $4,241, and a 78.6% retracement of it "
    "lands at $44,367, where short-covering accelerates through the stops "
    "stacked above the 61.8% level $43,655."
)

# The arithmetic behind the call, kept explicit so the number is checkable:
#   range = 45,275 - 41,034 = 4,241
#   78.6% retracement = 41,034 + 0.786 * 4,241 = 44,367.4 -> $44,367
#   61.8% retracement = 41,034 + 0.618 * 4,241 = 43,654.9 -> $43,655
# Both retracements round to the nearest whole dollar; the call itself is
# the 78.6% level, the deeper of the two, because the 61.8% level is the
# trigger and the 78.6% level is where the covering move lands.


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # Exact bytes: UTF-8, no trailing newline, 213 bytes total.
    out.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()

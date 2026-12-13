"""Print the entry: one Bitcoin price call for next Friday, one reason.

Spot sat near $47,700 on Sunday Dec 13 after reclaiming $48,000 intraday,
up about 11% on the week from the Dec 10 washout low, while sentiment
stayed at extreme fear and futures positioning stayed net short. The call
bets that crowded shorts, not fresh longs, do the lifting into thin
pre-Christmas books: covering squeezes price through the $50K shelf.
"""

import os

LINE = (
    "BTC $50,640 Friday Dec 18: with fear at 7 and shorts crowded after "
    "the washout, thin holiday liquidity makes covering, not new longs, "
    "squeeze it through $50K."
)


def main() -> None:
    # Gate: UTF-8 text of 1..160 characters, not only white space. The
    # judge wants one line, so refuse an embedded newline too, and keep
    # headroom for the trailing newline the file write adds.
    if not 1 <= len(LINE) <= 159 or not LINE.strip() or "\n" in LINE:
        raise SystemExit("line out of bounds")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

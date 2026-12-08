#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two-sentence BTC price call for tomorrow (9 December 2026)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Python standard library only; no network access. The call is fixed at
build time: it is a genuine, committed view — direction, one key catalyst
and an exact invalidation level — not a generated or hedged recap.

Use --print to inspect the call on stdout without writing a file.
"""

import argparse
import os
import sys

# The call: direction (up toward $48,000), one catalyst (the Fed meeting
# opening Dec 9, with traders front-running a dovish signal), and an exact
# invalidation level (a daily close below $45,500, the Dec 5 open).
ENTRY_TEXT = (
    "BTC pushes toward $48,000 tomorrow, as traders front-run a dovish "
    "signal from the Fed meeting that opens Dec 9 and rotate back into "
    "risk after the weekend's dip-and-recovery to $46,400. "
    "The call is dead on a daily close below $45,500."
)

MIN_CHARS = 1
MAX_CHARS = 400


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the BTC price call for tomorrow to entry.txt."
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="print the entry text to stdout instead of writing a file",
    )
    args = parser.parse_args(argv)

    text = ENTRY_TEXT.strip()

    # Built-in gate check: 1-400 characters, not only white space.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"gate failed: entry is {len(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text:
        print("gate failed: entry is blank", file=sys.stderr)
        return 1

    if args.print:
        print(text)
        return 0

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

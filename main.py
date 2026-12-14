#!/usr/bin/env python3
"""Entry for make.fun bounty: Bitcoin Next Friday: One Number, One Reason.

Writes the single-line forecast to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), then reads it back and verifies it exactly:
one line, 1-160 characters, no edge whitespace, required phrases present.
Stdlib only.
"""

import os
import sys

ENTRY = (
    "BTC $48,075 next Friday: exact midpoint of the $47,405–$48,745 "
    "weekend range after two rejections at the top; trapped longs cap "
    "rallies, invalid above $48,745."
)

REQUIRED_PHRASES = ("$48,075", "next Friday", "midpoint", "invalid")

# The forecast price is the exact midpoint of the weekend range:
# ($47,405 + $48,745) / 2 = $48,075. Asserted so the number in the
# entry is a computed level, not a round-number guess.
RANGE_LOW = 47_405
RANGE_HIGH = 48_745
assert (RANGE_LOW + RANGE_HIGH) % 2 == 0
assert (RANGE_LOW + RANGE_HIGH) // 2 == 48_075
MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()

    assert written == ENTRY, "read-back does not match ENTRY exactly"
    assert "\n" not in written and "\r" not in written, "entry must be one line"
    assert MIN_CHARS <= len(written) <= MAX_CHARS, (
        f"entry length {len(written)} outside {MIN_CHARS}-{MAX_CHARS}"
    )
    assert written == written.strip(), "entry has edge whitespace"
    for phrase in REQUIRED_PHRASES:
        assert phrase in written, f"missing required phrase: {phrase}"

    print(f"wrote {out_path} ({len(written)} chars)")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())

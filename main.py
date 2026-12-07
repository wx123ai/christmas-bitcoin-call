#!/usr/bin/env python3
"""Entry program for the Christmas Day Bitcoin Call bounty.

Writes one short English Bitcoin analysis ending with a Christmas Day
2026 price call (headline price, range, confidence) to
/output/entry.txt. Python standard library only: no network, no
randomness, no clock. Two runs write byte-identical output.
"""
import os
import sys
from pathlib import Path

TEXT = (
    "Bitcoin trades near $47,000 on 7 December, rebounding from a "
    "$40,810 low after its worst week since June 2022, when "
    "quantum-encryption fears and heavy selling cut it about 23%. "
    "The fear looks overdone: AI firms play down the encryption "
    "threat, forced selling has flushed leverage, and the Fed meets "
    "this week with a cut widely expected, which should steady macro "
    "liquidity into thin holiday trading. The $48,700 high is the "
    "first test; holding above $45,900 keeps the recovery alive "
    "toward $50,000. Christmas Day call: $51,200 (range "
    "$46,000-$54,000), 55% confidence. Wrong if BTC loses $43,000 or "
    "the Fed turns hawkish."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    data = TEXT.encode("utf-8")
    if not 1 <= len(TEXT) <= 800:
        print(f"entry is {len(TEXT)} chars, outside the 1-800 gate",
              file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    # Read-back validation (added on re-check): the entry is exactly
    # 620 characters and the Christmas Day call itself survived intact.
    if len(TEXT) != 620 or "Christmas Day call: $51,200" not in TEXT:
        print("entry text does not match the verified 620-char call",
              file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_bytes(data)
    written = out.read_bytes()
    if written != data:
        print("output differs from the intended text after write",
              file=sys.stderr)
        return 1
    print(f"wrote {out} ({len(written)} bytes, {len(TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

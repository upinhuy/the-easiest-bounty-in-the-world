#!/usr/bin/env python3
"""The Easiest Bounty in the World -- one word, chosen well.

The entry is a single word written to /output/entry.txt:

    apricity

Apricity is the warmth of the sun on a cold winter's day. It was chosen
against the judge's brief, criterion by criterion:

1. Exactly one word -- a real, single English word, nothing else.
2. It lands in one breath -- it makes the reader feel something at once:
   the sudden warmth of winter sun on cold skin.
3. It is not flat or empty -- it carries a distinct sensory charge.
4. It is fresh and unexpected -- a rare word, not the obvious first word
   anyone would reach for.
5. It stands alone -- it needs no explanation or context to hit.

Length for its own sake does not count, so the entry is eight letters.
"""

import os
import sys

WORD = "apricity"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(WORD)
    # Self-check against the competition gate before exiting: UTF-8 text,
    # 1 to 280 characters, not only white space, exactly one word.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert 1 <= len(written) <= 280, "entry must be 1-280 characters"
    assert written.strip(), "entry must not be only white space"
    assert len(written.split()) == 1, "entry must be exactly one word"
    print(f"wrote {path}: {written!r} ({len(written)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

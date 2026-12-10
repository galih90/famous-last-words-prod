#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun one-liner entry.

Prints one line to stdout and writes the exact same bytes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The gate: the entry must be exactly one line of 70–140 characters — a
single "famous last words" quote, no more, no less. This line fits at
117 characters because it is one self-contained sentence that names the
exact moment of overconfidence right before a production incident: a
Friday-afternoon deploy, pushed straight to prod, defended only by
"it worked on my machine". The reader already knows how the story ends,
which is what makes the line the famous last words of the title.

Deterministic: stdlib only, no network, no randomness, no clock.
"""

import os
import sys

LINE = (
    "I just pushed straight to prod on Friday at 4:59 PM \u2014 "
    "the tests passed on my laptop, so what could possibly go wrong?"
)


def main() -> None:
    data = (LINE + "\n").encode("utf-8")
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()

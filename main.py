#!/usr/bin/env python3
"""One-Line Language Roast: writes the roast line to /output/entry.txt.

The line (82 chars, one sentence, R's `<-` vs `=` assignment quirk):
    In R, <- assigns, = also assigns, and picking the wrong one is a personality test.

Pure stdlib, deterministic: the same bytes on every run.
"""

import os

ROAST = "In R, <- assigns, = also assigns, and picking the wrong one is a personality test."

MAX_CHARS = 160


def main() -> None:
    line = ROAST
    assert 1 <= len(line) <= MAX_CHARS, f"line must be 1-{MAX_CHARS} chars, got {len(line)}"
    assert "\n" not in line, "roast must be a single line"
    assert line.strip() == line, "no leading/trailing whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    # Round-trip guard: what the grader reads back must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == line, "round-trip mismatch in entry.txt"


if __name__ == "__main__":
    main()

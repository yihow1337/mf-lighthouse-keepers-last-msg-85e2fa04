#!/usr/bin/env python3
"""Write the lighthouse keeper's last message to the output directory.

The message itself lives beside this file in entry.txt, so it can be read and
edited as prose instead of as a string literal. This program moves those exact
bytes to $MAKEFUN_OUTPUT_DIR (or /output) as entry.txt: it reads and writes in
binary, so no newline translation or locale can touch them and every run on
every platform produces an identical artifact. Nothing here is random,
timestamped, or read from the network.
"""

import os
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.txt"
MAX_CHARS = 500


def main() -> int:
    raw = SOURCE.read_bytes()

    # The gate: valid UTF-8, 1 to 500 Unicode code points, not only whitespace.
    text = raw.decode("utf-8")
    if not text.strip() or not 1 <= len(text) <= MAX_CHARS:
        print(f"entry.txt fails the gate: {len(text)} chars", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(raw)

    print(f"wrote {target} ({len(text)} chars, {len(raw)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

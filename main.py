#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes a single formal resignation line (at most 25 words, well under the
200-character gate) to entry.txt in the output directory. The output
directory comes from MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os
from pathlib import Path

# The resignation itself. The joke stacks three grievances every cat
# owner recognises -- the visible bottom of a supposedly full bowl,
# the ignored 6 a.m. wake-up call, and being summoned with "pspsps"
# as if that were a performance review -- then lands the sting:
# the neighbour has made a better offer, in tuna.
LINE = (
    'Dear Human, I resign effective today: nine years of visible '
    'bowl-bottoms, ignored 6 a.m. reminders, and performance reviews '
    'called "pspsps"; the neighbour offers tuna.'
)


def output_dir() -> Path:
    """Return where entry.txt belongs, creating it if needed."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def main() -> None:
    # Guard the gate locally: one line, at most 25 words, 1-200 chars.
    assert "\n" not in LINE
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert 1 <= len(LINE) <= 200, len(LINE)

    target = output_dir() / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")

    # Read it back and verify exactly what the scorer will see: the
    # same single line, UTF-8, inside the 1-200 character gate.
    written = target.read_text(encoding="utf-8")
    assert written == LINE + "\n", repr(written)
    assert 1 <= len(written.strip()) <= 200
    print(f"Wrote {len(LINE.split())} words ({len(LINE)} chars) to {target}")


if __name__ == "__main__":
    main()

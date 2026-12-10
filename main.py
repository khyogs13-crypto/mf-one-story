"""One Line, One Whole Story.

Writes a single line holding a complete tiny story to entry.txt:
a character (Mara), a change (two cups become one), and an ending
that lands (she finally drinks hers while it is still hot).

Usage:
    python3 main.py

The output directory defaults to /output (the grader's sandbox) and
can be overridden with MAKEFUN_OUTPUT_DIR for local runs.
"""

import os
from pathlib import Path

STORY = (
    "For forty years, Mara set two cups on the table each morning; "
    "today she set one, sat down, and for the first time drank hers "
    "while it was still hot."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(STORY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

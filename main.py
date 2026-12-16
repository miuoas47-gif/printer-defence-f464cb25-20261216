#!/usr/bin/env python3
"""Write the office printer's one-line excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I didn't jam — I read the last page, saw you'd thanked the wrong "
    "client, and took the fall to buy you five minutes."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

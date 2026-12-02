"""Name the Final Boss - make.fun micro entry.

Prints the one-line boss name and intro, and writes the same text
to entry.txt inside MAKEFUN_OUTPUT_DIR (or ./output next to this script).
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Final Boss: Monday, 9 AM \u2014 10,000 HP, immune to snooze, "
    "weak against coffee, and its only loot drop is more meetings."
)


def main() -> None:
    print(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir)
    else:
        out_path = Path(__file__).resolve().parent / "output"
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

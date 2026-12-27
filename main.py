"""Write the entry line to /output/entry.txt.

One fixed line, under the 140-character cap.
MAKEFUN_OUTPUT_DIR stands in for /output outside the checker.
"""

import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LINE = "Those dots typed for a minute, so she's either writing a novel about my 2 a.m. instant noodles or deleting 'never mind' in chapters."


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} characters, over the cap")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

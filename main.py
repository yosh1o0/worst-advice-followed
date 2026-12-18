"""Write one line about the worst advice ever followed to entry.txt."""

import os
from pathlib import Path

LINE = (
    "'Just reply-all, everyone should see this' - everyone did, "
    "including HR: famous, unemployed, and out by lunch."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

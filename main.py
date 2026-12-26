"""Write the one-line entry naming Santa's backup reindeer."""

import os
from pathlib import Path

ENTRY = "Solar, Santa's backup reindeer: fully charged in June, flat by Christmas Eve."


def validate(entry: str) -> None:
    """Enforce the competition gate before writing anything."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(entry) >= 2 and entry[0] == entry[-1] and entry[0] in "\"'":
        raise ValueError("entry must not be wrapped in quotes")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

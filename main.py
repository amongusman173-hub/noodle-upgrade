"""Write the noodle upgrade line to a plain-text entry file."""

from __future__ import annotations

import os
from pathlib import Path

LINE = (
    "Stir a spoon of peanut butter into the hot broth with a splash of lime, "
    "soy and chili oil: the fat turns a cheap packet silky and rich, like a "
    "noodle bar bowl in three minutes."
)

DEFAULT_OUTPUT_DIR = "/output"
MAX_LINE_LENGTH = 180


def validate_line(line: str) -> str:
    """Return the line to write, refusing empty or over-long input."""
    text = line.strip()
    if not text:
        raise ValueError("refusing to write an empty line")
    if len(text) > MAX_LINE_LENGTH:
        raise ValueError(
            f"refusing to write a line of {len(text)} characters "
            f"(limit is {MAX_LINE_LENGTH})"
        )
    return text


def output_path() -> Path:
    """Return the entry file path, honouring NOODLE_OUTPUT_DIR when it is set."""
    directory = Path(os.environ.get("NOODLE_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)
    return directory / "entry.txt"


def main() -> None:
    line = validate_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {path}")


if __name__ == "__main__":
    main()

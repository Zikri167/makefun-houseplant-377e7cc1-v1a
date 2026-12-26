#!/usr/bin/env python3
"""Write one houseplant excuse sentence to entry.txt."""

from pathlib import Path

SENTENCE = (
    "You went on vacation leaving the sitter one fridge note — "
    "DO NOT OVERWATER, underlined twice — so they heroically saved me "
    "from drowning while I died of thirst."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 200:
        raise ValueError("Sentence must be between 1 and 200 characters.")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise ValueError("Sentence must be exactly one sentence ending in a period.")
    if "\n" in SENTENCE or "http" in SENTENCE.lower():
        raise ValueError("Sentence must be one clean line without links.")
    output_dir = Path("/output")
    target = output_dir / "entry.txt" if output_dir.is_dir() else Path("entry.txt")
    target.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

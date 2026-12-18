#!/usr/bin/env python3
"""Deterministic one-line status update entry."""

import os

ENTRY = "Day three of a five-minute task: I stopped working on it and now pay it rent."


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert len(text) <= 160, "entry must be at most 160 characters"
    lowered = text.lower()
    assert "day three" in lowered, "entry must mention day three"
    assert "five-minute" in lowered or "five minutes" in lowered, (
        "entry must mention the five-minute task"
    )

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")


if __name__ == "__main__":
    main()

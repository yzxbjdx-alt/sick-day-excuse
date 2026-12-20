"""Sick day excuse entry for make.fun.

The voice is the evidence: a haunted answering machine sparing
the 10 a.m. call is funnier, and more specific, than "I'm ill".
"""

from pathlib import Path

ENTRY = (
    "I woke up sounding like a haunted answering machine, "
    "so I'm sparing the 10 a.m. call."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200
ANCHORS = ("haunted answering machine", "10 a.m. call", "sparing")


def validate(line: str) -> None:
    """Fail loudly if the excuse loses its voice or its call."""
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    missing = [a for a in ANCHORS if a not in line]
    if missing:
        raise ValueError(f"entry lost excuse anchors: {missing}")
    if "sorry" in line.lower():
        raise ValueError("excuse should show the voice, not apologise")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

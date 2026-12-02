#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence - entry 1.

Writes the one-sentence product review of being an adult to
/output/entry.txt. Standard library only.
"""

from pathlib import Path

ENTRY = "Adulthood gets two stars: the free trial ended at eighteen, and now Sunday evening feels like the loading screen for a week I never downloaded."


def verify(path: Path) -> None:
    """Read the entry back and check it against the bounty spec."""
    text = path.read_text(encoding="utf-8")
    assert text == ENTRY, "read-back differs from the entry text"
    assert 1 <= len(text) <= 160, f"char count {len(text)} outside 1-160"
    assert len(text.split()) <= 25, f"word count {len(text.split())} over 25"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip() == text, "entry must not be only whitespace"
    print(f"verified: {len(text)} chars, {len(text.split())} words, 1 line")


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    verify(out)


if __name__ == "__main__":
    main()

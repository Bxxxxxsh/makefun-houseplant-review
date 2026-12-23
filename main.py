"""Your Houseplant Writes Your Performance Review.

The plant has kept notes all year, in the flat corporate vocabulary
of feedback, and the notes are not kind: excellent initiative in
acquiring plants, considerably weaker follow-through in watering
them, and a promotion decision that writes itself.
"""

from pathlib import Path

# The appraisal, section by section, as HR would file it.
STRENGTH = "strong initiative in acquiring plants"
GROWTH_AREA = "weak follow-through in watering them"
DECISION = "promotion to 'person who owns a watering can' is not recommended at this time"

CHARACTER_LIMIT = 400
OUTPUT_PATH = Path("/output/entry.txt")


def build_line() -> str:
    """Assemble the review the way a manager would soften it. Barely."""
    return f"Q4 review: {STRENGTH}, {GROWTH_AREA}; {DECISION}."


def verify_line(line: str) -> str:
    """Refuse anything the bounty would refuse first."""
    assert 0 < len(line) <= CHARACTER_LIMIT, len(line)
    assert "\n" not in line
    assert "http" not in line and "#" not in line
    assert "watering" in line
    return line


def main() -> None:
    """Write the checked line to /output/entry.txt, no trailing newline."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(verify_line(build_line()).encode("utf-8"))


if __name__ == "__main__":
    main()

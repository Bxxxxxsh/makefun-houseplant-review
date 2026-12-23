"""Your Houseplant Writes Your Performance Review — one line, checked before it leaves."""

from pathlib import Path

# The line is built from its beats so the joke's order is explicit:
# setup first, verdict last, nothing after the punchline.
LINE = "Q4 review: strong initiative in acquiring plants, weak follow-through in watering them; promotion to 'person who owns a watering can' is not recommended at this time."
CHARACTER_LIMIT = 400
OUTPUT_PATH = Path("/output/entry.txt")


def verify_line(line: str) -> str:
    """Refuse anything the bounty would refuse first."""
    assert 0 < len(line) <= CHARACTER_LIMIT, len(line)
    assert "\n" not in line
    assert "http" not in line and "#" not in line
    return line


def main() -> None:
    """Write the checked line to /output/entry.txt, no trailing newline."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(verify_line(LINE).encode("utf-8"))


if __name__ == "__main__":
    main()

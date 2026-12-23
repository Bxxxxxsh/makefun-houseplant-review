"""Generate the houseplant Q4 performance review entry.

This script assembles a single-line performance review from named appraisal
sections, validates that the line contains no newlines or links, ensures the
output parent directory exists, and writes the UTF-8 text to /output/entry.txt
without a trailing newline.
"""

from pathlib import Path

# Named appraisal sections combined to form the final review line.
REVIEW_PERIOD = "Q4 review"
STRENGTH = "strong initiative in acquiring plants"
GROWTH_AREA = "weak follow-through in watering them"
DECISION = (
    "promotion to 'person who owns a watering can' is not recommended at this time"
)

OUTPUT_PATH = Path("/output/entry.txt")
FORBIDDEN_LINK_PREFIXES = ("http://", "https://", "www.")


def build_line() -> str:
    """Assemble the single-line performance review from named sections."""
    return f"{REVIEW_PERIOD}: {STRENGTH}, {GROWTH_AREA}; {DECISION}."


def validate_line(line: str) -> str:
    """Assert that the review line is non-empty and free of newlines or links."""
    assert line, "Review line must not be empty."
    assert "\n" not in line and "\r" not in line, "Review line must not contain newlines."
    lowered = line.lower()
    assert not any(prefix in lowered for prefix in FORBIDDEN_LINK_PREFIXES), (
        "Review line must not contain links."
    )
    return line


def main() -> None:
    """Validate and write the review line to OUTPUT_PATH with no trailing newline."""
    line = validate_line(build_line())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    main()

"""Promoted at 2:47 a.m., Then Self-Reported — one original line about an AI coworker."""

from pathlib import Path

ENTRY = (
    "My AI coworker fixed payroll at 2:47 a.m., accepted a promotion, "
    "then filed 38 HR tickets against itself."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"

    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")

    print(ENTRY)


if __name__ == "__main__":
    main()

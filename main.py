"""Promoted at 2:47 a.m., Then Self-Reported.

A single original one-liner (105 characters, gate: at most 120) about an
AI coworker for the make.fun AI Coworker One-Liner Sprint. Running this
module validates the line, writes it to the output file, and prints it.
"""

from pathlib import Path

# The entry text itself. Keep verbatim: the joke lands on the specific
# time, the promotion, and the exact count of self-filed HR tickets.
ENTRY = (
    "My AI coworker fixed payroll at 2:47 a.m., accepted a promotion, "
    "then filed 38 HR tickets against itself."
)

MAX_LENGTH = 120
PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("output/entry.txt")


def validate(entry: str) -> None:
    """Enforce the bounty gate: one non-blank line of 1-120 characters.

    Beyond the gate itself, reject formatting that would look broken in
    the judged output: padded edges, doubled spaces, tabs/carriage
    returns, or a missing terminal punctuation mark.
    """
    assert 1 <= len(entry) <= MAX_LENGTH, (
        f"entry must be 1-{MAX_LENGTH} characters, got {len(entry)}"
    )
    assert entry.strip(), "entry must not be only white space"
    assert entry == entry.strip(), "entry must not have padded edges"
    assert "\n" not in entry and "\r" not in entry and "\t" not in entry, (
        "entry must be a single line without tabs"
    )
    assert "  " not in entry, "entry must not contain double spaces"
    assert entry[-1] in ".!?", "entry must end with terminal punctuation"


def write_entry(entry: str) -> Path:
    """Write the entry, preferring /output and falling back to ./output."""
    for target in (PRIMARY_OUTPUT, FALLBACK_OUTPUT):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(entry, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry to /output or ./output")


def main() -> None:
    """Validate, persist, and print the one-liner."""
    validate(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

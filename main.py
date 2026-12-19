#!/usr/bin/env python3
"""Write the cold-email subject line formula entry to entry.txt.

The entry is one reusable fill-in formula plus one filled example, under
40 words total. It names the recipient, opens on a trigger event (the
reason to write now), states an exact measured leak, and offers one fix
with a timeframe -- every slot refills for another recipient or offer.

Output directory: $MAKEFUN_OUTPUT_DIR if set, else /output, else ./output.
"""

import os
from pathlib import Path

ENTRY = (
    "Formula: [Name], [trigger]: [page] loses [exact %] at [step]; "
    "[fix] in [time]? Example: Mai, Series A week: checkout loses 31% "
    "at payment; cut 3 fields in 2 days?"
)

MAX_CHARS = 280  # machine gate: entry.txt UTF-8, 1-280 characters
MAX_WORDS = 39   # brief: formula + example under 40 words


def output_dir() -> Path:
    """Pick the output directory, preferring the grader-provided path."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir() or os.access("/", os.W_OK):
        return Path("/output")
    return Path("./output")


def main() -> None:
    chars = len(ENTRY)
    byte_count = len(ENTRY.encode("utf-8"))
    words = len(ENTRY.split())

    assert 1 <= chars <= MAX_CHARS, f"entry is {chars} chars, gate is 1-{MAX_CHARS}"
    assert words <= MAX_WORDS, f"entry is {words} words, brief is under 40"
    assert ENTRY.startswith("Formula:") and "Example:" in ENTRY
    # Every reusable slot must survive into the formula half of the entry.
    formula = ENTRY.split("Example:")[0]
    for slot in ("[Name]", "[trigger]", "[page]", "[exact %]", "[step]",
                 "[fix]", "[time]"):
        assert slot in formula, f"missing fill-in slot {slot}"

    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Read back from disk so a truncated or re-encoded write fails loudly.
    assert target.read_text(encoding="utf-8") == ENTRY, "entry.txt mismatch"

    print(ENTRY)
    print(f"words={words} chars={chars} bytes={byte_count}")
    print(f"wrote {target}")


if __name__ == "__main__":
    main()

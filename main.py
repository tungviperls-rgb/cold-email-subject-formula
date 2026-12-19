"""The Cold-Email Subject Line Formula — make.fun entry v5.

One reusable fill-in subject-line formula plus one filled example,
under 40 words and under the 280 character/byte gate. The formula
leads with a complaint quoted from the prospect's own customers,
shows a fix that is already drafted, and prices the ask in
seconds — no invented savings math, peer case study, or trigger
event needed.
"""

import os
from pathlib import Path

ENTRY = (
    'Formula: [Name], [N] [source] said "[complaint]"; '
    "I drafted [fix], [seconds] to check? "
    'Example: Ana, 14 reviewers said "payment is confusing"; '
    "I drafted 3 checkout fixes, 20 seconds to check?"
)


def check(entry: str) -> tuple[int, int, int]:
    """Return (words, characters, bytes) and enforce the entry gates."""
    words = len(entry.split())
    characters = len(entry)
    byte_count = len(entry.encode("utf-8"))
    # Self-cap below the official gates (40 words / 280 chars/bytes) so
    # a future tweak can never drift over the line unnoticed.
    assert words <= 38, f"word self-cap exceeded: {words} > 38"
    assert characters <= 275, f"character self-cap exceeded: {characters} > 275"
    assert byte_count <= 275, f"byte self-cap exceeded: {byte_count} > 275"
    # Structural guard: a fill-in formula AND a filled example must both
    # survive any future edit, with every reusable slot still present.
    for marker in ("Formula:", "Example:", "[Name]", "[N]", "[source]",
                   "[complaint]", "[fix]", "[seconds]"):
        assert marker in entry, f"missing required slot/marker: {marker}"
    # Mechanism parity: the quoted complaint, the already-drafted fix
    # and the seconds-to-check ask are the entry's engine, so each
    # must appear in BOTH the formula and the filled example, exactly
    # as a sender would copy them. The example must also keep its
    # concrete numbers, or the specificity claim collapses.
    for phrase in ('said "', "I drafted", "to check?"):
        assert entry.count(phrase) == 2, (
            f"mechanism phrase must appear in formula and example: {phrase!r}"
        )
    example = entry.split("Example:", 1)[1]
    assert any(char.isdigit() for char in example), (
        "filled example lost its concrete numbers"
    )
    return words, characters, byte_count


def main() -> None:
    words, characters, byte_count = check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"words={words} characters={characters} bytes={byte_count}")


if __name__ == "__main__":
    main()

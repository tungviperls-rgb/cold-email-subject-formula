"""The Cold-Email Subject Line Formula — make.fun entry v4.

One reusable fill-in subject-line formula plus one filled example,
under 40 words and under the 280 character/byte gate. The formula
prices the prospect's own delay per week, offers a dated pilot with
an "or it's free" kill criterion, and asks for a one-character
reply to see the math — no peer case study or broken page needed.
"""

import os
from pathlib import Path

ENTRY = (
    "Formula: [Name] ([Company]), [metric] costs ~[$/wk]; "
    "[N]-day pilot hits [target] or it's free: reply 1 for math? "
    "Example: Sarah (Acme), 14-day invoice lag costs ~$9,200/wk; "
    "14-day pilot hits 6 days or it's free: reply 1 for math?"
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
    for marker in ("Formula:", "Example:", "[Name]", "[Company]",
                   "[metric]", "[$/wk]", "[N]-day", "[target]"):
        assert marker in entry, f"missing required slot/marker: {marker}"
    # Mechanism parity: the guarantee and the one-character reply ask
    # are the entry's engine, so each must appear in BOTH the formula
    # and the filled example, exactly as a sender would copy them.
    for phrase in ("or it's free", "reply 1 for math?"):
        assert entry.count(phrase) == 2, (
            f"mechanism phrase must appear in formula and example: {phrase!r}"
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

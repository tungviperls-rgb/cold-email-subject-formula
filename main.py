"""The Cold-Email Subject Line Formula — make.fun entry v3.

One reusable fill-in subject-line formula plus one filled example,
under 40 words and under the 280 character/byte gate. The formula
mirrors the recipient's own trigger event in a peer company's
quantified result, offers a countable step-by-step playbook, and
closes with a deadline-or-close choice so either reply is easy.
"""

import os
from pathlib import Path

ENTRY = (
    "Formula: [Name]: [peer-company] cut [pain-metric] [exact-%] in [days] "
    "post-[trigger-event]; [N]-step playbook by [date], or close file? "
    "Example: Linh Tran: Globex cut expense-approval delays 63% in 21 days "
    "post-hiring-38-sales-reps; 5-step playbook by Friday, or close file?"
)


def check(entry: str) -> tuple[int, int, int]:
    """Return (words, characters, bytes) and enforce the entry gates."""
    words = len(entry.split())
    characters = len(entry)
    byte_count = len(entry.encode("utf-8"))
    assert words < 40, f"word gate exceeded: {words} >= 40"
    assert characters < 280, f"character gate exceeded: {characters} >= 280"
    assert byte_count < 280, f"byte gate exceeded: {byte_count} >= 280"
    # Structural guard: a fill-in formula AND a filled example must both
    # survive any future edit, with every reusable slot still present.
    for marker in ("Formula:", "Example:", "[Name]", "[peer-company]",
                   "[pain-metric]", "[exact-%]", "[trigger-event]", "[date]"):
        assert marker in entry, f"missing required slot/marker: {marker}"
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

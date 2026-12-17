"""The Cold-Email Subject Line Formula entry.

Writes one reusable fill-in subject-line formula plus one filled
example to entry.txt. Gate: 1-280 UTF-8 characters; the brief also
requires under 40 words total, so this asserts at most 35 words.
"""

import os
import stat

ENTRY = (
    "Formula: [Company]'s [page] loses [exact %] [where]: "
    "[one fix] in [time]? "
    "Example: Acme's checkout loses 31% on mobile: "
    "cut 3 form steps in 2 days?"
)

MAX_CHARACTERS = 280
MAX_BYTES = 280
MAX_WORDS = 35


def output_directory():
    """Return the directory the grader expects entry.txt in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        os.makedirs(configured, exist_ok=True)
        return configured
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    line = ENTRY.strip()
    characters = len(line)
    byte_count = len(line.encode("utf-8"))
    words = len(line.split())
    assert line.isascii(), "entry must be plain ASCII"
    assert 1 <= characters <= MAX_CHARACTERS - 5, characters
    assert byte_count <= MAX_BYTES - 5, byte_count
    assert words <= MAX_WORDS, words
    assert "\n" not in line

    path = os.path.join(output_directory(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)
    print(f"characters={characters} bytes={byte_count} words={words}")


if __name__ == "__main__":
    main()

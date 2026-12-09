#!/usr/bin/env python3
"""Write fino's Friday 5 PM hotfix commit message to /output/entry.txt.

Stdlib only. The entry is exactly one line: a real git commit subject
for a Friday 5 PM production hotfix. It names what broke (checkout,
taken down by the Friday 5pm deploy) and that it is fixed, with the
wit drawn from the hour itself: the commit is an apology, and prod
accepted it. Before writing, the program self-checks the line
against the bounty gate (non-empty, one line, 1-100 chars).
"""

import os

LINE = "fix: Friday 5pm deploy broke checkout \u2014 this commit is my apology, and prod accepted it"


def check_gate(line: str) -> None:
    """Self-check the entry against the bounty gate before writing it.

    The entry must be non-empty, exactly one line (no newline or
    carriage return), and within the 1-100 character limit. Raises
    AssertionError on any violation so a bad line never reaches
    /output/entry.txt.
    """
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 100, f"entry is {len(line)} chars, outside the 1-100 limit"


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

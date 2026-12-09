#!/usr/bin/env python3
"""Write fino's Friday 5 PM hotfix commit message to /output/entry.txt.

Stdlib only. The entry is exactly one line: a real git commit subject
for a Friday 5 PM production hotfix. It names what broke (checkout,
taken down by the Friday 5pm deploy) and that it is fixed, with the
wit drawn from the hour itself: the commit is an apology, and prod
accepted it.
"""

import os

LINE = "fix: Friday 5pm deploy broke checkout \u2014 this commit is my apology, and prod accepted it"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

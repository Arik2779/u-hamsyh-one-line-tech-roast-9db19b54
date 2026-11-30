#!/usr/bin/env python3
"""One-Line Tech Roast entry.

Writes a single roast line (one line, 1-160 UTF-8 chars) to /output/entry.txt.
"""

import os

ROAST = "My 2FA code expired before I finished typing it, so my account is now secure from me."

# The gate requires /output/entry.txt to be UTF-8 text of 1-160
# characters, not only whitespace. Fail loudly instead of writing
# an invalid entry if the line is ever edited past the limit.
assert 1 <= len(ROAST) <= 160 and ROAST.strip(), "roast line fails the 1-160 char gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Write atomically: a partial write must never leave a truncated
    # entry.txt behind for the gate scorer to read.
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST + "\n")
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()

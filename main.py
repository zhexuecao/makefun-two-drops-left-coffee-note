"""Two Drops Left: write the polite coffee-machine note to /output/entry.txt.

The note is 171 characters, inside the 1-180 character gate.
"""

import os

LINE = "Friendly reminder: two drops is not 'leaving some for others.' It's leaving the work, the wait, and a tiny brown alibi. Please finish the pot or brew a new one. Thank you!"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

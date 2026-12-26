"""Two Drops Left: write the polite coffee-machine note to /output/entry.txt.

The note is 171 characters, inside the 1-180 character gate.

How the note is built (so a future edit keeps the joke intact):

1. Polite opener -- "Friendly reminder:" sets the passive-aggressive
   register: sweet on the surface, pointed underneath.
2. The reframe -- two drops is not "leaving some for others." This names
   the excuse the last drinker tells themselves and rejects it outright.
3. Triple escalation -- "the work, the wait, and a tiny brown alibi"
   moves from the practical cost (someone else must brew), to the social
   cost (everyone waits), to the comic image (the drops as evidence).
4. A clear, fair ask -- "finish the pot or brew a new one" gives the
   reader two acceptable options instead of just scolding them.
5. Polite closer -- "Thank you!" restores the friendly mask, which is
   what makes the note passive-aggressive rather than merely rude.

The entry text itself must not change casually: ``validate_entry``
enforces the bounty's length gate and single-line shape before anything
is written, so an edit that breaks the rules fails loudly instead of
producing an invalid submission.
"""

import os

LINE = "Friendly reminder: two drops is not 'leaving some for others.' It's leaving the work, the wait, and a tiny brown alibi. Please finish the pot or brew a new one. Thank you!"

# Bounty gate: the entry must be a single line of 1-180 characters.
MIN_LENGTH = 1
MAX_LENGTH = 180

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def validate_entry(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the entry rules.

    Raises ``ValueError`` with a specific reason when it does not:
    not a string, empty/whitespace-only, padded with leading or
    trailing whitespace, containing a line break (the entry is one
    line; the trailing newline is added when writing), or outside
    the 1-180 character gate.
    """
    if not isinstance(line, str):
        raise ValueError(f"entry must be a string, got {type(line).__name__}")
    if not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line without line breaks")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry is {len(line)} characters; "
            f"the gate is {MIN_LENGTH}-{MAX_LENGTH}"
        )
    return line


def main(output_dir: str | None = None) -> str:
    """Validate the note and write it to ``<output_dir>/entry.txt``.

    ``output_dir`` defaults to the ``OUTPUT_DIR`` environment variable
    when set (handy for local testing), otherwise ``/output`` -- the
    location the bounty expects. Returns the path written.
    """
    entry = validate_entry(LINE)
    directory = output_dir or os.environ.get("OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    return path


if __name__ == "__main__":
    main()

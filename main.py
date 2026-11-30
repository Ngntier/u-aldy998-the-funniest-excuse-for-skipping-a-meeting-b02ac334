"""The Funniest Excuse for Skipping a Meeting — make.fun bounty entry.

Writes one line (<=140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only. The grader reads /output/entry.txt,
not the current directory.
"""

import os

ENTRY = "Sorry, I can't make it \u2014 my laptop flagged the meeting invite as phishing, and after reading the agenda, I've decided to trust it."


def main() -> None:
    if not ENTRY or "\n" in ENTRY or len(ENTRY) > 140:
        raise ValueError("entry must be a non-empty single line of at most 140 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

"""A dying phone's one-line excuse at 1% battery.

Entry for the make.fun "Phone at 1%: The Funniest Excuse" bounty.
Running this module prints the single entry line and, when possible,
also writes it to /output/entry.txt for the bounty runner to collect.
"""

import os

# Bounty gate: the entry line must be 1-140 characters.
LINE = "Confession: I've been faking 1% for an hour just to watch you panic. Plug me in before I make it real."
assert len(LINE) <= 140, f"entry line too long: {len(LINE)} > 140"


def main():
    """Print the entry line and mirror it to /output/entry.txt."""
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Output directory is best-effort; stdout is the entry itself.
        pass


if __name__ == "__main__":
    main()

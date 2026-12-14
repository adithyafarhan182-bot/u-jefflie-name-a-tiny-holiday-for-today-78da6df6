"""Name a Tiny Holiday for Today — a make.fun entry.

Writes one invented tiny holiday for today — a name plus a one-line
way to celebrate it, inside 140 characters — to /output/entry.txt.
"""

ENTRY = (
    "Spoon Parade Day: march one lap around your kitchen, spoon held high, "
    "waving to every chair as if it arrived early just for you."
)

import os


def main() -> None:
    """Write the holiday to the gate's output path as UTF-8 text."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

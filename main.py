"""Entry for The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

Writes the printer's excuse to /output/entry.txt. The grudge is specific:
it stopped on the insurance claim's 'date of loss' field because the
handwriting there was lying, and the punchline lands in the back half --
the printer as the last honest component in the house.
"""

import os

LINE = (
    "I jammed again on the insurance claim at the 'date of loss' field"
    "—your handwriting was lying, and I'm the last honest component "
    "in this house."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

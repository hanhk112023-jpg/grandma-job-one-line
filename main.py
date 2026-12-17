"""A cloud engineer's job, translated for grandma in one sentence.

Counting beans for a data analyst felt familiar, and prompt
engineer needs explaining itself. The purse gives grandma a
concrete place her photos might otherwise live. Warehouse
keeps the cloud physical, which is how grandma pictures it.
"""

import os
import sys

LINE = (
    "I keep other people's computers in a warehouse so your photos "
    "live somewhere safer than your purse, Grandma."
)
MAX_WORDS = 25


def check_line(line: str) -> None:
    if len(line.split()) > MAX_WORDS:
        raise ValueError("the explanation runs over 25 words")
    if line.count(".") != 1 or "\n" in line:
        raise ValueError("the explanation must be one sentence")
    if not line.isascii():
        raise ValueError("the explanation must be plain ASCII")


def main() -> int:
    check_line(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(LINE)
        os.chmod("/output/entry.txt", 0o644)
    except OSError as problem:
        print(f"entry.txt not written: {problem}", file=sys.stderr)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

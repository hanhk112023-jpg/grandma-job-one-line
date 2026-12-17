"""Explain Your Job to Grandma in One Line.

Drafts rejected: data analyst as counting beans (familiar) and
prompt engineer (needs explaining itself). The purse comparison
gives grandma a concrete place her photos could live instead.
"""

import os
import sys

TEXT = "I keep other people's computers in a warehouse so your photos live somewhere safer than your purse, Grandma."


def validate(text: str) -> None:
    assert 1 <= len(text) <= 200
    assert "\n" not in text
    assert text.isascii()
    assert len(text.split()) <= 25
    assert text.count(".") == 1


def main() -> int:
    validate(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
        os.chmod("/output/entry.txt", 0o644)
    except OSError as err:
        print(f"could not write /output/entry.txt: {err}", file=sys.stderr)
    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Write "Weekstartle" (11 characters) as the sole Monday entry.

The entry passes the 1–16 character gate as one non-whitespace word, with no
surrounding whitespace or newline. It wins by naming Monday's abrupt week-start
jolt in a fresh, self-explanatory blend with a little wit.
"""

import os
import sys
from pathlib import Path


ENTRY_TEXT = "Weekstartle"


def validate_entry(text: str) -> None:
    if not 1 <= len(text) <= 16:
        raise ValueError("entry must contain 1 to 16 characters")
    if not text.strip():
        raise ValueError("entry must contain at least one non-whitespace character")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must not contain a newline")
    if not text.isalpha():
        raise ValueError("entry must be exactly one word or one emoji")


def main() -> int:
    try:
        validate_entry(ENTRY_TEXT)
        output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        with (output_dir / "entry.txt").open(
            "w", encoding="utf-8", newline=""
        ) as entry_file:
            entry_file.write(ENTRY_TEXT)
    except (OSError, ValueError) as error:
        print(f"Unable to write a valid entry: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

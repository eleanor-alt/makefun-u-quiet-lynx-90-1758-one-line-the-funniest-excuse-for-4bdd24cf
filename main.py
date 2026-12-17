"""Writes a single-line excuse for being late to work.

The competition gate accepts UTF-8 text of 1 to 140 characters. The line
is validated before anything is written — it must be non-empty, a single
line, and within the character limit — so the program fails loudly rather
than emitting an invalid entry. Output goes to /output/entry.txt.
"""

import os

LINE = (
    "Sorry I'm late — I set five alarms, and my cat treated every single "
    "one as a personal challenge."
)

MAX_CHARS = 140


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over {MAX_CHARS}")


def main() -> None:
    validate(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

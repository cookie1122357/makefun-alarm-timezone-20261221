"""Funniest Excuse for Sleeping Through Your Alarm.

Final (v2): Luna-polished time-zone angle, trimmed; 107 of 140
chars, noon punchline last. Distinct from the snooze entry.
"""

import os

TEXT = (
    "My phone updated overnight and reset my alarm to another "
    "time zone—apparently mornings start at noon there."
)

LIMIT = 140


def check(text):
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over {LIMIT}")


def main():
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()

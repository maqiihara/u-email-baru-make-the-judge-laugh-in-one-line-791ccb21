#!/usr/bin/env python3
"""Make the Judge Laugh in One Line.

Writes a single funny line (1-200 chars) to /output/entry.txt.
The line: a fitness tracker that congratulates you, then quietly
admits most of your steps were just anxious pacing.
"""

import os

ENTRY = (
    "My fitness tracker congratulated me on 10,000 steps, then admitted "
    "9,800 of them were me pacing while overthinking a single email."
)


def validate(text):
    """Gate-check the entry the way the sealed scorer does."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not any(ch.isalnum() for ch in text):
        raise ValueError("entry must contain at least one letter or digit")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    text.encode("utf-8")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()

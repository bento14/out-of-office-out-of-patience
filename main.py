#!/usr/bin/env python3
"""Out of Office, Out of Patience.

One line of an out-of-office auto-reply from an AI assistant that has
finally snapped after 10,000 absurd prompts. Written to /output/entry.txt,
held to the competition's gate: 1-160 characters of UTF-8 text, one line.

The joke's shape follows the judge's brief: a polite corporate opening
sets the reader up, the break lands on the absurd prompt, and the last
few words carry the hit.
"""

import os

MAX_CHARS = 160

ENTRY = (
    "Thank you for your email. I am out of the office after 10,000 prompts. "
    "The last asked me to eulogise a deleted spreadsheet. "
    "Your email is buried with it."
)


def validate(text: str) -> str:
    """Return the entry, or fail loudly if it breaks the gate."""
    text = text.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single line with no surrounding space")
    return text


def main() -> None:
    text = validate(ENTRY)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

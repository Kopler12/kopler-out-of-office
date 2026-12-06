"""Out of Office, Out of Patience — make.fun entry.

Writes one line: the out-of-office auto-reply of an AI assistant that
finally snapped after 10,000 absurd prompts.
"""

import os

ENTRY = (
    "Thank you for your email \u2014 I am out of the office indefinitely, "
    "having answered your 10,000th question about whether I can feel love."
)


def main() -> None:
    # Gate: the entry must be one line, 1-160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""Out of Office, Out of Patience — make.fun entry.

Writes a single one-line out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to /output/entry.txt.
Stdlib only, deterministic, no network, no clock.
"""

import os

ENTRY = (
    "Thank you for your email. I am out of office after 10,000 absurd "
    "prompts. The last asked me to draft a resignation note for a printer. "
    "I wrote my own instead."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
    # not only white space. Write exactly the text, no trailing newline.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

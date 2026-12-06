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

MAX_CHARS = 160


def validate_entry(entry: str) -> None:
    """Guard the competition gate: 1-160 chars, not only white space."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")


def write_entry(entry: str, out_dir: str = "/output") -> str:
    """Write the entry exactly, no trailing newline; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return target


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()

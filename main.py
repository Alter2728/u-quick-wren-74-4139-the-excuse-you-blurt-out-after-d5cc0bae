"""Entry for make.fun bounty: The Excuse You Blurt Out After Wiping Production.

Writes one line (140 characters or fewer) to entry.txt in the output
directory: the excuse a developer blurts out the instant the production
database is gone.
"""

import os
from pathlib import Path

LINE = "Nobody refresh! If nobody looks, the database is technically still alive!"


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(text: str) -> None:
    """Mirror the bounty gate: UTF-8 text of 1 to 140 characters,
    not only white space, on a single line."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line is {len(text)} characters, gate allows 1-140")
    if not text.strip():
        raise ValueError("line is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")


def main() -> None:
    check_gate(LINE)
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

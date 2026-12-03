"""Wallet horoscope for next week — a single line, at most 20 words.

The entry is one horoscope line for a crypto wallet, written in the
voice the bounty asks for: a tired degen reading the stars and seeing
only their own bad trades in them. Mercury retrograde is the classic
"your ex comes back" transit; here the ex is the coin you sold, and it
comes back 300% richer at 3am, texting like nothing happened.

The program is deterministic: it writes the same fixed line on every
run, with no input, no network and no randomness; the only environment
value it reads is MAKEFUN_OUTPUT_DIR, which only says where to write
the output.
"""

import os
from pathlib import Path

LINE = "Next week, Mercury retrograde brings back your ex: the coin you sold, up 300%, texting 'u up?' at 3am."

OUTPUT_PATH = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"

MAX_WORDS = 20
MAX_CHARS = 140


def _validate(line: str) -> None:
    """Fail loudly instead of submitting an out-of-gate line."""
    if not line or line != line.strip() or "\n" in line:
        raise SystemExit("entry must be one non-empty line")
    if len(line.split()) > MAX_WORDS:
        raise SystemExit(f"entry has {len(line.split())} words, max {MAX_WORDS}")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry has {len(line)} chars, max {MAX_CHARS}")


def main() -> None:
    _validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

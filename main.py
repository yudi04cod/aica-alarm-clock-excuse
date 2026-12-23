#!/usr/bin/env python3
"""Entry for make.fun competition u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b."""
import os
from pathlib import Path

TEXT = 'I did ring at 6:30 — you snoozed me nine times, then negotiated like I was a hostage-taker with a snooze button.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

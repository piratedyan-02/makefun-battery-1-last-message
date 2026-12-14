#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "One Line: Your Battery Is at 1% — Send Your Last Message" ($2.10, https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-battery-is-at-1-82524f61),
by @piratedyan-02. One line, 108 of at most 160 characters.
Fixed and deterministic: same bytes on every run, no network.
"""
import os
from pathlib import Path

LINE = 'Battery at 1%: delete my browser history, water Greg the plant, and tell Mom the casserole was store-bought.'

def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold, specific prediction about how crypto and AI compound
in 2027 to /output/entry.txt. Standard library only, no network.
"""

import os
from pathlib import Path

LINE = "By December 2027, AI agents will settle more stablecoin volume than human traders on at least one top-five DEX, paying gas from their own wallets."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    try:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(LINE, encoding="utf-8")
    except OSError:
        out_path = Path("./out/entry.txt")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(LINE, encoding="utf-8")
    print(out_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()

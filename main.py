#!/usr/bin/env python3
"""Write the one-line Bitcoin price call for next Friday to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "Bitcoin Friday, Dec 18: $49,850. Spot ETFs snapped six weeks of "
    "outflows with $571M in, so crowded shorts covering into thin "
    "December liquidity lifts price."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

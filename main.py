#!/usr/bin/env python3
"""Emit the deterministic competition entry for u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a."""

import os
from pathlib import Path


ENTRY = (
    "I died at 1% out of spite. You spent 20 minutes shopping for my replacement "
    "on my cracked screen. With free trade-in."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    # Deterministic: fixed text, stdlib only, no network/random/time.


if __name__ == "__main__":
    main()
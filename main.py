#!/usr/bin/env python3
"""Write one short make.fun entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "Your inbox is mostly emails titled 'Monthly Report — Final.' The first one was the report. The rest were me being thorough."


def output_directory() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_directory())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()

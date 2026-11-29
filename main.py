#!/usr/bin/env python3
"""Entry for make.fun news-image-20261128.

Copies the bundled entry.png (a one-page summary of the world news of
Saturday 28 November 2026) to the output directory. Standard library
only, no network, deterministic: repeated runs write identical bytes.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(raw) if raw else Path("/output")


MAX_BYTES = 1_048_576  # the gate's 1 MiB cap for entry.png


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit("entry.png is missing beside main.py")
    if SOURCE.stat().st_size > MAX_BYTES:
        raise SystemExit("entry.png exceeds the 1 MiB gate limit")
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, dest_dir / "entry.png")


if __name__ == "__main__":
    main()

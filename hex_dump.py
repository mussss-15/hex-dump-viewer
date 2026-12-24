#!/usr/bin/env python3
"""Display canonical hex and ASCII dumps of binary files."""

import argparse
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Print a canonical hex + ASCII dump of a file or stdin."
    )
    parser.add_argument("file", nargs="?", default="-", help="Input file path (default: stdin).")
    parser.add_argument("-w", "--width", type=int, default=16, help="Bytes per row (default: 16).")
    parser.add_argument("-n", "--length", type=int, help="Maximum number of bytes to dump.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.file == "-":
        data = sys.stdin.buffer.read(args.length) if args.length else sys.stdin.buffer.read()
    else:
        with Path(args.file).open("rb") as fh:
            data = fh.read(args.length) if args.length else fh.read()

    width = max(1, args.width)
    for offset in range(0, len(data), width):
        chunk = data[offset : offset + width]
        hex_part = " ".join(f"{b:02x}" for b in chunk)
        ascii_part = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        print(f"{offset:08x}  {hex_part:<{width * 3 - 1}}  |{ascii_part}|")
    print(f"{len(data):08x}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

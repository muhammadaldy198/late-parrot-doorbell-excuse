#!/usr/bin/env python3
"""Write one late-for-work excuse line to /output/entry.txt."""
import os

# Gate: UTF-8 text, 1-120 characters, one line.
LINE = "Sorry I'm late — the neighbour's parrot learned my doorbell, so I spent ten minutes answering my own front door."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

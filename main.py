#!/usr/bin/env python3
"""Write the wifi-excuse entry line to /output/entry.txt."""

import os

ENTRY = "Sorry I dropped — your neighbor's microwave, three phones, and a baby monitor all screamed my name at once, and I chose peace over your video call."
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def verify(expected):
    """Re-read the output file and confirm it matches byte for byte."""
    with open(OUTPUT_PATH, "rb") as handle:
        actual = handle.read()
    if actual != expected:
        raise SystemExit(
            "verification failed: /output/entry.txt does not match the entry line"
        )
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    if mode != 0o644:
        raise SystemExit(f"verification failed: mode is {oct(mode)}, expected 0o644")
    # The gate is 1-200 characters; sanity-check the line length too.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"verification failed: entry is {len(ENTRY)} characters")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    expected = (ENTRY + "\n").encode("utf-8")
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    verify(expected)
    print(f"Wrote {len(expected)} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

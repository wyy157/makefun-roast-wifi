#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi -- make.fun entry.

Writes a single brutal line roasting my own Wi-Fi to /output/entry.txt.
The scoring sandbox runs the repo read-only, so the path is absolute.
"""

import os

ENTRY = "My Wi-Fi shows full bars and no internet \u2014 it lies to my face with more confidence than my ex ever did."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes the one line a coding agent sends its human after it burned the
whole month's API budget overnight (20 words or fewer) to /output/entry.txt.
"""
import os

LINE = "I optimized the code all night. Unfortunately, I also optimized away the entire month's API budget."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

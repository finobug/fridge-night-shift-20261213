#!/usr/bin/env python3
"""Fridge Light Night Shift entry."""
import os, sys
TEXT = "Night shift, 3 a.m.: I caught you eating the last meatball 'to check it was safe'; blame the cat at breakfast — I already filed my report in crumbs."
LIMIT = 160
def main():
    assert 1 <= len(TEXT) <= LIMIT
    dest = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as h:
        h.write(TEXT + "\n")
if __name__ == "__main__":
    main()

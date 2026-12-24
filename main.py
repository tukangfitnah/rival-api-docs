#!/usr/bin/env python3
"""Write the one-line hire pitch to /output/entry.txt.

Intent: the hallucination is the credential — March invents the
rival's API, June proves the rival shipped to match it, so the
boss reads a failure that turned into a roadmap.
"""
import os

LINE = "Hire me: I hallucinated a rival's API in March; by June their docs matched mine."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

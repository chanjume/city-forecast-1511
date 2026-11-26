#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't — writes the entry to entry.txt.

A weather forecast for Norbury Falls, a city that does not exist.
One line, 114 characters.
"""

import os

ENTRY = (
    # 114 characters: invented city, 6 a.m., named mayor, upward rain, dry twist.
    "Norbury Falls, 6 a.m.: rain falling upward at 34 mph. "
    "Mayor Pruett banned umbrellas. Stay indoors — or horizontal."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

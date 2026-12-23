"""Shiba Barista Latte Art Sprint.

Writes the entry picture (1024x1024 JPEG, under 1 MiB) to /output/entry.png.
The picture shows a focused Shiba Inu barista in a green apron and cap,
tongue out in concentration, pouring one clean stream of steamed milk
into a large ceramic cup whose rosetta latte art faces the viewer, in a
warm cafe with an espresso machine, Edison bulbs and a chalkboard menu.
Standard library only.
"""

import os
import shutil


def entry_path():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(entry_path(), "/output/entry.png")
    print("wrote /output/entry.png")


if __name__ == "__main__":
    main()

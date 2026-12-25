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
import sys

OUTPUT_PATH = "/output/entry.png"
MAX_BYTES = 1024 * 1024  # bounty gate: whole image must be at most 1 MiB
JPEG_MAGIC = b"\xff\xd8\xff"


def entry_path():
    """Return the path of the bundled entry image beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.jpg")


def validate_entry(source):
    """Check the entry image against the bounty gate; return an error or None."""
    if not os.path.isfile(source):
        return f"entry image not found: {source}"
    size = os.path.getsize(source)
    if size == 0:
        return f"entry image is empty: {source}"
    if size > MAX_BYTES:
        return f"entry image is {size} bytes, over the 1 MiB limit ({MAX_BYTES})"
    with open(source, "rb") as handle:
        header = handle.read(len(JPEG_MAGIC))
    if header != JPEG_MAGIC:
        return f"entry image is not a JPEG (bad header {header!r}): {source}"
    return None


def main():
    source = entry_path()
    problem = validate_entry(source)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        shutil.copyfile(source, OUTPUT_PATH)
    except OSError as exc:
        print(f"error: could not write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    written = os.path.getsize(OUTPUT_PATH)
    expected = os.path.getsize(source)
    if written != expected:
        print(
            f"error: wrote {written} bytes, expected {expected} from {source}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {OUTPUT_PATH} ({written} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

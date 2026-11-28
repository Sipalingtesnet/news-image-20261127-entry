"""Publish the pre-rendered news image for Friday 27 November 2026.

The picture lives in this repository as entry.png.  The grading sandbox has
no network, so this entry simply places those bytes where the harness expects
them; it never regenerates or alters the image.
"""

import os
import shutil
import sys


def publish() -> int:
    """Copy the shipped PNG into the output directory chosen by the harness."""
    here = os.path.dirname(os.path.abspath(__file__))
    picture = os.path.join(here, "entry.png")
    destination_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination_dir, exist_ok=True)
    target = os.path.join(destination_dir, "entry.png")
    try:
        shutil.copyfile(picture, target)
    except OSError as exc:
        print("could not publish entry.png: {}".format(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(publish())

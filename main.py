"""Deliver the finished picture.

The runner points this program at an output folder, and the
picture committed beside this script is copied there under the
name entry.png, replacing whatever already sits at that spot.
Only the Python standard library is used.
"""

from os import environ
from pathlib import Path
from shutil import copyfile
from stat import S_IRWXU
from sys import argv


def pick_output_dir():
    from_env = environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return Path(from_env)
    if len(argv) > 1:
        return Path(argv[1])
    return Path("/output")


def deliver():
    out_dir = pick_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    picture = Path(__file__).resolve().with_name("entry.png")
    target = out_dir / "entry.png"
    if target.exists():
        target.chmod(S_IRWXU)
        target.unlink()
    copyfile(picture, target)
    print("wrote", target)


if __name__ == "__main__":
    deliver()

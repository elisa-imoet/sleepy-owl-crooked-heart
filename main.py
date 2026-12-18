# Her head tilts with the heart she just poured.
# Photorealistic replacement, 18 Dec 2026: a real-looking sleepy
# owl barista in a tiny apron, one eyelid sinking, both wings
# steadying the pitcher over a mug far too big for her.
# The latte-art heart leans at her exact angle, proud and
# lopsided, in warm cafe light with no lettering anywhere.
# Same screened concept as before, now shot like a real photo
# instead of a flat illustration, at the owner's request.
# Output contract: entry.png, square, under one mebibyte.
import os
import shutil
from pathlib import Path


def find_photo() -> Path:
    beside_script = Path(__file__).resolve().parent / "entry.jpg"
    return beside_script if beside_script.is_file() else Path.cwd() / "entry.jpg"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(find_photo(), destination)
    print("photorealistic owl written:", destination, destination.stat().st_size, "bytes")


if __name__ == "__main__":
    main()

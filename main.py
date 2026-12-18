# Night shift ends, and the first customer crows.
# Fresh edition, 18 Dec 2026: the sleepy barn-owl barista, head
# tilting with exhaustion in her apron, pours a perfect latte
# heart for her first dawn customer -- a wide-awake rooster
# tapping one foot impatiently on the counter, sunrise and a
# red barn in the window, a little alarm clock beside him.
# The joke is the shift change: she should be asleep, he has
# just woken the whole farm, and she still nails the heart.
# Gate: entry.png, 1024x1024 PNG or JPEG, at most 1 MiB.
# entry.jpg measured 1024x1024 JPEG, 365492 bytes, no text.
# Final title: Night Shift Ends, First Customer Crows.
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
    # Thumbnail read: sleepy owl left, giant heart latte center,
    # impatient rooster right, sunrise behind -- subject, action,
    # customer and consequence all land without a caption. Warm
    # wood, croissants and cafe jars keep it rich, never flat.
    print("dawn shift owl written:", destination, destination.stat().st_size, "bytes")


if __name__ == "__main__":
    main()

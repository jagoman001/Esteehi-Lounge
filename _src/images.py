"""Makes the website's photos from the master photos in _src/photos/.

    python3 _src/images.py

For each master it writes, into assets/img/:
  name.jpg            fallback for very old browsers
  name.webp           full size
  name-480.webp ...   smaller copies for phones (480, 960, 1440 wide where the master is bigger)
and records the sizes in _src/img_sizes.json for build.py.

Masters are kept at high quality so the site's photos are only ever compressed once.
To add or replace a photo, put a large, sharp JPEG in _src/photos/ and run this, then build.py.
"""
import json
from pathlib import Path
from PIL import Image, ImageFilter

HERE = Path(__file__).parent
OUT = HERE.parent / "assets" / "img"
WIDTHS = (480, 960, 1440)


def sharpen(im, amount):
    return im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=amount, threshold=2))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*"):
        old.unlink()
    sizes = {}
    for src in sorted((HERE / "photos").glob("*.jpg")):
        name = src.stem
        im = Image.open(src).convert("RGB")
        w, h = im.size
        sharpen(im, 35).save(OUT / f"{name}.webp", quality=84, method=6)
        fb = im.copy()
        fb.thumbnail((1200, 1200), Image.LANCZOS)
        sharpen(fb, 45).save(OUT / f"{name}.jpg", quality=84, optimize=True, progressive=True)
        made = []
        for tw in WIDTHS:
            if tw < w * 0.9:
                small = im.resize((tw, round(h * tw / w)), Image.LANCZOS)
                sharpen(small, 55).save(OUT / f"{name}-{tw}.webp", quality=82, method=6)
                made.append(tw)
        sizes[name] = [w, h, made]
    (HERE / "img_sizes.json").write_text(json.dumps(sizes, indent=0))
    print(len(sizes), "photos")


if __name__ == "__main__":
    main()

"""
Make a portrait out of numbers.

The script reads a photo and writes one new picture.
Every cell of the new picture is a digit.
The digit has the colour of that cell in the photo.
Near-black cells stay empty, so the face sits on black.

Use:
    pip install pillow
    python make_numbers.py photo.jpg numbers.png
    python make_numbers.py photo.jpg numbers.png --cols 220
"""

import argparse

from PIL import Image, ImageDraw, ImageFont

# Digits from dark to bright.
DIGITS = "1024753986"
BOOST = 1.45          # lift the colours so the face does not look dull
MIN_LUMA = 0.055      # below this, leave the cell empty


def find_font(size: int):
    """Use a monospace font. Fall back to the default font."""
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
        "/System/Library/Fonts/Menlo.ttc",
        "C:/Windows/Fonts/consola.ttf",
    ]
    for path in names:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def make(photo_path: str, out_path: str, cols: int = 160, cell: int = 12,
         bg: str = "#000000") -> None:
    photo = Image.open(photo_path).convert("RGB")

    # Keep the aspect ratio of the photo.
    small_w = cols
    small_h = max(1, round(photo.height / photo.width * cols))
    small = photo.resize((small_w, small_h), Image.LANCZOS)

    width, height = small_w * cell, small_h * cell
    canvas = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(canvas)
    font = find_font(int(cell * 0.98))

    px = small.load()
    for gy in range(small_h):
        for gx in range(small_w):
            r, g, b = px[gx, gy]
            luma = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255
            if luma < MIN_LUMA:
                continue
            digit = DIGITS[min(len(DIGITS) - 1, int(luma * len(DIGITS)))]
            colour = (
                min(255, int(r * BOOST)),
                min(255, int(g * BOOST)),
                min(255, int(b * BOOST)),
            )
            draw.text((gx * cell, gy * cell), digit, font=font, fill=colour)

    canvas.save(out_path)
    print("saved", out_path, "(" + str(width) + "x" + str(height) + ",", cols, "digits wide)")


def main() -> None:
    p = argparse.ArgumentParser(description="Turn a photo into a picture made of numbers.")
    p.add_argument("photo", help="input photo, for example photo.jpg")
    p.add_argument("out", help="output picture, for example numbers.png")
    p.add_argument("--cols", type=int, default=160, help="how many digits wide (default 160)")
    p.add_argument("--cell", type=int, default=12, help="pixel size of one digit (default 12)")
    args = p.parse_args()
    make(args.photo, args.out, cols=args.cols, cell=args.cell)


if __name__ == "__main__":
    main()

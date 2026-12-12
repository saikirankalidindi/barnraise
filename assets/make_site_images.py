"""Images for the landing page in site/: icons resized from the listing icon, and the
1200x630 social card, which draws the real e2e run from docs/evaluation.md.

Usage: python3 assets/make_site_images.py <archivo-800 font> <archivo-500 font>
(any TTF, OTF, WOFF or WOFF2 file; the site uses Archivo from Google Fonts).
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
RED, DEEP, CREAM, DIM, MARK = (
    (158, 43, 37),
    (118, 30, 26),
    (246, 236, 220),
    (227, 205, 180),
    (255, 216, 168),
)

# (key, label, start s, end s) from the timeline in docs/evaluation.md.
RUN = [
    ("T0", "Scaffold the project", 1.6, 19.5),
    ("T1", "Tasks API", 21.6, 57.0),
    ("T2", "CLI client", 33.6, 70.5),
    ("T3", "Web page", 33.6, 58.7),
    ("T4", "Wire up and test", 73.1, 91.7),
]
PUBLISH_AT, SPAN = 32.0, 95.0


def icons() -> None:
    src = Image.open(ROOT / "plugin/.claude-plugin/icon.png").convert("RGB")
    for name, size in (
        ("icon.png", 128),
        ("favicon.png", 64),
        ("apple-touch-icon.png", 180),
    ):
        src.resize((size, size), Image.LANCZOS).save(SITE / name, optimize=True)


def card(bold_path: str, medium_path: str) -> None:
    s = 2  # supersample
    w, h = 1200 * s, 630 * s
    img = Image.new("RGB", (w, h), RED)
    d = ImageDraw.Draw(img)
    for x in range(118 * s, w, 122 * s):  # board-and-batten siding, as on the page
        d.rectangle([x, 0, x + 4 * s, h], fill=(146, 39, 34))

    big = ImageFont.truetype(bold_path, 76 * s)
    name = ImageFont.truetype(bold_path, 34 * s)
    small = ImageFont.truetype(medium_path, 24 * s)
    label = ImageFont.truetype(medium_path, 20 * s)

    icon = (
        Image.open(ROOT / "plugin/.claude-plugin/icon.png")
        .convert("RGB")
        .resize((56 * s, 56 * s), Image.LANCZOS)
    )
    img.paste(icon, (72 * s, 64 * s))
    d.text((144 * s, 72 * s), "Barnraise", font=name, fill=CREAM)
    d.text((72 * s, 160 * s), "Raise a whole project with", font=big, fill=CREAM)
    d.text((72 * s, 244 * s), "a crew of Claude workers.", font=big, fill=CREAM)
    d.text(
        (72 * s, 348 * s),
        "A Claude Code plugin: contract-first plans, parallel worktrees, verified merges.",
        font=small,
        fill=DIM,
    )

    left, right, top, row = 300 * s, 1128 * s, 418 * s, 34 * s
    x = lambda t: left + (right - left) * t / SPAN
    for i, (key, text, start, end) in enumerate(RUN):
        y = top + i * row
        d.text((72 * s, y + 4 * s), f"{key}  {text}", font=label, fill=DIM)
        d.rounded_rectangle(
            [left, y + 2 * s, right, y + row - 6 * s], radius=3 * s, fill=(140, 38, 33)
        )
        d.rounded_rectangle(
            [x(start), y + 7 * s, x(end), y + row - 11 * s], radius=2 * s, fill=CREAM
        )
        d.rounded_rectangle(
            [x(start), y + row - 11 * s, x(end), y + row - 8 * s],
            radius=1 * s,
            fill=DEEP,
        )
        if key == "T1":
            px = x(PUBLISH_AT)
            d.rectangle([px - 4 * s, y - 4 * s, px + 4 * s, y + row], fill=DEEP)
            d.rectangle([px - 2 * s, y - 2 * s, px + 2 * s, y + row - 2 * s], fill=MARK)
    img.resize((1200, 630), Image.LANCZOS).save(SITE / "og.png", optimize=True)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    icons()
    card(sys.argv[1], sys.argv[2])

"""Render the November 26 news front page with original line illustrations."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


SIZE = 1024
SCALE = 2
PAPER = "#f8f4e9"
INK = "#172d31"
MUTED = "#405556"
RULE = "#d8d2c4"
FONT_DIR = Path("/usr/share/fonts")
SERIF = "opentype/urw-base35/P052-Bold.otf"
SANS = "opentype/urw-base35/NimbusSans-Regular.otf"
BOLD = "opentype/urw-base35/NimbusSans-Bold.otf"

# Each digest item was reported on 26 November 2026.
STORIES = (
    ("GLOBAL TRADE", "U.S. tariff plan draws pushback",
     "China and Japan push back. The plan would tax Chinese imports at 20%.", "#1a5c57"),
    ("GAZA", "Israeli strikes hit Gaza overnight",
     "Hospital officials reported eight Palestinians killed.", "#8c4537"),
    ("DR CONGO", "Ebola cases pass 12,000",
     "Fighting in eastern Congo is disrupting the outbreak response.", "#8c4537"),
    ("UKRAINE", "Two grain ships hit near Odesa",
     "Kyiv says Russia struck vessels carrying over 100,000 tonnes of grain.", "#315770"),
    ("EGYPT", "Egypt detains driver after tanker fire",
     "At least 31 people died after a fuel tanker overturned near Cairo.", "#8c4537"),
    ("INDONESIA", "Rescuers search flooded gold mine",
     "Crews have recovered 16 bodies, and 10 miners remain missing.", "#315770"),
)


def font(face, size):
    return ImageFont.truetype(FONT_DIR / face, size * SCALE)


def illustration(draw, index, left, top, color):
    def points(vertices):
        return [((left + x) * SCALE, (top + y) * SCALE) for x, y in vertices]

    def line(*vertices):
        draw.line(points(vertices), fill=color, width=3 * SCALE, joint="curve")

    def box(x0, y0, x1, y1):
        draw.rectangle(points(((x0, y0), (x1, y1))), outline=color, width=3 * SCALE)

    def circle(x0, y0, x1, y1):
        draw.ellipse(points(((x0, y0), (x1, y1))), outline=color, width=3 * SCALE)

    if index == 0:
        box(3, 24, 46, 50)
        line((16, 27), (16, 47))
        line((28, 27), (28, 47))
        line((39, 27), (39, 47))
        line((45, 16), (57, 4), (68, 4))
        line((58, 14), (68, 4), (68, 14))
    elif index == 1:
        line((5, 51), (5, 17), (26, 17), (26, 29), (42, 29), (42, 51))
        line((1, 51), (67, 51))
        line((51, 46), (57, 35), (62, 46))
        line((49, 11), (49, 22))
        line((58, 15), (54, 24))
        line((41, 15), (45, 24))
    elif index == 2:
        box(8, 17, 58, 49)
        line((25, 17), (25, 7), (41, 7), (41, 17))
        line((33, 23), (33, 43))
        line((23, 33), (43, 33))
    elif index == 3:
        line((3, 33), (63, 33), (51, 47), (16, 47), (3, 33))
        box(14, 21, 28, 33)
        box(28, 21, 42, 33)
        line((46, 33), (46, 12), (58, 12), (58, 33))
        line((4, 55), (15, 52), (26, 55), (37, 52), (48, 55), (60, 52))
    elif index == 4:
        draw.rounded_rectangle(points(((3, 17), (40, 39))), radius=10 * SCALE,
                               outline=color, width=3 * SCALE)
        line((41, 39), (41, 22), (54, 22), (64, 34), (64, 44), (5, 44))
        circle(11, 42, 24, 55)
        circle(45, 42, 58, 55)
    else:
        line((4, 33), (18, 10), (30, 26), (44, 9), (64, 33))
        for y in (42, 52):
            line((4, y), (14, y - 3), (24, y), (34, y - 3),
                 (44, y), (54, y - 3), (64, y))


def render():
    image = Image.new("RGB", (SIZE * SCALE, SIZE * SCALE), PAPER)
    draw = ImageDraw.Draw(image)

    def rect(x0, y0, x1, y1, color):
        draw.rectangle(tuple(value * SCALE for value in (x0, y0, x1, y1)), fill=color)

    def text(x, y, label, face, size, color, anchor="lt"):
        location = (x * SCALE, y * SCALE)
        selected_font = font(face, size)
        bounds = draw.textbbox(location, label, font=selected_font, anchor=anchor)
        if bounds[0] < 0 or bounds[2] > (SIZE - 42) * SCALE:
            raise ValueError(f"Text does not fit: {label}")
        draw.text(location, label, font=selected_font, fill=color, anchor=anchor)

    rect(0, 0, SIZE, 205, INK)
    rect(42, 39, 88, 43, "#e3a963")
    text(104, 32, "THURSDAY  /  26 NOVEMBER 2026", BOLD, 23, PAPER)
    text(40, 76, "The World Today", SERIF, 97, PAPER)
    rect(0, 205, SIZE, 209, "#e3a963")

    for index, (region, title, summary, color) in enumerate(STORIES):
        y = 227 + index * 119
        rect(42, y + 5, 142, y + 95, "#eee8db")
        illustration(draw, index, 58, y + 18, color)
        text(168, y, region, BOLD, 19, color)
        text(168, y + 25, title, SERIF, 40, INK)
        text(168, y + 74, summary, SANS, 25, MUTED)
        rect(42, y + 107, 982, y + 108, RULE)

    text(42, 964, "REPORTING  /  ASSOCIATED PRESS & REUTERS", BOLD, 18, MUTED)
    target = Path(__file__).with_name("entry.png")
    image.resize((SIZE, SIZE), Image.Resampling.LANCZOS).save(target, optimize=True)


if __name__ == "__main__":
    render()

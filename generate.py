"""Draw the 26 November world news digest with Pillow and DejaVu fonts."""

from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

EDGE = 1024
SCALE = 2
FONT_ROOT = Path("/usr/share/fonts/truetype/dejavu")
INK = "#17252e"
PAPER = "#f3ede0"

STORIES = (
    ("CHINA + JAPAN", "AP", "Pushback on\nU.S. tariff plan",
     "China and Japan pushed back against proposed U.S. tariffs.",
     "#184e50", "#b5d9c5", "trade"),
    ("GAZA", "AP", "8 Palestinians\nkilled in Gaza",
     "Israeli strikes hit overnight, hospital officials said.",
     "#713d34", "#efd0a8", "city"),
    ("EASTERN DR CONGO", "AP", "Ebola cases\npass 12,000",
     "The outbreak has spread through eastern DR Congo.",
     "#503f68", "#e1caeb", "health"),
    ("ODESA, UKRAINE", "REUTERS", "Two grain\nships struck",
     "Ukraine says Russia hit two vessels near Odesa carrying over 100,000 tonnes of grain.",
     "#234c69", "#b7dce8", "ship"),
    ("NEAR CAIRO, EGYPT", "AP", "Tanker fire\nkills at least 31",
     "Authorities detained the driver after the deadly fuel tanker fire near Cairo.",
     "#674721", "#f1ce8c", "truck"),
    ("INDONESIA", "AP", "Gold mine flood\nkills 16",
     "Ten people remain missing after a gold mine flooded.",
     "#295748", "#c5ddb2", "mine"),
)


@lru_cache
def typeface(size, family):
    return ImageFont.truetype(FONT_ROOT / f"DejaVu{family}.ttf", size * SCALE)


def pixels(coordinates):
    return tuple(round(value * SCALE) for value in coordinates)


def lettering(canvas, position, words, size, family, color, anchor="lt"):
    canvas.text(pixels(position), words, font=typeface(size, family),
                fill=color, anchor=anchor)


def story_lines(summary):
    """Wrap the summary to the actual pixel width of its card."""
    font = typeface(20, "Sans")
    lines = [""]
    for word in summary.split():
        candidate = f"{lines[-1]} {word}".strip()
        if font.getlength(candidate) <= 429 * SCALE:
            lines[-1] = candidate
        else:
            lines.append(word)
    if len(lines) > 3:
        raise ValueError(f"Story needs more than three lines: {summary}")
    return lines


def draw_symbol(canvas, x, y, kind, light, dark):
    """Draw a small editorial scene in a circular field."""
    def bounds(x0, y0, x1, y1):
        return pixels((x + x0, y + y0, x + x1, y + y1))

    def block(x0, y0, x1, y1, fill=dark):
        canvas.rectangle(bounds(x0, y0, x1, y1), fill=fill)

    def disk(x0, y0, x1, y1, fill=dark):
        canvas.ellipse(bounds(x0, y0, x1, y1), fill=fill)

    def stroke(*vertices, fill=dark, width=3):
        canvas.line([pixels((x + a, y + b)) for a, b in vertices],
                    fill=fill, width=width * SCALE, joint="curve")

    def silhouette(*vertices):
        canvas.polygon([pixels((x + a, y + b)) for a, b in vertices], fill=dark)

    disk(0, 0, 91, 91, light)
    if kind == "trade":
        block(17, 46, 74, 67)
        for column in (27, 38, 49, 60):
            stroke((column, 50), (column, 63), fill=light, width=2)
        stroke((19, 34), (70, 34), (60, 25))
        stroke((71, 34), (61, 42))
    elif kind == "city":
        disk(56, 14, 71, 29)
        silhouette((13, 68), (13, 42), (27, 42), (27, 52), (37, 52),
                   (37, 35), (51, 35), (51, 57), (63, 57), (63, 45),
                   (76, 45), (76, 68))
        for column, row in ((19, 49), (42, 43), (42, 51), (68, 51)):
            block(column, row, column + 4, row + 5, light)
    elif kind == "health":
        canvas.rounded_rectangle(bounds(19, 31, 73, 69), radius=6 * SCALE, fill=dark)
        stroke((35, 31), (35, 22), (56, 22), (56, 31))
        block(41, 39, 50, 61, light)
        block(34, 46, 57, 54, light)
    elif kind == "ship":
        silhouette((14, 53), (78, 53), (65, 67), (25, 67))
        block(24, 44, 38, 50)
        block(41, 44, 55, 50)
        block(59, 33, 70, 50)
        stroke((63, 31), (63, 24))
        stroke((16, 75), (29, 72), (42, 75), (55, 72), (68, 75), (77, 73))
    elif kind == "truck":
        canvas.rounded_rectangle(bounds(13, 39, 52, 57), radius=8 * SCALE, fill=dark)
        silhouette((55, 40), (66, 40), (76, 50), (76, 62), (55, 62))
        block(16, 59, 64, 62)
        disk(22, 57, 36, 71)
        disk(58, 57, 72, 71)
        stroke((31, 32), (36, 24), (35, 17))
        stroke((44, 33), (48, 27), width=2)
    else:
        silhouette((11, 56), (34, 24), (47, 39), (57, 29), (80, 56))
        canvas.rounded_rectangle(bounds(34, 41, 51, 58), radius=5 * SCALE, fill=light)
        for row in (62, 70):
            stroke((17, row), (29, row - 2), (42, row), (54, row - 2),
                   (67, row), (74, row - 2))


def render():
    page = Image.new("RGB", (EDGE * SCALE, EDGE * SCALE), PAPER)
    canvas = ImageDraw.Draw(page)
    canvas.rectangle(pixels((0, 0, EDGE, 174)), fill=INK)
    lettering(canvas, (37, 31), "THURSDAY  /  26 NOVEMBER 2026", 22,
              "Sans-Bold", "#efc88a")
    lettering(canvas, (32, 69), "World in Brief", 79, "Serif-Bold", PAPER)
    canvas.rectangle(pixels((0, 174, EDGE, 178)), fill="#cf9e59")

    for index, (place, source, title, summary, dark, light, symbol) in enumerate(STORIES):
        x = 34 + index % 2 * 488
        y = 197 + index // 2 * 255
        canvas.rounded_rectangle(pixels((x, y, x + 467, y + 236)),
                                 radius=13 * SCALE, fill=dark)
        lettering(canvas, (x + 19, y + 17), place, 17, "Sans-Bold", light)
        lettering(canvas, (x + 448, y + 17), source, 15, "Sans-Bold", light, "rt")
        draw_symbol(canvas, x + 353, y + 44, symbol, light, dark)
        for line_number, line in enumerate(title.splitlines()):
            lettering(canvas, (x + 18, y + 48 + line_number * 44), line, 37,
                      "Serif-Bold", "#fffaf0")
        for line_number, line in enumerate(story_lines(summary)):
            lettering(canvas, (x + 20, y + 150 + line_number * 25), line,
                      20, "Sans", "#fffaf0")

    lettering(canvas, (35, 976), "REPORTING BY THE ASSOCIATED PRESS AND REUTERS",
              16, "Sans-Bold", INK)
    final = page.resize((EDGE, EDGE), Image.Resampling.LANCZOS)
    final.save(Path(__file__).resolve().parent / "entry.png", optimize=True)


if __name__ == "__main__":
    render()

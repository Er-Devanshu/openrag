
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "openrag-system-flow.gif"

WIDTH = 1440
HEIGHT = 810
FRAMES_PER_STAGE = 12
STAGES = 5

BG = "#171717"
PANEL = "#222222"
PANEL_ACTIVE = "#302B3B"
WHITE = "#F4F1EC"
MUTED = "#A7A29B"
ACCENT = "#A78BFA"
LINE = "#514B5B"
GREEN = "#91B9A1"

FONT_PATHS = [
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "C:/Windows/Fonts/arial.ttf",
]


def font(size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_PATHS:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


TITLE = font(48)
SUBTITLE = font(21)
HEADING = font(23)
BODY = font(16)
SMALL = font(14)


STAGE_DATA = [
    {
        "number": "01",
        "title": "Knowledge Sources",
        "subtitle": "Connect information",
        "items": ["Documents", "Web sources", "Structured data"],
    },
    {
        "number": "02",
        "title": "Knowledge Processing",
        "subtitle": "Understand content",
        "items": ["Extraction", "Normalization", "Enrichment"],
    },
    {
        "number": "03",
        "title": "Retrieval Intelligence",
        "subtitle": "Find evidence",
        "items": ["Vector search", "Hybrid retrieval", "Graph retrieval"],
    },
    {
        "number": "04",
        "title": "Specialist Teams",
        "subtitle": "Coordinate intelligence",
        "items": ["Research", "Analytics", "Reasoning"],
    },
    {
        "number": "05",
        "title": "Independent Evaluation",
        "subtitle": "Verify the response",
        "items": ["Grounding", "Citation checks", "Quality decision"],
    },
]


def rounded_box(
    draw: ImageDraw.ImageDraw,
    coords: tuple[int, int, int, int],
    fill: str,
    outline: str = LINE,
    radius: int = 18,
    width: int = 2,
) -> None:
    draw.rounded_rectangle(
        coords,
        radius=radius,
        fill=fill,
        outline=outline,
        width=width,
    )


def centered_text(
    draw: ImageDraw.ImageDraw,
    center_x: int,
    y: int,
    value: str,
    selected_font: ImageFont.FreeTypeFont,
    color: str,
) -> None:
    bounds = draw.textbbox((0, 0), value, font=selected_font)
    text_width = bounds[2] - bounds[0]
    draw.text(
        (center_x - text_width / 2, y),
        value,
        font=selected_font,
        fill=color,
    )


def draw_background(draw: ImageDraw.ImageDraw) -> None:
    draw.rectangle((0, 0, WIDTH, HEIGHT), fill=BG)

    # Restrained decorative grid.
    for x in range(0, WIDTH, 48):
        draw.line((x, 0, x, HEIGHT), fill="#1D1D1D", width=1)

    for y in range(0, HEIGHT, 48):
        draw.line((0, y, WIDTH, y), fill="#1D1D1D", width=1)


def draw_header(draw: ImageDraw.ImageDraw) -> None:
    draw.text((76, 52), "OPENRAG", font=SMALL, fill=ACCENT)
    draw.text((76, 88), "From information to intelligence.", font=TITLE, fill=WHITE)

    draw.text(
        (79, 160),
        "A multi-source, evidence-driven knowledge intelligence architecture",
        font=SUBTITLE,
        fill=MUTED,
    )

    draw.line((76, 205, 1364, 205), fill=LINE, width=2)


def draw_stage(
    draw: ImageDraw.ImageDraw,
    index: int,
    active: int,
) -> tuple[int, int, int, int]:
    card_width = 238
    card_height = 270
    gap = 22
    start_x = 76
    top = 300

    x = start_x + index * (card_width + gap)
    box = (x, top, x + card_width, top + card_height)

    is_active = index == active
    fill = PANEL_ACTIVE if is_active else PANEL
    outline = ACCENT if is_active else LINE

    rounded_box(draw, box, fill, outline, width=3 if is_active else 1)

    stage = STAGE_DATA[index]

    draw.text(
        (x + 20, top + 22),
        stage["number"],
        font=SMALL,
        fill=ACCENT if is_active else MUTED,
    )

    draw.text(
        (x + 20, top + 62),
        stage["title"],
        font=HEADING,
        fill=WHITE,
    )

    draw.text(
        (x + 20, top + 103),
        stage["subtitle"],
        font=BODY,
        fill=ACCENT if is_active else MUTED,
    )

    draw.line(
        (x + 20, top + 142, x + card_width - 20, top + 142),
        fill=LINE,
        width=1,
    )

    for row, item in enumerate(stage["items"]):
        item_y = top + 164 + row * 30
        draw.ellipse(
            (x + 22, item_y + 5, x + 29, item_y + 12),
            fill=ACCENT if is_active else GREEN,
        )
        draw.text(
            (x + 40, item_y),
            item,
            font=BODY,
            fill=WHITE,
        )

    return box


def draw_connections(
    draw: ImageDraw.ImageDraw,
    boxes: list[tuple[int, int, int, int]],
    active: int,
    frame: int,
) -> None:
    for index in range(len(boxes) - 1):
        x1 = boxes[index][2] + 5
        x2 = boxes[index + 1][0] - 5
        y = 435

        draw.line((x1, y, x2, y), fill=LINE, width=3)

        progress = (frame % FRAMES_PER_STAGE) / FRAMES_PER_STAGE
        px = int(x1 + (x2 - x1) * progress)

        if index == active or index == active - 1:
            draw.ellipse(
                (px - 7, y - 7, px + 7, y + 7),
                fill=ACCENT,
            )

        draw.polygon(
            [
                (x2 - 7, y - 6),
                (x2 + 1, y),
                (x2 - 7, y + 6),
            ],
            fill=ACCENT if index < active else LINE,
        )


def draw_feedback(
    draw: ImageDraw.ImageDraw,
    frame: int,
) -> None:
    # Evaluation feedback loop.
    y = 620

    draw.line((1200, 585, 1200, y), fill=LINE, width=2)
    draw.line((1200, y, 470, y), fill=LINE, width=2)
    draw.line((470, y, 470, 580), fill=LINE, width=2)

    pulse = (math.sin(frame * 0.35) + 1) / 2
    radius = int(5 + pulse * 4)

    draw.ellipse(
        (
            470 - radius,
            620 - radius,
            470 + radius,
            620 + radius,
        ),
        fill=ACCENT,
    )

    centered_text(
        draw,
        840,
        642,
        "Independent verification  •  Feedback  •  Controlled retry",
        BODY,
        MUTED,
    )


def draw_footer(draw: ImageDraw.ImageDraw, active: int) -> None:
    draw.text(
        (77, 735),
        "OPEN-SOURCE FIRST  /  MODULAR ARCHITECTURE  /  EVIDENCE BEFORE GENERATION",
        font=SMALL,
        fill=MUTED,
    )

    status = f"PROCESSING STAGE {active + 1:02d} / 05"
    bounds = draw.textbbox((0, 0), status, font=SMALL)
    draw.text(
        (1360 - (bounds[2] - bounds[0]), 735),
        status,
        font=SMALL,
        fill=ACCENT,
    )


def create_frame(frame_number: int) -> Image.Image:
    active_stage = min(
        frame_number // FRAMES_PER_STAGE,
        STAGES - 1,
    )

    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)

    draw_background(draw)
    draw_header(draw)

    boxes = [
        draw_stage(draw, index, active_stage)
        for index in range(STAGES)
    ]

    draw_connections(draw, boxes, active_stage, frame_number)
    draw_feedback(draw, frame_number)
    draw_footer(draw, active_stage)

    return image


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    frames = [
        create_frame(index)
        for index in range(STAGES * FRAMES_PER_STAGE)
    ]

    frames[0].save(
        OUTPUT,
        save_all=True,
        append_images=frames[1:],
        duration=110,
        loop=0,
        optimize=True,
        disposal=2,
    )

    print(f"Generated animation: {OUTPUT}")


if __name__ == "__main__":
    main()

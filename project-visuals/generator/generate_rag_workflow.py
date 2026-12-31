from __future__ import annotations

import math
from pathlib import Path
from typing import Final

from PIL import Image, ImageDraw, ImageFont


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

ROOT_DIR: Final = Path(__file__).resolve().parents[1]
OUTPUT_DIR: Final = ROOT_DIR / "output"
OUTPUT_FILE: Final = OUTPUT_DIR / "openrag-rag-workflow.gif"

WIDTH: Final = 1440
HEIGHT: Final = 810

BACKGROUND: Final = "#171717"
PANEL: Final = "#222222"
PANEL_ACTIVE: Final = "#30283F"
FOREGROUND: Final = "#F4F1EA"
MUTED: Final = "#A7A29B"
ACCENT: Final = "#A78BFA"
ACCENT_SOFT: Final = "#59477D"
BORDER: Final = "#39363B"
TRACK: Final = "#38343D"
WHITE: Final = "#FFFFFF"

STAGE_WIDTH: Final = 170
STAGE_HEIGHT: Final = 280
STAGE_Y: Final = 280
STAGE_GAP: Final = 24
LEFT_MARGIN: Final = 65

FRAMES_PER_STAGE: Final = 14
FRAME_COUNT: Final = 7 * FRAMES_PER_STAGE
FRAME_DURATION_MS: Final = 100


STAGES: Final = [
    {
        "number": "01",
        "title": "Knowledge",
        "subtitle": "Sources",
        "items": ["PDF / TXT", "Web pages", "Data sources"],
        "description": "Connect knowledge",
        "icon": "SOURCE",
    },
    {
        "number": "02",
        "title": "Extraction",
        "subtitle": "Content",
        "items": ["Read content", "Extract text", "Preserve metadata"],
        "description": "Extract information",
        "icon": "EXTRACT",
    },
    {
        "number": "03",
        "title": "Chunking",
        "subtitle": "Structure",
        "items": ["Split content", "Create chunks", "Track provenance"],
        "description": "Structure knowledge",
        "icon": "CHUNK",
    },
    {
        "number": "04",
        "title": "Embeddings",
        "subtitle": "Representation",
        "items": ["Encode chunks", "Create vectors", "Store references"],
        "description": "Represent meaning",
        "icon": "VECTOR",
    },
    {
        "number": "05",
        "title": "Retrieval",
        "subtitle": "Candidates",
        "items": ["Process query", "Search index", "Retrieve evidence"],
        "description": "Find relevant evidence",
        "icon": "SEARCH",
    },
    {
        "number": "06",
        "title": "Reranking",
        "subtitle": "Relevance",
        "items": ["Score candidates", "Rank evidence", "Select context"],
        "description": "Improve relevance",
        "icon": "RANK",
    },
    {
        "number": "07",
        "title": "Response",
        "subtitle": "Grounded output",
        "items": ["Use evidence", "Generate answer", "Attach citations"],
        "description": "Respond with evidence",
        "icon": "ANSWER",
    },
]


# ---------------------------------------------------------------------------
# Fonts
# ---------------------------------------------------------------------------

def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = []

    if bold:
        candidates.extend(
            [
                "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                "C:/Windows/Fonts/arialbd.ttf",
            ]
        )
    else:
        candidates.extend(
            [
                "/System/Library/Fonts/Supplemental/Arial.ttf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                "C:/Windows/Fonts/arial.ttf",
            ]
        )

    for candidate in candidates:
        path = Path(candidate)
        if path.exists():
            return ImageFont.truetype(str(path), size=size)

    return ImageFont.load_default()


FONT_SMALL = load_font(14)
FONT_BODY = load_font(16)
FONT_BODY_BOLD = load_font(16, bold=True)
FONT_STAGE_NUMBER = load_font(15, bold=True)
FONT_STAGE_TITLE = load_font(21, bold=True)
FONT_SUBTITLE = load_font(15)
FONT_HEADING = load_font(39, bold=True)
FONT_KICKER = load_font(13, bold=True)
FONT_FOOTER = load_font(15)


# ---------------------------------------------------------------------------
# Layout helpers
# ---------------------------------------------------------------------------

def stage_x(index: int) -> int:
    return LEFT_MARGIN + index * (STAGE_WIDTH + STAGE_GAP)


def stage_center(index: int) -> tuple[int, int]:
    return (
        stage_x(index) + STAGE_WIDTH // 2,
        STAGE_Y + STAGE_HEIGHT // 2,
    )


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    center_x: int,
    y: int,
    text: str,
    font: ImageFont.ImageFont,
    fill: str,
) -> None:
    bounds = draw.textbbox((0, 0), text, font=font)
    text_width = bounds[2] - bounds[0]
    draw.text(
        (center_x - text_width / 2, y),
        text,
        font=font,
        fill=fill,
    )


def draw_arrow(
    draw: ImageDraw.ImageDraw,
    start: tuple[int, int],
    end: tuple[int, int],
    fill: str,
    width: int = 3,
) -> None:
    draw.line([start, end], fill=fill, width=width)

    angle = math.atan2(end[1] - start[1], end[0] - start[0])
    arrow_length = 10
    arrow_angle = math.pi / 6

    left = (
        end[0] - arrow_length * math.cos(angle - arrow_angle),
        end[1] - arrow_length * math.sin(angle - arrow_angle),
    )
    right = (
        end[0] - arrow_length * math.cos(angle + arrow_angle),
        end[1] - arrow_length * math.sin(angle + arrow_angle),
    )

    draw.polygon([end, left, right], fill=fill)


def draw_stage_icon(
    draw: ImageDraw.ImageDraw,
    center_x: int,
    center_y: int,
    icon: str,
    color: str,
) -> None:
    """Draw a restrained geometric icon for each pipeline stage."""

    if icon == "SOURCE":
        draw.rounded_rectangle(
            (center_x - 19, center_y - 21, center_x + 19, center_y + 21),
            radius=5,
            outline=color,
            width=3,
        )
        for offset in (-9, 0, 9):
            draw.line(
                (center_x - 10, center_y + offset,
                 center_x + 10, center_y + offset),
                fill=color,
                width=2,
            )

    elif icon == "EXTRACT":
        draw.rectangle(
            (center_x - 18, center_y - 22, center_x + 18, center_y + 22),
            outline=color,
            width=3,
        )
        for offset in (-10, 0, 10):
            draw.line(
                (center_x - 9, center_y + offset,
                 center_x + 9, center_y + offset),
                fill=color,
                width=2,
            )

    elif icon == "CHUNK":
        for row in range(2):
            for column in range(2):
                x = center_x - 18 + column * 23
                y = center_y - 17 + row * 23
                draw.rounded_rectangle(
                    (x, y, x + 16, y + 16),
                    radius=3,
                    outline=color,
                    width=2,
                )

    elif icon == "VECTOR":
        points = [
            (center_x - 18, center_y + 13),
            (center_x - 5, center_y - 14),
            (center_x + 17, center_y - 6),
            (center_x + 10, center_y + 17),
        ]
        draw.line(points + [points[0]], fill=color, width=2)
        for x, y in points:
            draw.ellipse((x - 4, y - 4, x + 4, y + 4), fill=color)

    elif icon == "SEARCH":
        draw.ellipse(
            (center_x - 18, center_y - 20, center_x + 10, center_y + 8),
            outline=color,
            width=3,
        )
        draw.line(
            (center_x + 6, center_y + 5, center_x + 20, center_y + 20),
            fill=color,
            width=4,
        )

    elif icon == "RANK":
        for index, length in enumerate((15, 26, 37)):
            y = center_y - 16 + index * 16
            draw.line(
                (center_x - 18, y, center_x - 18 + length, y),
                fill=color,
                width=5,
            )

    elif icon == "ANSWER":
        draw.rounded_rectangle(
            (center_x - 22, center_y - 18, center_x + 22, center_y + 15),
            radius=7,
            outline=color,
            width=3,
        )
        draw.polygon(
            [
                (center_x - 10, center_y + 14),
                (center_x - 16, center_y + 24),
                (center_x + 1, center_y + 14),
            ],
            fill=color,
        )
        draw.line(
            (center_x - 10, center_y - 2, center_x + 10, center_y - 2),
            fill=color,
            width=2,
        )


# ---------------------------------------------------------------------------
# Static frame elements
# ---------------------------------------------------------------------------

def draw_background(draw: ImageDraw.ImageDraw) -> None:
    draw.rectangle((0, 0, WIDTH, HEIGHT), fill=BACKGROUND)

    # Subtle top and bottom separators.
    draw.line((65, 205, WIDTH - 65, 205), fill=BORDER, width=1)
    draw.line((65, 690, WIDTH - 65, 690), fill=BORDER, width=1)

    # Small decorative grid marks.
    for x in range(65, WIDTH - 65, 48):
        draw.ellipse((x, 228, x + 2, 230), fill="#343039")


def draw_header(draw: ImageDraw.ImageDraw) -> None:
    draw.text(
        (65, 48),
        "OPENRAG  /  KNOWLEDGE INTELLIGENCE",
        font=FONT_KICKER,
        fill=ACCENT,
    )

    draw.text(
        (65, 83),
        "From raw knowledge to grounded answers.",
        font=FONT_HEADING,
        fill=FOREGROUND,
    )

    draw.text(
        (67, 151),
        "A retrieval-augmented generation workflow",
        font=FONT_SUBTITLE,
        fill=MUTED,
    )

    draw.rounded_rectangle(
        (1190, 73, 1375, 112),
        radius=18,
        outline=BORDER,
        width=1,
        fill=PANEL,
    )
    draw_centered_text(
        draw,
        1282,
        85,
        "RAG PIPELINE",
        FONT_KICKER,
        FOREGROUND,
    )


def draw_stage(
    draw: ImageDraw.ImageDraw,
    index: int,
    active: bool,
    progress: float,
) -> None:
    stage = STAGES[index]

    x = stage_x(index)
    y = STAGE_Y

    panel_fill = PANEL_ACTIVE if active else PANEL
    border_fill = ACCENT if active else BORDER
    text_fill = FOREGROUND if active else MUTED
    icon_color = ACCENT if active else "#8C8790"

    draw.rounded_rectangle(
        (x, y, x + STAGE_WIDTH, y + STAGE_HEIGHT),
        radius=16,
        fill=panel_fill,
        outline=border_fill,
        width=2 if active else 1,
    )

    # Stage number.
    draw.text(
        (x + 17, y + 17),
        stage["number"],
        font=FONT_STAGE_NUMBER,
        fill=ACCENT if active else MUTED,
    )

    # Stage icon.
    draw_stage_icon(
        draw,
        x + STAGE_WIDTH // 2,
        y + 91,
        stage["icon"],
        icon_color,
    )

    # Stage title and subtitle.
    draw_centered_text(
        draw,
        x + STAGE_WIDTH // 2,
        y + 137,
        stage["title"],
        FONT_STAGE_TITLE,
        text_fill,
    )

    draw_centered_text(
        draw,
        x + STAGE_WIDTH // 2,
        y + 169,
        stage["subtitle"],
        FONT_SUBTITLE,
        ACCENT if active else MUTED,
    )

    # Divider.
    draw.line(
        (x + 17, y + 203, x + STAGE_WIDTH - 17, y + 203),
        fill=BORDER,
        width=1,
    )

    # Stage operations.
    for item_index, item in enumerate(stage["items"]):
        item_y = y + 218 + item_index * 20

        bullet_color = ACCENT if active else "#77717B"
        draw.ellipse(
            (x + 18, item_y + 5, x + 24, item_y + 11),
            fill=bullet_color,
        )

        draw.text(
            (x + 34, item_y),
            item,
            font=FONT_SMALL,
            fill=FOREGROUND if active else MUTED,
        )

    # Active stage progress indicator.
    if active:
        bar_x = x + 17
        bar_y = y + STAGE_HEIGHT - 12
        bar_width = STAGE_WIDTH - 34

        draw.rounded_rectangle(
            (bar_x, bar_y, bar_x + bar_width, bar_y + 3),
            radius=2,
            fill=TRACK,
        )

        draw.rounded_rectangle(
            (
                bar_x,
                bar_y,
                bar_x + max(4, int(bar_width * progress)),
                bar_y + 3,
            ),
            radius=2,
            fill=ACCENT,
        )


def draw_connections(
    draw: ImageDraw.ImageDraw,
    active_stage: int,
) -> None:
    connection_y = STAGE_Y + 91

    for index in range(len(STAGES) - 1):
        start_x = stage_x(index) + STAGE_WIDTH + 4
        end_x = stage_x(index + 1) - 4

        completed = index < active_stage
        current = index == active_stage

        if completed:
            color = ACCENT
        elif current:
            color = ACCENT_SOFT
        else:
            color = TRACK

        draw_arrow(
            draw,
            (start_x, connection_y),
            (end_x, connection_y),
            color,
            width=3 if completed or current else 2,
        )


def draw_footer(draw: ImageDraw.ImageDraw) -> None:
    draw.text(
        (65, 716),
        "EVIDENCE-GROUNDED GENERATION",
        font=FONT_KICKER,
        fill=ACCENT,
    )

    draw.text(
        (65, 745),
        "Relevant context  ·  Source traceability  ·  Cited responses",
        font=FONT_FOOTER,
        fill=FOREGROUND,
    )

    draw.text(
        (1120, 745),
        "OPENRAG / RAG WORKFLOW",
        font=FONT_KICKER,
        fill=MUTED,
    )


# ---------------------------------------------------------------------------
# Animation
# ---------------------------------------------------------------------------

def interpolate(
    start: tuple[float, float],
    end: tuple[float, float],
    progress: float,
) -> tuple[float, float]:
    return (
        start[0] + (end[0] - start[0]) * progress,
        start[1] + (end[1] - start[1]) * progress,
    )


def draw_particle(
    draw: ImageDraw.ImageDraw,
    position: tuple[float, float],
    pulse: float,
) -> None:
    x, y = position
    radius = 5 + pulse * 2

    draw.ellipse(
        (
            x - radius - 5,
            y - radius - 5,
            x + radius + 5,
            y + radius + 5,
        ),
        fill="#493B65",
    )

    draw.ellipse(
        (
            x - radius,
            y - radius,
            x + radius,
            y + radius,
        ),
        fill=ACCENT,
    )


def create_frame(frame_number: int) -> Image.Image:
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(image)

    draw_background(draw)
    draw_header(draw)
    draw_footer(draw)

    stage_index = frame_number // FRAMES_PER_STAGE
    local_frame = frame_number % FRAMES_PER_STAGE

    progress = local_frame / (FRAMES_PER_STAGE - 1)

    # Smooth interpolation.
    eased_progress = progress * progress * (3 - 2 * progress)

    draw_connections(draw, stage_index)

    for index in range(len(STAGES)):
        draw_stage(
            draw,
            index,
            active=index == stage_index,
            progress=eased_progress if index == stage_index else 0,
        )

    # Animate a signal travelling from one stage to the next.
    if stage_index < len(STAGES) - 1:
        start = stage_center(stage_index)
        end = stage_center(stage_index + 1)

        # Keep the signal on the connector rather than through the cards.
        start_position = (
            stage_x(stage_index) + STAGE_WIDTH + 5,
            STAGE_Y + 91,
        )
        end_position = (
            stage_x(stage_index + 1) - 5,
            STAGE_Y + 91,
        )

        particle_position = interpolate(
            start_position,
            end_position,
            eased_progress,
        )
    else:
        # Hold the signal at the final response stage.
        particle_position = (
            stage_x(stage_index) + STAGE_WIDTH // 2,
            STAGE_Y + 91,
        )

    pulse = (math.sin(frame_number * 0.7) + 1) / 2
    draw_particle(draw, particle_position, pulse)

    # Current operation label.
    operation = STAGES[stage_index]["description"].upper()

    draw.rounded_rectangle(
        (65, 600, 1375, 655),
        radius=12,
        fill="#1F1D22",
        outline=BORDER,
        width=1,
    )

    draw.text(
        (88, 619),
        "CURRENT STAGE",
        font=FONT_KICKER,
        fill=MUTED,
    )

    draw.text(
        (275, 615),
        operation,
        font=FONT_BODY_BOLD,
        fill=ACCENT,
    )

    # Overall progress indicator.
    overall_progress = (
        frame_number + 1
    ) / FRAME_COUNT

    progress_x = 1120
    progress_y = 628
    progress_width = 225

    draw.rounded_rectangle(
        (
            progress_x,
            progress_y,
            progress_x + progress_width,
            progress_y + 5,
        ),
        radius=3,
        fill=TRACK,
    )

    draw.rounded_rectangle(
        (
            progress_x,
            progress_y,
            progress_x + int(progress_width * overall_progress),
            progress_y + 5,
        ),
        radius=3,
        fill=ACCENT,
    )

    return image


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    frames = [
        create_frame(frame_number)
        for frame_number in range(FRAME_COUNT)
    ]

    frames[0].save(
        OUTPUT_FILE,
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_DURATION_MS,
        loop=0,
        optimize=True,
        disposal=2,
    )

    print("Generated OpenRAG animated RAG workflow:")
    print(f"  {OUTPUT_FILE}")
    print(f"Frames: {FRAME_COUNT}")
    print(f"Duration per frame: {FRAME_DURATION_MS} ms")
    print(f"Total loop duration: {FRAME_COUNT * FRAME_DURATION_MS / 1000:.1f}s")


if __name__ == "__main__":
    main()
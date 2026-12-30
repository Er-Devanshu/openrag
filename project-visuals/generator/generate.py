from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = ROOT / "project-visuals" / "config" / "project.json"
THEME_PATH = ROOT / "project-visuals" / "templates" / "theme.json"
OUTPUT_DIR = ROOT / "project-visuals" / "output"


def load_json(path: Path) -> dict[str, Any]:
    """Load a JSON configuration file."""
    if not path.is_file():
        raise FileNotFoundError(f"Configuration file not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict):
        raise TypeError(f"Expected a JSON object in {path}")

    return data


def validate_project(project: dict[str, Any]) -> None:
    """Validate the project configuration."""
    required_sections = (
        "project",
        "statuses",
        "architecture",
        "roadmap",
        "knowledge_flow",
        "provenance",
    )

    for section in required_sections:
        if section not in project:
            raise ValueError(f"Missing project configuration section: {section}")

    valid_statuses = set(project["statuses"])

    for section_name in ("architecture", "roadmap", "knowledge_flow"):
        items = project[section_name]

        if not isinstance(items, list) or not items:
            raise ValueError(f"{section_name} must be a non-empty list")

        identifiers: set[str] = set()

        for item in items:
            for field in ("id", "number", "name", "status"):
                if not item.get(field):
                    raise ValueError(
                        f"Missing '{field}' in {section_name} item: {item}"
                    )

            if item["id"] in identifiers:
                raise ValueError(f"Duplicate ID '{item['id']}' in {section_name}")

            identifiers.add(item["id"])

            if item["status"] not in valid_statuses:
                raise ValueError(
                    f"Invalid status '{item['status']}' in {section_name}: {item['id']}"
                )

            if section_name == "architecture" and not item.get("components"):
                raise ValueError(f"Architecture item '{item['id']}' has no components")

            if section_name == "roadmap" and not item.get("milestones"):
                raise ValueError(f"Roadmap item '{item['id']}' has no milestones")

            if section_name == "knowledge_flow" and not item.get("description"):
                raise ValueError(
                    f"Knowledge flow item '{item['id']}' has no description"
                )


def validate_theme(theme: dict[str, Any]) -> None:
    """Validate the visual theme configuration."""
    required_sections = (
        "canvas",
        "accent",
        "status_colors",
        "typography",
        "layout",
    )

    for section in required_sections:
        if section not in theme:
            raise ValueError(f"Missing theme section: {section}")

    required_statuses = (
        "implemented",
        "in_progress",
        "planned",
        "verified",
    )

    for status in required_statuses:
        if status not in theme["status_colors"]:
            raise ValueError(f"Missing theme color for status: {status}")


def escape(value: Any) -> str:
    """Escape text before inserting it into SVG markup."""
    return html.escape(str(value), quote=True)


def text(
    x: float,
    y: float,
    value: str,
    size: int = 12,
    color: str = "#20211F",
    weight: int = 400,
    anchor: str = "start",
) -> str:
    return (
        f'<text x="{x}" y="{y}" fill="{escape(color)}" '
        f'font-size="{size}" font-weight="{weight}" '
        f'text-anchor="{anchor}">{escape(value)}</text>'
    )


def rect(
    x: float,
    y: float,
    width: float,
    height: float,
    fill: str,
    stroke: str = "none",
    radius: int = 12,
    stroke_width: int = 1,
) -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
        f'rx="{radius}" fill="{escape(fill)}" '
        f'stroke="{escape(stroke)}" stroke-width="{stroke_width}"/>'
    )


def line(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    color: str,
    width: int = 1,
) -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
        f'stroke="{escape(color)}" stroke-width="{width}"/>'
    )


def svg_start(
    width: int,
    height: int,
    theme: dict[str, Any],
    title: str,
    description: str,
) -> list[str]:
    canvas = theme["canvas"]
    typography = theme["typography"]

    return [
        '<?xml version="1.0" encoding="UTF-8"?>',
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" '
            f'role="img" aria-labelledby="diagram-title diagram-description">'
        ),
        f'<title id="diagram-title">{escape(title)}</title>',
        f'<desc id="diagram-description">{escape(description)}</desc>',
        (
            f'<g font-family="{escape(typography["family"])}" '
            f'fill="{escape(canvas["foreground"])}">'
        ),
        rect(0, 0, width, height, canvas["background"], radius=0),
    ]


def svg_end() -> str:
    return "</g></svg>"


def header(
    parts: list[str],
    theme: dict[str, Any],
    eyebrow: str,
    title: str,
    subtitle: str,
) -> None:
    typography = theme["typography"]
    accent = theme["accent"]["primary"]
    muted = theme["canvas"]["muted"]

    parts.append(text(48, 43, eyebrow.upper(), 10, accent, 700))
    parts.append(text(48, 86, title, typography["title_size"], weight=700))
    parts.append(text(48, 113, subtitle, typography["subtitle_size"], muted))


def status_pill(
    parts: list[str],
    x: float,
    y: float,
    status: str,
    project: dict[str, Any],
    theme: dict[str, Any],
) -> None:
    label = project["statuses"][status]["label"]
    color = theme["status_colors"][status]
    width = max(70, len(label) * 6.5 + 20)

    parts.append(rect(x, y - 14, width, 23, color + "18", radius=11))
    parts.append(text(x + width / 2, y + 2, label, 9, color, 700, "middle"))


def footer(
    parts: list[str],
    width: int,
    y: int,
    theme: dict[str, Any],
) -> None:
    muted = theme["canvas"]["muted"]
    border = theme["canvas"]["border"]

    parts.append(line(48, y, width - 48, y, border))
    parts.append(
        text(
            48,
            y + 23,
            "OPENRAG  /  KNOWLEDGE INTELLIGENCE",
            9,
            muted,
            600,
        )
    )
    parts.append(
        text(
            width - 48,
            y + 23,
            "GENERATED FROM PROJECT CONFIGURATION",
            9,
            muted,
            500,
            "end",
        )
    )


def render_architecture(
    project: dict[str, Any],
    theme: dict[str, Any],
) -> str:
    width, height = 1120, 1050

    parts = svg_start(
        width,
        height,
        theme,
        "OpenRAG architecture overview",
        "Layered overview of the OpenRAG platform architecture and its implementation status.",
    )

    header(
        parts,
        theme,
        "01 / SYSTEM DESIGN",
        "OpenRAG architecture",
        "A modular architecture for evidence-grounded knowledge intelligence.",
    )

    border = theme["canvas"]["border"]
    surface = theme["canvas"]["surface"]
    muted = theme["canvas"]["muted"]
    accent = theme["accent"]["primary"]

    card_height = 91
    start_y = 150
    gap = 15

    for index, item in enumerate(project["architecture"]):
        y = start_y + index * (card_height + gap)

        parts.append(rect(48, y, 1024, card_height, surface, border, 12))
        parts.append(text(72, y + 28, item["number"], 11, accent, 700))
        parts.append(text(112, y + 29, item["name"], 16, weight=700))
        parts.append(text(112, y + 49, item["description"], 11, muted))

        status_pill(
            parts,
            930,
            y + 26,
            item["status"],
            project,
            theme,
        )

        component_text = "   /   ".join(item["components"])
        parts.append(text(112, y + 73, component_text, 10, muted))

        if index < len(project["architecture"]) - 1:
            center = y + card_height
            parts.append(line(560, center, 560, center + gap, accent))

    legend_y = 1000
    parts.append(text(48, legend_y, "STATUS", 9, muted, 700))

    x = 110

    for status in project["statuses"]:
        status_pill(parts, x, legend_y - 2, status, project, theme)
        x += 125

    parts.append(svg_end())
    return "\n".join(parts)


def render_roadmap(
    project: dict[str, Any],
    theme: dict[str, Any],
) -> str:
    width, height = 1120, 800

    parts = svg_start(
        width,
        height,
        theme,
        "OpenRAG product roadmap",
        "Six-phase product roadmap from platform foundation to production intelligence.",
    )

    header(
        parts,
        theme,
        "02 / PRODUCT EVOLUTION",
        "The OpenRAG roadmap",
        "From document ingestion to an independently evaluated knowledge platform.",
    )

    surface = theme["canvas"]["surface"]
    border = theme["canvas"]["border"]
    muted = theme["canvas"]["muted"]
    accent = theme["accent"]["primary"]

    card_width = 326
    card_height = 252
    gap_x = 22
    gap_y = 22
    start_x = 48
    start_y = 150

    for index, phase in enumerate(project["roadmap"]):
        column = index % 3
        row = index // 3

        x = start_x + column * (card_width + gap_x)
        y = start_y + row * (card_height + gap_y)

        parts.append(rect(x, y, card_width, card_height, surface, border, 12))
        parts.append(text(x + 20, y + 29, phase["number"], 11, accent, 700))

        status_pill(
            parts,
            x + card_width - 105,
            y + 27,
            phase["status"],
            project,
            theme,
        )

        parts.append(text(x + 20, y + 65, phase["name"], 17, weight=700))
        parts.append(text(x + 20, y + 88, phase["subtitle"], 11, muted))
        parts.append(
            line(
                x + 20,
                y + 105,
                x + card_width - 20,
                y + 105,
                border,
            )
        )

        milestone_y = y + 132

        for milestone_index, milestone in enumerate(phase["milestones"]):
            current_y = milestone_y + milestone_index * 25
            parts.append(rect(x + 20, current_y - 8, 5, 5, accent, radius=2))
            parts.append(text(x + 35, current_y, milestone, 10, muted))

    footer(parts, width, 740, theme)
    parts.append(svg_end())

    return "\n".join(parts)


def render_knowledge_flow(
    project: dict[str, Any],
    theme: dict[str, Any],
) -> str:
    width, height = 1120, 650

    parts = svg_start(
        width,
        height,
        theme,
        "OpenRAG knowledge flow",
        "Eight-stage flow from source connection through extraction, retrieval, reasoning, evaluation and response.",
    )

    header(
        parts,
        theme,
        "03 / KNOWLEDGE LIFECYCLE",
        "From source to answer",
        "Every response should be connected to traceable evidence and its provenance.",
    )

    steps = project["knowledge_flow"]
    surface = theme["canvas"]["surface"]
    border = theme["canvas"]["border"]
    muted = theme["canvas"]["muted"]
    accent = theme["accent"]["primary"]

    columns = 4
    card_width = 240
    card_height = 115
    gap_x = 24
    gap_y = 30
    start_x = 48
    start_y = 160

    positions: list[tuple[int, int]] = []

    for index, step in enumerate(steps):
        row = index // columns
        column = index % columns

        visual_column = column if row == 0 else columns - 1 - column

        x = start_x + visual_column * (card_width + gap_x)
        y = start_y + row * (card_height + gap_y)

        positions.append((x, y))

        parts.append(rect(x, y, card_width, card_height, surface, border, 12))
        parts.append(text(x + 18, y + 25, step["number"], 10, accent, 700))
        parts.append(text(x + 18, y + 52, step["name"], 16, weight=700))
        parts.append(text(x + 18, y + 75, step["description"], 10, muted))

        status_pill(
            parts,
            x + 18,
            y + 101,
            step["status"],
            project,
            theme,
        )

    # Connect the stages in their actual process order.
    for index in range(len(positions) - 1):
        x1, y1 = positions[index]
        x2, y2 = positions[index + 1]

        if y1 == y2:
            if x2 > x1:
                start = x1 + card_width
                end = x2
            else:
                start = x1
                end = x2 + card_width

            parts.append(
                line(
                    start,
                    y1 + card_height / 2,
                    end,
                    y2 + card_height / 2,
                    accent,
                )
            )
        else:
            parts.append(
                line(
                    x1 + card_width / 2,
                    y1 + card_height,
                    x2 + card_width / 2,
                    y2,
                    accent,
                )
            )

    provenance_y = 470

    parts.append(
        rect(
            48,
            provenance_y,
            1024,
            125,
            theme["canvas"]["surface_alt"],
            radius=12,
        )
    )

    parts.append(
        text(
            68,
            provenance_y + 28,
            "EVIDENCE PROVENANCE",
            10,
            accent,
            700,
        )
    )

    parts.append(
        text(
            68,
            provenance_y + 53,
            "Preserve the context behind every piece of knowledge.",
            12,
            theme["canvas"]["foreground"],
            600,
        )
    )

    item_width = 155

    for index, item in enumerate(project["provenance"]):
        column = index % 3
        row = index // 3

        x = 68 + column * item_width
        y = provenance_y + 80 + row * 22

        parts.append(text(x, y, f"•  {item}", 10, muted))

    footer(parts, width, 615, theme)
    parts.append(svg_end())

    return "\n".join(parts)


def generate(
    project: dict[str, Any],
    theme: dict[str, Any],
    output_dir: Path = OUTPUT_DIR,
) -> list[Path]:
    """Generate all project SVG diagrams."""
    validate_project(project)
    validate_theme(theme)

    output_dir.mkdir(parents=True, exist_ok=True)

    diagrams = {
        "architecture-overview.svg": render_architecture(project, theme),
        "roadmap.svg": render_roadmap(project, theme),
        "knowledge-flow.svg": render_knowledge_flow(project, theme),
    }

    written: list[Path] = []

    for filename, content in diagrams.items():
        path = output_dir / filename
        path.write_text(content + "\n", encoding="utf-8")
        written.append(path)

    return written


def check(
    project: dict[str, Any],
    theme: dict[str, Any],
    output_dir: Path = OUTPUT_DIR,
) -> list[str]:
    """Check whether committed diagrams match their configuration."""
    validate_project(project)
    validate_theme(theme)

    expected = {
        "architecture-overview.svg": render_architecture(project, theme),
        "roadmap.svg": render_roadmap(project, theme),
        "knowledge-flow.svg": render_knowledge_flow(project, theme),
    }

    errors: list[str] = []

    for filename, content in expected.items():
        path = output_dir / filename

        if not path.is_file():
            errors.append(f"Missing generated file: {path}")
            continue

        actual = path.read_text(encoding="utf-8")

        if actual != content + "\n":
            errors.append(f"Generated diagram is out of date: {path}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate OpenRAG project diagrams.")

    parser.add_argument(
        "--check",
        action="store_true",
        help="Check whether committed diagrams match the configuration.",
    )

    args = parser.parse_args()

    try:
        project = load_json(CONFIG_PATH)
        theme = load_json(THEME_PATH)

        if args.check:
            errors = check(project, theme)

            if errors:
                for error in errors:
                    print(f"ERROR: {error}", file=sys.stderr)

                print(
                    "\nRun the generator to update the diagrams.",
                    file=sys.stderr,
                )
                return 1

            print("All project diagrams are up to date.")
            return 0

        generated = generate(project, theme)

        print("Generated OpenRAG project diagrams:")

        for path in generated:
            print(f"  - {path.relative_to(ROOT)}")

        return 0

    except (
        FileNotFoundError,
        json.JSONDecodeError,
        TypeError,
        ValueError,
    ) as error:
        print(f"Generation failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

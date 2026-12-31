# OpenRAG Project Visuals

The visual tooling is maintained separately from the application runtime. It contains two distinct tools:

1. A deterministic, configuration-driven SVG generator for repository documentation.
2. A desktop 3D architecture explorer for interactively inspecting the documented system layers.

Neither tool is a runtime dependency of the OpenRAG backend. The 3D explorer is an interactive architecture model, not live service telemetry.

## Documentation diagrams

| Output | Purpose |
|---|---|
| `output/architecture-overview.svg` | Layered system architecture |
| `output/roadmap.svg` | Product development roadmap |
| `output/knowledge-flow.svg` | Knowledge lifecycle and provenance |
| `output/openrag-system-flow.gif` | Explanatory system-flow animation |
| `output/openrag-rag-workflow.gif` | Explanatory RAG workflow animation |

### Generate diagrams

From the repository root:

```bash
python project-visuals/generator/generate.py
```

### Validate generated diagrams

```bash
python project-visuals/generator/generate.py --check
```

The check compares committed SVG outputs with the current configuration and returns a non-zero exit code if an output is missing or stale.

### Run generator tests

```bash
python -m unittest discover -s project-visuals/tests -p "test_*.py" -v
```

### Update diagram content

Edit `project-visuals/config/project.json` for architecture, roadmap, knowledge-flow and provenance data. Edit `project-visuals/templates/theme.json` for visual tokens. Regenerate the SVGs and commit the configuration and outputs together.

## Interactive 3D explorer

### What it does

`live-3d/main.py` loads the architecture definition from `config/live-architecture.json` and renders a layered 3D model. You can rotate and zoom the scene, inspect component descriptions, isolate any of the eight layers, and animate an exploded view.

The JSON file is the source of the displayed layer and component labels, descriptions, colours and implementation statuses. Statuses are explicitly maintained documentation data; the renderer does not inspect the backend or infer whether a feature is implemented.

### Requirements

- Python 3.13+
- A desktop session with an OpenGL 3.3-capable graphics context
- Pygame, ModernGL and NumPy

Install the renderer dependencies in your active virtual environment:

```bash
python -m pip install pygame-ce moderngl numpy
```

### Launch

Run from the repository root:

```bash
python project-visuals/live-3d/main.py
```

The window opens at 1440 × 900 and can be resized. If the application cannot create an OpenGL 3.3 context, check the system graphics driver and desktop environment.

### Controls

| Interaction | Control |
|---|---|
| Rotate | Click and drag |
| Zoom | Mouse wheel |
| Inspect a component | Click the component |
| Explode / assemble the layers | Space |
| Isolate layer 1–8 | Number keys 1–8 |
| Show all layers | 0 |
| Toggle automatic rotation | A |
| Reset camera | R |
| Exit | Esc |

### Architecture data format

Each layer in `config/live-architecture.json` defines its identity, display number, name, description, status, colour, vertical position and component list. Each component carries a name, description and status. Update this file to change the explorer's content; no renderer code change is required for ordinary content edits.

Keep the data aligned with the implementation status documented in the root README. Do not mark a target component as implemented merely because it appears in the 3D scene.

## Directory structure

```text
project-visuals/
├── config/
│   ├── project.json
│   └── live-architecture.json
├── generator/
│   ├── __init__.py
│   ├── generate.py
│   ├── generate_animation.py
│   └── generate_rag_workflow.py
├── live-3d/
│   └── main.py
├── output/
│   ├── architecture-overview.svg
│   ├── roadmap.svg
│   ├── knowledge-flow.svg
│   ├── openrag-system-flow.gif
│   └── openrag-rag-workflow.gif
├── templates/
│   └── theme.json
├── tests/
│   └── test_generator.py
└── README.md
```

## Design and maintenance principles

1. Keep visual tooling independent from application runtime code.
2. Keep diagram content configuration-driven and generated SVGs deterministic.
3. Keep architecture statuses evidence-based and explicitly maintained.
4. Treat the 3D scene as an explanatory model, not a source of runtime truth.
5. Keep generated assets and their configuration in the same change.
6. Validate generator output with `--check` and run the generator tests after changes.

The SVG generator uses the Python standard library. The 3D explorer has separate third-party graphics dependencies; installing them is only necessary when running the desktop explorer.

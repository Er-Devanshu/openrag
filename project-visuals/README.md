
# OpenRAG Project Visuals

A standalone, configuration-driven diagram generation system for OpenRAG.

This subsystem maintains visual documentation independently from the
application's backend, frontend and infrastructure code.

## What it generates

| Output | Purpose |
|---|---|
| `architecture-overview.svg` | Layered system architecture |
| `roadmap.svg` | Product development roadmap |
| `knowledge-flow.svg` | Knowledge lifecycle and provenance |

## Directory structure

```text
project-visuals/
├── config/
│   └── project.json
├── generator/
│   ├── __init__.py
│   └── generate.py
├── output/
│   ├── architecture-overview.svg
│   ├── roadmap.svg
│   └── knowledge-flow.svg
├── templates/
│   └── theme.json
├── tests/
│   └── test_generator.py
└── README.md
```

## Requirements

- Python 3.13+
- Python standard library only

No backend, frontend or third-party rendering dependencies are required.

## Generate diagrams

From the repository root:

```bash
python project-visuals/generator/generate.py
```

The generated SVG files are written to:

```text
project-visuals/output/
```

## Validate generated diagrams

```bash
python project-visuals/generator/generate.py --check
```

The check command compares the committed SVG files against the current
configuration. It returns a non-zero exit code when files are missing
or outdated.

## Run tests

```bash
python -m unittest discover \
  -s project-visuals/tests \
  -p "test_*.py" \
  -v
```

## Updating the visuals

### Update architecture

Edit:

```text
config/project.json
```

Modify the `architecture` section.

### Update roadmap

Edit the `roadmap` section in:

```text
config/project.json
```

### Update knowledge lifecycle

Modify the `knowledge_flow` and `provenance` sections.

### Update the design system

Edit:

```text
templates/theme.json
```

The theme controls colours, typography, spacing and status colours.

After making changes, regenerate the SVGs and commit the configuration
and generated outputs together.

## Design principles

1. Application code must never depend on this subsystem.
2. Diagram content must be configuration-driven.
3. Generated files must be deterministic.
4. Statuses must reflect actual implementation evidence.
5. The generator must remain dependency-light.
6. CI must detect stale generated assets.
7. Visual documentation must evolve with the product.

## Scope boundaries

This subsystem generates project documentation visuals only.

It does not:

- Modify backend or frontend source code.
- Generate application architecture or runtime configuration.
- Execute application workflows.
- Infer implementation status from source code.
- Replace technical documentation or tests.

Implementation statuses are maintained explicitly in the project configuration.

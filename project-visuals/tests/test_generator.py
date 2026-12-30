import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GENERATOR = ROOT / "project-visuals" / "generator" / "generate.py"

sys.path.insert(0, str(GENERATOR.parent))

import generate


class ProjectVisualsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.project = generate.load_json(generate.CONFIG_PATH)
        cls.theme = generate.load_json(generate.THEME_PATH)

    def test_project_configuration_is_valid(self):
        generate.validate_project(self.project)

    def test_theme_configuration_is_valid(self):
        generate.validate_theme(self.theme)

    def test_duplicate_architecture_ids_are_rejected(self):
        project = json.loads(json.dumps(self.project))
        project["architecture"][1]["id"] = project["architecture"][0]["id"]

        with self.assertRaises(ValueError):
            generate.validate_project(project)

    def test_unknown_status_is_rejected(self):
        project = json.loads(json.dumps(self.project))
        project["architecture"][0]["status"] = "unknown"

        with self.assertRaises(ValueError):
            generate.validate_project(project)

    def test_missing_components_are_rejected(self):
        project = json.loads(json.dumps(self.project))
        project["architecture"][0]["components"] = []

        with self.assertRaises(ValueError):
            generate.validate_project(project)

    def test_svg_renderers_return_valid_document_structure(self):
        renderers = (
            generate.render_architecture,
            generate.render_roadmap,
            generate.render_knowledge_flow,
        )

        for renderer in renderers:
            with self.subTest(renderer=renderer.__name__):
                svg = renderer(self.project, self.theme)

                self.assertIn("<svg ", svg)
                self.assertIn("</svg>", svg)
                self.assertIn("<title ", svg)
                self.assertIn("<desc ", svg)

    def test_user_content_is_escaped(self):
        project = json.loads(json.dumps(self.project))
        project["architecture"][0]["name"] = "<OpenRAG & Platform>"

        svg = generate.render_architecture(project, self.theme)

        self.assertIn("&lt;OpenRAG &amp; Platform&gt;", svg)

    def test_generation_creates_three_diagrams(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_dir = Path(temporary_directory)

            written = generate.generate(
                self.project,
                self.theme,
                output_dir,
            )

            self.assertEqual(len(written), 3)

            for path in written:
                self.assertTrue(path.is_file())
                self.assertTrue(path.read_text(encoding="utf-8").endswith("\n"))

    def test_check_detects_outdated_output(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_dir = Path(temporary_directory)

            errors = generate.check(
                self.project,
                self.theme,
                output_dir,
            )

            self.assertEqual(len(errors), 3)

    def test_check_passes_after_generation(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_dir = Path(temporary_directory)

            generate.generate(
                self.project,
                self.theme,
                output_dir,
            )

            errors = generate.check(
                self.project,
                self.theme,
                output_dir,
            )

            self.assertEqual(errors, [])

    def test_cli_generates_diagrams(self):
        result = subprocess.run(
            [sys.executable, str(GENERATOR)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(
            "Generated OpenRAG project diagrams",
            result.stdout,
        )


if __name__ == "__main__":
    unittest.main()

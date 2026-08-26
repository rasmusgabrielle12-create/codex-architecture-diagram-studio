import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skill/build-architecture-diagrams/scripts/validate_diagram_brief.py"
SPEC = importlib.util.spec_from_file_location("validator", SCRIPT)
validator = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(validator)


class ValidateDiagramBriefTests(unittest.TestCase):
    def test_example_passes(self):
        text = (ROOT / "examples/ai-agent-platform-brief.md").read_text(encoding="utf-8")
        errors, warnings = validator.validate(text)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_missing_field_fails(self):
        text = "| Field | Decision |\n|---|---|\n| Pattern | Flow |\n"
        errors, _ = validator.validate(text)
        self.assertTrue(any("Pipeline" in error for error in errors))

    def test_external_image_generation_fails(self):
        rows = "\n".join(f"| {field} | value |" for field in validator.FIELDS)
        rows = rows.replace("| Pipeline | value |", "| Pipeline | Image generation PNG |")
        text = f"| Field | Decision |\n|---|---|\n{rows}\n\n## Edges and relationships\n\n- A → B\n\n- Audience: client\n"
        errors, _ = validator.validate(text)
        self.assertTrue(any("cannot use image generation" in error for error in errors))


if __name__ == "__main__":
    unittest.main()

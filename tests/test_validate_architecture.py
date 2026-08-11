import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "skills/building-production-grade-skills/scripts/validate_architecture.py"


def load_module():
    spec = importlib.util.spec_from_file_location("validate_architecture", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ValidateArchitectureTests(unittest.TestCase):
    def make_skill(self, root: Path, description="Use when building multi-artifact domain skills.") -> Path:
        skill = root / "demo-skill"
        (skill / "references").mkdir(parents=True)
        (skill / "templates").mkdir()
        (skill / "evals/rubrics").mkdir(parents=True)
        (skill / "SKILL.md").write_text(
            f"---\nname: demo-skill\ndescription: {description}\n---\n\n"
            "Read [domain routing](references/domain-routing.md).\n"
            "Use templates/artifact-schema.json as the canonical source.\n"
            "Connector unavailable fallback: continue with user-provided material.\n",
            encoding="utf-8",
        )
        (skill / "references/domain-routing.md").write_text("# Routing\n", encoding="utf-8")
        (skill / "templates/artifact-schema.json").write_text(json.dumps({"outputs": ["a", "b"]}), encoding="utf-8")
        (skill / "evals/rubrics/shared.csv").write_text("criterion,description\nshared,works\n", encoding="utf-8")
        (skill / "evals/rubrics/domain.csv").write_text("criterion,description\ndomain,works\n", encoding="utf-8")
        return skill

    def test_complete_package_has_no_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = self.make_skill(Path(tmp))
            self.assertEqual(load_module().validate_skill(skill), [])

    def test_description_requires_use_when_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = self.make_skill(Path(tmp), "Builds domain skills.")
            self.assertIn("description must contain 'Use when'", load_module().validate_skill(skill))

    def test_missing_referenced_file_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = self.make_skill(Path(tmp))
            (skill / "references/domain-routing.md").unlink()
            errors = load_module().validate_skill(skill)
            self.assertIn("missing referenced file: references/domain-routing.md", errors)

    def test_connector_requires_unavailable_fallback(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = self.make_skill(Path(tmp))
            path = skill / "SKILL.md"
            path.write_text(path.read_text(encoding="utf-8").replace("Connector unavailable fallback: continue with user-provided material.\n", "Use a Connector.\n"), encoding="utf-8")
            self.assertIn("connector use requires an unavailable fallback", load_module().validate_skill(skill))


if __name__ == "__main__":
    unittest.main()

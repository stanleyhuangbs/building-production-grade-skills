import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "skills/building-production-grade-skills/scripts/check_artifact_consistency.py"


def load_module():
    spec = importlib.util.spec_from_file_location("check_artifact_consistency", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ArtifactConsistencyTests(unittest.TestCase):
    def fixture(self, root: Path):
        (root / "deck.html").write_text("<h1>AI Basics</h1>", encoding="utf-8")
        (root / "course.pdf").write_bytes(b"pdf")
        canonical = {
            "metadata": {"title": "AI Basics", "duration_minutes": 90},
            "shared": {"task_brief": "Task, context, material, tools, acceptance"},
            "artifacts": ["deck.html", "course.pdf"],
        }
        manifest = {
            "metadata": {"title": "AI Basics", "duration_minutes": 90},
            "required_outputs": ["deck.html", "course.pdf"],
            "shared_ids": ["task_brief"],
            "provenance": [{"source": "canonical", "license": "original"}],
        }
        canonical_path = root / "course.json"
        manifest_path = root / "manifest.json"
        canonical_path.write_text(json.dumps(canonical), encoding="utf-8")
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        return canonical_path, manifest_path

    def test_complete_package_has_no_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            canonical, manifest = self.fixture(Path(tmp))
            self.assertEqual(load_module().check_consistency(canonical, manifest), [])

    def test_missing_output_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            canonical, manifest = self.fixture(root)
            (root / "course.pdf").unlink()
            self.assertIn("missing required output: course.pdf", load_module().check_consistency(canonical, manifest))

    def test_unresolved_shared_id_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            canonical, manifest = self.fixture(root)
            data = json.loads(manifest.read_text())
            data["shared_ids"].append("unknown")
            manifest.write_text(json.dumps(data), encoding="utf-8")
            self.assertIn("unresolved shared id: unknown", load_module().check_consistency(canonical, manifest))

    def test_metadata_drift_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            canonical, manifest = self.fixture(root)
            data = json.loads(manifest.read_text())
            data["metadata"]["duration_minutes"] = 60
            manifest.write_text(json.dumps(data), encoding="utf-8")
            self.assertIn("metadata drift: duration_minutes", load_module().check_consistency(canonical, manifest))


if __name__ == "__main__":
    unittest.main()

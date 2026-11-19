"""Release-channel rendering keeps the shared and private catalogs separate."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("render_registry", ROOT / "scripts/render_registry.py")
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)


class RegistryRenderingTests(unittest.TestCase):
    def test_release_channels_have_identical_apps_and_different_refs(self):
        catalog = json.loads((ROOT / "catalog.json").read_text())
        stable = renderer.render(catalog, "latest")
        development = renderer.render(catalog, "next")
        self.assertEqual(len(stable), 22)
        self.assertNotIn("workspace-switcher", {a["name"] for a in stable})
        self.assertFalse(any("kiro-crew-solutions" in a["gitUrl"] for a in stable))
        self.assertNotIn("agent-bench", {a["name"] for a in stable})
        self.assertFalse(any("agent-bench" in a["gitUrl"] for a in stable))
        self.assertEqual([a["name"] for a in stable], [a["name"] for a in development])
        self.assertEqual({a["branch"] for a in stable}, {"latest"})
        self.assertEqual({a["branch"] for a in development}, {"next"})
        self.assertTrue({"kiro-crew-hello", "onboarding", "registry-management", "personal-hub", "history-bench"} <= {a["name"] for a in stable})

    def test_private_input_does_not_change_shared_catalog(self):
        shared = (ROOT / "app-registry.json").read_bytes()
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            catalog = folder / "catalog.json"
            output = folder / "private-registry.json"
            catalog.write_text(json.dumps([{"name":"example", "repo":"https://github.com/example/example.git"}]))
            subprocess.run([sys.executable, str(ROOT / "scripts/render_registry.py"), "--catalog", str(catalog), "--channel", "latest", "--output", str(output)], check=True, capture_output=True)
            self.assertEqual(json.loads(output.read_text())[0]["branch"], "latest")
        self.assertEqual((ROOT / "app-registry.json").read_bytes(), shared)

    def test_invalid_channel_is_rejected(self):
        with self.assertRaises(ValueError):
            renderer.render([], "feature")

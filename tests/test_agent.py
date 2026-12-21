"""检验另一台机器上的 Agent 能否只按公开入口定位和做无写入预检。"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from common.catalog import ROOT


def query(*args):
    output = subprocess.check_output(
        [sys.executable, "-B", "-m", "common", *args], cwd=ROOT, text=True
    )
    return json.loads(output)


class AgentEntry(unittest.TestCase):
    def test_self_contained_instructions(self):
        for profile in query("list")["profiles"]:
            out = query("guide", profile["id"])
            self.assertEqual(out["doc"], profile["doc"])
            self.assertTrue((ROOT / out["first_read"]).is_file())
            self.assertNotIn("sha256", out["instructions"])
            self.assertIn(profile["id"], out["instructions"])
            self.assertGreater(len(out["instructions"]), 300)

    def test_stack_in_an_empty_location(self):
        with tempfile.TemporaryDirectory() as work:
            destination = Path(work) / "new model store"
            p = query("plan", "amphion-voice", "--store", str(destination))
            self.assertTrue(p["private_adapter"])
            self.assertEqual(p["missing"], 198)
            self.assertEqual(p["bytes"], p["missing_bytes"])
            self.assertEqual(set(p["ports"]), {9300, 8795, 8796})
            self.assertEqual(len(p["sources"]), 4)
            self.assertFalse(destination.exists())

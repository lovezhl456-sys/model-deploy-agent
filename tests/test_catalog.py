import ast
import re
import subprocess
import unittest

from common.catalog import ROOT, artifacts, catalog, relative, validate


class Cards(unittest.TestCase):
    def setUp(self):
        self.cards = catalog()

    def test_inventory(self):
        models = [m for m in self.cards.values() if "sources" in m]
        self.assertEqual((len(models), len(self.cards)), (15, 18))
        self.assertEqual(sum(len(x["files"]) for m in models for x in m["sources"]), 252)
        for card in self.cards.values():
            self.assertIn("(" + card["doc"] + ")", (ROOT / "README.md").read_text())

    def test_dependencies(self):
        for name, count in [("fish-voice",144), ("amphion-voice",198), ("moss-turn",40),
                            ("amphion",172), ("cosyvoice",6)]:
            paths = [a["name"] for a in artifacts(self.cards, name)]
            self.assertEqual((len(paths),len(set(paths))), (count,count))
        self.assertTrue(any("/mmproj-" in r["name"] for r in artifacts(self.cards,"thinker")))

    def test_lock_failures(self):
        for value in ("../test", "/tmp", "dir//file", "model?query", "a/.git/config", "a\\b"):
            with self.assertRaises(ValueError):
                relative(value)
        s = self.cards["silero"]["sources"][0]
        for change in [dict(revision="main"),dict(provider="local"),dict(repository="a/../b"),
                       dict(files=[dict(s["files"][0], sha256="bad")])]:
            with self.assertRaises(ValueError):
                validate(dict(s,**change))

    def test_docs(self):
        for page in ROOT.rglob("*.md"):
            if ".git" in page.parts:
                continue
            source = page.read_text()
            self.assertEqual(source.count("```") % 2, 0, page.name)
            for address in re.findall(r"\]\(([^)]+)\)", source):
                if address.startswith("https://"):
                    continue
                dest=(page.parent / address.partition("#")[0]).resolve()
                self.assertTrue(dest.is_relative_to(ROOT) and dest.is_file(), (page.name,address))
            for shell in re.findall(r"^```bash\n(.*?)^```", source, re.S|re.M):
                subprocess.run(["bash","-n"], input=shell, text=True, check=True)
                for code in re.findall(r"<<'PY(?:CODE)?'\n(.*?)^PY(?:CODE)?$", shell, re.S|re.M):
                    ast.parse(code, filename=page.name)
        subprocess.run(["bash","-n",str(ROOT / "common/env.sh")], check=True)

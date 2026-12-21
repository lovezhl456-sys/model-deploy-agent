import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from common.catalog import ROOT
from common.store import check, install, inspect, store_path, target


class StoreSafety(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.base = Path(work.name).resolve() / "store"
        self.row = dict(name="example/test.bin", size=4, sha256=hashlib.sha256(b"test").hexdigest())
        self.dst = target(self.base, self.row)

    def test_no_replace(self):
        install(self.base,self.row,lambda _,p:p.write_bytes(b"test"))
        self.assertEqual(check(self.dst,self.row),"ok")
        self.dst.write_bytes(b"else")
        self.assertEqual(inspect(self.base,[self.row])[1],["example/test.bin"])
        with self.assertRaises(FileExistsError):
            install(self.base,self.row,lambda _,p:p.write_bytes(b"test"))
        self.assertEqual(self.dst.read_bytes(),b"else")

    def test_partial(self):
        for data in (b"t", b"xxxx", b"extra"):
            with self.assertRaises(ValueError):
                install(self.base,self.row,lambda _,p:p.write_bytes(data))
            self.assertFalse(self.dst.exists())

    def test_path_escape(self):
        self.base.mkdir()
        (self.base / "example").symlink_to(self.base.parent, target_is_directory=True)
        with self.assertRaises(ValueError):
            target(self.base,self.row)
        for path in [ROOT, ROOT / "cache", Path.home(), Path("relative")]:
            with self.assertRaises(ValueError):
                store_path(path, ROOT)

    def invoke(self, *args):
        p=subprocess.run([sys.executable,"-B","-m","common",*args,"--store",str(self.base)],
                         cwd=ROOT,capture_output=True,text=True)
        return p.returncode, json.loads(p.stdout)

    def test_cli_dry_run(self):
        code, out = self.invoke("plan", "fish-voice")
        self.assertEqual((code,out["missing"],out["private_adapter"]),(0,144,True))
        self.assertEqual(self.invoke("verify","silero")[0],3)
        self.assertEqual(self.invoke("fetch","silero","--confirm","other")[0],2)
        self.assertEqual(self.invoke("plan","unknown")[0],2)
        self.assertFalse(self.base.exists())

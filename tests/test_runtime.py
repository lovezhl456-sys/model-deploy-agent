import tempfile
import unittest
from pathlib import Path

from common.adapter import archive
from common.catalog import catalog
from common.probe import probe


class RuntimeChecks(unittest.TestCase):
    def test_wrong_bundle(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"wrong.zip"
            p.write_bytes(b"not the adapter")
            with self.assertRaises(ValueError):
                archive(p)

    def test_health_contract(self):
        cards=catalog()
        for key in ("amphion-voice","fish-voice","moss-turn"):
            c=cards[key]
            services={
                9300:dict(ok=True, model="fishaudio/realtime1-mini-atd", tick_ms=320, sessions=0,
                          text_bits=c["atd_bits"]),
                8795:dict(ok=True, service="fish-realtime-mac", thinker=c["engine"], sessions=0,
                          text_bits=c["text_bits"], generations=0, evaluation_policies=c["policies"],
                          tts="mlx-community/Kokoro-82M-bf16" if c["policies"] else "macOS Tingting",
                          reader="SenseVoiceSmall-int8"),
                8796:dict(ok=True, service="amphion-live-mac", model=c["engine"], sessions=0, generations=0)
            }
            code, payload=probe(c,services.get)
            self.assertTrue(code==0 and payload["idle"])
            services[9300]["sessions"]=1
            self.assertFalse(probe(c,services.get)[1]["idle"])
            services[9300]["text_bits"]=0
            self.assertEqual(probe(c,services.get)[0],3)
            self.assertEqual(probe(c,lambda _: {})[0],3)

    def test_wrong_profile(self):
        with self.assertRaises(ValueError):
            probe(catalog()["atd"])

import shutil
import tempfile
import unittest
from pathlib import Path
from prompt_vault import ROOT, verify


class TestPromptVault(unittest.TestCase):
    def test_catalog(self):
        current, blobs = verify()
        self.assertEqual(len(blobs), 2)
        self.assertEqual(len(current), 1)
        self.assertEqual(current, {("EVENT", "4.3.2")})
        self.assertEqual((ROOT / "VERSION").read_text().strip(), "4.3.2")
        versions = {v["version"]: v["prompt_sha256"] for v, _ in blobs}
        self.assertEqual(versions, {
            "2026-12-13": "a244466dcf1c107b316eceb46afebddc1670d049dc9236fe51385bf5f4d41a87",
            "4.3.2": "da6841dbec7deab90539d7c4a16be46b5ad03263ec3c6377ea1fb0661270fae1",
        })

    def test_reject_plaintext(self):
        with tempfile.TemporaryDirectory() as work:
            tmp = Path(work)
            shutil.copytree(ROOT / "prompts", tmp / "prompts")
            (tmp / "prompts" / "example.txt").write_text("synthetic")
            with self.assertRaisesRegex(ValueError, "plaintext"):
                verify(tmp)

    def test_reject_changed_record(self):
        with tempfile.TemporaryDirectory() as work:
            tmp = Path(work)
            shutil.copytree(ROOT / "prompts", tmp / "prompts")
            f = next((tmp / "prompts").rglob("prompt.enc"))
            f.write_bytes(f.read_bytes() + b"X")
            with self.assertRaisesRegex(ValueError, "Changed ciphertext"):
                verify(tmp)

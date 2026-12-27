import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OLD_MARK = "ig" + "nius"


class TestVbotV3(unittest.TestCase):
    def test_cad_package_and_hygiene(self):
        self.assertTrue((ROOT / "vbot-v3-assembly.step").is_file())
        self.assertGreaterEqual(len(list(ROOT.glob("*.stl"))), 4)
        txt = (ROOT / "README_MANUFACTURER.txt").read_text(encoding="utf-8")
        self.assertNotIn(OLD_MARK, txt.lower())


if __name__ == "__main__":
    unittest.main()

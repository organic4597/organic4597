"""Regression checks for the assembled public profile; no network required."""
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from render_terminal import AWARDS, ROOT, build_outputs, readme_terminal

NS = {"s": "http://www.w3.org/2000/svg"}
XLINK = "{http://www.w3.org/1999/xlink}href"


class TerminalTests(unittest.TestCase):
    def test_shared_surface_and_content(self):
        result = build_outputs([{"stargazers_count": 13, "forks_count": 4}])
        portrait = (ROOT / "assets" / "portrait.txt").read_text(encoding="utf-8").splitlines()
        for name in ("terminal.svg", "terminal-compact.svg"):
            with self.subTest(name=name):
                root = ET.fromstring(result[name])
                art = root.find(".//s:g[@id='art']", NS)
                self.assertEqual(["".join(row.itertext()) for row in art], portrait)
                face = root.find(".//s:g[@id='readout']", NS)
                self.assertEqual(face.find("s:use", NS).get(XLINK), "#art")
                texts = [t.text for t in face.findall("s:text", NS)]
                for award in AWARDS:
                    self.assertIn(award, texts)
                stats = [t.text for t in face.findall("s:text[@class='stat']", NS)]
                self.assertEqual(stats, ["1", "13", "4"])
                mask = root.find(".//s:mask[@id='phosphor']/s:use", NS)
                self.assertEqual(mask.get(XLINK), "#readout")
                self.assertIn("prefers-reduced-motion", result[name])
                self.assertFalse(root.findall(".//s:script", NS))
                self.assertFalse(root.findall(".//s:image", NS))
        for award in AWARDS:
            self.assertIn(award, result["terminal.txt"])
        self.assertNotIn("<table", readme_terminal())
        self.assertEqual(readme_terminal().count("<img "), 1)
        self.assertIn("max-width: 640px", readme_terminal())


if __name__ == "__main__":
    unittest.main()

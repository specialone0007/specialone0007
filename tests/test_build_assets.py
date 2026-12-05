"""Checks for scripts/build_assets.py. Run: python -m unittest discover -s tests"""
import re
import sys
import unittest
import xml.dom.minidom
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_assets  # noqa: E402


def style_of(svg):
    return re.search(r"<style>(.*?)</style>", svg, re.S).group(1)


class BannerTest(unittest.TestCase):
    def test_parses_as_xml(self):
        for theme, t in build_assets.THEMES.items():
            with self.subTest(theme=theme):
                xml.dom.minidom.parseString(build_assets.banner(t))

    def test_every_animation_has_keyframes(self):
        for theme, t in build_assets.THEMES.items():
            with self.subTest(theme=theme):
                css = style_of(build_assets.banner(t))
                used = {n.strip() for names in re.findall(r"animation-name:\s*([^;]+);", css)
                        for n in names.split(",")}
                defined = set(re.findall(r"@keyframes\s+([\w-]+)", css))
                self.assertTrue(used)
                self.assertEqual(used - defined, set(), "animation-name with no @keyframes")
                self.assertEqual(defined - used, set(), "@keyframes nothing uses")

    def test_every_class_has_a_rule(self):
        for theme, t in build_assets.THEMES.items():
            with self.subTest(theme=theme):
                svg = build_assets.banner(t)
                # drop the keyframes so a percentage like "3.1%" is not read as a class
                rules = re.sub(r"@keyframes\s+[\w-]+\s*\{(?:[^{}]|\{[^{}]*\})*\}", "", style_of(svg))
                styled = set(re.findall(r"\.([A-Za-z][\w-]*)", rules))
                used = {c for attr in re.findall(r'class="([^"]+)"', svg) for c in attr.split()}
                self.assertEqual(used - styled, set(), "class in the markup with no style rule")

    def test_committed_banners_match_the_script(self):
        for theme, t in build_assets.THEMES.items():
            with self.subTest(theme=theme):
                committed = (ROOT / "assets" / f"header-{theme}.svg").read_text(encoding="utf-8")
                self.assertEqual(build_assets.banner(t), committed,
                                 "run python scripts/build_assets.py and commit assets/")


if __name__ == "__main__":
    unittest.main()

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


class TileTest(unittest.TestCase):
    def tiles(self):
        for theme, t in build_assets.THEMES.items():
            for i, (slug, *rest) in enumerate(build_assets.TILES):
                yield theme, slug, rest[2], build_assets.tile(t, *rest, wait=build_assets.tile_wait(i))

    def test_parses_as_xml(self):
        for theme, slug, _, svg in self.tiles():
            with self.subTest(theme=theme, tile=slug):
                xml.dom.minidom.parseString(svg)

    def test_every_figure_takes_a_turn(self):
        for theme, slug, figures, svg in self.tiles():
            with self.subTest(theme=theme, tile=slug):
                css = style_of(svg)
                self.assertEqual(len(re.findall(r'class="fg f\d+"', svg)), len(figures))
                for k in range(len(figures)):
                    self.assertIn(f".f{k} {{ animation-name: fig{k}; }}", css)
                    self.assertIn(f"@keyframes fig{k} ", css)

    def test_the_first_figure_shows_without_motion(self):
        for theme, slug, _, svg in self.tiles():
            with self.subTest(theme=theme, tile=slug):
                css = style_of(svg)
                self.assertIn(".fg { opacity: 0;", css)
                self.assertIn(".f0 { opacity: 1; }", css)
                self.assertIn("prefers-reduced-motion: reduce", css)

    def test_the_loop_opens_and_closes_on_the_first_figure(self):
        for theme, slug, _, svg in self.tiles():
            with self.subTest(theme=theme, tile=slug):
                shown = "{ opacity: 1; transform: translateY(0); }"
                first = next(line.strip() for line in style_of(svg).splitlines() if "@keyframes fig0 " in line)
                self.assertRegex(first, r"^@keyframes fig0 \{ 0%, [\d.]+% " + re.escape(shown))
                self.assertTrue(first.endswith("100% " + shown + " }"))

    def test_committed_tiles_match_the_script(self):
        for theme, slug, _, svg in self.tiles():
            with self.subTest(theme=theme, tile=slug):
                committed = (ROOT / "assets" / f"tile-{slug}-{theme}.svg").read_text(encoding="utf-8")
                self.assertEqual(svg, committed, "run python scripts/build_assets.py and commit assets/")


if __name__ == "__main__":
    unittest.main()

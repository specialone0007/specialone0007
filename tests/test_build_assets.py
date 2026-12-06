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


def figure_track(css, k):
    """One figure's keyframes as (percent, vertical offset in px, holds until the next frame) in order."""
    body = next(line for line in css.splitlines() if f"@keyframes fig{k} " in line)
    track = []
    for stops, rule in re.findall(r"([\d.%, ]+) \{ ([^}]*) \}", body.split("{", 1)[1]):
        y = float(re.search(r"translateY\((-?[\d.]+)", rule).group(1))
        track += [(float(stop.strip().rstrip("%")), y, "step-end" in rule) for stop in stops.split(",")]
    return track


def offset_at(track, at):
    """Where a figure is at `at` percent of the loop. Every figure moves on the same curve, so a straight
    line between two frames keeps their distance and order right."""
    for (p0, y0, holds), (p1, y1, _) in zip(track, track[1:]):
        if p0 <= at <= p1:
            if holds or p1 == p0:
                return y1 if at == p1 else y0
            return y0 + (y1 - y0) * (at - p0) / (p1 - p0)
    raise AssertionError(f"no frame covers {at}%")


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

    def test_the_dollar_is_hidden_without_motion(self):
        for theme, t in build_assets.THEMES.items():
            with self.subTest(theme=theme):
                rule = re.search(r"\.plus \{([^}]*)\}", style_of(build_assets.banner(t))).group(1)
                self.assertIn("opacity: 0;", rule)

    def test_a_wipe_starts_again_in_one_step(self):
        for theme, t in build_assets.THEMES.items():
            css = style_of(build_assets.banner(t))
            for name in ["bar1", "bar2", "bar3", "stripe", "num"]:
                with self.subTest(theme=theme, wipe=name):
                    frames = next(line for line in css.splitlines() if f"@keyframes {name} " in line)
                    # full and faded out at 3%, empty at 3.1%: nothing may be drawn between the two
                    self.assertRegex(frames, r" 3% \{[^}]*opacity: 0; animation-timing-function: step-end; \} 3\.1%")

    def test_committed_banners_match_the_script(self):
        for theme, t in build_assets.THEMES.items():
            with self.subTest(theme=theme):
                committed = (ROOT / "assets" / f"header-{theme}.svg").read_text(encoding="utf-8")
                self.assertEqual(build_assets.banner(t), committed,
                                 "run python scripts/build_assets.py and commit assets/")


class TileTest(unittest.TestCase):
    def tiles(self):
        for theme, t in build_assets.THEMES.items():
            for slug, *rest in build_assets.TILES:
                yield theme, slug, rest[2], build_assets.tile(t, *rest)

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

    def test_figures_roll_one_at_a_time(self):
        roll = build_assets.ROLL
        for theme, slug, figures, svg in self.tiles():
            with self.subTest(theme=theme, tile=slug):
                tracks = [figure_track(style_of(svg), k) for k in range(len(figures))]
                for step in range(0, 100 * 20 + 1):
                    at = step / 20
                    seen = sorted(y for y in (offset_at(track, at) for track in tracks) if abs(y) < roll)
                    self.assertIn(len(seen), (1, 2), f"{len(seen)} figures in the window at {at}%")
                    if len(seen) == 2:
                        self.assertAlmostEqual(seen[1] - seen[0], roll, msg=f"figures overlap at {at}%")

    def test_figures_sit_behind_the_window(self):
        roll = build_assets.ROLL
        for theme, slug, figures, svg in self.tiles():
            with self.subTest(theme=theme, tile=slug):
                doc = xml.dom.minidom.parseString(svg)
                window = next(c for c in doc.getElementsByTagName("clipPath") if c.getAttribute("id") == "win")
                height = int(window.getElementsByTagName("rect")[0].getAttribute("height"))
                # no taller than the roll plus a little headroom, or a waiting figure would show
                self.assertIn(height - roll, (0, 1, 2))
                clipped = [g for g in doc.getElementsByTagName("g") if g.getAttribute("clip-path") == "url(#win)"]
                self.assertEqual(len(clipped), 1)
                inside = [g for g in clipped[0].getElementsByTagName("g") if g.getAttribute("class").startswith("fg ")]
                self.assertEqual(len(inside), len(figures))

    def test_committed_tiles_match_the_script(self):
        for theme, slug, _, svg in self.tiles():
            with self.subTest(theme=theme, tile=slug):
                committed = (ROOT / "assets" / f"tile-{slug}-{theme}.svg").read_text(encoding="utf-8")
                self.assertEqual(svg, committed, "run python scripts/build_assets.py and commit assets/")


if __name__ == "__main__":
    unittest.main()

"""Keeps the README, tools/draw_pictures.py and the saved pictures in step. Run: python -m unittest discover -s tests

It needs no browser. The words in a picture are saved as shapes, so only the number, the order and the colour of its texts are
compared, not their letters, size or place. Draw a picture again after you move or change a text in it. The title and the
description, which repeat most of the words, are compared in full.
"""
import re
import sys
import unittest
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / ".github" / "assets"
sys.path.insert(0, str(ROOT / "tools"))

import draw_pictures  # noqa: E402
from kit import Outline, Picture  # noqa: E402

README = (ROOT / "README.md").read_text(encoding="utf-8")
FIGURE = r"\d[\d,.]*\d[+%KM]*|\d[+%KM]*"


def pictures():
    """Every picture of the script, under the name of its file."""
    found = {}
    for name, draw in draw_pictures.PICTURES.items():
        drawn = draw()
        found.update({name: drawn} if isinstance(drawn, Picture) else {f"{name}-wide": drawn[0], f"{name}-narrow": drawn[1]})
    return found


def without_letters(code):
    """The lines of a picture. Only a text starts its path with a small m, and the path holds its letters, size and place."""
    return re.sub(r'd="(m[^"]*)?"', 'd=""', code).splitlines()


class NoLetters(Outline):
    """Stands in for the shapes of a text, which only the browser can make."""

    def __init__(self):
        self.commands, self.width = [], 0


class PicturesTest(unittest.TestCase):
    def test_the_readme_names_exactly_the_saved_pictures(self):
        named = set(re.findall(r"\.github/assets/([\w.-]+)", README))
        saved = {file.name for file in ASSETS.iterdir()}
        self.assertEqual(named, saved)
        self.assertEqual(saved, {f"{name}.svg" for name in pictures()})

    def test_the_saved_pictures_match_the_script(self):
        for name, picture in pictures().items():
            with self.subTest(name):
                expected = picture.svg({text: NoLetters() for text in picture.texts()})
                saved = (ASSETS / f"{name}.svg").read_text(encoding="utf-8")
                self.assertEqual(without_letters(saved), without_letters(expected))

    def test_the_alt_texts_have_the_figures_of_their_pictures(self):
        drawn = pictures()
        images = re.findall(r'<img src="\.github/assets/([\w-]+)\.svg"[^>]* alt="([^"]*)"', README)
        self.assertEqual(len(images), len(draw_pictures.PICTURES))
        for name, alt in images:
            with self.subTest(name):
                self.assertLessEqual(set(re.findall(FIGURE, drawn[name].desc)), set(re.findall(FIGURE, unescape(alt))))

    def test_a_figure_is_the_same_everywhere_on_the_page(self):
        for what in ("automated tests", "downloads", "beta users"):
            with self.subTest(what):
                found = re.findall(rf"({FIGURE}) {what}", README)
                self.assertGreater(len(found), 1)
                self.assertEqual(len(set(found)), 1, found)

    def test_every_section_title_is_a_heading(self):
        headings = re.findall(r'<h3 id="[\w-]+">.*?/section-([\w-]+)-wide\.svg.*?</h3>', README, re.S)
        self.assertEqual(headings, list(draw_pictures.SECTIONS))


if __name__ == "__main__":
    unittest.main()

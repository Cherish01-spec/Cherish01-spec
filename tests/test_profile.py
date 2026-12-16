import sys
import unittest
from unittest.mock import patch, Mock
from pathlib import Path
from html import unescape
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_profile import build, PROFILE, read
from fetch_contributions import fetch_days, compute_current_streak
from render_languages_svg import allocate


class ProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = build()

    def test_preserved_content(self):
        text = unescape(self.files["README.md"])
        for value in (
            PROFILE["bio"] + PROFILE["skills"] + sum(PROFILE["experience"], [])
        ):
            self.assertIn(value, text)
        log = read("data/public-log.json")
        self.assertEqual(6 + len(log), text.count("<a href="))
        self.assertEqual(len(set(r["date"][:4] for r in log)), text.count("<details>"))
        for row in log:
            section = text.split("<strong>" + row["date"][:4] + "</strong>")[1].split(
                "</details>"
            )[0]
            self.assertIn(row["sha"], section)
        self.assertEqual(15, text.count("<picture>"))
        for project in PROFILE["projects"]:
            self.assertIn("github.com/Cherish01-spec/" + project[0], text)

    def test_squares(self):
        for theme in ("dark", "light"):
            art = self.files[f"assets/{theme}/header.svg"]
            self.assertEqual(96, art.count('xml:space="preserve"'))
            self.assertIn("$ git log", art)
            self.assertNotIn("Public commits", art)
            self.assertNotIn("@Cherish01-spec", art)
            for layout in ("", "mobile/"):
                grid = self.files[f"assets/{theme}/{layout}languages.svg"]
                self.assertEqual(100, grid.count('class="pop"'))
                stack = self.files[f"assets/{theme}/{layout}stack.svg"]
                self.assertEqual(26, stack.count('class="flip"'))
                self.assertEqual(24, stack.count("data:image/svg+xml"))
                self.assertNotIn('<rect x="24" y="80"', stack)
        self.assertEqual([34, 33, 33], allocate([1, 1, 1]))

    def test_streak(self):
        data = read("data/contributions.json")
        s = self.files["contrib-heatmap.svg"]
        self.assertEqual(data["longest_streak"]["length"], s.count('class="highlight"'))
        self.assertEqual(len(data["days"]), s.count('class="pop"'))
        self.assertEqual(
            (1, "yesterday", "yesterday"),
            compute_current_streak(
                [dict(date="yesterday", count=1), dict(date="today", count=0)]
            ),
        )

    @patch("fetch_contributions.requests.get")
    def test_missing_tooltip(self, get):
        get.return_value = Mock(
            text='<table><tr><td class="ContributionCalendar-day" data-date="2026-01-01"></td></tr></table>'
        )
        with self.assertRaises(ValueError):
            fetch_days()

    @patch("fetch_contributions.fetch_days", side_effect=TimeoutError)
    def test_failure_leaves_assets_unchanged(self, days):
        with self.assertRaises(TimeoutError):
            build(True)
        self.assertEqual(self.files, build())

    def test_motion(self):
        for name, svg in self.files.items():
            if not name.endswith(".svg"):
                continue
            root = ET.fromstring(svg)
            self.assertEqual("still", root.attrib["id"])
            for r in root.findall(".//{*}rect"):
                self.assertNotEqual(
                    (root.get("width"), root.get("height")),
                    (r.get("width"), r.get("height")),
                )
            self.assertIn("svg:target", svg)
            self.assertIn("infinite both", svg)
            self.assertIn("#still", self.files["README.md"])

import sys
import unittest
from unittest.mock import patch, Mock
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from render_stack_svg import TOOLS
from build_profile import build, read
from fetch_contributions import fetch_days, compute_current_streak
from bs4 import BeautifulSoup


class ProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = build()

    def test_showcase(self):
        doc = BeautifulSoup(self.files["README.md"], "html.parser")
        images = doc.select("img")
        self.assertEqual(
            [Path(img["src"]).stem for img in images],
            "hero website internships stack skills cipher cipher-source counter nexuslink nexuslink-source explore linkedin".split(),
        )
        for image in images:
            self.assertTrue(image["alt"])
        root = Path(__file__).resolve().parents[1]
        for name, content in self.files.items():
            if name.startswith("assets/showcase/") or name == "README.md":
                self.assertEqual(content, (root / name).read_text("utf8"), name)
        for link in doc.select("a"):
            self.assertTrue(link["href"].startswith("https://"))
            self.assertIsNotNone(link.find("img"))
        github = "https://github.com/Cherish01-spec"
        self.assertEqual(
            [a["href"] for a in doc.select("a") if a["href"].startswith(github)],
            [
                github + "/Cipher_Ai",
                github + "/YOLO-Object-Detection",
                github + "/nexuslink-url-shortener",
                github + "?tab=repositories",
            ],
        )

    def test_cipher_dashboard(self):
        doc = BeautifulSoup(self.files["README.md"], "html.parser")
        preview = doc.find("img", src="./assets/showcase/cipher.svg")
        links = preview.find_parent("p").find_all("a")
        self.assertEqual(
            [a["href"] for a in links],
            [
                "https://cipher-ai-opal.vercel.app/#login",
                "https://github.com/Cherish01-spec/Cipher_Ai",
            ],
        )
        for prefix, count in [("", 3), ("mobile/", 2)]:
            root = ET.fromstring(self.files[f"assets/showcase/{prefix}cipher.svg"])
            images = root.findall(".//{*}image")
            self.assertEqual(len(images), count)
            for img in images:
                self.assertEqual(img.get("preserveAspectRatio"), "xMidYMin slice")
                self.assertTrue(
                    img.get("{http://www.w3.org/1999/xlink}href").startswith(
                        "data:image/jpeg;base64,"
                    )
                )
            self.assertIn(
                f"assets/showcase/{prefix}cipher.svg#still", self.files["README.md"]
            )

    def test_nexuslink_preview(self):
        doc = BeautifulSoup(self.files["README.md"], "html.parser")
        card = doc.find("img", src="./assets/showcase/nexuslink.svg").find_parent("p")
        self.assertEqual(
            [a["href"] for a in card.find_all("a")],
            [
                "https://nexuslink-url-shortener.vercel.app/",
                "https://github.com/Cherish01-spec/nexuslink-url-shortener",
            ],
        )
        for layout in ("", "mobile/"):
            path = f"assets/showcase/{layout}nexuslink.svg"
            root = ET.fromstring(self.files[path])
            self.assertEqual(len(root.findall(".//{*}image")), 2)
            self.assertIn(path + "#still", self.files["README.md"])

    def test_profile_cards(self):
        from svg_common import PROFILE
        from showcase import STACK

        for prefix in ("assets/showcase/", "assets/showcase/mobile/"):
            cards = [
                ET.fromstring(self.files[prefix + name + ".svg"])
                for name in ("internships", "stack", "skills")
            ]
            text = " ".join(" ".join(card.itertext()) for card in cards)
            for item in PROFILE["skills"] + [
                v for job in PROFILE["experience"] for v in job[:3]
            ]:
                self.assertIn(item, text)
            self.assertEqual(len(cards[0].findall(".//{*}image")), 2)
            self.assertEqual(len(cards[1].findall(".//{*}text")), len(STACK))
        for name, content in self.files.items():
            if name.startswith("assets/showcase/") and "/mobile/" not in name:
                self.assertEqual(ET.fromstring(content).get("width"), "840", name)

    def test_squares(self):
        for theme in ("dark", "light"):
            art = self.files[f"assets/{theme}/header.svg"]
            self.assertEqual(96, art.count('xml:space="preserve"'))
            self.assertIn("$ git log", art)
            self.assertNotIn("Public commits", art)
            self.assertNotIn("@Cherish01-spec", art)
            data = read("data/contributions.json")
            days = [
                d for d in data["days"] if d["date"][:4] == data["range"]["end"][:4]
            ]
            art = ET.fromstring(self.files[f"assets/{theme}/year-calendar.svg"])
            cells = art.findall(".//{*}g")
            self.assertEqual(len(days), len(cells))
            self.assertIn(
                f"{sum(d['count'] for d in days):,} contributions",
                art.find("{*}title").text,
            )
            for day, cell in zip(days, cells):
                self.assertEqual(
                    cell.find("{*}title").text, f"{day['date']} ? {day['count']}"
                )
                if day["count"]:
                    rgb = bytes.fromhex(cell.find("{*}rect").get("fill")[1:])
                    self.assertGreater(rgb[1], max(rgb[0], rgb[2]))

    def test_skill_logos(self):
        for theme in ("light", "dark"):
            for layout in ("", "mobile/"):
                svg = ET.fromstring(self.files[f"assets/{theme}/{layout}stack.svg"])
                labels = svg.findall("{*}text")
                self.assertEqual([t.text for t in labels], list(TOOLS))
                logos = svg.findall("{*}g")
                self.assertEqual(len(logos), len(labels))
                for logo, label in zip(logos, labels):
                    self.assertTrue(
                        logo.findall(".//{*}image") or logo.findall(".//{*}path")
                    )
                    self.assertEqual(label.get("text-anchor"), "middle")

    def test_without_images(self):
        doc = BeautifulSoup(self.files["README.md"], "html.parser")
        for image in doc.select("img"):
            image.replace_with(image["alt"])
        text = doc.get_text(" ", strip=True)
        for term in (
            "Cherish Kumar Satpathy",
            "Python Developer / AI & Machine Learning",
            "LinkedIn",
            "Cipher AI",
            "YOLO Object Detection",
            "Explore All Repositories",
        ):
            self.assertIn(term, text)
        for link in doc.select("a"):
            self.assertTrue(link.get_text(strip=True))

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

    def test_hero_motion(self):
        for layout in ("", "mobile/"):
            svg = self.files[f"assets/showcase/{layout}hero.svg"]
            root = ET.fromstring(svg)
            dots = root.find(".//{*}g[@id='dots']")
            rows = dots.findall("{*}g")
            self.assertGreater(len({r.get("style") for r in rows}), 12)
            self.assertGreater(len(dots.findall(".//{*}circle")), 500)
            self.assertNotIn("translate", svg)
            self.assertNotIn("<filter", svg)
            self.assertIn("prefers-reduced-motion: no-preference", svg)
            self.assertIn("animation-duration: 12s, 6s", svg)
            self.assertIn("#still:target #dots circle", svg)
            circles = dots.findall(".//{*}circle")
            breathing = [c for c in circles if "breathe" in c.get("class", "")]
            self.assertTrue(0 < len(breathing) < len(circles))
            for dot in circles:
                self.assertEqual(bool(dot.get("class")), float(dot.get("opacity")) > 0)
            self.assertFalse(dots.findall(".//{*}text"))
            self.assertIn(
                f"assets/showcase/{layout}hero.svg#still", self.files["README.md"]
            )

    def test_motion(self):
        for name, svg in self.files.items():
            if not name.endswith(".svg"):
                continue
            root = ET.fromstring(svg)
            if name.startswith("assets/showcase/"):
                self.assertIsNone(root.find(".//{*}animate"))
                continue
            self.assertEqual("still", root.attrib["id"])
            for r in root.findall(".//{*}rect"):
                self.assertNotEqual(
                    (root.get("width"), root.get("height")),
                    (r.get("width"), r.get("height")),
                )
            self.assertIn("svg:target", svg)
            self.assertIn("infinite both", svg)

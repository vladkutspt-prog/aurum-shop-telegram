import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://vladkutspt-prog.github.io/aurum-shop-telegram/"


class StorefrontSeoTests(unittest.TestCase):
    def test_homepage_has_metadata_and_store_schema(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        for value in (
            'name="description"',
            f'<link rel="canonical" href="{BASE_URL}">',
            "og:title",
            "ClothingStore",
        ):
            with self.subTest(value=value):
                self.assertIn(value, html)

    def test_public_page_canonicals_match_sitemap(self):
        sitemap = ET.parse(ROOT / "sitemap.xml").getroot()
        namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        urls = {
            node.text
            for node in sitemap.findall("sm:url/sm:loc", namespace)
        }
        expected = {
            BASE_URL,
            f"{BASE_URL}privacy.html",
            f"{BASE_URL}terms.html",
        }
        self.assertEqual(urls, expected)
        for filename, canonical in (
            ("privacy.html", f"{BASE_URL}privacy.html"),
            ("terms.html", f"{BASE_URL}terms.html"),
        ):
            with self.subTest(page=filename):
                html = (ROOT / filename).read_text(encoding="utf-8")
                self.assertIn(f'rel="canonical" href="{canonical}"', html)
                self.assertIn('name="description"', html)

    def test_robots_points_to_sitemap_and_footer_remains_hidden(self):
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn(f"Sitemap: {BASE_URL}sitemap.xml", robots)
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn(".site-footer {", html)
        self.assertIn("display: none;", html)

    def test_homepage_displays_its_qr_and_short_link(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        qr = ROOT / "assets" / "qr" / "site.svg"
        self.assertTrue(qr.is_file())
        self.assertIn('src="assets/qr/site.svg"', html)
        self.assertIn("https://is.gd/ySpUnz", html)


if __name__ == "__main__":
    unittest.main()

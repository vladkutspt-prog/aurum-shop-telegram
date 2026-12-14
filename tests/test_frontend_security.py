import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class FrontendSecurityTests(unittest.TestCase):
    def test_catalog_and_cart_text_is_escaped_before_html_rendering(self):
        source = (ROOT / "index.html").read_text(encoding="utf-8")
        for expression in (
            "escapeHtml(item.badge)",
            "escapeHtml(imageUrl)",
            "escapeHtml(fallbackImageUrl)",
            "escapeHtml(item.title)",
            "escapeHtml(item.categoryLabel || item.category)",
            "escapeHtml(item.id)",
            "escapeHtml(c.title)",
            "escapeHtml(c.size)",
            "escapeHtml(c.qty)",
        ):
            with self.subTest(expression=expression):
                self.assertIn(expression, source)

    def test_catalog_images_use_restricted_urls_and_no_inline_error_handler(self):
        source = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('path.startsWith("assets/")', source)
        self.assertIn('url.protocol === "https:"', source)
        self.assertIn('url.hostname === "via.placeholder.com"', source)
        self.assertIn('img.addEventListener("error"', source)
        self.assertNotIn("onerror=", source.lower())


if __name__ == "__main__":
    unittest.main()

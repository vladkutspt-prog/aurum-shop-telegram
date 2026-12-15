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
            "Бердянск",
            "Москва",
            "Яна",
            '"telephone": "+79900096010"',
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

    def test_homepage_has_click_to_call_store_contact(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="tel:+79900096010"', html)
        self.assertIn("+7 990 009-60-10", html)
        self.assertIn("☎</span> Яна: +7 990 009-60-10", html)
        self.assertIn('class="call-contact-link"', html)

    def test_promo_banner_is_text_only_and_order_explanation_is_compact(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="promoBanner"', html)
        self.assertIn('banner.textContent = promo.text.trim()', html)
        self.assertIn('fetch("promo.json?v=" + Date.now()', html)
        self.assertIn("expiresAt <= Date.now()", html)
        self.assertIn("Number.isFinite(expiresAt)", html)
        self.assertIn("Заявка нужна для проверки наличия и расчёта доставки.", html)
        self.assertIn(
            "Заказ и обязанность его оплатить возникают только после согласования "
            "итоговых условий с продавцом и вашего отдельного подтверждения.",
            html,
        )
        self.assertIn("cart-confirmation-hint-icon", html)
        self.assertIn("Это заявка: заказ оформляется после согласования условий", html)
        consent = html.split('<label class="privacy-consent">', 1)[1].split("</label>", 1)[0]
        self.assertIn(
            "Согласен(на) на обработку персональных данных для рассмотрения "
            "заявки и оформления заказа.",
            consent,
        )
        self.assertNotIn("<a ", consent)

    def test_original_brand_logo_is_reused_as_favicon(self):
        logo = ROOT / "assets" / "logo.jpg"
        favicon = ROOT / "favicon.png"
        self.assertTrue(logo.is_file())
        self.assertTrue(favicon.is_file())
        self.assertEqual(favicon.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")
        for filename in ("index.html", "privacy.html", "terms.html"):
            with self.subTest(page=filename):
                html = (ROOT / filename).read_text(encoding="utf-8")
                self.assertIn(
                    '<link rel="icon" href="favicon.png" type="image/png">',
                    html,
                )
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('src="assets/logo.jpg"', homepage)


if __name__ == "__main__":
    unittest.main()

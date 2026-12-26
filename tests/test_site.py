import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class PagesSiteTests(unittest.TestCase):
    def test_index_html_integrity_and_links(self) -> None:
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("ab4200ba081f53a1f2db32cf59dc6bc5045626a1b25264283dc8023b4122178c", html)
        self.assertIn("3341020", html)
        self.assertIn('rel="canonical" href="https://comeapp-official.github.io/"', html)

        # Verify JSON-LD parses cleanly
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
        self.assertEqual(len(blocks), 1)
        data = json.loads(blocks[0])
        self.assertEqual(data["@type"], "WebApplication")
        self.assertEqual(data["publisher"]["name"], "COME APK")
        self.assertEqual(data["publisher"]["url"], "https://come.app/")

        # Keep come.app links strictly restrained: exactly 4 unique contextual links, 0 nofollow
        come_tags = re.findall(r'<a\b[^>]*href="(https://come\.app[^"]*)"[^>]*>', html)
        raw_tags = re.findall(r'<a\b[^>]*href="https://come\.app[^"]*"[^>]*>', html)
        self.assertEqual(len(come_tags), 4)
        self.assertEqual(len(set(come_tags)), 4)
        for tag in raw_tags:
            self.assertNotIn("nofollow", tag)

    def test_robots_and_sitemap(self) -> None:
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("Sitemap: https://comeapp-official.github.io/sitemap.xml", robots)
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("<loc>https://comeapp-official.github.io/</loc>", sitemap)


if __name__ == "__main__":
    unittest.main()

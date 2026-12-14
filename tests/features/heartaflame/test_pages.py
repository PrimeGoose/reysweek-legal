from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[3] / "heartaflame"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        self.urls.extend(value for key, value in attrs if key in {"href", "src"})


class Pages(unittest.TestCase):
    def test_local_links_and_contact(self):
        for name in ("support.html", "privacy.html"):
            html = (ROOT / name).read_text()
            links = Links()
            links.feed(html)
            self.assertIn("https://www.instagram.com/reysweek/", links.urls)
            self.assertIn("privacy.html" if name == "support.html" else "support.html", links.urls)
            for url in links.urls:
                if not url.startswith("https://"):
                    self.assertTrue((ROOT / url).exists(), url)
            self.assertNotIn("<script", html)

    def test_recovery_and_privacy(self):
        for name, terms in {"support.html": ["Restore Purchases", "Rescan library", "one-time", "Sound effects", "Identify with Shazam", "Stats"],
                            "privacy.html": ["StoreKit", "Deleting the app", "backups", "fingerprint", "Shazam", "30 days", "microphone"]}.items():
            for term in terms:
                self.assertIn(term, (ROOT / name).read_text())

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent.parent


class TestWebsite(unittest.TestCase):

    def test_index_exists(self):
        self.assertTrue((ROOT / "index.html").exists())

    def test_about_exists(self):
        self.assertTrue((ROOT / "about.html").exists())

    def test_css_exists(self):
        self.assertTrue((ROOT / "style.css").exists())

    def test_index_uses_css(self):
        content = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="style.css"', content)

    def test_about_uses_css(self):
        content = (ROOT / "about.html").read_text(encoding="utf-8")
        self.assertIn('href="style.css"', content)


if __name__ == "__main__":
    unittest.main()
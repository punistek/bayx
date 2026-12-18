import tempfile
import unittest
from pathlib import Path
from engine.web_panels import parse_betmatik_catalog, render_catalog
from web_panel_update import update

ROOT = "https://example.test/"
CAT = "".join(f'<a class="single-match show" href="channel?id={i}">'
              f'<div class="home">Test Kanal {i}</div></a>' for i in range(1, 4))
BASE = {"version": 1, "panels": [
    {"id": "panel1", "title": "Panel 1", "url": "https://example.test/one"},
    {"id": "panel2", "title": "Panel 2", "url": "https://example.test/two"}]}
CFG = {"catalog_base_url": "https://raw.example.test/main/", "sources": [
    {"id": "panel3", "title": "Yeni", "adapter": "betmatik",
     "base_url": ROOT, "catalog_url": "https://api.example.test/list",
     "min_channels": 2}]}


class WebPanelsTest(unittest.TestCase):
    def test_list(self):
        rows = parse_betmatik_catalog(CAT, ROOT)
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0]["name"], "Test Kanal 1")

    def test_same_origin_only(self):
        bad = '<a class="single-match" href="https://other.test/channel?id=1"><div class="home">Bad</div></a>'
        self.assertEqual(parse_betmatik_catalog(bad, ROOT), [])

    def test_no_duplicates(self):
        self.assertEqual(len(parse_betmatik_catalog(CAT + CAT, ROOT)), 3)

    def test_escaped_html(self):
        value = render_catalog([{"name": 'A < B "X"', "url": ROOT + "channel?id=1&x=2"}])
        self.assertIn('id="channelsSection"', value)
        self.assertIn('class="gold-card"', value)
        self.assertIn('channel-name-txt', value)
        self.assertIn('&lt;', value)
        self.assertIn('&amp;', value)

    def test_preserve_panels_and_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            good = lambda url, headers: CAT if 'api.' in url else '<html></html>'
            result = update(CFG, BASE, tmp, good)
            self.assertEqual(result["panels"][:2], BASE["panels"])
            self.assertEqual(result["panels"][2]["id"], "panel3")
            path = Path(tmp) / "web_panels/panel3.html"
            original = path.read_bytes()
            again = update(CFG, BASE, tmp, lambda url, headers: None)
            self.assertEqual(again["panels"], result["panels"])
            self.assertEqual(path.read_bytes(), original)

    def test_disable(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = update(CFG, BASE, tmp, lambda u, headers: CAT if 'api.' in u else '<html></html>')
            second = update({**CFG, "sources": []}, first, tmp, lambda *a: None)
            self.assertEqual(second["panels"], BASE["panels"])

    def test_no_catalog_no_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(update(CFG, BASE, tmp, lambda u, headers: None)["panels"], BASE["panels"])

    def test_no_probe_no_new_catalog(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = update(CFG, BASE, tmp, lambda u, headers: CAT if 'api.' in u else None)
            self.assertEqual(result["panels"], BASE["panels"])


if __name__ == "__main__":
    unittest.main()

import tempfile
import unittest
from pathlib import Path
from engine.web_panels import (parse_betmatik_catalog, parse_taraftarium_catalog,
                               is_taraftarium_player_page, render_catalog)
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


TARA = "https://player.example.test/"
TARA_CAT = "".join(f'<a class="single-match show" data-matchtype="tv" href="matches?id={i}">'
                   f'<div class="home">Örnek TV {i}</div></a>' for i in range(1, 4))
PLAYER = '<html><body><div id="player"></div><script>new Clappr.Player({});</script></body></html>'
TARA_SOURCE = {"id": "panel4", "title": "Yeni Panel", "adapter": "taraftarium",
               "base_url": TARA, "catalog_url": "https://api.example.test/tara",
               "min_channels": 2}
TARA_CFG = {**CFG, "sources": [*CFG["sources"], TARA_SOURCE]}


class TaraftariumPanelTest(unittest.TestCase):
    def test_tv_catalog(self):
        rows = parse_taraftarium_catalog(TARA_CAT, TARA)
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0], {"name": "Örnek TV 1", "url": TARA + "matches?id=1"})
        self.assertEqual(parse_taraftarium_catalog(TARA_CAT + TARA_CAT, TARA), rows)

    def test_reject_non_tv_test_and_non_player(self):
        rejected = [
            ("test1", "matches?id=test1", "tv"),
            ("Canlı maç", "matches?id=match", "match"),
            ("Other host", "https://other.test/matches?id=3", "tv"),
            ("Wrong page", "channel?id=2", "tv"),
            ("Extra query", "matches?id=2&secret=value", "tv"),
            ("Empty ID", "matches?id=", "tv"),
            ("Media URL", "stream.m3u8?id=1", "tv"),
            ("Insecure", "http://player.example.test/matches?id=2", "tv"),
        ]
        for name, url, typ in rejected:
            html = f'<a class="single-match" data-matchtype="{typ}" href="{url}"><div class="home">{name}</div></a>'
            self.assertEqual(parse_taraftarium_catalog(html, TARA), [], name)

    def test_standalone_page(self):
        self.assertTrue(is_taraftarium_player_page(PLAYER))
        self.assertFalse(is_taraftarium_player_page('<html>error</html>'))
        self.assertFalse(is_taraftarium_player_page(PLAYER.replace('<body>', '<body><header>Site</header>')))
        self.assertFalse(is_taraftarium_player_page(PLAYER.replace('id="player"', 'id="other"')))

    def test_only_panel4_addition_with_panel3_untouched(self):
        with tempfile.TemporaryDirectory() as tmp:
            def original_get(url, headers):
                return CAT if 'api.' in url else '<html></html>'
            first = update(CFG, BASE, tmp, original_get)
            p3 = Path(tmp) / 'web_panels/panel3.html'
            original_bytes = p3.read_bytes()
            # Existing Betmatik request can still fail; new panel independent.
            def getter(url, headers):
                if url == TARA_SOURCE['catalog_url']:
                    return TARA_CAT
                if url.startswith(TARA):
                    return PLAYER
                return None
            second = update(TARA_CFG, first, tmp, getter)
            self.assertEqual(second['panels'][:3], first['panels'])
            self.assertEqual(second['panels'][-1]['id'], 'panel4')
            self.assertEqual(p3.read_bytes(), original_bytes)
            p4 = Path(tmp) / 'web_panels/panel4.html'
            original_p4 = p4.read_bytes()
            third = update(TARA_CFG, second, tmp, lambda u, headers: None)
            self.assertEqual(third['panels'], second['panels'])
            self.assertEqual(p4.read_bytes(), original_p4)

    def test_full_website_rejected_and_existing_panel4_cache_retained(self):
        with tempfile.TemporaryDirectory() as tmp:
            def getter(url, headers):
                return TARA_CAT if url == TARA_SOURCE['catalog_url'] else PLAYER
            cfg = {**CFG, 'sources': [TARA_SOURCE]}
            first = update(cfg, BASE, tmp, getter)
            p4 = Path(tmp) / 'web_panels/panel4.html'
            before = p4.read_bytes()
            def site_get(url, headers):
                return TARA_CAT if url == TARA_SOURCE['catalog_url'] else '<html><header>Website</header></html>'
            second = update(cfg, first, tmp, site_get)
            self.assertEqual(second, first)
            self.assertEqual(p4.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()

import json
import tempfile
import unittest
from pathlib import Path
from engine.web_panels import (parse_betmatik_catalog, parse_taraftarium_catalog,
                               is_taraftarium_player_page, parse_patronhd_catalog,
                               is_patronhd_player_page, parse_selcuk_catalog,
                               is_selcuk_player_page, render_catalog)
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


PATRON = "https://patron.example.test/"
PATRON_SOURCE = {"id": "panel5", "title": "PatronHD", "adapter": "patronhd",
                 "base_url": PATRON, "catalog_url": "https://api.example.test/patron",
                 "min_channels": 2}
PATRON_CFG = {**CFG, "sources": [*TARA_CFG["sources"], PATRON_SOURCE]}
PATRON_CAT = json.dumps([
    {"Mac": "Örnek Kanal 1", "URL": "/ch.html?id=one"},
    {"Mac": "Örnek Kanal 2", "URL": "/ch.html?id=two"},
    {"Mac": "Örnek Kanal 3", "URL": "/ch.html?id=three"},
])


class PatronHDPanelTest(unittest.TestCase):
    def test_json_catalog_and_aliases(self):
        records = json.loads(PATRON_CAT)
        records.extend([records[0], {"Mac": "Alternatif ad", "URL": "/ch.html?id=one"}])
        rows = parse_patronhd_catalog(json.dumps(records), PATRON)
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[0], {"name": "Örnek Kanal 1", "url": PATRON + "ch.html?id=one"})
        self.assertEqual(rows[-1]["url"], rows[0]["url"])

    def test_reject_wrong_json(self):
        for raw in ("", "not json", "<html>403</html>", "{}", "null"):
            self.assertEqual(parse_patronhd_catalog(raw, PATRON), [])

    def test_reject_non_player_urls(self):
        bad = ["https://other.test/ch.html?id=one", "/stream.m3u8?id=one",
               "/channel?id=one", "/ch.html?id=", "/ch.html?id=a&id=b",
               "/ch.html?id=one&token=secret", "http://patron.example.test/ch.html?id=one",
               "/ch.html?id=bad%20id", "https://user:pass@patron.example.test/ch.html?id=one"]
        records = [{"Mac": "Bad", "URL": url} for url in bad]
        records += [{"Mac": "test1", "URL": "/ch.html?id=test"}, None, {"Mac": "Bad", "URL": 1}]
        self.assertEqual(parse_patronhd_catalog(json.dumps(records), PATRON), [])

    def test_standalone_page(self):
        self.assertTrue(is_patronhd_player_page(PLAYER))
        self.assertFalse(is_patronhd_player_page("<html>403</html>"))
        self.assertFalse(is_patronhd_player_page(PLAYER.replace("<body>", "<body><nav>Site</nav>")))

    def test_panel5_only_and_old_caches_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            def initial_get(url, headers):
                if url == CFG["sources"][0]["catalog_url"]:
                    return CAT
                if url == TARA_SOURCE["catalog_url"]:
                    return TARA_CAT
                return PLAYER
            first = update(TARA_CFG, BASE, tmp, initial_get)
            self.assertEqual([r["id"] for r in first["panels"]], ["panel1", "panel2", "panel3", "panel4"])
            paths = [Path(tmp) / f"web_panels/panel{i}.html" for i in (3, 4)]
            old = [p.read_bytes() for p in paths]

            def get5(url, headers):
                if url == PATRON_SOURCE["catalog_url"]:
                    return PATRON_CAT
                if url.startswith(PATRON):
                    return PLAYER
                return None

            second = update(PATRON_CFG, first, tmp, get5)
            self.assertEqual(second["panels"][:4], first["panels"])
            self.assertEqual(second["panels"][-1]["id"], "panel5")
            self.assertEqual([p.read_bytes() for p in paths], old)
            path5 = Path(tmp) / "web_panels/panel5.html"
            old5 = path5.read_bytes()
            third = update(PATRON_CFG, second, tmp, lambda url, headers: None)
            self.assertEqual(third, second)
            self.assertEqual(path5.read_bytes(), old5)
            self.assertEqual([p.read_bytes() for p in paths], old)

    def test_bad_new_player_does_not_activate_without_cache(self):
        cfg = {**CFG, "sources": [PATRON_SOURCE]}
        with tempfile.TemporaryDirectory() as tmp:
            def getter(url, headers):
                return PATRON_CAT if url == PATRON_SOURCE["catalog_url"] else "<html><header>Site</header></html>"
            self.assertEqual(update(cfg, BASE, tmp, getter), BASE)
            self.assertFalse((Path(tmp) / "web_panels/panel5.html").exists())

    def test_bad_refresh_retains_seed(self):
        cfg = {**CFG, "sources": [PATRON_SOURCE]}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "web_panels/panel5.html"
            path.parent.mkdir()
            seed = render_catalog(parse_patronhd_catalog(PATRON_CAT, PATRON))
            path.write_text(seed, encoding="utf-8")
            def getter(url, headers):
                return PATRON_CAT if url == PATRON_SOURCE["catalog_url"] else "<html>403</html>"
            result = update(cfg, BASE, tmp, getter)
            self.assertEqual(result["panels"][-1]["id"], "panel5")
            self.assertEqual(path.read_text(encoding="utf-8"), seed)


SELCUK = "https://selcuk-player.example.test/"
SELCUK_SOURCE = {"id": "panel6", "title": "SelçukSports", "adapter": "selcuksports",
                 "base_url": "https://selcuk.example.test/",
                 "catalog_url": "https://selcuk.example.test/",
                 "player_base_url": SELCUK, "min_channels": 2}
SELCUK_CFG = {**CFG, "sources": [*PATRON_CFG["sources"], SELCUK_SOURCE]}


def selcuk_card(name, url, time="7/24"):
    from html import escape
    return (f'<a href="javascript:void(0);" data-url="{escape(url, quote=True)}">'
            f'<div class="icon"><i class="icon-tv"></i></div>'
            f'<div class="name">{name}</div><time class="time">{time}</time></a>')


SELCUK_CAT = "".join(selcuk_card(f"Örnek TV {i}", SELCUK + f"index.php?id=tv{i}")
                     for i in range(1, 4))


class SelcukPanelTest(unittest.TestCase):
    def test_select_only_724_rows_and_deduplicate(self):
        raw = SELCUK_CAT + SELCUK_CAT + selcuk_card("Maç", SELCUK + "index.php?id=match", "20:00")
        raw += selcuk_card("Undefined TV", "Undefined channel.")
        rows = parse_selcuk_catalog(raw, SELCUK)
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0], {"name": "Örnek TV 1", "url": SELCUK + "index.php?id=tv1"})

    def test_preserve_public_player_fragment_and_escape_html(self):
        from html.parser import HTMLParser
        fragment = "poster=https%3A%2F%2Fimg.example.test%2Fcover.webp&watermark=https%3A%2F%2Fimg.example.test%2Fw.png"
        url = SELCUK + "index.php?id=tv1#" + fragment
        rows = parse_selcuk_catalog(selcuk_card("Kanal 1", url), SELCUK)
        self.assertEqual(rows[0]["url"], url)
        class Cards(HTMLParser):
            def handle_starttag(self, tag, attrs):
                if dict(attrs).get("class") == "gold-card":
                    self.url = dict(attrs).get("data-url")
        rendered = render_catalog(rows)
        parser = Cards()
        parser.feed(rendered)
        self.assertEqual(parser.url, url)
        self.assertIn("&amp;watermark=", rendered)

    def test_reject_invalid_urls_and_unknown_fragment_parameters(self):
        urls = [
            "https://other.test/index.php?id=one", "/index.php?id=one",
            SELCUK + "stream.m3u8?id=one", SELCUK + "index.php?id=",
            SELCUK + "index.php?id=a&id=b", SELCUK + "index.php?id=a&token=x",
            SELCUK + "index.php?id=a#token=x",
            SELCUK + "index.php?id=a#poster=x&poster=y",
            SELCUK + "index.php?id=a#poster",
            "http://selcuk-player.example.test/index.php?id=a",
            "https://user:pass@selcuk-player.example.test/index.php?id=a",
        ]
        self.assertEqual(parse_selcuk_catalog("".join(selcuk_card("Bad", u) for u in urls), SELCUK), [])

    def test_standalone_structural_check(self):
        self.assertTrue(is_selcuk_player_page(PLAYER))
        self.assertTrue(is_selcuk_player_page('<html><body><video></video></body></html>'))
        self.assertFalse(is_selcuk_player_page('<html><div id="player"></div></html>'))
        self.assertFalse(is_selcuk_player_page('<html>403</html>'))
        self.assertFalse(is_selcuk_player_page(PLAYER.replace("<body>", "<body><header>Site</header>")))

    def test_append_panel6_preserves_first_five_and_old_cache_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            def initial_get(url, headers):
                if url == CFG["sources"][0]["catalog_url"]:
                    return CAT
                if url == TARA_SOURCE["catalog_url"]:
                    return TARA_CAT
                if url == PATRON_SOURCE["catalog_url"]:
                    return PATRON_CAT
                return PLAYER
            first = update(PATRON_CFG, BASE, tmp, initial_get)
            self.assertEqual([p["id"] for p in first["panels"]], [f"panel{i}" for i in range(1, 6)])
            paths = [Path(tmp) / f"web_panels/panel{i}.html" for i in (3, 4, 5)]
            before = [p.read_bytes() for p in paths]
            seen = []
            def getter(url, headers):
                if url == SELCUK_SOURCE["catalog_url"]:
                    seen.append(headers)
                    return SELCUK_CAT
                if url.startswith(SELCUK):
                    seen.append(headers)
                    return PLAYER
                return None
            second = update(SELCUK_CFG, first, tmp, getter)
            self.assertEqual(second["panels"][:5], first["panels"])
            self.assertEqual(second["panels"][5]["id"], "panel6")
            self.assertEqual(before, [p.read_bytes() for p in paths])
            self.assertEqual(seen[0], {"Origin": "https://selcuk.example.test", "Referer": SELCUK_SOURCE["base_url"]})
            self.assertEqual(seen[1], {"Referer": SELCUK_SOURCE["base_url"]})
            p6 = Path(tmp) / "web_panels/panel6.html"
            seed = p6.read_bytes()
            third = update(SELCUK_CFG, second, tmp, lambda *a, **kw: None)
            self.assertEqual(third, second)
            self.assertEqual(p6.read_bytes(), seed)
            self.assertEqual(before, [p.read_bytes() for p in paths])

    def test_invalid_player_no_new_catalog(self):
        cfg = {**CFG, "sources": [SELCUK_SOURCE]}
        with tempfile.TemporaryDirectory() as tmp:
            def getter(url, headers):
                return SELCUK_CAT if url == SELCUK_SOURCE["catalog_url"] else "<html>403</html>"
            self.assertEqual(update(cfg, BASE, tmp, getter), BASE)
            self.assertFalse((Path(tmp) / "web_panels/panel6.html").exists())

    def test_invalid_player_keeps_seed(self):
        cfg = {**CFG, "sources": [SELCUK_SOURCE]}
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "web_panels/panel6.html"
            p.parent.mkdir()
            seed = render_catalog(parse_selcuk_catalog(SELCUK_CAT, SELCUK))
            p.write_text(seed, encoding="utf-8")
            def getter(url, headers):
                return SELCUK_CAT if url == SELCUK_SOURCE["catalog_url"] else "<html>403</html>"
            result = update(cfg, BASE, tmp, getter)
            self.assertEqual(result["panels"][-1]["id"], "panel6")
            self.assertEqual(p.read_text(encoding="utf-8"), seed)

    def test_invalid_player_origin_does_not_request(self):
        bad = {**SELCUK_SOURCE, "player_base_url": "http://invalid.test/"}
        cfg = {**CFG, "sources": [bad]}
        with tempfile.TemporaryDirectory() as tmp:
            def getter(*args, **kwargs):
                self.fail("Unexpected network request")
            self.assertEqual(update(cfg, BASE, tmp, getter), BASE)


if __name__ == "__main__":
    unittest.main()

# -*- coding: utf-8 -*-
"""Ağsız test: HTML ayrıştırma, JSON uyumu, sıralama ve önbellek."""
import json
import tempfile
import sys
import types
from unittest.mock import patch
import unittest
from pathlib import Path

from engine import taraftarium as T
import betmatik_update as U

BASE = "https://example.com/"
TV = '''
<div id="matches"><div class="mac iframeYayin" data-url="/event.html?id=match">
<div class="takimlar">MAÇ</div></div></div>
<div class="macListe" id="tv" style="display:none">
<div class="mac iframeYayin" data-url="/event.html?id=a">
<div class="takimlar">BeIN <span>Sports</span> 1</div></div>
<div class="mac iframeYayin" data-url="/event.html?id=b">
<div class="takimlar">Smart Spor 1</div></div>
<div class="mac iframeYayin" data-url="/event.html?id=c">
<div class="takimlar">Tabi Spor 1</div></div>
<div class="mac iframeYayin" data-url="/event.html?id=a">
<div class="takimlar">Tekrar</div></div>
<div class="mac iframeYayin" data-url="https://other.example/event.html?id=a">
<div class="takimlar">Harici</div></div>
<div class="mac iframeYayin" data-url="javascript:void(0)">
<div class="takimlar">Geçersiz</div></div>
</div>
<div id="other"><div class="mac iframeYayin" data-url="/event.html?id=z">
<div class="takimlar">Sonraki eşleşme</div></div></div>
'''


def rows(source, count=10, name="BEIN SPORTS 1"):
    return [
        {"name": name if i == 0 else f"KANAL {i}", "url": f"https://{source}.example/event.html?id={i}"}
        for i in range(count)
    ]


class TestTaraftarium(unittest.TestCase):
    def test_only_tv_and_valid_unique_player_pages(self):
        out = T.parse_channels(TV, BASE)
        self.assertEqual(out, [
            {"name": "BeIN Sports 1", "url": BASE + "event.html?id=a"},
            {"name": "SMART SPOR", "url": BASE + "event.html?id=b"},
            {"name": "TABII SPOR 1", "url": BASE + "event.html?id=c"},
        ])

    def test_raw_html_empty(self):
        self.assertEqual(T.parse_channels('<div id="tv"></div>', BASE), [])

    def test_keeps_distinct_channel_aliases(self):
        self.assertEqual(T.normalize_name("Tivibu Spor"), "Tivibu Spor")
        self.assertEqual(T.normalize_name("Tivibu Spor 1"), "Tivibu Spor 1")
        self.assertEqual(T.normalize_name("Smart Spor 2"), "Smart Spor 2")

    def test_same_name_different_url_kept_and_ordered(self):
        merged, status = U.merge_sources({}, {"taraftarium": rows("t"), "betmatik": rows("b", 2)})
        self.assertEqual(len(merged), 12)
        self.assertEqual(merged[0]["source_id"], "betmatik")
        self.assertEqual(merged[2]["source_id"], "taraftarium")
        self.assertEqual(merged[0]["name"], merged[2]["name"])
        self.assertEqual(status["taraftarium"]["status"], "fresh")

    def test_failed_source_keeps_own_last_good(self):
        cached = {"betmatik": rows("b", 2), "taraftarium": rows("t", 53)}
        merged, status = U.merge_sources(cached, {"betmatik": rows("new-b", 3), "taraftarium": None})
        self.assertEqual(len(merged), 56)
        self.assertEqual(status["betmatik"]["status"], "fresh")
        self.assertEqual(status["taraftarium"], {"status": "cached", "count": 53})
        self.assertTrue(merged[3]["url"].startswith("https://t.example/"))

    def test_betmatik_failure_does_not_stop_taraftarium(self):
        merged, status = U.merge_sources({"betmatik": rows("b", 2)}, {"betmatik": None, "taraftarium": rows("t", 53)})
        self.assertEqual(len(merged), 55)
        self.assertEqual(status["betmatik"]["status"], "cached")
        self.assertEqual(status["taraftarium"]["status"], "fresh")

    def test_partial_taraftarium_cannot_erase_full_list(self):
        merged, status = U.merge_sources({"taraftarium": rows("t", 53)}, {"taraftarium": rows("new", 5)})
        self.assertEqual(len(merged), 53)
        self.assertEqual(status["taraftarium"]["status"], "cached")

    def test_legacy_and_atomic_write(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "betmatik.json"
            out.write_text(json.dumps({"version": 1, "channels": rows("b", 2)}))
            prev = U.load_previous(out)
            self.assertEqual(len(prev["betmatik"]), 2)
            merged, _ = U.merge_sources(prev, {"taraftarium": rows("t")})
            U.write_atomic(out, merged, now=42)
            data = json.loads(out.read_text())
            self.assertEqual(data["version"], 1)
            self.assertEqual(data["generated_at"], 42)
            self.assertEqual(len(data["channels"]), 12)
            self.assertEqual(U.load_previous(out)["taraftarium"][0]["name"], "BEIN SPORTS 1")
            self.assertFalse(list(Path(d).glob("*.tmp")))


class TestBrowserFlow(unittest.TestCase):
    def test_delayed_tv_tab_and_browser_cleanup(self):
        # Playwright API'sini taklit eden çevrimdışı test. Chromium kurulumu
        # olmadan TV sekmesi seçimi ve DOM'dan sonuç toplama akışı sınanır.
        class BrowserTimeout(Exception):
            pass

        class Page:
            url = BASE
            clicked = False
            main_frame = object()

            def route(self, pattern, fn):
                self.route_handler = fn

            def goto(self, url, **kwargs):
                return types.SimpleNamespace(ok=True, status=200)

            def locator(self, selector):
                owner = self

                class Locator:
                    @property
                    def first(self):
                        return self

                    def wait_for(self, **kwargs):
                        raise BrowserTimeout()

                    def count(self):
                        return 1

                    def is_visible(self):
                        return True

                    def click(self, **kwargs):
                        assert selector == '.changeSportButton[data-target="tv"]'
                        owner.clicked = True

                return Locator()

            def content(self):
                return TV if self.clicked else '<div id="tv"></div>'

            def wait_for_timeout(self, ms):
                pass

        page = Page()
        browser = types.SimpleNamespace(closed=False)
        browser.new_context = lambda **kwargs: types.SimpleNamespace(new_page=lambda: page)
        browser.close = lambda: setattr(browser, "closed", True)

        class Manager:
            def __enter__(self):
                return types.SimpleNamespace(chromium=types.SimpleNamespace(launch=lambda **kwargs: browser))

            def __exit__(self, *args):
                return False

        mock_sync = types.SimpleNamespace(sync_playwright=lambda: Manager(), TimeoutError=BrowserTimeout)
        with patch.dict(sys.modules, {"playwright.sync_api": mock_sync}):
            out = T.fetch(BASE, timeout=10)
        self.assertTrue(page.clicked)
        self.assertTrue(browser.closed)
        self.assertEqual(len(out), 3)


if __name__ == "__main__":
    unittest.main()

# -*- coding: utf-8 -*-
"""Taraftarium TV sekmesini okuyup {name, url} PLAYER SAYFALARI üretir.

Kök HTML'de #tv başlangıçta boştur (verilen HAR/HTML kaydı). Chromium
JavaScript'i çalıştırır; yalnız #tv içindeki kanal kartları okunur.
Maç sekmeleri, medya URL'leri, iframe video içeriği veya reklamlar toplanmaz.
"""
import logging
import os
import time
from html.parser import HTMLParser
from urllib.parse import parse_qs, urljoin, urlsplit, urlunsplit

DEFAULT_URL = "https://taraftarium24.xyz/"
log = logging.getLogger("taraftarium")

# Uygulama adları noktalama/boşluk farklarını birleştiriyor.
# Yalnız mevcut Betmatik listesindeki bilinen yazım farklarını düzelt.
def normalize_name(name):
    name = " ".join(name.split())
    upper = name.upper()
    if upper == "SMART SPOR 1":
        return "SMART SPOR"
    if upper == "TABI SPOR" or (
        upper.startswith("TABI SPOR ") and upper[len("TABI SPOR "):].isdigit()
    ):
        return "TABII SPOR" + upper[len("TABI SPOR"):]
    return name


def _player_url(base_url, raw):
    if not raw:
        return None
    try:
        base = urlsplit(base_url)
        target = urlsplit(urljoin(base_url, raw.strip()))
        # Sadece kaynağın kendi normal player sayfası; harici/özel şemalar yok.
        if (
            target.scheme not in ("https", "http")
            or not target.hostname
            or target.hostname != base.hostname
            or target.port != base.port
            or target.username or target.password
            or not target.path.endswith("/event.html")
            or not any(parse_qs(target.query).get("id", []))
        ):
            return None
        return urlunsplit((target.scheme, target.netloc, target.path, target.query, ""))
    except (ValueError, TypeError):
        return None


class _TvParser(HTMLParser):
    """Verilen şablondaki #tv, .iframeYayin, .takimlar div'lerini takip et."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.tv_depth = None
        self.row_depth = None
        self.name_depth = None
        self.row_url = ""
        self.name_parts = []
        self.rows = []

    def handle_starttag(self, tag, attrs):
        if tag != "div":
            return
        self.depth += 1
        attrs = dict(attrs)
        classes = (attrs.get("class") or "").split()
        if self.tv_depth is None and attrs.get("id") == "tv":
            self.tv_depth = self.depth
        if self.tv_depth is None:
            return
        if self.row_depth is None and "iframeYayin" in classes and attrs.get("data-url"):
            self.row_depth = self.depth
            self.row_url = attrs["data-url"]
            self.name_parts = []
        elif self.row_depth is not None and self.name_depth is None and "takimlar" in classes:
            self.name_depth = self.depth

    def handle_data(self, data):
        if self.name_depth is not None:
            self.name_parts.append(data)

    def handle_endtag(self, tag):
        if tag != "div":
            return
        if self.name_depth == self.depth:
            self.name_depth = None
        if self.row_depth == self.depth:
            self.rows.append(("".join(self.name_parts), self.row_url))
            self.row_depth = None
            self.row_url = ""
            self.name_parts = []
        if self.tv_depth == self.depth:
            self.tv_depth = None
        self.depth = max(0, self.depth - 1)


def parse_channels(html, base_url=DEFAULT_URL):
    parser = _TvParser()
    parser.feed(html or "")
    parser.close()
    out, seen = [], set()
    for raw_name, raw_url in parser.rows:
        name = normalize_name(raw_name)
        url = _player_url(base_url, raw_url)
        if not name or not url or url in seen:
            continue
        seen.add(url)
        out.append({"name": name, "url": url})
    return out


def _catalog_url(url=None):
    url = (url or os.environ.get("TARAFTARIUM_URL") or DEFAULT_URL).strip()
    parsed = urlsplit(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("TARAFTARIUM_URL geçerli bir HTTP(S) katalog adresi olmalı")
    return url


def fetch(url=None, timeout=30, executable_path=None):
    """Normal katalog sayfasını açar; TV listesi dolunca kapatır.

    Chromium sadece botta çalışır; uygulamada site kendi player'ını açmaya
    devam eder. Tarayıcı kurulu değilse veya liste gelmezse None; son iyi
    kaydın korunmasına karar veren üst katmandır.
    executable_path yalnız yerel test/sistem Chromium seçimi içindir.
    """
    try:
        from playwright.sync_api import sync_playwright, TimeoutError as BrowserTimeout
    except ImportError:
        log.warning("Playwright yok. Taraftarium güncellenmedi.")
        return None

    try:
        base = _catalog_url(url)
        with sync_playwright() as p:
            launch_args = {"headless": True}
            if executable_path:
                launch_args["executable_path"] = executable_path
            browser = p.chromium.launch(**launch_args)
            try:
                context = browser.new_context(
                    viewport={"width": 1280, "height": 800},
                    service_workers="block",
                )
                page = context.new_page()

                def list_only(route):
                    req = route.request
                    # Katalog JS'ine izin ver; video açma/oynatma yok.
                    if req.resource_type in ("image", "font", "media"):
                        return route.abort()
                    if req.resource_type == "document":
                        try:
                            if req.frame != page.main_frame:
                                return route.abort()
                        except Exception:
                            pass
                    return route.continue_()

                page.route("**/*", list_only)
                response = page.goto(base, wait_until="domcontentloaded", timeout=timeout * 1000)
                if response is not None and not response.ok:
                    log.warning("Katalog HTTP %s; son iyi liste korunacak.", response.status)
                    return None

                selector = "#tv .iframeYayin[data-url]"
                deadline = time.monotonic() + timeout
                # #tv display:none olsa bile DOM'a eklenmiş kartlar okunur.
                try:
                    page.locator(selector).first.wait_for(state="attached", timeout=min(8, timeout) * 1000)
                except BrowserTimeout:
                    # Sadece normal TV sekmesini seç; herhangi bir play/reklam tıklaması yok.
                    tab = page.locator('.changeSportButton[data-target="tv"]').first
                    if tab.count() and tab.is_visible():
                        try:
                            tab.click(timeout=2500)
                        except BrowserTimeout:
                            pass
                # Parça parça eklenen kartlarda ilk satır gelir gelmez bitirme.
                last_signature = None
                stable = 0
                while time.monotonic() < deadline:
                    rows = parse_channels(page.content(), page.url)
                    signature = tuple((row["name"], row["url"]) for row in rows)
                    if rows and signature == last_signature:
                        stable += 1
                    else:
                        stable = 0
                    last_signature = signature
                    if stable >= 3:
                        return rows
                    page.wait_for_timeout(500)
                log.warning("TV listesi boş veya tamamlanmadı; son iyi liste korunacak.")
                return None
            finally:
                browser.close()
    except Exception as exc:
        log.warning("Taraftarium katalog okunamadı: %s", type(exc).__name__)
        return None

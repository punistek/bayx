"""Normal web player sayfalarını ortak TV panel KATALOG şablonuna dönüştürür.

Medya/manifest adresleri, oturum bilgileri, iframe içeriği veya reklamlar
toplanmaz. Uygulama zaten paneller.json ve gold-card şablonunu okur.
"""
import json
import re
from html import escape
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, parse_qs, urlunsplit


def _classes(attrs):
    return (attrs.get("class") or "").split()


class _ChannelCards(HTMLParser):
    """Katalogdaki normal tıklanabilir kanal kartı ve görünen kanal adı."""
    def __init__(self, *, tv_only=False):
        super().__init__(convert_charrefs=True)
        self.tv_only = tv_only
        self.rows = []
        self.href = None
        self.depth = 0
        self.home_depth = None
        self.name = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a":
            if self.href is not None:
                self._finish()
            if ("single-match" in _classes(a) and a.get("href")
                    and (not self.tv_only or a.get("data-matchtype") == "tv")):
                self.href = a["href"]
                self.depth = 0
                self.home_depth = None
                self.name = []
        elif self.href is not None and tag == "div":
            self.depth += 1
            if self.home_depth is None and "home" in _classes(a):
                self.home_depth = self.depth

    def handle_data(self, data):
        if self.href is not None and self.home_depth is not None:
            self.name.append(data)

    def handle_endtag(self, tag):
        if self.href is None:
            return
        if tag == "div":
            if self.home_depth == self.depth:
                self.home_depth = None
            self.depth = max(0, self.depth - 1)
        elif tag == "a":
            self._finish()

    def _finish(self):
        self.rows.append((" ".join("".join(self.name).split()), self.href))
        self.href = None
        self.home_depth = None
        self.depth = 0
        self.name = []


def parse_betmatik_catalog(html, base_url):
    """HAR'daki Kanallar cevabından yalnız normal kanal sayfaları."""
    parser = _ChannelCards()
    parser.feed(html or "")
    parser.close()
    base = urlsplit(base_url)
    seen, out = set(), []
    for name, href in parser.rows:
        try:
            u = urlsplit(urljoin(base_url, href))
            if (u.scheme != "https" or u.hostname != base.hostname
                or u.port != base.port or u.username or u.password
                or u.path != "/channel" or not parse_qs(u.query).get("id")):
                continue
            url = urlunsplit((u.scheme, u.netloc, u.path, u.query, ""))
        except (ValueError, TypeError):
            continue
        if name and url not in seen:
            seen.add(url)
            out.append({"name": name, "url": url})
    return out



def parse_taraftarium_catalog(html, base_url):
    """Read the public TV catalogue's normal, standalone player pages.

    Only same-origin HTTPS player documents (not media URLs, secrets, or
    scripts) are accepted. The catalogue's test entry is excluded.
    """
    parser = _ChannelCards(tv_only=True)
    parser.feed(html or "")
    parser.close()
    base = urlsplit(base_url)
    seen, out = set(), []
    for name, href in parser.rows:
        name = name.strip()
        if not name or name.casefold().replace(" ", "").startswith("test"):
            continue
        try:
            u = urlsplit(urljoin(base_url, href))
            query = parse_qs(u.query, keep_blank_values=True)
            if (u.scheme != "https" or u.hostname != base.hostname
                    or u.port != base.port or u.username or u.password
                    or u.path != "/matches" or set(query) != {"id"}
                    or len(query["id"]) != 1 or not query["id"][0].strip()):
                continue
            url = urlunsplit((u.scheme, u.netloc, u.path, u.query, ""))
        except (ValueError, TypeError):
            continue
        if url not in seen:
            seen.add(url)
            out.append({"name": name, "url": url})
    return out


def parse_patronhd_catalog(raw, base_url):
    """Read the standalone HTML player links in the JSON TV catalogue.

    Preserve distinct channel names, including provider-declared aliases
    that point at the same page. Do not accept media URLs or extra parameters.
    """
    try:
        records = json.loads(raw or "")
        base = urlsplit(base_url)
    except (ValueError, TypeError):
        return []
    if not isinstance(records, list) or base.scheme != "https" or not base.hostname:
        return []
    seen, out = set(), []
    for record in records:
        if not isinstance(record, dict):
            continue
        name, href = record.get("Mac"), record.get("URL")
        if not isinstance(name, str) or not isinstance(href, str):
            continue
        name = " ".join(name.split())
        if not name or name.casefold().replace(" ", "").startswith("test"):
            continue
        try:
            u = urlsplit(urljoin(base_url, href))
            query = parse_qs(u.query, keep_blank_values=True)
            if (u.scheme != "https" or u.hostname != base.hostname
                    or u.port != base.port or u.username or u.password
                    or u.path != "/ch.html" or set(query) != {"id"}
                    or len(query["id"]) != 1
                    or not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", query["id"][0])):
                continue
            # Regenerate the single allowed parameter; do not retain arbitrary
            # URL query text or fragments supplied by the catalogue.
            url = urlunsplit((u.scheme, u.netloc, u.path, "id=" + query["id"][0], ""))
        except (ValueError, TypeError):
            continue
        key = (name.casefold(), url)
        if key not in seen:
            seen.add(key)
            out.append({"name": name, "url": url})
    return out


class _PlayerPage(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.player = False
        self.site_layout = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "div" and a.get("id") == "player":
            self.player = True
        if tag in ("header", "nav", "footer") or (tag == "iframe" and a.get("id") == "macth-video"):
            self.site_layout = True


def is_taraftarium_player_page(html):
    """Require the standalone player document instead of the full website."""
    if not html or "<html" not in html.lower() or "Clappr.Player" not in html:
        return False
    parser = _PlayerPage()
    parser.feed(html)
    parser.close()
    return parser.player and not parser.site_layout


def is_patronhd_player_page(html):
    """PatronHD documents observed in the HAR use a standalone Clappr layout."""
    return is_taraftarium_player_page(html)


def render_catalog(channels):
    """Mevcut Flutter parsePanelContent() için sade, betiksiz HTML."""
    lines = ['<!doctype html>', '<html lang="tr"><head><meta charset="utf-8">'
             '<title>TV kanal katalogu</title></head><body>',
             '<section id="matchesSection"></section>',
             '<section id="channelsSection">']
    for row in channels:
        name = escape(row["name"], quote=True)
        url = escape(row["url"], quote=True)
        lines.append(f'<div class="gold-card" data-name="{name}" data-url="{url}">'
                     f'<span class="channel-name-txt">{name}</span></div>')
    lines.extend(['</section>', '</body></html>', ''])
    return "\n".join(lines)

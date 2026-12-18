"""Normal web player sayfalarını ortak TV panel KATALOG şablonuna dönüştürür.

Medya/manifest adresleri, oturum bilgileri, iframe içeriği veya reklamlar
toplanmaz. Uygulama zaten paneller.json ve gold-card şablonunu okur.
"""
from html import escape
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, parse_qs, urlunsplit


def _classes(attrs):
    return (attrs.get("class") or "").split()


class _ChannelCards(HTMLParser):
    """Katalogdaki normal tıklanabilir kanal kartı ve görünen kanal adı."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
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
            if "single-match" in _classes(a) and a.get("href"):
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

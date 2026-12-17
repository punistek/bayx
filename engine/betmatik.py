# -*- coding: utf-8 -*-
"""
betmatiktv156.com "Kanallar" sekmesindeki 7/24 yayın listesini bulur -> betmatik.json.

PuuStream TV uygulaması burada yalnız {ad, url} okur ve her kanalı WebView'de açar
(oynatıcı sayfasının kendisi, bkz. uygulamadaki tv_betmatik.dart) — kaynağın HTML
yapısı (etiket adları, kanal id'leri, domain numarası) değişirse düzeltme YALNIZ
burada yapılır, uygulama güncellemesi GEREKMEZ.

Kanal listesi sitenin kendi sayfasında değil, istemci tarafı fetch() ile çekilen
data-reality.com/channels.php cevabında gelir (bkz. HAR kaydı); biz aynı isteği
sunucudan yaparız. Site "bir sonraki alan adımız bir sayı artarak devam edecektir"
uyarısı veriyor: sabit adres ulaşılamazsa DOMAIN_PATTERN ile artan numaraları dener.

Format hiç tanınmazsa eski betmatik.json'a DOKUNULMAZ (uygulama son iyi listede kalır).

Çıktı (betmatik.json):
  {"version":1, "generated_at":<sn>, "channels":[
     {"name":"BEIN SPORTS 1","url":"https://betmatiktv156.com/channel?id=zirve"}, ...]}
"""
import json
import re
import time
from urllib.parse import urljoin

from .fetch import BROWSER_UA, get_text

CHANNELS_API = 'https://data-reality.com/channels.php'

BASE_URL = 'https://betmatiktv156.com/'
DOMAIN_PATTERN = 'https://betmatiktv{n}.com/'
DOMAIN_SCAN_START = 156
DOMAIN_SCAN_LIMIT = 20

REQUIRED_MARKERS = ('single-match', 'channels-content')

_ITEM_RE = re.compile(
    r'<a\s+class="single-match[^"]*"\s+href="channel\?id=([^"]+)"[^>]*>.*?'
    r'<div class="home">([^<]*)</div>\s*'
    r'<div class="away"[^>]*><img src="([^"]+)"',
    re.S,
)


def _candidate_domains():
    seen = set()
    out = []
    for url in [BASE_URL] + [DOMAIN_PATTERN.format(n=n)
                              for n in range(DOMAIN_SCAN_START, DOMAIN_SCAN_START + DOMAIN_SCAN_LIMIT)]:
        if url not in seen:
            seen.add(url)
            out.append(url)
    return out


def _find_base(session, timeout):
    """Sabit adres çalışıyorsa onu, yoksa artan domain numaralarını sırayla dener."""
    for url in _candidate_domains():
        raw = get_text(url, timeout=timeout, session=session, headers={'User-Agent': BROWSER_UA})
        if raw and any(marker in raw for marker in REQUIRED_MARKERS):
            return url
    return None


def parse_channels(html, base_url):
    """data-reality.com/channels.php cevabından {ad, url} listesi. Boşsa []."""
    out = []
    seen = set()
    for cid, name, _logo in _ITEM_RE.findall(html or ''):
        cid = cid.strip()
        name = re.sub(r'\s+', ' ', name).strip()
        if not cid or not name or cid in seen:
            continue
        seen.add(cid)
        out.append({'name': name, 'url': urljoin(base_url, 'channel?id=' + cid)})
    return out


def fetch(session, timeout=10):
    """Güncel betmatik adresini bulur, kanal listesini çeker. Sorun olursa None döner."""
    base = _find_base(session, timeout)
    if not base:
        return None
    raw = get_text(CHANNELS_API, timeout=timeout, session=session, headers={
        'User-Agent': BROWSER_UA,
        'Origin': base.rstrip('/'),
        'Referer': base,
    })
    if not raw:
        return None
    channels = parse_channels(raw, base)
    return channels or None


def write(path, channels, now=None):
    data = {'version': 1, 'generated_at': int(now or time.time()), 'channels': channels}
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    return data

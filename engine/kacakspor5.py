# -*- coding: utf-8 -*-
"""
kacakspor5.com ana sayfasındaki kanal kartlarından ad + kanal sayfası adresi
(`href`) okunur -> kacakspor5.json.

PuuStream TV uygulaması burada yalnız {ad, url} okur ve her kanalı Panel 1/2 ve
Betmatik ile AYNI mantıkla, kendi kanal sayfasıyla WebView'de açar (sitenin kendi
oynatıcısı çalışır; bkz. uygulamadaki tv_kacakspor5.dart, TvSource.isPanelWebview)
— m3u8 çözme YOK. Kaynağın HTML yapısı değişirse düzeltme YALNIZ burada yapılır,
uygulama güncellemesi GEREKMEZ.

Format hiç tanınmazsa eski kacakspor5.json'a DOKUNULMAZ (uygulama son iyi listede kalır).

Çıktı (kacakspor5.json):
  {"version":1, "generated_at":<sn>, "channels":[
     {"name":"BeIN Sports 1","url":"https://www.kacakspor5.com/channel/bein-sports-1-canli-izle"}, ...]}
"""
import html
import json
import re
import time
from urllib.parse import urljoin

from .fetch import BROWSER_UA, get_text

BASE_URL = 'https://www.kacakspor5.com/'

_CARD_RE = re.compile(r'<a\b[^>]*\bdata-stream=["\'][^"\']+["\'][^>]*>', re.I)
_NAME_RE = re.compile(r'\bdata-name=["\']([^"\']+)["\']', re.I)
_HREF_RE = re.compile(r'\bhref=["\']([^"\']+)["\']', re.I)


def _cards(raw):
    """Sayfadaki kartlardan [(ad, kanal sayfası href)] listesi. Tanınmazsa []."""
    out = []
    for tag in _CARD_RE.findall(raw or ''):
        name_m, href_m = _NAME_RE.search(tag), _HREF_RE.search(tag)
        if name_m and href_m and href_m.group(1) not in ('', '#'):
            out.append((html.unescape(name_m.group(1)), href_m.group(1)))
    return out


def fetch(session, timeout=10, base_url=BASE_URL):
    """Ana sayfadan kanal kartlarını okur. Sorun olursa None döner (eski kacakspor5.json korunur)."""
    home = get_text(base_url, timeout=timeout, session=session, headers={'User-Agent': BROWSER_UA})
    if not home:
        return None
    seen = set()
    out = []
    for name, href in _cards(home):
        url = urljoin(base_url, href)
        if url in seen:
            continue
        seen.add(url)
        out.append({'name': name, 'url': url})
    return out or None


def write(path, channels, now=None):
    data = {'version': 1, 'generated_at': int(now or time.time()), 'channels': channels}
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    return data

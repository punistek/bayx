"""Kacakspor5: ana sayfadaki kanal kartlarından (data-stream/data-name) kimlik + ad
okunur, her biri için kendi JSON API'si (/api/v1/stream-resolve?id=...) çağrılıp
gerçek HLS adresi alınır.

Aynı "andro" CDN ağının (andro.*.click) farklı bir vitrini (kanal kimlikleri
"androstreamlivebs1" gibi andro.py ile aynı isimlendirmeyi kullanıyor) ama
event.html/baseurls kazıması burada çalışmaz; bu site kendi API'sinden adres
veriyor. Kanal listesi sabit yazılmaz, sayfadan okunur: yeni bir kanal eklenirse
Python'a dokunmadan otomatik gelir.
"""
import html
import json
import re
from .common import active_home, item, origin_of, try_get

_CARD_RE = re.compile(r'<[^>]*\bdata-stream=["\'][^"\']+["\'][^>]*>', re.I)
_NAME_RE = re.compile(r'\bdata-name=["\']([^"\']+)["\']', re.I)
_ID_RE = re.compile(r'\bdata-stream=["\']([^"\']+)["\']', re.I)


def _card_ids(raw):
    out = {}
    for tag in _CARD_RE.findall(raw):
        name_m, id_m = _NAME_RE.search(tag), _ID_RE.search(tag)
        if name_m and id_m:
            out.setdefault(id_m.group(1), html.unescape(name_m.group(1)))
    return out


def discover(client, conf):
    home = active_home(client, conf)
    if not home:
        return []
    domain = origin_of(home.url)
    ids = conf.get('channels') or _card_ids(home.text)
    out = []
    for cid, name in list(ids.items())[:60]:
        page = try_get(client, domain + '/api/v1/stream-resolve?id=' + cid, {'Referer': domain + '/'})
        if not page:
            continue
        try:
            data = json.loads(page.text)
        except ValueError:
            continue
        if not isinstance(data, dict) or not data.get('ok'):
            continue
        ch = item('kacakspor5', name, data.get('stream_url'), referer=domain + '/')
        if ch:
            out.append(ch)
    return out

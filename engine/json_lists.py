# -*- coding: utf-8 -*-
"""
JSON biçimindeki kanal listeleri (m3u olmayan).

İki yerde kullanılır:
  1) sources.txt  → adres JSON dönerse kanallar normal aday olur (süzgeç + sağlık testi,
                    listeye girip girmeyeceğine botun kuralları karar verir).
  2) zirhli.m3u   → satıra yalnızca ".json" ile biten adres yazılırsa içindeki kanallar
                    ZIRHLI kayıt olur: her çalışmada test edilir, listeden asla düşmez.
                    Adres o tur açılmazsa son başarılı kopya (state/zirhli_json.json) kullanılır.

Desteklenen yapı (alan adları büyük/küçük harf ve _ / - farkı gözetmez):
  [ {...}, {...} ]                                   ya da
  { "channels" | "items" | "data" | "list" | "kanallar": [ ... ] }  ya da
  { "Kategori A": [ ... ], "Kategori B": [ ... ] }   (anahtar = kategori)

  Kanal:  name | title | channel | tvg-name | ad | kanal
  Adres:  streamUrl | url | stream | link | src | m3u8 | hls   (tek adres)
          backupUrl | backup | yedek | alt | backupUrl2 …     (yedek adresler)
          urls | streams | sources | backups                  (liste: metin ya da {url, headers})
  Logo:   logo | logoUrl | icon | image | tvg-logo | poster
  Grup:   category | group | group-title | genre | kategori
  EPG:    tvgId | tvg-id | epgId
  Başlık: headers {…} · userAgent · referer / referrer · origin
  "enabled" / "active" / "isActive" / "aktif" alanı açıkça false ise kayıt atlanır.
"""
import json
import logging
import os
import re
import time

from . import config as C
from .parse import Channel, _add_header, _parse_header_blob

log = logging.getLogger("jsonlist")

CACHE_FILE = os.path.join(C.STATE_DIR, "zirhli_json.json")
JSON_URL_RE = re.compile(r"\.json(?:$|[?#])", re.I)

_NAME_KEYS = ("name", "title", "channel", "channelname", "tvgname", "ad", "kanal", "kanaladi")
_URL_KEYS = ("streamurl", "url", "stream", "link", "src", "m3u8", "hls", "playurl", "liveurl")
_BACKUP_RE = re.compile(r"^(backup|yedek|alt|alternative|fallback|mirror)(url|link|stream)?\d*$")
_LIST_KEYS = ("urls", "streams", "sources", "backups", "backupurls", "yedekler", "links", "mirrors")
_LOGO_KEYS = ("logo", "logourl", "icon", "image", "tvglogo", "poster", "thumbnail")
_GROUP_KEYS = ("category", "group", "grouptitle", "genre", "kategori", "grup")
_TVG_KEYS = ("tvgid", "epgid", "epg")
_OFF_KEYS = ("enabled", "active", "isactive", "aktif")
_CONTAINER_KEYS = ("channels", "items", "data", "list", "kanallar", "results", "playlist")


def _k(key):
    return re.sub(r"[\s_\-]", "", str(key)).lower()


def is_json_url(url):
    return bool(JSON_URL_RE.search((url or "").strip()))


def _norm(d):
    return {_k(k): v for k, v in d.items()} if isinstance(d, dict) else {}


def _first(d, keys):
    for k in keys:
        v = d.get(k)
        if isinstance(v, (str, int, float)) and str(v).strip():
            return str(v).strip()
    return ""


def _is_http(u):
    return isinstance(u, str) and u.strip().lower().startswith(("http://", "https://"))


def _headers(d):
    h = {}
    raw = d.get("headers") or d.get("httpheaders") or d.get("header")
    if isinstance(raw, dict):
        for k, v in raw.items():
            _add_header(h, str(k), str(v))
    elif isinstance(raw, str):
        _parse_header_blob(h, raw)
    for k, name in (("useragent", "User-Agent"), ("ua", "User-Agent"), ("referer", "Referer"),
                    ("referrer", "Referer"), ("origin", "Origin")):
        v = d.get(k)
        if isinstance(v, str) and v.strip():
            _add_header(h, name, v)
    return h


def _split_url(u, headers):
    """'adres|User-Agent=..&Referer=..' → temiz adres (başlıklar headers'a)."""
    u = u.strip()
    p = u.find("|")
    if p > 0:
        headers = dict(headers)
        _parse_header_blob(headers, u[p + 1:])
        u = u[:p]
    return u, headers


def _streams(d, base_headers):
    """Kanalın bütün adresleri: [(url, headers)] — sıra: ana adres, yedekler, listeler."""
    out = []

    def add(v, hdr=None):
        if isinstance(v, str) and _is_http(v):
            out.append(_split_url(v, hdr if hdr is not None else base_headers))
        elif isinstance(v, dict):
            nd = _norm(v)
            h = dict(base_headers)
            h.update(_headers(nd))
            u = _first(nd, _URL_KEYS)
            if _is_http(u):
                out.append(_split_url(u, h))
        elif isinstance(v, list):
            for x in v:
                add(x, hdr)

    for k in _URL_KEYS:
        if k in d:
            add(d[k])
            break
    for k in sorted(d):
        if _BACKUP_RE.match(k):
            add(d[k])
    for k in _LIST_KEYS:
        if k in d:
            add(d[k])
    seen, uniq = set(), []
    for u, h in out:
        if u not in seen:
            seen.add(u)
            uniq.append((u, h))
    return uniq


def _entries(data):
    """JSON kökünden (kanal_sözlüğü, varsayılan_grup) çiftleri."""
    if isinstance(data, list):
        for x in data:
            if isinstance(x, dict):
                yield x, ""
        return
    if not isinstance(data, dict):
        return
    nd = _norm(data)
    for k in _CONTAINER_KEYS:
        v = nd.get(k)
        if isinstance(v, list):
            yield from _entries(v)
            return
        if isinstance(v, dict):
            yield from _entries(v)
            return
    # { "Ulusal": [ ... ], "Spor": [ ... ] }
    for grp, v in data.items():
        if isinstance(v, list):
            for x in v:
                if isinstance(x, dict):
                    yield x, str(grp)


def parse_json(text, source=""):
    """JSON metnini Channel listesine çevir. Kanal listesi değilse None."""
    try:
        data = json.loads((text or "").lstrip("﻿"))
    except ValueError:
        return None
    chans, seen_any = [], False
    for raw, default_group in _entries(data):
        d = _norm(raw)
        name = _first(d, _NAME_KEYS)
        if not name:
            continue
        seen_any = True
        if any(d.get(k) is False or str(d.get(k)).strip().lower() in ("false", "0", "hayır", "hayir")
               for k in _OFF_KEYS if k in d):
            continue
        logo = _first(d, _LOGO_KEYS)
        group = _first(d, _GROUP_KEYS) or default_group
        tvg = _first(d, _TVG_KEYS)
        for url, hdr in _streams(d, _headers(d)):
            chans.append(Channel(name=name, url=url, logo=logo if _is_http(logo) else "",
                                 group=group, tvg_id=tvg, headers=hdr, source=source))
    if not chans and not seen_any:
        return None
    return chans


# ------------------------------------------------------------------ zırhlı JSON kaynakları
def _to_rec(c):
    return {"name": c.name, "url": c.url, "logo": c.logo, "group": c.group,
            "tvg_id": c.tvg_id, "headers": c.headers}


def _from_rec(r, source):
    return Channel(name=r.get("name", ""), url=r.get("url", ""), logo=r.get("logo", ""),
                   group=r.get("group", ""), tvg_id=r.get("tvg_id", ""),
                   headers=r.get("headers") or {}, source=source)


def _load_cache():
    try:
        with open(CACHE_FILE, encoding="utf-8") as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def _save_cache(d):
    try:
        os.makedirs(os.path.dirname(CACHE_FILE), exist_ok=True)
        tmp = CACHE_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
        os.replace(tmp, CACHE_FILE)
    except OSError as e:
        log.warning("Zırhlı JSON önbelleği yazılamadı: %s", e)


def load_armor_json(urls, fetch=True, getter=None):
    """zirhli.m3u'daki JSON adreslerinin kanalları. Açılmayan adres için son sağlam kopya.

    fetch=False (yalnızca-test modu) → indirme yapılmaz, önbellek kullanılır.
    """
    if not urls:
        return []
    if getter is None:
        from .fetch import get_text as getter
    cache = _load_cache()
    out, changed = [], False
    for url in urls:
        chans = None
        if fetch:
            txt = getter(url, timeout=C.HTTP_TIMEOUT)
            if txt:
                chans = parse_json(txt, source=url)
                if chans is None:
                    log.warning("Zırhlı JSON okunamadı (geçerli kanal listesi değil): %s", url)
            else:
                log.warning("Zırhlı JSON indirilemedi: %s", url)
        if chans:
            cache[url] = {"t": int(time.time()), "items": [_to_rec(c) for c in chans]}
            changed = True
            log.info("Zırhlı JSON: %d adres ← %s", len(chans), url)
        else:
            rec = cache.get(url) or {}
            chans = [_from_rec(r, url) for r in rec.get("items", []) if r.get("url")]
            if chans:
                log.info("Zırhlı JSON: %d adres (son sağlam kopya, %s) ← %s", len(chans),
                         time.strftime("%d.%m %H:%M", time.localtime(rec.get("t", 0))), url)
        out.extend(chans)
    # zirhli.m3u'dan silinen adreslerin kopyası da silinsin
    for u in [u for u in cache if u not in urls]:
        del cache[u]
        changed = True
    if changed:
        _save_cache(cache)
    return out

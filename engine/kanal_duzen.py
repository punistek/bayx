# -*- coding: utf-8 -*-
"""Yönetimin kanal düzeni (yönetim uygulaması → "Kanal Düzenle" → Sheet "kanalduzen").

Apps Script'ten okunur: GET <exec>?action=kanalduzen →
    {"ok": true, "surum": "...", "kanallar": [{"id", "ad", "grup", "durum"}, ...]}   (liste sırası = sıra)

Uygulanınca:
  - düzendeki kanallar kendi kategorilerinde düzendeki sırayla gelir; düzende olmayanlar
    (botun yeni bulduğu kanallar) kategorinin SONUNA, botun kendi sırasıyla eklenir;
  - "grup" doluysa kanal o kategoriye taşınır;
  - durum "gizli": kanal tr.m3u'ya yazılmaz, channels.json'da "gizli": true olur;
  - durum "yasak": kanal tr.m3u'ya yazılmaz, channels.json'da "yasak": true olur
    (uygulama listede gösterir ama açmaz).
Sunucuya ulaşılamazsa son başarılı kopya (state/kanal_duzen.json) kullanılır.
"""
import json
import logging
import os

from . import clean
from . import config as C
from .fetch import get_json
from .health import dump_json

log = logging.getLogger(__name__)

DURUMLAR = ("gizli", "yasak")


def _gecerli(d):
    return isinstance(d, dict) and d.get("ok") is True and isinstance(d.get("kanallar"), list)


def load():
    """Düzen listesi ([{id, ad, grup, durum}] sırayla) ya da None (hiç düzen yok)."""
    url = (C.KANAL_DUZEN_URL or "").strip()
    if url:
        d = get_json(url, timeout=30)
        if _gecerli(d):
            try:
                dump_json(C.KANAL_DUZEN_STATE, d)
            except OSError as e:
                log.warning("Kanal düzeni kaydedilemedi: %s", e)
            log.info("Kanal düzeni alındı: %d kanal", len(d["kanallar"]))
            return d["kanallar"]
        log.warning("Kanal düzeni sunucudan alınamadı → son kopya kullanılacak")
    try:
        with open(C.KANAL_DUZEN_STATE, encoding="utf-8") as f:
            d = json.load(f)
        if _gecerli(d):
            return d["kanallar"]
    except (OSError, ValueError):
        pass
    return None


def _anahtar(ad):
    return "".join(ch for ch in clean.fold(ad or "") if ch.isalnum())


def apply(channels, duzen):
    """Kanalları (assemble çıktısı) düzene göre sıralar/işaretler. Yeni liste döner."""
    if not duzen:
        return channels
    by_id, by_key = {}, {}
    for rank, e in enumerate(duzen):
        if not isinstance(e, dict):
            continue
        cid = str(e.get("id") or "").strip()
        ad = str(e.get("ad") or "").strip()
        item = {"rank": rank, "grup": str(e.get("grup") or "").strip(),
                "durum": str(e.get("durum") or "").strip().lower()}
        if cid:
            by_id.setdefault(cid, item)
        k = _anahtar(ad or cid)
        if k:
            by_key.setdefault(k, item)

    out = []
    for i, ch in enumerate(channels):
        e = by_id.get(ch["id"]) or by_key.get(_anahtar(ch["name"]))
        ch = dict(ch)
        for k in DURUMLAR:
            ch.pop(k, None)
        if e:
            if e["grup"]:
                ch["group"] = e["grup"]
            if e["durum"] in DURUMLAR:
                ch[e["durum"]] = True
        gidx = C.GROUP_ORDER.index(ch["group"]) if ch["group"] in C.GROUP_ORDER else 99
        ch["_layout"] = (gidx, 0 if e else 1, e["rank"] if e else i)
        out.append(ch)
    out.sort(key=lambda c: c["_layout"])
    for ch in out:
        del ch["_layout"]
    n_g = sum(1 for c in out if c.get("gizli"))
    n_y = sum(1 for c in out if c.get("yasak"))
    log.info("Kanal düzeni uygulandı: %d kanal düzende · %d gizli · %d yasak",
             sum(1 for c in channels if by_id.get(c["id"]) or by_key.get(_anahtar(c["name"]))), n_g, n_y)
    return out


def in_m3u(ch):
    """tr.m3u'ya yazılsın mı? Gizli ve yasaklı kanallar herkese açık listeye girmez."""
    return not (ch.get("gizli") or ch.get("yasak"))

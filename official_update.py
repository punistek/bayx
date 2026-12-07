#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Resmî kaynak tazeleme (saatlik, hafif).

Tam güncelleme (update_list.py) 6 saatte bir çalışır; bazı kanalların kendi sitelerindeki
yayın adresi (anahtarlı daioncdn adresleri gibi) arada eskiyor. Bu betik yalnız
official_sources.json'daki kanalları çözer, sağlık testinden geçirir ve SAĞLAM çıkan
adresi mevcut channels.json + tr.m3u'da o kanalın EN ÜSTÜNE koyar. Başka hiçbir kanala,
kaynağa ya da sıraya dokunmaz; yeni kanal eklemez, kanal silmez.

  python official_update.py --resolve   # çöz + test et → state/official_live.json
  python official_update.py --apply     # state/official_live.json → channels.json + tr.m3u yamala
  python official_update.py             # ikisi birden

İş akışı (.github/workflows/official.yml) --resolve'u bir kez, --apply'ı her push denemesinde
en güncel dosyalar üzerinde çalıştırır (tam güncelleme arada yayınladıysa onun üstüne yamalar).
"""
import argparse
import json
import logging
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor

from engine import config as C
from engine import identity, liveness, official
from engine.health import atomic_write, dump_json, iso, now_ts
from engine.parse import Channel, parse

log = logging.getLogger("official_update")
LIVE_FILE = os.path.join(C.STATE_DIR, "official_live.json")
OK_SET = ("ok", "unstable", "geo")


# ------------------------------------------------------------------ çöz + test
def resolve_and_test():
    cands = official.collect()
    if not cands:
        return []
    with ThreadPoolExecutor(max_workers=16) as ex:
        probes = list(ex.map(lambda c: liveness.probe(c.url, c.headers), cands))
    if C.PROGRESS_CHECK:
        idx = [i for i, p in enumerate(probes) if p.status == "ok" and p.kind == "hls"]
        with ThreadPoolExecutor(max_workers=16) as ex:
            list(ex.map(lambda i: liveness.recheck(probes[i]), idx))
    official.annotate(cands, probes)
    official.save_memory()

    best = {}
    for c, p in zip(cands, probes):
        name = c.raw_name or c.name
        if not p.ok:
            continue
        cur = best.get(name)
        # ok > unstable; eşitse bulunuş sırası (sayfa → sabit → tarayıcı → hafıza)
        if cur is None or (cur["status"] != "ok" and p.status == "ok"):
            best[name] = {
                "name": name, "url": c.url, "headers": c.headers or {}, "status": p.status,
                "reason": p.reason, "latency_ms": p.latency_ms, "kind": p.kind,
                "startup_ms": p.startup_ms or p.latency_ms, "width": p.width, "height": p.height,
                "vcodec": p.vcodec, "audio": p.has_audio, "progress": p.progress,
                "tls_insecure": p.tls_insecure, "logo": c.logo, "tvg_id": c.tvg_id,
            }
    for name, rep in sorted(official.REPORT.items()):
        b = best.get(name)
        log.info("  %-18s %s", name, f"✅ {b['url']}" if b else f"— {rep.get('reason') or 'sağlam adres yok'}")
    out = list(best.values())
    dump_json(LIVE_FILE, {"at": now_ts(), "items": out})
    log.info("Resmî tazeleme: %d/%d kanal için sağlam adres", len(out), len(official.REPORT))
    return out


# ------------------------------------------------------------------ channels.json
def _source(item, old=None):
    old = old or {}
    return {
        "url": item["url"], "headers": item["headers"],
        "score": max(int(old.get("score") or 0), 70), "status": item["status"],
        "reason": item["reason"], "latency_ms": item["latency_ms"], "kind": item["kind"],
        "reliability": old.get("reliability", 100), "startup_ms": item["startup_ms"],
        "width": item["width"] or old.get("width", 0), "height": item["height"] or old.get("height", 0),
        "vcodec": item["vcodec"] or old.get("vcodec", ""), "audio": item["audio"],
        "progress": item["progress"], "tls_insecure": item["tls_insecure"],
        "armored": bool(old.get("armored")), "last_ok": now_ts(), "official": True,
    }


def patch_channels(data, items, reg):
    """Sağlam resmî adresi kanalın en üstüne koyar. → değişen kanallar."""
    by_id = {ch["id"]: ch for ch in data.get("channels", [])}
    changed = []
    for it in items:
        c = Channel(name=it["name"], url=it["url"], tvg_id=it.get("tvg_id") or "")
        c.raw_name = it["name"]
        cid, known = reg.resolve(c, True)
        ch = by_id.get(cid)
        if not ch:
            log.info("  %s: listede kanal yok (%s) → tam güncellemeye bırakıldı", it["name"], cid)
            continue
        srcs = ch.get("sources") or []
        old = next((s for s in srcs if s.get("url") == it["url"]), None)
        if srcs and srcs[0].get("url") == it["url"] and srcs[0].get("status") in OK_SET:
            srcs[0].update(_source(it, srcs[0]))      # zaten en üstte: yalnız ölçümleri tazele
            continue
        # eski resmî kayıtlar ve aynı adres çıkar, yenisi en üste
        rest = [s for s in srcs if s.get("url") != it["url"] and not s.get("official")]
        new = [_source(it, old)] + rest
        keep, n = [], 0                      # zırhlılar hep kalır; diğerleri en fazla MAX
        for s in new:
            if s.get("armored"):
                keep.append(s)
            elif n < C.MAX_SOURCES_PER_CHANNEL:
                keep.append(s)
                n += 1
        ch["sources"] = keep
        ch["status"] = it["status"]
        ch["score"] = max(int(ch.get("score") or 0), keep[0]["score"])
        changed.append(ch)
        log.info("  %s → en üste: %s", ch["name"], it["url"])
    if changed:
        data["official_refreshed_at"] = iso(now_ts())
        st = data.setdefault("stats", {})
        st["healthy_channels"] = sum(1 for ch in data.get("channels", []) if ch.get("status") in OK_SET)
    return changed


# ------------------------------------------------------------------ tr.m3u
NAME_RE = re.compile(r'tvg-name="([^"]*)"')
GROUP_RE = re.compile(r'group-title="([^"]*)"')


def _blocks(text):
    """tr.m3u → (baş satırlar, [blok satırları]). Blok: #EXTINF … adres satırı."""
    head, blocks, cur = [], [], None
    for ln in text.splitlines():
        if ln.upper().startswith("#EXTINF"):
            if cur:
                blocks.append(cur)
            cur = [ln]
        elif cur is None:
            head.append(ln)
        else:
            cur.append(ln)
            if ln.strip() and not ln.startswith("#"):
                blocks.append(cur)
                cur = None
    if cur:
        blocks.append(cur)
    return head, blocks


def _base_name(block):
    m = NAME_RE.search(block[0])
    return re.sub(r" \(Yedek \d+\)$", "", m.group(1)) if m else None


def patch_m3u(text, changed):
    """Değişen kanalların tr.m3u kayıtlarını channels.json'daki yeni sıraya göre yeniden yazar.
    Diğer bütün satırlar AYNEN kalır."""
    if not changed:
        return text
    head, blocks = _blocks(text)
    extra_by_url = {}
    for b in blocks:
        for c in parse("\n".join(b)):
            if c.extra:
                extra_by_url[c.url] = c.extra
    for ch in changed:
        if ch.get("gizli") or ch.get("yasak"):
            continue                       # yönetim gizledi / yasakladı: tr.m3u'ya girmez
        working = [s for s in ch["sources"] if s.get("status") in OK_SET][:1 + C.M3U_BACKUPS]
        if not working:
            continue
        labels = [ch["name"]] + [f'{ch["name"]} (Yedek {i})' for i in range(1, len(working))]
        new = []
        for s, label in zip(working, labels):
            c = Channel(name=label, url=s["url"], logo=ch.get("logo", ""), group=ch.get("group", ""),
                        tvg_id=ch.get("tvg_id", ""), extra=extra_by_url.get(s["url"], []),
                        headers=s.get("headers") or {})
            new.append(c.to_m3u().split("\n"))
        idx = [i for i, b in enumerate(blocks) if _base_name(b) == ch["name"]]
        if idx:
            at = idx[0]
            blocks = [b for i, b in enumerate(blocks) if i not in idx]
            blocks[at:at] = new
        else:
            # Listede yoktu (ör. ölüydü): kendi kategorisinin sonuna
            same = [i for i, b in enumerate(blocks)
                    if (GROUP_RE.search(b[0]) or [None, None])[1] == ch.get("group")]
            at = same[-1] + 1 if same else len(blocks)
            blocks[at:at] = new
    head = [re.sub(r"· \d+ kayıt", f"· {len(blocks)} kayıt", h) for h in head]
    return "\n".join(head + [ln for b in blocks for ln in b]) + "\n"


def apply(items=None):
    if items is None:
        try:
            with open(LIVE_FILE, encoding="utf-8") as f:
                items = json.load(f).get("items") or []
        except (OSError, ValueError):
            log.error("%s yok; önce --resolve çalıştır", LIVE_FILE)
            return 1
    if not items:
        log.info("Uygulanacak sağlam resmî adres yok")
        return 0
    if not (os.path.exists(C.CHANNELS_FILE) and os.path.exists(C.TR_FILE)):
        log.error("channels.json / tr.m3u yok")
        return 1
    with open(C.CHANNELS_FILE, encoding="utf-8") as f:
        data = json.load(f)
    reg = identity.load_registry(None)
    changed = patch_channels(data, items, reg)
    if not changed:
        log.info("Değişiklik yok (resmî adresler zaten en üstte)")
        return 0
    with open(C.TR_FILE, encoding="utf-8") as f:
        m3u = f.read()
    atomic_write(C.TR_FILE, patch_m3u(m3u, changed))
    dump_json(C.CHANNELS_FILE, data, compact=True)
    log.info("Yamalandı: %d kanal → %s, %s", len(changed), C.CHANNELS_FILE, C.TR_FILE)
    return 0


def main():
    ap = argparse.ArgumentParser(description="Resmî kaynak tazeleme")
    ap.add_argument("--resolve", action="store_true")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s",
                        datefmt="%H:%M:%S")
    logging.getLogger("urllib3").setLevel(logging.ERROR)
    both = not (a.resolve or a.apply)
    items = None
    if a.resolve or both:
        items = resolve_and_test()
    if a.apply or both:
        return apply(items)
    return 0


if __name__ == "__main__":
    sys.exit(main())

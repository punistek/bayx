#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""WebView TV kaynakları, geriye uyumlu tek betmatik.json çıktısı.

Mevcut uygulama sadece name/url alanlarını tüketir. Betmatik her zaman
ilk, yeni Taraftarium kayıtları sonra gelir. Her sağlayıcının başarılı
sonuçları bağımsız korunur. Boş/hatalı cevap başka kaynağı silmez.
"""
import argparse
import json
import logging
import os
from pathlib import Path
import tempfile
import time
from urllib.parse import urlsplit

log = logging.getLogger("web_channels")

SOURCE_ORDER = ("betmatik", "taraftarium")


def _valid_rows(rows, source_id):
    if not isinstance(rows, list):
        return []
    result, seen = [], set()
    for row in rows:
        if not isinstance(row, dict):
            continue
        raw_name, raw_url = row.get("name"), row.get("url")
        if not isinstance(raw_name, str) or not isinstance(raw_url, str):
            continue
        name, url = raw_name.strip(), raw_url.strip()
        try:
            parsed = urlsplit(url)
            valid = parsed.scheme in ("http", "https") and parsed.hostname and not parsed.username and not parsed.password
        except ValueError:
            continue
        if not name or not valid or url in seen:
            continue
        seen.add(url)
        result.append({"name": name, "url": url, "source_id": source_id})
    return result


def load_previous(path):
    """Eski v1 dosyaları (source_id yok) Betmatik kabul edilir."""
    old = {key: [] for key in SOURCE_ORDER}
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        for row in data.get("channels", []):
            if not isinstance(row, dict):
                continue
            key = row.get("source_id")
            if key is None:
                key = "betmatik"
            if isinstance(key, str) and key:
                old.setdefault(key, []).append(row)
    except (OSError, ValueError, AttributeError, TypeError):
        pass
    return {key: _valid_rows(rows, key) for key, rows in old.items()}


def merge_sources(previous, fetched):
    """Sağlayıcı bazında atomik seçim: geçerli yeni liste veya son iyi liste."""
    order = list(dict.fromkeys([*SOURCE_ORDER, *previous, *fetched]))
    output, statuses, seen = [], {}, set()
    for source in order:
        cached = _valid_rows(previous.get(source, []), source)
        fresh = _valid_rows(fetched.get(source, []), source)
        # Çok eksik bir cevap eski tam listeyi yanlışlıkla silmesin.
        # İlk başarılı okumada Taraftarium için en az 10 kayıt beklenir.
        # Önceki katalog 50+ ise yarıdan az gelen cevap da güvenilmez.
        minimum = max(10 if source == "taraftarium" else 1, (len(cached) + 1) // 2)
        if len(fresh) >= minimum:
            selected, status = fresh, "fresh"
        elif cached:
            selected, status = cached, "cached"
        else:
            selected, status = [], "unavailable"
        statuses[source] = {"status": status, "count": len(selected)}
        for row in selected:
            # Aynı kanal adı, farklı player adresi = ayrı kaynak. Sadece
            # URL'nin kendisi aynıysa tekrardır; isimle ASLA silme.
            if row["url"] not in seen:
                seen.add(row["url"])
                output.append(row)
    return output, statuses


def write_atomic(path, rows, now=None):
    path = Path(path)
    payload = {"version": 1, "generated_at": int(time.time() if now is None else now), "channels": rows}
    path.parent.mkdir(parents=True, exist_ok=True)
    # Yarım JSON oluşmasın.
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=".web-channels-", suffix=".tmp", delete=False) as f:
            temp_name = f.name
            json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
        os.replace(temp_name, path)
        temp_name = None
    finally:
        if temp_name:
            try:
                os.unlink(temp_name)
            except OSError:
                pass
    return payload


def main(argv=None):
    ap = argparse.ArgumentParser(description="Betmatik + Taraftarium WebView kanal listesi")
    ap.add_argument("--dry-run", action="store_true", help="sonucu göster, JSON yazma")
    ap.add_argument("--out", default="betmatik.json")
    ap.add_argument("--taraftarium-url", default=None, help="isteğe bağlı güncel katalog adresi")
    ap.add_argument("--chromium-path", default=None, help="isteğe bağlı kurulu Chromium yolu")
    ap.add_argument("--taraftarium-html", default=None, help="çevrimdışı HTML testi; gerçek siteye gidilmez")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
                        datefmt="%H:%M:%S")
    from engine import taraftarium as T

    previous = load_previous(args.out)
    fetched = {}
    if args.taraftarium_html:
        # Verilen kayıtla ayrıştırıcı testi: ağ yok, mutlaka dry-run.
        if not args.dry_run:
            ap.error("--taraftarium-html yalnız --dry-run ile kullanılabilir")
        raw = Path(args.taraftarium_html).read_text(encoding="utf-8")
        fetched["taraftarium"] = T.parse_channels(raw, args.taraftarium_url or T.DEFAULT_URL)
    else:
        # Betmatik mevcut motoru olduğu gibi koru. Bir sağlayıcı hata
        # verse bile diğerinin güncellemesini dene.
        try:
            from engine.fetch import make_session
            from engine import betmatik as B
            with make_session(retries=2) as session:
                fetched["betmatik"] = B.fetch(session)
        except Exception as exc:
            log.warning("Betmatik güncellenemedi: %s", type(exc).__name__)
        try:
            fetched["taraftarium"] = T.fetch(args.taraftarium_url, executable_path=args.chromium_path)
        except Exception as exc:
            log.warning("Taraftarium güncellenemedi: %s", type(exc).__name__)

    rows, statuses = merge_sources(previous, fetched)
    for source, info in statuses.items():
        log.info("%s: %s · %d kanal", source, info["status"], info["count"])
    log.info("Birleşik WebView listesi: %d player sayfası", len(rows))
    if not rows or not any(info["status"] == "fresh" for info in statuses.values()):
        log.warning("Yeni geçerli sağlayıcı yanıtı yok; dosyaya dokunulmadı.")
        return 1

    if args.dry_run:
        for row in rows:
            print(f'{row["source_id"]}: {row["name"]}')
    else:
        write_atomic(args.out, rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

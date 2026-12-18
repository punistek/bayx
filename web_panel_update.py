#!/usr/bin/env python3
"""Harici web kataloglarını mevcut paneller.json sonuna ekle.

Panel 1/2'yi panel_update.py yönetir; bu dosya onun ardından çalışır.
Her sağlayıcı başarısız olduğunda kendi son geçerli katalogu korunur.
Uygulamada yeni provider, URL çözümleyici veya WebView değişikliği yok.
"""
import argparse
import json
import logging
import os
import re
import time
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from engine.web_panels import (parse_betmatik_catalog, parse_taraftarium_catalog,
                               is_taraftarium_player_page, parse_patronhd_catalog,
                               is_patronhd_player_page, parse_selcuk_catalog,
                               is_selcuk_player_page, render_catalog)

log = logging.getLogger("web-panels")
ADAPTERS = {"betmatik": parse_betmatik_catalog,
            "taraftarium": parse_taraftarium_catalog,
            "patronhd": parse_patronhd_catalog,
            "selcuksports": parse_selcuk_catalog}


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def atomic_write(path, content):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(content, encoding="utf-8")
    os.replace(temp, path)


def is_https_url(url):
    try:
        u = urlsplit(url)
        return u.scheme == "https" and bool(u.hostname) and not u.username and not u.password
    except (ValueError, TypeError):
        return False


def cached_count(path):
    try:
        s = Path(path).read_text(encoding="utf-8")
    except OSError:
        return 0
    return s.count('class="gold-card"') if '<section id="channelsSection">' in s else 0


def update(config, manifest, root, getter):
    # Kendi ürettiğimiz satırları yeniden hesapla, var olan gerçek panelleri
    # asla düzenleme veya yeniden sıralama.
    panels = manifest.get("panels")
    if not isinstance(panels, list):
        raise ValueError("paneller.json panels listesi yok")
    out = [p for p in panels if isinstance(p, dict) and p.get("managed_by") != "web_panels"]
    used = {p.get("id") for p in out}
    base = config.get("catalog_base_url", "")
    if not is_https_url(base) or not base.endswith("/"):
        raise ValueError("Geçersiz katalog_base_url")
    sources = config.get("sources")
    if not isinstance(sources, list):
        raise ValueError("sources listesi yok")

    for src in sources:
        if not isinstance(src, dict) or src.get("enabled", True) is not True:
            continue
        pid, title = str(src.get("id", "")), str(src.get("title", "")).strip()
        if (not re.fullmatch(r"panel[1-9]\d*", pid) or int(pid[5:]) < 3
            or pid in used or not title):
            log.warning("Geçersiz/çakışan panel kimliği: %s", pid)
            continue
        adapter = ADAPTERS.get(src.get("adapter"))
        if adapter is None:
            log.warning("%s: tanımsız bot adapterı", pid)
            continue
        page_base = src.get("base_url", "")
        catalog_url = src.get("catalog_url", "")
        if not is_https_url(page_base) or not is_https_url(catalog_url):
            log.warning("%s: URL geçersiz", pid)
            continue
        adapter_base = page_base
        if src.get("adapter") == "selcuksports":
            adapter_base = src.get("player_base_url", "")
            if not is_https_url(adapter_base):
                log.warning("%s: player_base_url geçersiz", pid)
                continue
        relative = f"web_panels/{pid}.html"
        cached = Path(root) / relative
        old_count = cached_count(cached)
        try:
            minimum = max(1, int(src.get("min_channels", 1)), (old_count + 1) // 2)
            u = urlsplit(page_base)
            raw = getter(catalog_url, headers={
                "Origin": f"{u.scheme}://{u.netloc}",
                "Referer": page_base,
            })
            if not raw:
                raise ValueError("kanal katalogu HTTP cevabı alınamadı")
            rows = adapter(raw, adapter_base)
            log.info("%s: ayrıştırılan kanal=%d, gerekli en az=%d", pid, len(rows), minimum)
            if len(rows) < minimum:
                raise ValueError(f"eksik katalog ({len(rows)}/{minimum})")
            # Yalnız normal HTML sayfasını kontrol et; medya isteği YOK.
            probe = getter(rows[0]["url"], headers={"Referer": page_base})
            if not probe or "<html" not in probe.lower():
                raise ValueError("örnek kanal HTML sayfası okunamadı")
            if src.get("adapter") == "taraftarium" and not is_taraftarium_player_page(probe):
                raise ValueError("bağımsız player sayfası doğrulanamadı")
            if src.get("adapter") == "patronhd" and not is_patronhd_player_page(probe):
                raise ValueError("bağımsız player sayfası doğrulanamadı")
            if src.get("adapter") == "selcuksports" and not is_selcuk_player_page(probe):
                raise ValueError("bağımsız player sayfası doğrulanamadı")
            atomic_write(cached, render_catalog(rows))
            log.info("%s (%s): %d kanal, örnek HTML sayfası OK", pid, title, len(rows))
        except Exception as exc:
            # Kendi kontrollü ValueError mesajlarımız saf tanı metnidir.
            detail = str(exc) if isinstance(exc, ValueError) else type(exc).__name__
            log.warning("%s: yenilenemedi (%s), önbellek=%d", pid, detail, old_count)
        if cached_count(cached) > 0:
            out.append({"id": pid, "title": title, "url": urljoin(base, relative),
                        "managed_by": "web_panels"})
            used.add(pid)
            log.info("%s: manifestte aktif, kayıt=%d", pid, cached_count(cached))
    log.info("Manifest panel sırası: %s", ", ".join(str(p.get("id")) for p in out))
    return {**manifest, "panels": out}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    args = ap.parse_args()
    root = Path(args.root)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    # Orijinal botun normal doğrulanmış HTTPS istemcisi; sertifika atlama YOK.
    from engine.fetch import make_session
    import requests
    with make_session(verify=True, retries=1) as session:
        def getter(url, headers):
            u = urlsplit(url)
            label = f"{u.hostname}{u.path}"
            try:
                with session.get(url, timeout=12, stream=True, headers=headers,
                                 allow_redirects=True) as response:
                    final = urlsplit(response.url)
                    # Ne URL sorgu verisi ne çerez ne de sayfa içeriği loglanır.
                    log.info("HTTP %s %d (son adres: %s%s)", label,
                             response.status_code, final.hostname, final.path)
                    if response.status_code != 200 or final.scheme != "https":
                        return None
                    body = bytearray()
                    deadline = time.monotonic() + 25
                    for chunk in response.iter_content(65536):
                        body.extend(chunk)
                        if len(body) > 2 * 1024 * 1024 or time.monotonic() > deadline:
                            log.warning("%s: yanıt boyut/süre sınırını aştı", label)
                            return None
                    log.info("%s: %d bayt", label, len(body))
                    try:
                        return body.decode(response.encoding or "utf-8", "replace")
                    except LookupError:
                        return body.decode("utf-8", "replace")
            except requests.RequestException as exc:
                log.warning("%s: bağlantı hatası %s", label, type(exc).__name__)
                return None
        path = root / "paneller.json"
        updated = update(read_json(root / "web_panel_sources.json"), read_json(path),
                         root, getter)
        atomic_write(path, json.dumps(updated, ensure_ascii=False, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()

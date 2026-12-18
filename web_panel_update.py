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
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from engine.web_panels import parse_betmatik_catalog, render_catalog

log = logging.getLogger("web-panels")
ADAPTERS = {"betmatik": parse_betmatik_catalog}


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
            rows = adapter(raw, page_base)
            if len(rows) < minimum:
                raise ValueError(f"eksik katalog ({len(rows)}/{minimum})")
            # Yalnız normal HTML sayfasını kontrol et; medya isteği YOK.
            probe = getter(rows[0]["url"], headers={"Referer": page_base})
            if not probe or "<html" not in probe.lower():
                raise ValueError("örnek kanal HTML sayfası okunamadı")
            atomic_write(cached, render_catalog(rows))
            log.info("%s (%s): %d kanal, örnek HTML sayfası OK", pid, title, len(rows))
        except Exception as exc:
            log.warning("%s: yenilenemedi (%s), önbellek=%d", pid, type(exc).__name__, old_count)
        if cached_count(cached) > 0:
            out.append({"id": pid, "title": title, "url": urljoin(base, relative),
                        "managed_by": "web_panels"})
            used.add(pid)
    return {**manifest, "panels": out}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    args = ap.parse_args()
    root = Path(args.root)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    # Orijinal botun normal doğrulanmış HTTPS istemcisi; sertifika atlama YOK.
    from engine.fetch import make_session, get_text
    with make_session(verify=True, retries=1) as session:
        def getter(url, headers):
            return get_text(url, session=session, timeout=12,
                            max_bytes=2 * 1024 * 1024, headers=headers)
        path = root / "paneller.json"
        updated = update(read_json(root / "web_panel_sources.json"), read_json(path),
                         root, getter)
        atomic_write(path, json.dumps(updated, ensure_ascii=False, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kacakspor5 kanal listesi (kacakspor5.json) — ana motordan BAĞIMSIZ, hafif.
.github/workflows/panel.yml düzenli çalıştırır.

    python kacakspor5_update.py               # kacakspor5.com'dan oku
    python kacakspor5_update.py --dry-run     # dosya yazmadan dene, bulduklarını yazdır

Format okunamazsa eski kacakspor5.json'a DOKUNULMAZ (uygulama son iyi listede kalır).
"""
import argparse
import logging
import sys


def main():
    ap = argparse.ArgumentParser(description="Kacakspor5 kanal listesi")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default="kacakspor5.json")
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
                         datefmt="%H:%M:%S")
    from engine.fetch import make_session
    from engine import kacakspor5 as K

    channels = K.fetch(make_session(retries=2))
    if not channels:
        logging.error("Kacakspor5 kanal listesi okunamadı; kacakspor5.json değiştirilmedi.")
        return 1
    for c in channels:
        logging.info("  %s · %s", c["name"], c["url"])
    if not a.dry_run:
        K.write(a.out, channels)
    return 0


if __name__ == "__main__":
    sys.exit(main())

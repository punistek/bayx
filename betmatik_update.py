#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Betmatik 7/24 kanal listesi (betmatik.json) — ana motordan BAĞIMSIZ, hafif.
.github/workflows/panel.yml düzenli çalıştırır.

    python betmatik_update.py               # betmatiktv156.com'dan oku
    python betmatik_update.py --dry-run     # dosya yazmadan dene, bulduklarını yazdır

Format okunamazsa eski betmatik.json'a DOKUNULMAZ (uygulama son iyi listede kalır).
"""
import argparse
import logging
import sys


def main():
    ap = argparse.ArgumentParser(description="Betmatik 7/24 kanal listesi")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default="betmatik.json")
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
                         datefmt="%H:%M:%S")
    from engine.fetch import make_session
    from engine import betmatik as B

    channels = B.fetch(make_session(retries=2))
    if not channels:
        logging.error("Betmatik kanal listesi okunamadı; betmatik.json değiştirilmedi.")
        return 1
    for c in channels:
        logging.info("  %s · %s", c["name"], c["url"])
    if not a.dry_run:
        B.write(a.out, channels)
    return 0


if __name__ == "__main__":
    sys.exit(main())

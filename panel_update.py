#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Canlı Spor Panel adresleri (paneller.json) — ana motordan BAĞIMSIZ, hafif (birkaç sn).
.github/workflows/panel.yml düzenli çalıştırır.

    python panel_update.py               # config.e-droid.net'ten oku
    python panel_update.py --dry-run     # dosya yazmadan dene, bulduklarını yazdır

Format okunamazsa eski paneller.json'a DOKUNULMAZ (uygulama son iyi adreste kalır).
"""
import argparse
import logging
import sys


def main():
    ap = argparse.ArgumentParser(description="Canlı Spor Panel adresleri")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default="paneller.json")
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
                         datefmt="%H:%M:%S")
    from engine.fetch import make_session
    from engine import panels as P

    panels = P.fetch(make_session(retries=2))
    if not panels:
        logging.error("Panel adresleri okunamadı; paneller.json değiştirilmedi.")
        return 1
    for p in panels:
        logging.info("  %s (%s) · %s", p["id"], p["title"], p["url"])
    if not a.dry_run:
        P.write(a.out, panels)
    return 0


if __name__ == "__main__":
    sys.exit(main())

# -*- coding: utf-8 -*-
"""Excel kanal listesini (tv_radyo_kanal_listesi.xlsx) motorun okuduğu
engine/kanal_listesi.csv dosyasına çevirir.

Kullanım:
    pip install openpyxl
    python tools/excel_to_csv.py tv_radyo_kanal_listesi.xlsx

Kurallar
- Radyo bölümü alınmaz.
- Excel'deki bölüm → uygulamadaki kategori (KATEGORI_ESLEME, aşağıda).
- Bir kanal birden çok bölümde geçiyorsa EN UYGUN bölümde bir kez yazılır
  (ör. Habertürk: Ulusal + Haber → Haber; Kanal D: Ulusal + Dizi → Ulusal).
  Öncelik: ONCELIK listesi. Sırası, seçilen bölümdeki yeridir.
- Ulusal'daki dini kanallar (Diyanet TV, Semerkand TV, Dost TV…) → TR-DİNİ.
- CSV elle de düzenlenebilir: satır sırası = listedeki sıra, "grup" = kategori,
  "takma_adlar" = kaynaklarda geçen başka yazılışlar ("|" ile ayrılır).
"""
import csv
import os
import re
import sys
import unicodedata

KATEGORI_ESLEME = [
    # (Excel bölüm adında geçen kelime, kategori)
    ("ulusal", "TR-ULUSAL"),
    ("haber", "TR-HABER"),
    ("spor", "TR-SPOR"),
    ("sinema", "TR-SİNEMA"),
    ("dizi", "TR-DİZİ"),
    ("belgesel", "TR-BELGESEL"),
    ("cocuk", "TR-ÇOCUK"),
    ("muzik", "TR-MÜZİK"),
    # Uygulamada "Yabancı" kategorisi yok → Diğer. Ayrı kategori istenirse
    # burayı "TR-YABANCI" yapıp config.GROUP_ORDER'a eklemek yeterli.
    ("yabanci", "TR-DİĞER"),
    ("yerel", "TR-YEREL"),
    ("radyo", None),            # alınmaz
]

# Aynı kanal birden çok bölümdeyse hangisi kazanır (soldaki önce).
ONCELIK = ["TR-HABER", "TR-SPOR", "TR-ÇOCUK", "TR-BELGESEL", "TR-MÜZİK", "TR-SİNEMA",
           "TR-ULUSAL", "TR-DİZİ", "TR-YEREL", "TR-DİĞER"]

# Ulusal bölümündeki bu kanallar Dini kategorisine alınır.
DINI = {"diyanet", "semerkand", "dost", "vav", "lalegul"}   # anahtar(): sondaki "tv" atılmış

ALAN_ADLARI = ["sira", "grup", "kanal", "takma_adlar", "excel_bolum"]


def fold(s):
    s = (s or "").replace("ı", "i").replace("İ", "i")
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def anahtar(ad):
    """'Habertürk TV' ile 'Habertürk', 'TV Net' ile 'TVNET' aynı kanal sayılır."""
    k = re.sub(r"[^a-z0-9]+", "", fold(ad))
    return k[:-2] if k.endswith("tv") and len(k) > 4 else k


def bolum_kategorisi(bolum):
    b = fold(bolum)
    for kelime, grup in KATEGORI_ESLEME:
        if kelime in b:
            return grup, True
    return "TR-DİĞER", False


def oku(xlsx):
    import openpyxl
    wb = openpyxl.load_workbook(xlsx, read_only=True)
    ws = wb.worksheets[0]
    satirlar = []
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i == 0 or not r or not r[0] or not r[1]:
            continue
        satirlar.append((str(r[0]).strip(), str(r[1]).strip()))
    return satirlar


def donustur(satirlar):
    # anahtar → [(grup, bölüm içi sıra, ad, bölüm)]
    gorulen = {}
    bolum_sira = {}
    sira_listesi = []
    for bolum, ad in satirlar:
        grup, _ = bolum_kategorisi(bolum)
        if grup is None:
            continue
        k = anahtar(ad)
        if not k:
            continue
        if grup == "TR-ULUSAL" and k in DINI:
            grup = "TR-DİNİ"
        n = bolum_sira.get(grup, 0)
        bolum_sira[grup] = n + 1
        if k not in gorulen:
            gorulen[k] = []
            sira_listesi.append(k)
        gorulen[k].append((grup, n, ad, bolum))

    sec = []
    for k in sira_listesi:
        adaylar = gorulen[k]
        adaylar.sort(key=lambda a: ONCELIK.index(a[0]) if a[0] in ONCELIK else 99)
        grup, n, ad, bolum = adaylar[0]
        sec.append((grup, n, ad, bolum))

    sira = {g: i for i, g in enumerate(["TR-ULUSAL", "TR-SPOR", "TR-HABER", "TR-ÇOCUK",
                                        "TR-BELGESEL", "TR-MÜZİK", "TR-DİNİ", "TR-SİNEMA",
                                        "TR-DİZİ", "TR-YEREL", "TR-DİĞER"])}
    sec.sort(key=lambda x: (sira.get(x[0], 99), x[1]))
    return [{"sira": i + 1, "grup": g, "kanal": ad, "takma_adlar": "", "excel_bolum": b}
            for i, (g, _, ad, b) in enumerate(sec)]


def yaz(kayitlar, hedef):
    with open(hedef, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ALAN_ADLARI)
        w.writeheader()
        w.writerows(kayitlar)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    hedef = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine",
                         "kanal_listesi.csv")
    kayitlar = donustur(oku(argv[1]))
    yaz(kayitlar, hedef)
    print(f"{len(kayitlar)} kanal → {os.path.normpath(hedef)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

# -*- coding: utf-8 -*-
"""Kanal listesi (Excel → kanal_listesi.csv): kimlik, kategori, sıra ve isim temizliği."""
import csv
import os

from engine import clean, config as C, identity
from engine.parse import Channel

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _resolve(reg, raw, url="https://x.daioncdn.net/a.m3u8"):
    c = Channel(raw, url)
    c.raw_name = raw
    c.name = clean.clean_name(raw)
    return reg.resolve(c, True)


def test_csv_gecerli_ve_radyo_yok():
    with open(os.path.join(ROOT, "engine", "kanal_listesi.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) > 500
    assert all(r["grup"] in C.GROUP_ORDER for r in rows)
    assert not any("radyo" in clean.fold(r["excel_bolum"]) for r in rows)
    names = [r["kanal"] for r in rows]
    assert names[:3] == ["TRT 1", "TRT 2", "TRT 3"]


def test_eski_kimlikler_korunur_ve_sira_listeden():
    reg = identity.Registry()
    for cid in ("trt1", "atv", "kanald", "showtv", "startv", "now", "tv8", "haberturk", "trtcocuk"):
        assert reg.is_known(cid), cid
    o = {cid: reg.meta[cid]["order"] for cid in ("trt1", "trt2", "atv", "kanald", "startv", "showtv")}
    assert o["trt1"] < o["trt2"] < o["atv"] < o["kanald"] < o["startv"] < o["showtv"]
    assert reg.meta["haberturk"]["group"] == C.G_HABER          # Ulusal + Haber → Haber
    assert reg.meta["kanald"]["group"] == C.G_ULUSAL            # Ulusal + Dizi → Ulusal
    assert reg.meta["diyanettv"]["group"] == C.G_DINI


def test_kopya_yazilislar_tek_kanala_duser():
    reg = identity.Registry()
    for raw in ("TRT OCUK", "179 TRT ÇOCUK", "COCUK TRT ÇOCUK", "TRT Çocuk HD"):
        assert _resolve(reg, raw) == ("trtcocuk", True), raw
    for raw in ("MINIKA OCUK", "2625 - MİNİKA ÇOCUK"):
        assert _resolve(reg, raw) == ("minikacocuk", True), raw
    for raw in ("TV8 HDD", "TR: TV8 FHD", "TV 8"):
        assert _resolve(reg, raw) == ("tv8", True), raw
    assert _resolve(reg, "TR: TRT-1 FULL HD") == ("trt1", True)
    assert _resolve(reg, "Habertürk TV") == ("haberturk", True)
    assert _resolve(reg, "24 TV") == ("tv24", True)


def test_genel_yeni_adlar_turkiye_isareti_ister():
    reg = identity.Registry()
    c = Channel("Kanal 3", "http://203.0.113.5/live.m3u8")
    c.raw_name = c.name = "Kanal 3"
    assert reg.resolve(c, False)[1] is False                    # yabancı "Kanal 3" eşlenmez
    assert _resolve(reg, "Kanal 3")[1] is True                  # Türk sunucusunda eşlenir


def test_isim_temizligi():
    assert clean.clean_name("2704 - NUMBER ONE TÜRK ASK") == "NUMBER ONE TÜRK ASK"
    assert clean.clean_name("TRT SPOR TR") == "TRT SPOR"
    assert clean.clean_name("24 TV") == "24 TV"                  # numara adın parçası
    assert clean.clean_name("360") == "360"
    assert clean.is_junk_name("D48F0DCCE2A0AC0DCB1CCCA42DFA83B2")
    assert clean.is_junk_name("ulusal.m3u")


def test_engelli_sunucu_ve_sifreli():
    assert clean.is_banned(Channel("A Spor TR", "https://ch.iptvmate.net/abc.m3u8"))
    assert clean.is_banned(Channel("NATURE TIME / ŞIFRELI", "http://a/b.m3u8"))
    assert not clean.is_banned(Channel("A Spor", "https://trkvz.daioncdn.net/aspor/x.m3u8"))

# -*- coding: utf-8 -*-
"""Yönetimin kanal düzeni: sıra, kategori, gizli, yasak (engine/kanal_duzen.py)."""
import json

from engine import config as C
from engine import kanal_duzen as K
from engine import output


def _ch(cid, name, group, url=None):
    return {"id": cid, "name": name, "group": group, "logo": "", "tvg_id": "", "armored": False,
            "known": True, "status": "ok", "score": 80,
            "sources": [{"url": url or f"https://x/{cid}.m3u8", "headers": {}, "status": "ok",
                         "score": 80, "armored": False}]}


BOT = [_ch("trt1", "TRT 1", "TR-ULUSAL"), _ch("atv", "ATV", "TR-ULUSAL"), _ch("show", "Show TV", "TR-ULUSAL"),
       _ch("yeni", "Yeni Kanal", "TR-ULUSAL"), _ch("ntv", "NTV", "TR-HABER"), _ch("tv8", "TV 8", "TR-ULUSAL")]


def test_apply_order_group_flags():
    duzen = [{"id": "show", "ad": "Show TV", "grup": "TR-ULUSAL"},
             {"id": "atv", "ad": "ATV", "grup": "TR-ULUSAL", "durum": "yasak"},
             {"id": "trt1", "ad": "TRT 1", "grup": "TR-ULUSAL"},
             {"id": "", "ad": "TV8", "grup": "TR-HABER"},              # adla eşleşir, kategorisi değişir
             {"id": "ntv", "ad": "NTV", "grup": "TR-HABER", "durum": "gizli"},
             {"id": "kapandi", "ad": "Kapanan", "grup": "TR-ULUSAL"}]  # listede yok: sorun değil
    out = K.apply(BOT, duzen)
    assert [c["id"] for c in out] == ["show", "atv", "trt1", "yeni", "tv8", "ntv"]
    by = {c["id"]: c for c in out}
    assert by["tv8"]["group"] == "TR-HABER"
    assert by["atv"]["yasak"] is True and by["ntv"]["gizli"] is True
    assert "yasak" not in by["show"] and "_layout" not in by["show"]
    assert BOT[0].get("group") == "TR-ULUSAL" and "_layout" not in BOT[0]     # girdiye dokunulmadı

    m3u, n = output._build_m3u_sorted(["#EXTM3U"], out)
    assert "https://x/atv.m3u8" not in m3u and "https://x/ntv.m3u8" not in m3u
    assert m3u.index("show.m3u8") < m3u.index("trt1.m3u8") < m3u.index("yeni.m3u8")
    pub = output._public_channel(by["atv"])
    assert pub["yasak"] is True


def test_no_layout_keeps_bot_order():
    assert K.apply(BOT, None) is BOT
    assert K.apply(BOT, []) is BOT


def test_load_falls_back_to_last_copy(tmp_path, monkeypatch):
    state = tmp_path / "kd.json"
    monkeypatch.setattr(C, "KANAL_DUZEN_STATE", str(state))
    monkeypatch.setattr(C, "KANAL_DUZEN_URL", "https://script.example/exec?action=kanalduzen")
    good = {"ok": True, "surum": "1", "kanallar": [{"id": "atv", "ad": "ATV", "grup": "TR-ULUSAL"}]}
    monkeypatch.setattr(K, "get_json", lambda url, timeout=None: good)
    assert K.load() == good["kanallar"]
    assert json.loads(state.read_text(encoding="utf-8"))["surum"] == "1"
    monkeypatch.setattr(K, "get_json", lambda url, timeout=None: None)       # sunucu kapalı
    assert K.load() == good["kanallar"]
    monkeypatch.setattr(K, "get_json", lambda url, timeout=None: {"ok": False})
    assert K.load() == good["kanallar"]
    state.unlink()
    assert K.load() is None


def test_official_patch_skips_hidden():
    import official_update as U
    m3u = ("#EXTM3U\n# --- GÜNCEL CANLI LİSTE (x) · 1 kayıt --- #\n"
           '#EXTINF:-1 tvg-id="" tvg-name="TRT 1" tvg-logo="" group-title="TR-ULUSAL",TRT 1\n'
           "https://x/trt1.m3u8\n")
    ch = dict(_ch("atv", "ATV", "TR-ULUSAL"), yasak=True)
    assert U.patch_m3u(m3u, [ch]) == m3u

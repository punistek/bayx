# -*- coding: utf-8 -*-
"""Ulusal / Spor / Belgesel: kaynaklar açılma yüzdesi + açılış hızına göre sıralanır."""
import pytest

from engine import build, config as C, health, liveness


@pytest.fixture(scope="module")
def server():
    import mock_server
    srv, base = mock_server.start()
    yield base
    srv.shutdown()


def _src(url, rel, ms, status="ok", h=1080, score=95, armored=False):
    return {"url": url, "status": status, "reliability": rel, "startup_ms": ms,
            "height": h, "score": score, "armored": armored}


RANK = {"ok": 0, "unstable": 1, "geo": 2}


def _order(srcs):
    return [s["url"] for s in sorted(srcs, key=lambda s: build._speed_key(s, RANK))]


def test_ayni_dilimde_en_hizli_once():
    srcs = [_src("yavas", 100, 900), _src("hizli", 97, 120), _src("orta", 99, 400)]
    assert _order(srcs) == ["hizli", "orta", "yavas"]           # %100-95 aynı dilim


def test_guvenilirlik_hizdan_once():
    srcs = [_src("cok_hizli_ama_kotu", 70, 50), _src("guvenilir", 98, 800)]
    assert _order(srcs) == ["guvenilir", "cok_hizli_ama_kotu"]


def test_4k_dilimin_sonuna_olcumsuz_en_sona():
    srcs = [_src("4k", 100, 80, h=2160), _src("hd", 100, 300), _src("olcumsuz", 100, 0)]
    assert _order(srcs) == ["hd", "olcumsuz", "4k"]


def test_calismayan_en_sonda():
    srcs = [_src("olu", 100, 10, status="dead"), _src("geo", 100, 10, status="geo"),
            _src("ok", 60, 3000)]
    assert _order(srcs) == ["ok", "geo", "olu"]


def test_yuzde_ve_ortanca_acilis():
    runs = [{"s": "ok", "st": v} for v in (100, 5000, 120, 110, 130)] + [{"s": "dead", "st": 0}]
    rec = {"runs": runs}
    assert health.startup_ms(rec) == 120                          # tek sapma (5000) etkilemez
    assert 0 < health.reliability_pct(rec) < 100                   # son test ölü → %100 değil
    assert health.reliability_pct({"runs": [{"s": "ok"}] * 10}) == 100


def test_hls_acilis_suresi_olculur(server):
    p = liveness.probe(server + "/live/master.m3u8")
    assert p.ok
    assert p.startup_ms >= p.latency_ms > 0                       # liste + varyant + parça


def test_sadece_uc_kategoride():
    assert C.SPEED_SORT_GROUPS == {"TR-ULUSAL", "TR-SPOR", "TR-BELGESEL"}

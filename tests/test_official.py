# -*- coding: utf-8 -*-
"""Resmî kaynak çözücü: en iyi adres, sabit adres, tarayıcı yedeği, hafıza, rapor, saatlik yama."""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from engine import config as C
from engine import official as O
from engine import output

REAL_RESOLVE = O.resolve_one          # conftest testlerde bunu kapatıyor; burada gerçeği lazım


@pytest.fixture(autouse=True)
def _real(monkeypatch, tmp_path):
    monkeypatch.setattr(O, "resolve_one", REAL_RESOLVE)
    monkeypatch.setattr(C, "OFFICIAL_MEMORY", str(tmp_path / "official.json"))
    monkeypatch.setattr(O, "_MEMORY", None)
    O.REPORT.clear()


def test_rank_prefers_master():
    urls = ["https://c/showtv/showtv_720p.m3u8?app=1", "https://c/showtv/showtv.m3u8?app=1",
            "https://c/showtv/chunklist_b1.m3u8", "https://c/x/master.m3u8"]
    assert O.rank(urls)[:2] == ["https://c/x/master.m3u8", "https://c/showtv/showtv.m3u8?app=1"]
    d = {"host": "c.example", "path": "showtv"}
    page = ('"https:\\/\\/c.example\\/showtv\\/showtv_1080p.m3u8?a=1" '
            '"https://c.example/showtv/showtv.m3u8?a=1"')
    assert O.extract(page, d) == "https://c.example/showtv/showtv.m3u8?a=1"
    assert len(O.extract_all(page, d)) == 2


def test_static_and_page(monkeypatch):
    monkeypatch.setattr(O, "get_text", lambda url, **k: '<script>src="https://cdn.x/kanal/master.m3u8"</script>')
    defs = [{"name": "Sabit", "urls": ["https://tv-x.example/master.m3u8"]},
            {"name": "Sayfa", "page": "https://kanal.example/canli", "host": "cdn.x", "path": "kanal"}]
    chans = O.collect(defs, browser=False)
    assert [c.url for c in chans] == ["https://tv-x.example/master.m3u8", "https://cdn.x/kanal/master.m3u8"]
    assert all(c.source.startswith("official:") for c in chans)
    assert O.REPORT["Sabit"]["how"] == ["sabit"] and O.REPORT["Sayfa"]["how"] == ["sayfa"]


def test_memory_fallback(monkeypatch):
    monkeypatch.setattr(O, "get_text", lambda url, **k: None)      # sayfa açılmıyor
    O.remember("Show TV", "https://ciner.example/showtv/showtv.m3u8")
    O.save_memory()
    monkeypatch.setattr(O, "_MEMORY", None)                          # diskten yeniden okunsun
    chans = O.collect([{"name": "Show TV", "page": "https://show.example/canli"}], browser=False)
    assert [c.url for c in chans] == ["https://ciner.example/showtv/showtv.m3u8"]
    assert O.REPORT["Show TV"]["how"] == ["hafıza"]
    assert O.REPORT["Show TV"]["reason"] == "sayfa açılmadı"


class _P:
    def __init__(self, status, reason=""):
        self.status, self.reason = status, reason

    @property
    def ok(self):
        return self.status in ("ok", "unstable")


def test_annotate_and_report(monkeypatch):
    monkeypatch.setattr(O, "get_text", lambda url, **k: "<html>adres yok</html>")
    defs = [{"name": "A", "urls": ["https://a/master.m3u8"]},
            {"name": "B", "urls": ["https://b/master.m3u8"]},
            {"name": "C", "page": "https://c/canli"}]
    chans = O.collect(defs, browser=False)
    O.annotate(chans, [_P("ok"), _P("dead", "http 404")])
    assert O._mem()["A"]["url"] == "https://a/master.m3u8"
    assert "B" not in O._mem()
    text = "\n".join(output.official_report())
    assert "## Resmî kaynaklar" in text
    assert "| A | sabit | ✅ 1/1 adres sağlam |" in text
    assert "| B | sabit | ❌ adres bulundu ama yayın açılmadı (http 404) |" in text
    assert "| C | — | ⚠️ sayfa kodunda adres yok |" in text


# ------------------------------------------------------------------ tarayıcı yedeği
@pytest.fixture()
def js_site():
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            if self.path == "/canli":
                # Adres sayfa kodunda YOK: 0,5 sn sonra JavaScript ile oluşturulup isteniyor
                body = ("<html><body><video></video><script>"
                        "setTimeout(function(){var h='/cdn/'+'kanal'+'/master.m3u8';"
                        "fetch(h+'?tok='+Date.now()).catch(function(){});"
                        "fetch('/reklam/ad.m3u8').catch(function(){});},500);"
                        "</script></body></html>")
                ct = "text/html"
            elif self.path.startswith(("/cdn/", "/reklam/")):
                body, ct = "#EXTM3U\n", "application/vnd.apple.mpegurl"
            else:
                self.send_response(404)
                self.end_headers()
                return
            data = body.encode()
            self.send_response(200)
            self.send_header("Content-Type", ct)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_address[1]}"
    srv.shutdown()


def _browser_ok():
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            pw.chromium.launch(headless=True).close()
        return True
    except Exception:
        return False


@pytest.mark.skipif(not _browser_ok(), reason="Playwright/Chromium yok")
def test_browser_captures_js_stream(js_site, monkeypatch):
    monkeypatch.setattr(O, "get_text", lambda url, **k: "<html>kodda adres yok</html>")
    d = {"name": "JS Kanal", "page": js_site + "/canli", "host": "127.0.0.1", "path": "cdn/kanal"}
    host = js_site.split("//")[1]
    d["host"] = host                                   # kalıp: kanalın kendi sunucusu
    chans = O.collect([d], browser=True)
    assert len(chans) == 1
    assert chans[0].url.startswith(js_site + "/cdn/kanal/master.m3u8?tok=")
    assert O.REPORT["JS Kanal"]["how"] == ["tarayıcı"]      # reklam adresi alınmadı


# ------------------------------------------------------------------ saatlik yama
def test_patch_channels_and_m3u(tmp_path):
    import official_update as U
    from engine import identity

    data = {"version": 2, "stats": {"healthy_channels": 1}, "channels": [
        {"id": "showtv", "name": "Show TV", "group": "TR-ULUSAL", "logo": "L", "tvg_id": "ShowTV.tr",
         "armored": False, "status": "ok", "score": 60,
         "sources": [{"url": "https://eski/show.m3u8", "headers": {}, "status": "ok", "score": 60},
                     {"url": "https://yedek/show.m3u8", "headers": {}, "status": "ok", "score": 50}]},
        {"id": "kanald", "name": "Kanal D", "group": "TR-ULUSAL", "logo": "", "tvg_id": "",
         "armored": False, "status": "ok", "score": 80,
         "sources": [{"url": "https://kd/kd.m3u8", "headers": {}, "status": "ok", "score": 80}]},
    ]}
    m3u = ("#EXTM3U\n# --- GÜNCEL CANLI LİSTE (x) · 3 kayıt --- #\n"
           '#EXTINF:-1 tvg-id="ShowTV.tr" tvg-name="Show TV" tvg-logo="L" group-title="TR-ULUSAL",Show TV\n'
           "https://eski/show.m3u8\n"
           '#EXTINF:-1 tvg-id="ShowTV.tr" tvg-name="Show TV (Yedek 1)" tvg-logo="L" group-title="TR-ULUSAL",Show TV (Yedek 1)\n'
           "#EXTVLCOPT:network-caching=1000\n"
           "https://yedek/show.m3u8\n"
           '#EXTINF:-1 tvg-id="" tvg-name="Kanal D" tvg-logo="" group-title="TR-ULUSAL",Kanal D\n'
           "https://kd/kd.m3u8\n")
    item = {"name": "Show TV", "url": "https://ciner/showtv.m3u8?app=yeni", "headers": {"Referer": "https://www.showtv.com.tr/"},
            "status": "ok", "reason": "", "latency_ms": 100, "kind": "hls", "startup_ms": 300,
            "width": 1280, "height": 720, "vcodec": "h264", "audio": True, "progress": True,
            "tls_insecure": False, "logo": "", "tvg_id": ""}
    reg = identity.load_registry(None)
    changed = U.patch_channels(data, [item], reg)
    assert [c["id"] for c in changed] == ["showtv"]
    show = data["channels"][0]
    assert [s["url"] for s in show["sources"]] == ["https://ciner/showtv.m3u8?app=yeni",
                                                  "https://eski/show.m3u8", "https://yedek/show.m3u8"]
    assert show["sources"][0]["official"] is True
    assert data["channels"][1]["sources"][0]["url"] == "https://kd/kd.m3u8"      # dokunulmadı

    out = U.patch_m3u(m3u, changed)
    lines = out.splitlines()
    assert lines[0] == "#EXTM3U" and "· 3 kayıt" in lines[1]
    assert "https://ciner/showtv.m3u8?app=yeni" in lines
    assert "#EXTVLCOPT:http-referrer=https://www.showtv.com.tr/" in lines
    assert "https://yedek/show.m3u8" not in lines            # M3U_BACKUPS=1 → ana + 1 yedek
    assert out.index("app=yeni") < out.index("https://eski/show.m3u8") < out.index("Kanal D")
    assert out.endswith("https://kd/kd.m3u8\n")

    # aynı adres tekrar gelirse değişiklik sayılmaz
    assert U.patch_channels(data, [item], reg) == []


# ------------------------------------------------------------------ uçtan uca (tam güncelleme)
def test_end_to_end_official(tmp_path, monkeypatch):
    import shutil
    import sys
    sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
    import mock_server
    from engine import build, guard

    srv, base = mock_server.start()
    try:
        monkeypatch.chdir(tmp_path)
        (tmp_path / "sources.txt").write_text(f"{base}/source.m3u\n", encoding="utf-8")
        (tmp_path / "official_sources.json").write_text(json.dumps({"channels": [
            {"name": "TRT Belgesel", "urls": [f"{base}/live5/index.m3u8"]},
            {"name": "TRT 3", "urls": [f"{base}/blocked/index.m3u8"]},
        ]}), encoding="utf-8")
        monkeypatch.setattr(C, "OFFICIAL_ENABLED", True)
        monkeypatch.setattr(C, "OFFICIAL_BROWSER", False)
        monkeypatch.setattr(C, "OFFICIAL_MEMORY", str(tmp_path / "state" / "official.json"))
        monkeypatch.setattr(C, "CURATED_SOURCES", [])
        monkeypatch.setattr(C, "GUARD_MIN_CHANNELS", 1)
        monkeypatch.setattr(guard, "LAST_PUBLISH", str(tmp_path / "state" / "last_publish.json"))
        opts = build.RunOptions(search=False, deep=False, progress=False, fetch_sites=False)
        channels, st = build.run(opts)
        rapor = (tmp_path / "RAPOR.md").read_text(encoding="utf-8")
        assert "## Resmî kaynaklar" in rapor
        assert "| TRT Belgesel | sabit | ✅ 1/1 adres sağlam |" in rapor
        assert "| TRT 3 | sabit | ❌" in rapor
        mem = json.loads((tmp_path / "state" / "official.json").read_text(encoding="utf-8"))
        assert mem["TRT Belgesel"]["url"] == f"{base}/live5/index.m3u8"
        trt = {c["id"]: c for c in channels}.get("trtbelgesel")
        assert trt and trt["status"] == "ok"
    finally:
        srv.shutdown()

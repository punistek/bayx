# -*- coding: utf-8 -*-
"""JSON kanal listeleri: sources.txt ve zirhli.m3u üzerinden."""
import json

from engine import build, identity, json_lists
from engine import config as C

GIST = [
    {"name": "TRT 1", "category": "Ulusal", "logo": "https://x/trt1.png",
     "streamUrl": "https://a.example/trt1/index.m3u8", "backupUrl": "https://b.example/trt1.m3u8"},
    {"name": "Show TV", "category": "Ulusal", "logo": "",
     "streamUrl": "https://a.example/show.m3u8|Referer=https://showtv.com.tr/&User-Agent=Foo"},
    {"name": "Kapalı", "streamUrl": "https://a.example/off.m3u8", "enabled": False},
    {"name": "Adressiz"},
]


def test_parse_gist_format():
    chans = json_lists.parse_json(json.dumps(GIST), source="g")
    urls = [c.url for c in chans]
    assert urls == ["https://a.example/trt1/index.m3u8", "https://b.example/trt1.m3u8",
                    "https://a.example/show.m3u8"]
    trt = chans[0]
    assert trt.name == "TRT 1" and trt.group == "Ulusal" and trt.logo == "https://x/trt1.png"
    show = chans[2]
    assert show.headers == {"Referer": "https://showtv.com.tr/", "User-Agent": "Foo"}


def test_parse_other_shapes():
    d = {"channels": [{"Title": "NTV", "stream_url": "https://n/ntv.m3u8",
                       "sources": [{"url": "https://n/2.m3u8", "headers": {"referer": "https://r/"}}],
                       "headers": {"User-Agent": "UA"}}]}
    c = json_lists.parse_json(json.dumps(d))
    assert [x.url for x in c] == ["https://n/ntv.m3u8", "https://n/2.m3u8"]
    assert c[1].headers == {"User-Agent": "UA", "Referer": "https://r/"}
    by_cat = {"Spor": [{"name": "TRT Spor", "url": "https://s/1.m3u8"}]}
    c = json_lists.parse_json(json.dumps(by_cat))
    assert c[0].group == "Spor"


def test_not_a_channel_list():
    assert json_lists.parse_json("not json") is None
    assert json_lists.parse_json(json.dumps({"version": 2, "stats": {}})) is None
    assert json_lists.is_json_url("https://gist.githubusercontent.com/u/1/raw/abc/channels.json")
    assert not json_lists.is_json_url("https://a/live.m3u8")


def test_fetch_source_reads_json(monkeypatch):
    monkeypatch.setattr(build, "get_text", lambda url, timeout=None: json.dumps(GIST))
    url, kind, chans = build.fetch_source(("https://g/channels.json", "manual"))
    assert chans is not None and len(chans) == 3


def test_armor_json_and_cache(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(json_lists, "CACHE_FILE", str(tmp_path / "state" / "zirhli_json.json"))
    src = "https://gist.example/u/raw/channels.json"
    (tmp_path / "zirhli.m3u").write_text(
        "#EXTM3U\n" + src + "\n#EXTINF:-1,ATV\nhttps://a.example/atv.m3u8\n", encoding="utf-8")
    calls = []

    def fake_get(url, timeout=None):
        calls.append(url)
        return json.dumps(GIST)
    import engine.fetch as F
    monkeypatch.setattr(F, "get_text", fake_get)
    reg = identity.load_registry(None)
    _, armor = build.load_armor(reg)
    assert calls == [src]
    urls = {c.url for c in armor}
    assert "https://a.example/trt1/index.m3u8" in urls and "https://a.example/atv.m3u8" in urls
    assert src not in urls                       # liste adresi kanal sayılmadı
    assert all(c.armored for c in armor)
    assert any(c.cid == "trt1" for c in armor)

    # Adres açılmazsa son sağlam kopya kullanılır
    monkeypatch.setattr(F, "get_text", lambda url, timeout=None: None)
    _, armor2 = build.load_armor(reg)
    assert {c.url for c in armor2} == urls
    # Yalnızca-test modu indirme yapmaz, kopyayı kullanır
    calls.clear()
    monkeypatch.setattr(F, "get_text", fake_get)
    _, armor3 = build.load_armor(reg, fetch=False)
    assert calls == [] and {c.url for c in armor3} == urls

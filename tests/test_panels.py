# -*- coding: utf-8 -*-
"""Canlı Spor Panel adres çözücü (engine/panels.py) testleri."""
from engine import panels as P

_MENU = ('[s1_tipo=2][s1_html=<a href="go:atom"><span class="title">CANLI SPOR PANEL</span></a>'
         '<a href="go:ardaspor1"><span class="title">CANLI SPOR PANEL 2</span></a>]')


def _raw(menu=_MENU, panel1_idgo="atom", panel2_idgo="ardaspor1"):
    return (
        "[idseccs=1,2,3]" + menu +
        f"[s2_idgo={panel1_idgo}][s2_tipo=1][s2_url=https://example.com/atom/]"
        f"[s3_idgo={panel2_idgo}][s3_tipo=1][s3_url=https://example.com/arda/]"
    )


def test_resolve_finds_both_panels():
    out = P.resolve(_raw())
    assert out == [
        {"id": "panel1", "title": "Panel 1", "url": "https://example.com/atom/"},
        {"id": "panel2", "title": "Panel 2", "url": "https://example.com/arda/"},
    ]


def test_resolve_survives_idgo_rename_via_title_text():
    # Kaynak go:atom'u go:atom100 yapsa bile menüdeki başlık metni aynı kalırsa bulunur.
    menu = _MENU.replace('go:atom"', 'go:atom100"')
    out = P.resolve(_raw(menu=menu, panel1_idgo="atom100"))
    assert {"id": "panel1", "title": "Panel 1", "url": "https://example.com/atom/"} in out


def test_resolve_falls_back_to_known_go_id_if_title_text_missing():
    # Menüdeki başlık metni kaybolsa (biçim değişse) bile idgo hâlâ "atom"/"ardaspor1" ise bulunur.
    out = P.resolve(_raw(menu='[s1_tipo=2][s1_html=<a href="go:atom">Spor</a>]'))
    assert {"id": "panel1", "title": "Panel 1", "url": "https://example.com/atom/"} in out


def test_resolve_none_when_format_unrecognized():
    assert P.resolve("tamamen bozuk cevap") is None
    assert P.resolve("") is None


def test_resolve_accepts_extra_panel_via_site_defs_without_code_change():
    # panel_sites.json'a yeni bir panel eklendiğinde (örn. "CANLI SPOR PANEL 3")
    # engine/panels.py'ye dokunmadan, sadece site_defs listesine ekleyerek bulunmalı.
    # Ayrıca "PANEL 3" metni "PANEL" alt dizisini de içerir; en uzun (en özgül)
    # eşleşme kazanmalı ki panel1/panel2 yanlışlıkla bu girdiyi kapmasın.
    menu = (_MENU.replace('</a>]', '') +
            '<a href="go:yeni"><span class="title">CANLI SPOR PANEL 3</span></a>]')
    raw = (
        "[idseccs=1,2,3,4]" + menu +
        "[s2_idgo=atom][s2_tipo=1][s2_url=https://example.com/atom/]"
        "[s3_idgo=ardaspor1][s3_tipo=1][s3_url=https://example.com/arda/]"
        "[s4_idgo=yeni][s4_tipo=1][s4_url=https://example.com/yeni/]"
    )
    site_defs = P.load_site_defs() + [
        {"id": "panel3", "title": "Panel 3", "match": "CANLI SPOR PANEL 3", "fallback_go_id": "yeni"}
    ]
    out = P.resolve(raw, site_defs=site_defs)
    assert out == [
        {"id": "panel1", "title": "Panel 1", "url": "https://example.com/atom/"},
        {"id": "panel2", "title": "Panel 2", "url": "https://example.com/arda/"},
        {"id": "panel3", "title": "Panel 3", "url": "https://example.com/yeni/"},
    ]

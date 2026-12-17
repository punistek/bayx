# -*- coding: utf-8 -*-
"""Kacakspor5 kanal kartı ayrıştırıcısı (engine/kacakspor5.py) testleri."""
from engine import kacakspor5 as K

_SAMPLE = '''
<a class="single-match show single-channel-item single-match-row" data-name="BeIN Sports 1"
   title="BeIN Sports 1" data-stream="androstreamlivebs1" data-seo-description=""
   href="/channel/bein-sports-1-canli-izle">x</a>
<a class="single-match show single-channel-item single-match-row" data-name="BeIN Sports 2"
   title="BeIN Sports 2" data-stream="androstreamlivebs2" href="/channel/bein-sports-2-canli-izle">x</a>
'''


def test_cards_extracts_name_and_href():
    assert K._cards(_SAMPLE) == [
        ('BeIN Sports 1', '/channel/bein-sports-1-canli-izle'),
        ('BeIN Sports 2', '/channel/bein-sports-2-canli-izle'),
    ]


def test_cards_skips_empty_or_placeholder_href():
    raw = '<a data-name="Boş" data-stream="x" href="">a</a><a data-name="Diyez" data-stream="y" href="#">a</a>'
    assert K._cards(raw) == []


def test_cards_empty_when_unrecognized():
    assert K._cards('tamamen bozuk cevap') == []
    assert K._cards('') == []


def test_fetch_builds_absolute_urls(monkeypatch):
    monkeypatch.setattr(K, 'get_text', lambda url, timeout=None, session=None, headers=None: _SAMPLE)
    out = K.fetch(session=object(), base_url='https://www.kacakspor5.com/')
    assert out == [
        {'name': 'BeIN Sports 1', 'url': 'https://www.kacakspor5.com/channel/bein-sports-1-canli-izle'},
        {'name': 'BeIN Sports 2', 'url': 'https://www.kacakspor5.com/channel/bein-sports-2-canli-izle'},
    ]


def test_fetch_none_when_home_unreachable(monkeypatch):
    monkeypatch.setattr(K, 'get_text', lambda url, timeout=None, session=None, headers=None: None)
    assert K.fetch(session=object()) is None

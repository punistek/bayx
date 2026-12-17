# -*- coding: utf-8 -*-
"""Betmatik kanal listesi ayrıştırıcı (engine/betmatik.py) testleri."""
from engine import betmatik as B

# data-reality.com/channels.php'den gerçek bir kayıt (HAR) parçası.
_SAMPLE = '''
<a class="single-match show " href="channel?id=zirve" data-matchtype="Zirve" target="macth-video">
<img src="img/tv.png" style="border-radius:0px !important;" width="20" height="20" loading="lazy">
<div class="match-detail">
<div class="event"><span class="lives">7/24</span></div>
    <div class="teams">
        <div class="home">BEIN SPORTS 1</div>
        <div class="away" style="text-align:right;"><img src="img/beinsports1.png" style="border-radius:0px !important; margin-top:-10px;" width="100" loading="lazy"></div>
    </div>
</div>
</a>
<a class="single-match show " href="channel?id=b2" data-matchtype="Zirve" target="macth-video">
<img src="img/tv.png" style="border-radius:0px !important;" width="20" height="20" loading="lazy">
<div class="match-detail">
    <div class="event"><span class="lives">7/24</span></div>
    <div class="teams">
        <div class="home">BEIN SPORTS 2</div>
        <div class="away" style="text-align:right;"><img src="img/beinsports2.png" style="border-radius:0px !important; margin-top:-10px;" width="100" loading="lazy"></div>
    </div>
</div>
</a>
'''


def test_parse_channels_extracts_name_and_absolute_url():
    out = B.parse_channels(_SAMPLE, 'https://betmatiktv156.com/')
    assert out == [
        {'name': 'BEIN SPORTS 1', 'url': 'https://betmatiktv156.com/channel?id=zirve'},
        {'name': 'BEIN SPORTS 2', 'url': 'https://betmatiktv156.com/channel?id=b2'},
    ]


def test_parse_channels_dedupes_by_id():
    out = B.parse_channels(_SAMPLE + _SAMPLE, 'https://betmatiktv156.com/')
    assert len(out) == 2


def test_parse_channels_empty_when_unrecognized():
    assert B.parse_channels('tamamen bozuk cevap', 'https://betmatiktv156.com/') == []
    assert B.parse_channels('', 'https://betmatiktv156.com/') == []

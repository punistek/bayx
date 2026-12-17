# -*- coding: utf-8 -*-
"""
NetV Gold (config.e-droid.net) kataloğundaki "CANLI SPOR PANEL" tarzı panel
menü girdilerini bulur -> paneller.json.

PuuStream TV uygulaması bu adresleri WebView'de açar (eklenti/medya adresi DEĞİL,
kaynağın kendi maç listesi + player sayfası, bkz. uygulamadaki tv_panels.dart).
Kaynak go: kimliğini (idgo) değiştirebilir (atom -> atom100 gibi); biz görünen
başlık metnine göre buluyoruz, kimlik değişse de takip ederiz. Format hiç
tanınmazsa eski paneller.json'a DOKUNULMAZ (uygulama son iyi adreste kalır).

Hangi panellerin aranacağı panel_sites.json'dan okunur (bkz. load_site_defs).
YENİ BİR PANEL EKLEMEK İÇİN KOD DEĞİŞTİRMEK GEREKMEZ: panel_sites.json'a bir
satır eklemek yeterlidir; uygulama derlenmez, yalnız bot tarafı güncellenir.

Çıktı (paneller.json):
  {"version":1, "generated_at":<sn>, "panels":[
     {"id":"panel1","title":"Panel 1","url":"https://..."},
     {"id":"panel2","title":"Panel 2","url":"https://..."}, ...]}
"""
import json
import os
import re
import time

CONFIG_URL = ("https://config.e-droid.net/srv/config.php?v=224&vname=9.8&idapp=4024449&idusu=0"
              "&cod_g=&gp=0&am=0&idl=tr&pa_env=1&pa=TR&pn=com.bynetvgoldv11&fus=&aid=0000000000000000")
CONFIG_UA = "Android Vinebre Software"

# panel_sites.json okunamazsa (silinmiş/bozuk) kullanılan son bilinen varsayılan liste.
_DEFAULT_SITE_DEFS = [
    {"id": "panel1", "title": "Panel 1", "match": "CANLI SPOR PANEL", "fallback_go_id": "atom"},
    {"id": "panel2", "title": "Panel 2", "match": "CANLI SPOR PANEL 2", "fallback_go_id": "ardaspor1"},
]

SITE_DEFS_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                               "panel_sites.json")

_ANCHOR_RE = re.compile(
    r'<a\s+href=["\']?go:([A-Za-z0-9_]+)["\']?[^>]*>((?:(?!</a>).)*?)</a>',
    re.IGNORECASE | re.DOTALL,
)


def load_site_defs(path=None):
    """panel_sites.json'daki panel tanımlarını okur. Dosya yoksa/bozuksa varsayılana döner."""
    p = path or SITE_DEFS_FILE
    try:
        with open(p, "r", encoding="utf-8") as f:
            data = json.load(f)
        sites = data.get("sites")
        if isinstance(sites, list) and sites:
            return sites
    except (OSError, ValueError, AttributeError):
        pass
    return _DEFAULT_SITE_DEFS


def _parse_config(raw):
    m = {}
    for tok in raw.split(']'):
        t = tok.strip()
        if not t.startswith('['):
            continue
        body = t[1:]
        eq = body.find('=')
        if eq < 0:
            m[body] = ''
        else:
            m[body[:eq]] = body[eq + 1:]
    return m


def _idgo2id(m):
    ids = [i for i in (m.get('idseccs') or '').split(',') if i]
    out = {}
    for i in ids:
        go = m.get('s%s_idgo' % i) or ''
        if go and go not in out:
            out[go] = i
    return out


def _title_go_ids(raw, site_defs):
    """Başlık metnine göre go: kimlikleri (idgo kimliği değişse de bulur).

    Bir menü girdisinin metni birden fazla tanıma uyabilir (ör. "CANLI SPOR
    PANEL 2" içinde "CANLI SPOR PANEL" de geçer) — bu yüzden en UZUN (en
    özgül) eşleşen tanım kazanır, "PANEL 2" "PANEL"den önce denenir.
    """
    by_len = sorted(site_defs, key=lambda s: -len(s.get('match') or ''))
    found = {}
    for mm in _ANCHOR_RE.finditer(raw):
        go_id, inner = mm.group(1), mm.group(2) or ""
        for s in by_len:
            match = s.get('match')
            if match and match in inner:
                found.setdefault(s['id'], go_id)
                break
    return found


def resolve(raw, site_defs=None):
    """Config metninden panel listesini çıkar. Format tanınmazsa None (eski dosyaya dokunulmaz)."""
    if site_defs is None:
        site_defs = load_site_defs()
    if not raw or 'idseccs' not in raw:
        return None
    m = _parse_config(raw)
    idgo2id = _idgo2id(m)
    title_go = _title_go_ids(raw, site_defs)
    out = []
    for s in site_defs:
        pid, title = s['id'], s['title']
        go_id = title_go.get(pid) or s.get('fallback_go_id')
        sid = idgo2id.get(go_id) if go_id else None
        url = m.get('s%s_url' % sid) if sid else None
        if url:
            out.append({'id': pid, 'title': title, 'url': url})
    return out or None


def fetch(session, timeout=25):
    from .fetch import get_text  # yalnız burada ağa çıkılır
    raw = get_text(CONFIG_URL, timeout=timeout, session=session, headers={'User-Agent': CONFIG_UA})
    return resolve(raw) if raw else None


def write(path, panels, now=None):
    data = {'version': 1, 'generated_at': int(now or time.time()), 'panels': panels}
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    return data

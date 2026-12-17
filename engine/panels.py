# -*- coding: utf-8 -*-
"""
NetV Gold (config.e-droid.net) kataloğundaki "CANLI SPOR PANEL" / "CANLI SPOR
PANEL 2" girdilerini bulur -> paneller.json.

PuuStream TV uygulaması bu adresleri WebView'de açar (eklenti/medya adresi DEĞİL,
kaynağın kendi maç listesi + player sayfası, bkz. uygulamadaki tv_panels.dart).
Kaynak go: kimliğini (idgo) değiştirebilir (atom -> atom100 gibi); biz görünen
başlık metnine göre buluyoruz, kimlik değişse de takip ederiz. Format hiç
tanınmazsa eski paneller.json'a DOKUNULMAZ (uygulama son iyi adreste kalır).

Çıktı (paneller.json):
  {"version":1, "generated_at":<sn>, "panels":[
     {"id":"panel1","title":"Panel 1","url":"https://..."},
     {"id":"panel2","title":"Panel 2","url":"https://..."}]}
"""
import json
import re
import time

CONFIG_URL = ("https://config.e-droid.net/srv/config.php?v=224&vname=9.8&idapp=4024449&idusu=0"
              "&cod_g=&gp=0&am=0&idl=tr&pa_env=1&pa=TR&pn=com.bynetvgoldv11&fus=&aid=0000000000000000")
CONFIG_UA = "Android Vinebre Software"

# Başlık metninden bulunamazsa düşülen son bilinen go: kimlikleri.
FALLBACK_GO_IDS = {"panel1": "atom", "panel2": "ardaspor1"}

_TITLES = {"panel1": "Panel 1", "panel2": "Panel 2"}

_ANCHOR_RE = re.compile(
    r'<a\s+href=["\']?go:([A-Za-z0-9_]+)["\']?[^>]*>((?:(?!</a>).)*?)</a>',
    re.IGNORECASE | re.DOTALL,
)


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


def _title_go_ids(raw):
    """Başlık metnine göre go: kimlikleri (idgo kimliği değişse de bulur)."""
    found = {}
    for mm in _ANCHOR_RE.finditer(raw):
        go_id, inner = mm.group(1), mm.group(2) or ""
        if 'CANLI SPOR PANEL 2' in inner:
            found.setdefault('panel2', go_id)
        elif 'CANLI SPOR PANEL' in inner:
            found.setdefault('panel1', go_id)
    return found


def resolve(raw):
    """Config metninden panel listesini çıkar. Format tanınmazsa None (eski dosyaya dokunulmaz)."""
    if not raw or 'idseccs' not in raw:
        return None
    m = _parse_config(raw)
    idgo2id = _idgo2id(m)
    title_go = _title_go_ids(raw)
    out = []
    for pid, title in _TITLES.items():
        go_id = title_go.get(pid) or FALLBACK_GO_IDS.get(pid)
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

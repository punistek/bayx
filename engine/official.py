# -*- coding: utf-8 -*-
"""Resmî kaynak çözücü: kanalın KENDİ canlı yayın sayfasından güncel adres.

Büyük kanalların yayın adresleri (ör. daioncdn ?app=... anahtarı) zaman zaman
değişir; kopya listeler eski adresle kalır. Bu katman her turda kanalın kendi
sayfasını okur, sayfada herkese açık duran yayın adresini kalıpla bulur ve aday
yapar. Aday diğerleri gibi sağlık testinden geçer.

Tanımlar official_sources.json'da (depo kökünde), elle düzenlenebilir:
  {"name": "Show TV", "page": "https://www.showtv.com.tr/canli-yayin",
   "host": "ciner.daioncdn.net", "path": "showtv",
   "headers": {"Referer": "https://www.showtv.com.tr/"}}
  - "pattern": regex. Grup varsa 1. grup, yoksa eşleşmenin tamamı alınır.
  - "host" (+ "path"): kalıp bundan kurulur (JSON içindeki kaçışlı adresleri de yakalar).
  - "json_path": sayfa JSON ise (ör. "VideoUrl") o alanın değeri alınır.
  - "url" / "urls": kanalın kendi sunucusundaki SABİT adres(ler) (ör. TRT'nin medya.trt.com.tr
    adresleri). Sayfa okunmadan her turda aday olur; "page" de verilirse ikisi birden denenir.
  - "browser": false → bu kanalda tarayıcı yedeği kullanılmaz.

Çözüm sırası (kanal başına):
  1. sayfa kodu  → kalıpla bulunan adresler (birden çok varsa ANA liste — master — önce)
  2. tarayıcı    → sayfa kodunda yoksa sayfa gerçek tarayıcıda açılır, oynatıcının istediği
                   .m3u8 ağ trafiğinden yakalanır (Playwright kuruluysa; JavaScript'le gelen
                   adresler için)
  3. hafıza      → ikisi de olmazsa son turlarda sağlık testini geçmiş son adres
  + sabit adresler (url/urls) her zaman eklenir.
Her kanalın sonucu REPORT'a yazılır (RAPOR.md "Resmî kaynaklar" bölümü).

Yalnızca sayfada herkese açık verilen adresler okunur; oturum, DRM ya da erişim
kontrolü aşılmaz.
"""
import html
import json
import logging
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor

from . import config as C
from .fetch import BROWSER_UA, get_text
from .parse import Channel

log = logging.getLogger("official")

# Adresin devamı: tırnak/boşluk/<> ve tek başına ters eğik çizgi bitirir; "\/" devam eder.
TAIL = r"""(?:\\/|[^"'\s<>\\])*"""
DEFAULT_PATTERN = r"""https?:(?:\\?/){2}(?:\\/|[^"'\s<>\\])+?\.m3u8""" + TAIL
# Varyant (tek kalite) adresi işaretleri: ana liste (master) bunlardan önce tercih edilir.
VARIANT_RE = re.compile(r"(_\d{3,4}p\b|chunklist|track_\d|/tracks-|_(low|mid|hi|sd|hd)\b|\b\d{3,4}p/)", re.I)
MASTER_RE = re.compile(r"(master|playlist|index|manifest)\.m3u8", re.I)

# Son çalışmanın kanal kanal sonucu: {ad: {...}}  (build ve output okur)
REPORT = {}
_MEMORY = None


# ------------------------------------------------------------------ tanımlar
def load_defs(path=None):
    path = path or C.OFFICIAL_FILE
    if not os.path.exists(path):
        return []
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:  # bozuk dosya motoru durdurmasın
        log.warning("official_sources.json okunamadı: %s", e)
        return []
    items = data.get("channels", data) if isinstance(data, dict) else data
    return [d for d in items if isinstance(d, dict) and d.get("name")
            and (d.get("page") or d.get("url") or d.get("urls")) and d.get("enabled", True)]


def _clean(u):
    u = u.replace("\\/", "/").replace("\\u0026", "&").replace("\\u002F", "/")
    return html.unescape(u).strip().strip("\"'")


def _pattern(d):
    """Tanımın kalıbı. "host" (+ "path") verilmişse kalıp ondan kurulur; JSON içinde
    kaçışlı yazılmış adresleri (ters eğik çizgili) de yakalar."""
    if d.get("pattern"):
        return d["pattern"]
    host = d.get("host")
    if host:
        path = (d.get("path") or "").strip("/")
        sep = r"(?:\\?/)+"
        p = r"https?:" + sep + re.escape(host)
        if path:
            p += sep + sep.join(re.escape(x) for x in path.split("/"))
        return p + TAIL
    return DEFAULT_PATTERN


def _has_own_pattern(d):
    return bool(d.get("pattern") or d.get("host"))


def _norm_url(u):
    u = _clean(u)
    if u.startswith("//"):
        u = "https:" + u
    return u if u.lower().startswith(("http://", "https://")) else None


def rank(urls):
    """Ana liste (master/playlist/index, kalite eki yok) önce; sonra bulunuş sırası."""
    def key(item):
        i, u = item
        return (1 if VARIANT_RE.search(u) else 0, 0 if MASTER_RE.search(u) else 1, i)
    return [u for _, u in sorted(enumerate(urls), key=key)]


def extract_all(text, d):
    """Sayfa metnindeki bütün yayın adresleri (tekrarsız, en iyisi önce)."""
    if not text:
        return []
    jp = d.get("json_path")
    if jp:
        found = [m.group(1) for m in re.finditer(r'"' + re.escape(jp) + r'"\s*:\s*"([^"]+)"', text)]
    else:
        found = []
        for m in re.finditer(_pattern(d), text):
            found.append(m.group(1) if m.groups() and m.group(1) else m.group(0))
    out = []
    for u in found:
        u = _norm_url(u)
        if u and u not in out:
            out.append(u)
    return rank(out)


def extract(text, d):
    """Sayfa metninden en iyi yayın adresi; yoksa None (eski arayüz)."""
    urls = extract_all(text, d)
    return urls[0] if urls else None


def _static_urls(d):
    urls = list(d.get("urls") or [])
    if d.get("url"):
        urls.insert(0, d["url"])
    return [u for u in (_norm_url(x) for x in urls) if u]


def _channel(d, url, how):
    c = Channel(name=d["name"], url=url, logo=d.get("logo", ""), group=d.get("group", ""),
                tvg_id=d.get("tvg_id", ""), headers=dict(d.get("headers") or {}),
                source="official:" + (d.get("page") or url))
    c.raw_name = d["name"]
    c.alive = None
    c.extra = []
    return c


# ------------------------------------------------------------------ hafıza
def _mem():
    global _MEMORY
    if _MEMORY is None:
        try:
            with open(C.OFFICIAL_MEMORY, encoding="utf-8") as f:
                _MEMORY = json.load(f)
            if not isinstance(_MEMORY, dict):
                _MEMORY = {}
        except (OSError, ValueError):
            _MEMORY = {}
    return _MEMORY


def remember(name, url):
    _mem()[name] = {"url": url, "t": int(time.time())}


def save_memory():
    if _MEMORY is None:
        return
    try:
        os.makedirs(os.path.dirname(C.OFFICIAL_MEMORY), exist_ok=True)
        tmp = C.OFFICIAL_MEMORY + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(_MEMORY, f, ensure_ascii=False, indent=0)
        os.replace(tmp, C.OFFICIAL_MEMORY)
    except OSError as e:
        log.warning("Resmî hafıza yazılamadı: %s", e)


# ------------------------------------------------------------------ çözüm
def resolve_one(d):
    """Sayfa kodundan + sabit adreslerden adaylar → [Channel]. Sonuç REPORT'a yazılır."""
    rep = REPORT.setdefault(d["name"], {"page": d.get("page", ""), "how": [], "urls": [],
                                        "reason": "", "test": {}})
    out = []
    if d.get("page"):
        hdrs = dict(d.get("page_headers") or {})
        text = get_text(d["page"], timeout=C.HTTP_TIMEOUT, headers=hdrs or None,
                        max_bytes=3_000_000)
        if text is None:
            rep["reason"] = "sayfa açılmadı"
        else:
            urls = extract_all(text, d)[:3]
            if urls:
                rep["how"].append("sayfa")
                out += [_channel(d, u, "sayfa") for u in urls]
            else:
                rep["reason"] = "sayfa kodunda adres yok"
    statics = _static_urls(d)
    if statics:
        rep["how"].append("sabit")
        out += [_channel(d, u, "sabit") for u in statics]
    rep["urls"] += [c.url for c in out]
    return out


def browser_find(defs, budget_s=None, wait_s=None):
    """Sayfaları gerçek tarayıcıda açar, oynatıcının istediği .m3u8 adreslerini yakalar.
    → {ad: [adresler]}. Playwright yoksa ya da açılamazsa {}."""
    if not defs:
        return {}
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        log.info("Playwright kurulu değil → tarayıcı yedeği atlandı (%d kanal)", len(defs))
        return {}
    budget_s = C.OFFICIAL_BROWSER_BUDGET_SEC if budget_s is None else budget_s
    wait_s = C.OFFICIAL_BROWSER_WAIT_SEC if wait_s is None else wait_s
    t_end = time.time() + budget_s
    found = {}
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(headless=True, args=[
                "--autoplay-policy=no-user-gesture-required", "--mute-audio"])
            ctx = br.new_context(user_agent=BROWSER_UA, locale="tr-TR",
                                 viewport={"width": 1280, "height": 720})
            for d in defs:
                if time.time() > t_end:
                    log.warning("Tarayıcı süresi doldu; %s ve sonrası atlandı", d["name"])
                    break
                own = re.compile(_pattern(d)) if _has_own_pattern(d) else None
                hits = []

                def on_request(req, hits=hits, own=own):
                    u = req.url
                    if ".m3u8" not in u.lower() and not (own and own.search(u)):
                        return
                    if own and not own.search(u):
                        return              # kanalın kendi sunucusu verilmişse reklam vb. alınmaz
                    if u not in hits:
                        hits.append(u)

                page = ctx.new_page()
                page.on("request", on_request)   # iframe'lerdeki istekler dahil
                try:
                    page.goto(d["page"], wait_until="domcontentloaded", timeout=25_000)
                except Exception as e:
                    log.info("Tarayıcı: %s açılmadı (%s)", d["name"], type(e).__name__)
                clicked = False
                deadline = time.time() + wait_s
                while time.time() < deadline and not hits:
                    page.wait_for_timeout(1000)
                    if not clicked and time.time() > deadline - wait_s + 3:
                        clicked = True      # 3 sn sonra hâlâ yoksa oynat düğmesine bas
                        for sel in (".vjs-big-play-button", "[class*=play-button]", "[class*=PlayButton]",
                                    "button[aria-label*=Oynat]", "button[aria-label*=Play]", "video"):
                            try:
                                page.locator(sel).first.click(timeout=800)
                                break
                            except Exception:
                                continue
                if hits:
                    page.wait_for_timeout(1500)  # master'dan sonra gelen istekleri de topla
                    found[d["name"]] = rank([_norm_url(h) for h in hits if _norm_url(h)])[:3]
                page.close()
            br.close()
    except Exception as e:
        log.warning("Tarayıcı yedeği çalışmadı: %s", e)
    return found


def collect(defs=None, browser=None):
    """Bütün resmî tanımlar → aday kanallar (sağlık testinden geçecek)."""
    REPORT.clear()
    defs = load_defs() if defs is None else defs
    if not defs:
        return []
    with ThreadPoolExecutor(max_workers=min(8, len(defs))) as ex:
        results = list(ex.map(resolve_one, defs))
    out, need_browser = [], []
    for d, chans in zip(defs, results):
        chans = chans or []           # (testlerde resolve_one None döndürebilir)
        if isinstance(chans, Channel):
            chans = [chans]
        out += chans
        rep = REPORT.setdefault(d["name"], {"page": d.get("page", ""), "how": [], "urls": [],
                                            "reason": "", "test": {}})
        if d.get("page") and "sayfa" not in rep["how"] and d.get("browser", True):
            need_browser.append(d)

    use_browser = C.OFFICIAL_BROWSER if browser is None else browser
    if use_browser and need_browser:
        log.info("Tarayıcı yedeği: %d kanal (sayfa kodunda adres yok)", len(need_browser))
        got = browser_find(need_browser)
        for d in need_browser:
            urls = got.get(d["name"]) or []
            if urls:
                REPORT[d["name"]]["how"].append("tarayıcı")
                REPORT[d["name"]]["reason"] = ""
                REPORT[d["name"]]["urls"] += urls
                out += [_channel(d, u, "tarayıcı") for u in urls]

    # Hafıza: bu tur sayfadan/tarayıcıdan hiç adres çıkmayan kanallara son sağlam adres
    mem = _mem()
    for d in defs:
        rep = REPORT.get(d["name"])
        if not rep or any(h in rep["how"] for h in ("sayfa", "tarayıcı")):
            continue
        rec = mem.get(d["name"]) or {}
        if rec.get("url") and rec["url"] not in rep["urls"]:
            rep["how"].append("hafıza")
            rep["urls"].append(rec["url"])
            out.append(_channel(d, rec["url"], "hafıza"))

    ok = sum(1 for r in REPORT.values() if r["urls"])
    log.info("Resmî kaynaklar: %d/%d kanal için %d aday adres", ok, len(defs), len(out))
    return out


def annotate(chans, probes):
    """Sağlık testi sonuçlarını rapora işle; sağlam resmî adresleri hafızaya yaz.
    Eşleşme ADRESLE yapılır: resmî adres başka bir listede de varsa o kopya test edilmiştir."""
    by_url = {}
    for c, p in zip(chans, probes):
        cur = by_url.get(c.url)
        if cur is None or (not cur.ok and p.ok):
            by_url[c.url] = p
    for name, rep in REPORT.items():
        for u in rep.get("urls") or []:
            p = by_url.get(u)
            if p is None:
                continue
            rep["test"][u] = (p.status, p.reason)
            if p.ok:
                remember(name, u)

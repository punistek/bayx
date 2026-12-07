# -*- coding: utf-8 -*-
"""
Aday m3u kaynaklarını toplar:

  sources.txt (elle)  — her satıra bir adres. Desteklenen biçimler:
      https://.../liste.m3u                       → doğrudan m3u
      https://github.com/kullanici/depo           → depodaki TÜM .m3u/.m3u8 dosyaları
      https://github.com/kullanici/depo/tree/dal/klasor   → o klasördeki dosyalar
      https://github.com/kullanici/depo/blob/dal/a.m3u    → raw adrese çevrilir
      https://gist.github.com/kullanici/abc123     → gist içindeki m3u dosyaları
  CURATED_SOURCES     — config.py'deki bilinen açık kaynaklar
  GitHub depo/konu araması — son X günde güncellenen TR iptv depoları
  GitHub kod araması (token gerekir) — taze .m3u dosyaları

Çıktı: [(url, tür)]  tür: manual | curated | auto
"""
import logging
import os
import re
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed, TimeoutError as FutTimeout
from datetime import datetime, timedelta, timezone

from . import budget
from . import config as C
from .fetch import get_json, gh_headers

log = logging.getLogger("sources")

GH_RE = re.compile(r"^https?://(?:www\.)?github\.com/([^/\s]+)/([^/\s#?]+)(?:/(tree|blob|raw)/([^/\s]+)(/[^\s#?]*)?)?/?$", re.I)
GIST_RE = re.compile(r"^https?://gist\.github(?:usercontent)?\.com/([^/\s]+)/([0-9a-f]{8,})", re.I)
M3U_EXT = (".m3u", ".m3u8")
_FILBOX_NAMES = {
    "24tv": "24 TV", "ahaber": "A Haber", "akittv": "Akit TV", "anews": "A News",
    "apara": "A Para", "aspor": "A Spor", "atvavrupa": "ATV Avrupa",
    "beinsportshaber": "beIN Sports Haber", "benguturk": "Beng\u00fc T\u00fcrk",
    "beyaz": "Beyaz TV", "cartoonnetworktr": "Cartoon Network T\u00fcrk\u00e7e",
    "cartoonnetworkeng": "Cartoon Network \u0130ngilizce", "cnnturk": "CNN T\u00fcrk",
    "ekoltv": "Ekol TV", "haberglobal": "Haber Global", "halktv": "Halk TV",
    "kabetv": "Kabe TV", "kanal1": "Kanal 1", "kanal7": "Kanal 7", "kanald": "Kanal D",
    "koytv": "K\u00f6y TV", "kozatv": "Koza TV", "liderhaber": "Lider Haber",
    "minikacocuk": "Minika \u00c7ocuk", "show": "Show TV", "showturk": "Show T\u00fcrk",
    "sifirtv": "S\u0131f\u0131r TV", "startv": "Star TV", "szc": "S\u00f6zc\u00fc TV",
    "tarimturk": "Tar\u0131m T\u00fcrk", "telenews": "Tele News", "tgrtbelgesel": "TGRT Belgesel",
    "tgrthaber": "TGRT Haber", "thturkhaber": "TH T\u00fcrk Haber", "trt1": "TRT 1",
    "trtcocuk": "TRT \u00c7ocuk", "trthaber": "TRT Haber", "tv2": "teve2",
    "tytturk": "TYT T\u00fcrk", "ulketv": "\u00dclke TV", "bextv": "BEX TV",
}


def filbox_channel_name(url):
    parsed = urllib.parse.urlsplit(url)
    path = urllib.parse.unquote(parsed.path).strip("/").split("/")
    if parsed.hostname != "raw.githubusercontent.com" or path[:2] != ["yaskar661-lgtm", "stream"]:
        return None
    tail = path[5:] if path[2:4] == ["refs", "heads"] else path[3:]
    if len(tail) < 2 or tail[0] != "filbox":
        return None
    stem, extension = os.path.splitext(tail[-1].lower())
    if not stem or extension not in M3U_EXT:
        return None
    name = stem.removesuffix("hd")
    return _FILBOX_NAMES.get(name, name.upper())


SKIPPED = {"foreign": 0, "capped": 0}
_TR_FILE_HINTS = ("turk", "turkiye", "turkey", "tr", "tur", "trt", "kanal", "ulusal", "yerel",
                  "canli", "spor", "haber", "ulke")


def excluded(url):
    """Kendi çıktımız / kopyası / elle dışlanan kaynak mı?"""
    low = url.lower()
    own = os.environ.get("GITHUB_REPOSITORY", "").lower()
    pats = [x.lower() for x in C.EXCLUDE_SOURCES] + ([own] if own else [])
    return any(f"/{x}/" in low or low.endswith(f"/{x}") for x in pats if x)


def foreign_path(path):
    """Dosya yolu yabancı ülke/dil ya da radyo listesi mi? (eng/business.m3u, us.m3u, Oldies...)"""
    low = path.lower()
    if any(w in low for w in C.SKIP_PATH_WORDS):
        return True
    parts = re.split(r"[/]", low)
    for seg in parts[:-1]:
        if seg in C.FOREIGN_PATH_CODES:
            return True
    stem = re.sub(r"\.m3u8?$", "", parts[-1])
    head = re.split(r"[_\-.]", stem)[0]
    return stem in C.FOREIGN_PATH_CODES or (head in C.FOREIGN_PATH_CODES and len(head) <= 3)


def tr_path_score(path):
    toks = set(re.split(r"[^a-z0-9]+", path.lower()))
    return sum(2 for h in _TR_FILE_HINTS if h in toks) + sum(1 for h in _TR_FILE_HINTS
                                                              if len(h) > 3 and h in path.lower())


def _q(path):
    return urllib.parse.quote(path.lstrip("/"), safe="/")


def _raw(o, r, b, path):
    return f"https://raw.githubusercontent.com/{o}/{r}/{_q(b)}/{_q(path)}"


# ------------------------------------------------------------------ depo dosyaları
def _default_branch(o, r):
    j = get_json(f"https://api.github.com/repos/{o}/{r}", headers=gh_headers())
    return (j or {}).get("default_branch")


def _list_jsdelivr(o, r, b):
    j = get_json(f"https://data.jsdelivr.com/v1/packages/gh/{o}/{r}@{_q(b)}?structure=flat")
    if not j:
        return None
    return [f["name"].lstrip("/") for f in j.get("files", [])] or None


def _list_gh_tree(o, r, b):
    j = get_json(f"https://api.github.com/repos/{o}/{r}/git/trees/{_q(b)}?recursive=1",
                 headers=gh_headers())
    if not j:
        return None
    if j.get("truncated"):
        log.warning("Incomplete GitHub tree: %s/%s (%s)", o, r, b)
    return [t["path"] for t in j.get("tree", []) if t.get("type") == "blob"]


def repo_m3u_urls(owner, repo, branch=None, subdir="", auto=False):
    """Bir depodaki tüm m3u/m3u8 dosyalarının raw adresleri.
    auto=True (aramadan gelen depo): yabancı ülke/dil dosyaları atlanır, TR'ye en yakın
    MAX_FILES_PER_REPO dosya alınır. Elle eklenen depolarda (sources.txt) hepsi alınır."""
    repo = repo.removesuffix(".git")
    branches = [branch] if branch else [b for b in (_default_branch(owner, repo), "main", "master") if b]
    seen = set()
    for b in branches:
        if b in seen:
            continue
        seen.add(b)
        files = _list_jsdelivr(owner, repo, b)
        if files is None:
            files = _list_gh_tree(owner, repo, b)
        if not files:
            continue
        sub = subdir.strip("/")
        picked = [f for f in files
                  if f.lower().endswith(M3U_EXT) and (not sub or f.startswith(sub + "/") or f == sub)]
        if auto:
            n0 = len(picked)
            picked = [f for f in picked if not foreign_path(f)]
            SKIPPED["foreign"] += n0 - len(picked)
            picked.sort(key=lambda f: (-tr_path_score(f), not f.lower().endswith(".m3u"), f))
            if len(picked) > C.MAX_FILES_PER_REPO:
                SKIPPED["capped"] += len(picked) - C.MAX_FILES_PER_REPO
                picked = picked[:C.MAX_FILES_PER_REPO]
        return [_raw(owner, repo, b, f) for f in picked]
    return []


def gist_m3u_urls(user, gid):
    j = get_json(f"https://api.github.com/gists/{gid}", headers=gh_headers())
    if not j:
        return [f"https://gist.githubusercontent.com/{user}/{gid}/raw"]
    return [f["raw_url"] for name, f in (j.get("files") or {}).items()
            if name.lower().endswith(M3U_EXT + (".json",)) or "mpegurl" in (f.get("type") or "")]


SLUG_RE = re.compile(r"^([\w.-]+)/([\w.-]+)$")


def expand(url):
    """Bir sources.txt satırını bir veya daha fazla doğrudan m3u adresine çevir."""
    url = url.strip()
    m = SLUG_RE.match(url)
    if m:                                   # "kullanici/depo" kısaltması
        return repo_m3u_urls(*m.groups())
    m = GH_RE.match(url)
    if m:
        o, r, mode, b, path = m.groups()
        path = (path or "").lstrip("/")
        if mode in ("blob", "raw") and path:
            return [_raw(o, r, b, path)]
        return repo_m3u_urls(o, r, b, path)   # elle eklenen: filtresiz
    g = GIST_RE.match(url)
    if g and "/raw" not in url:
        return gist_m3u_urls(*g.groups())
    return [url]


# ------------------------------------------------------------------ GitHub araması
# Arama aşamasının bitmesi gereken an (collect_all ayarlar). Geçince arama durur,
# o ana kadar bulunanlarla devam edilir.
_SEARCH_END = float("inf")


def _search_over():
    return time.time() > _SEARCH_END


def _since():
    return (datetime.now(timezone.utc) - timedelta(days=C.RECENT_DAYS)).strftime("%Y-%m-%d")


def _search(url):
    j = get_json(url, headers=gh_headers())
    time.sleep(C.SEARCH_PAUSE)          # dakikalık arama sınırı (token'lı 30/dk)
    return j


def gh_search_repos():
    repos = {}
    since = _since()
    queries = [f"{term} pushed:>={since}" for term in C.SEARCH_TERMS + C.TOPIC_SEARCH]
    next_queries = []
    for page in (1, 2):
        for query in queries:
            if _search_over() or len(repos) >= C.MAX_REPOS:
                return list(repos.values())
            params = {"q": query, "sort": "updated", "order": "desc",
                      "per_page": 40, "page": page}
            result = _search("https://api.github.com/search/repositories?"
                             + urllib.parse.urlencode(params)) or {}
            items = result.get("items", [])
            if page == 1 and len(items) == 40 and result.get("total_count", 0) > 40:
                next_queries.append(query)
            for item in items:
                if item.get("archived") or (item.get("fork") and not item.get("stargazers_count")):
                    continue
                repo = item["full_name"]
                if excluded(f"https://github.com/{repo}"):
                    continue
                owner, name = repo.split("/", 1)
                repos.setdefault(repo, (owner, name, item.get("default_branch") or "main"))
                if len(repos) >= C.MAX_REPOS:
                    return list(repos.values())
        queries = next_queries
    return list(repos.values())


def _recent_repo_tree(repo, branch, previous, timeout):
    branch_ref = urllib.parse.quote(branch, safe="")
    url = f"https://api.github.com/repos/{repo}/git/trees/{branch_ref}?recursive=1"
    tree = get_json(url, headers=gh_headers(), timeout=timeout)
    if not isinstance(tree, dict) or not isinstance(tree.get("tree"), list):
        return None
    if tree.get("truncated"):
        log.warning("Recent repository tree truncated: %s (%s)", repo, branch)
        return None
    files = {item["path"]: item["sha"] for item in tree["tree"]
             if item.get("type") == "blob" and item["path"].lower().endswith(M3U_EXT)}
    old_files = previous.get("files", {})
    changed = [path for path in files if files[path] != old_files.get(path)]
    previously_selected = previous.get("selected", [])
    selected = list(dict.fromkeys(changed + [path for path in previously_selected if path in files]
                                  + list(files)))
    return {"files": files, "selected": selected[:C.RECENT_REPO_MAX_FILES]}


def gh_recent_sources(source_state, deadline):
    """Sample new and pushed public repositories without name/path keyword filters."""
    now = int(time.time())
    since = datetime.fromtimestamp(now - 86400, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    stored = getattr(source_state, "recent_repos", {})
    entries = {repo: entry for repo, entry in stored.items()
               if entry.get("checked_at", 0) >= now - 7 * 86400}
    batches = []
    for field in ("pushed", "created"):
        if time.time() >= deadline:
            break
        params = {"q": f"is:public size:>0 {field}:>={since}",
                  "sort": "updated", "order": "desc", "per_page": 50}
        result = get_json("https://api.github.com/search/repositories?" + urllib.parse.urlencode(params),
                          headers=gh_headers(), timeout=5) or {}
        batches.append(iter(result.get("items", [])))
    repos = {}
    while batches:
        for batch in batches[:]:
            item = next(batch, None)
            if item is None:
                batches.remove(batch)
                continue
            repo = item.get("full_name", "")
            branch = item.get("default_branch")
            pushed = item.get("pushed_at")
            if (not branch or not pushed or not SLUG_RE.fullmatch(repo) or item.get("archived")
                    or excluded(f"https://github.com/{repo}")):
                continue
            old = entries.get(repo, {})
            if old.get("pushed_at") != pushed or old.get("branch") != branch:
                repos.setdefault(repo, (branch, pushed, old))

    done = 0
    if repos and C.RECENT_REPO_MAX > 0 and time.time() < deadline:
        with ThreadPoolExecutor(max_workers=min(6, C.THREADS_FETCH)) as pool:
            def scan(repo, branch, previous):
                remaining = deadline - time.time()
                if remaining > 0:
                    return _recent_repo_tree(repo, branch, previous, timeout=min(5, remaining))
                return None

            jobs = {pool.submit(scan, repo, branch, previous): (repo, branch, pushed)
                    for repo, (branch, pushed, previous) in list(repos.items())[:C.RECENT_REPO_MAX]}
            for future in as_completed(jobs):
                repo, branch, pushed = jobs[future]
                result = future.result()
                if result is not None:
                    entries[repo] = dict(result, branch=branch, pushed_at=pushed, checked_at=now)
                    done += 1

    if source_state is not None:
        source_state.recent_repos = entries
    # Reuse discovered URLs on later runs even when the repositories leave the search window.
    urls = []
    ranked = sorted(entries.items(), key=lambda pair: pair[1]["pushed_at"], reverse=True)
    for repo, entry in ranked:
        owner, name = repo.split("/", 1)
        for path in entry["selected"]:
            url = _raw(owner, name, entry["branch"], path)
            if not source_state or not source_state.quarantined(url):
                urls.append(url)
    log.info("Recent public repos: %d new/updated trees, %d playlist candidates", done, len(urls))
    return urls[:C.RECENT_REPO_SOURCE_LIMIT]


def gh_search_code():
    if not C.GITHUB_TOKEN:
        log.info("GITHUB_TOKEN yok → kod araması atlandı")
        return []
    out = set()
    for term in C.CODE_SEARCH_TERMS:
        if _search_over():
            log.warning("Arama süresi doldu → kod araması kesildi")
            break
        url = "https://api.github.com/search/code?" + urllib.parse.urlencode(
            {"q": term, "per_page": C.CODE_SEARCH_PER_PAGE})
        j = get_json(url, headers=gh_headers())
        time.sleep(6.5)                  # kod araması: dakikada 10 istek
        for it in (j or {}).get("items", []):
            repo = (it.get("repository") or {}).get("full_name")
            path = it.get("path", "")
            if not repo or not path or foreign_path(path):
                continue
            # Commit'e sabitlenmiş adres yerine HEAD: dosya güncellendikçe yeni hali gelir
            out.add(f"https://raw.githubusercontent.com/{repo}/HEAD/{_q(path)}")
    return list(out)


RAW_REPO_RE = re.compile(r"^https://raw\.githubusercontent\.com/([^/]+)/([^/]+)/", re.I)


def top_repos(source_state, n):
    """En çok sağlam kanal veren n depo (owner, repo) — kaynak hafızasından."""
    if not source_state or n <= 0:
        return []
    score = {}
    for url, r in (source_state.data or {}).items():
        m = RAW_REPO_RE.match(url)
        if not m:
            continue
        key = (m.group(1), m.group(2))
        slug = f"{key[0]}/{key[1]}".lower()
        if excluded(f"https://github.com/{slug}") or any(w in slug for w in ("radio", "radyo", "music")):
            continue   # kendi çıktımız / radyo-müzik depoları
        score[key] = score.get(key, 0) + int(r.get("alive") or 0)
    ranked = sorted((k for k, v in score.items() if v > 0), key=lambda k: -score[k])
    return ranked[:n]


def gh_fork_repos(source_state):
    """Verimli depoların son RECENT_DAYS günde güncellenen fork'ları."""
    since = _since()
    out = {}
    for owner, repo in top_repos(source_state, C.FORK_TRACK_TOP):
        if _search_over():
            break
        url = (f"https://api.github.com/repos/{owner}/{repo}/forks?"
               + urllib.parse.urlencode({"sort": "newest", "per_page": C.FORK_TRACK_MAX}))
        j = get_json(url, headers=gh_headers())
        for it in j if isinstance(j, list) else []:
            if (it.get("pushed_at") or "")[:10] < since:
                continue
            out.setdefault(it["full_name"], (it["owner"]["login"], it["name"],
                                             it.get("default_branch") or "main"))
    return list(out.values())


# ------------------------------------------------------------------ hepsi
def manual_lines():
    if not os.path.exists(C.SOURCES_FILE):
        return []
    out = []
    with open(C.SOURCES_FILE, encoding="utf-8") as f:
        for ln in f:
            ln = ln.split(" #", 1)[0].strip()
            if ln and not ln.startswith("#") and (ln.lower().startswith("http") or SLUG_RE.match(ln)):
                out.append(ln)
    return out


def collect_all(search=True, source_state=None):
    """Döndürür: [(m3u_url, tür)] — benzersiz."""
    SKIPPED.update(foreign=0, capped=0)
    found = {}

    def add(urls, kind):
        for u in urls:
            if u and u not in found:
                found[u] = kind

    manual = manual_lines()
    with ThreadPoolExecutor(max_workers=C.THREADS_FETCH) as ex:
        for lst in ex.map(expand, manual):
            add(lst, "manual")
    log.info("sources.txt: %d satır → %d m3u dosyası", len(manual), len(found))
    add(C.CURATED_SOURCES, "curated")

    if search and C.SEARCH_ENABLED:
        global _SEARCH_END
        t_search = time.time()
        _SEARCH_END = min(t_search + C.SEARCH_BUDGET_MIN * 60, budget.deadline() - 25 * 60)
        if C.RECENT_REPO_SCAN:
            recent_end = min(_SEARCH_END, t_search + C.RECENT_REPO_BUDGET_SEC)
            add(gh_recent_sources(source_state, recent_end), "auto")
        known = [(owner, repo, None) for owner, repo in top_repos(source_state, C.FORK_TRACK_TOP)]
        repos = list({(o, r): (o, r, b) for o, r, b in
                      known + gh_search_repos() + gh_fork_repos(source_state)}.values())
        log.info("GitHub aramasında %d depo bulundu, dosyalar listeleniyor...", len(repos))
        # Kod aramasına da süre kalsın: depo listeleme aramanın en fazla ~%75'i.
        list_end = t_search + (_SEARCH_END - t_search) * 0.75
        ex = ThreadPoolExecutor(max_workers=C.THREADS_FETCH)
        futs = [ex.submit(repo_m3u_urls, *t, auto=True) for t in repos]
        done_n = 0
        try:
            for f in as_completed(futs, timeout=max(1.0, list_end - time.time())):
                try:
                    add(f.result(), "auto")
                except Exception as e:   # tek depo tüm aramayı durdurmasın
                    log.debug("depo listeleme hata: %s", e)
                done_n += 1
        except FutTimeout:
            log.warning("Depo listeleme süresi doldu: %d/%d depo listelendi, kalanı bu tur atlandı",
                        done_n, len(repos))
        ex.shutdown(wait=False, cancel_futures=True)
        log.info("Depo listeleme: %d depo · %.0f sn", done_n, time.time() - t_search)
        code = gh_search_code()
        if code:
            log.info("Kod aramasından %d dosya", len(code))
        add(code, "auto")
        log.info("Arama toplam %.0f sn", time.time() - t_search)

    out = []
    skipped = 0
    found = {u: k for u, k in found.items() if not excluded(u)}
    for u, kind in found.items():
        if kind == "auto" and source_state and source_state.quarantined(u):
            skipped += 1
            continue
        out.append((u, kind))
    if skipped:
        log.info("Karantinadaki (verimsiz) %d kaynak bu tur atlandı", skipped)
    if SKIPPED["foreign"] or SKIPPED["capped"]:
        log.info("Yabancı ülke/dil dosyası atlandı: %d · depo başı sınır nedeniyle atlanan: %d",
                 SKIPPED["foreign"], SKIPPED["capped"])
    log.info("Toplam benzersiz m3u kaynağı: %d", len(out))
    return out

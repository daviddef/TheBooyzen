#!/usr/bin/env python3
"""One flat search index over the whole archive: people, places, pages and every
section heading with the paragraph under it. Run after `npm run build`."""
import json, os, re, glob, html, unicodedata
import sys

# --- the shared row contract -------------------------------------------------
# All seven archives now emit {k,t,s,h,q}: kind, title, subtitle, href, and a
# lowercased accent-folded haystack. The box that reads it is one component in
# @daviddef/archive-kit, so the schema has to be the same everywhere.
# One fold, shared with the search box and the other six archives.
sys.path.insert(0, os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "site", "node_modules", "@daviddef", "archive-kit", "kit", "tools"))
import searchkit  # noqa: E402
from nameforms import unlink  # noqa: E402  (this script's own folder is already on sys.path)

_fold = searchkit.fold

# THE FAMILY'S SPELLINGS ARE ONE NAME TO THE SEARCH BOX (audit E3, 22 December 2026). The box folds accents and nothing else,
# so ?q=booysen gave 994 results and ?q=booyzen 2,270 for one family, while /people/, /register/ and /searched/ already read
# site/src/data/namefold.json. The box is the kit's and takes no fold, so the fold goes where the kit reads it: into each row's
# haystack. A row that holds any spelling of a SURNAME also holds the others, so a query finds every spelling. It widens what
# a query matches and merges no record (namefold.json's own words). Only surname groups are folded: a group is a surname's if
# one of its forms is the last word of a person's name in people.json, which keeps Jacobus = James = Koos (given names, and a
# great deal of noise on a page of 13,000 rows) out of the haystack.
def _surname_groups():
    nf = json.load(open(os.path.join("site", "src", "data", "namefold.json"), encoding="utf-8"))["fold"]
    people = json.load(open(os.path.join("site", "src", "data", "people.json"), encoding="utf-8"))["people"]
    last = {_fold(re.sub(r"[^\w\s]", " ", p["n"])).split()[-1] for p in people if p.get("n")}
    groups = {}
    for form, canon in nf.items():
        groups.setdefault(_fold(canon), set()).update({_fold(form), _fold(canon)})
    return [g for g in groups.values() if g & last]

_SURNAME_GROUPS = _surname_groups()

def fold_family(q):
    words = set(re.findall(r"[a-z0-9]+", q))
    words |= {w[:-1] for w in words if len(w) > 4 and w.endswith("s")}     # Booyzens, Booysens: the possessive and the plural fold too
    extra = set()
    for g in _SURNAME_GROUPS:
        if g & words:
            extra |= g - words
    return q + (" " + " ".join(sorted(extra)) if extra else "")

def to_contract(rows):
    out = []
    for r in rows:
        k = r.get("k", "Page")
        t = r.get("t", "")
        s = r.get("s", r.get("d", ""))
        h = r.get("h", r.get("u", ""))
        q = r.get("q", r.get("x", ""))
        row = searchkit.row(k, t, s, h, q)
        row["q"] = fold_family(row["q"])
        out.append(row)
    return out

# THE BUILD TO READ. ARCHIVE_OUT beats the default, the way it does for every kit
# tool (kit/tools/outdir.py): an isolated build lives in site/$ARCHIVE_OUT, and this
# step used to read site/dist regardless, so a session building somewhere of its
# own derived its search index from whoever last built the shared directory. Found
# 9 October 2026 folding the letters page away: the index was unchanged by a build
# that had removed a page. The default is still dist, which CI uploads.
DIST, DATA = os.path.join("site", os.environ.get("ARCHIVE_OUT") or "dist"), "site/src/data"
def clean(t):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()

rows = []
d = json.load(open(os.path.join(DATA, "dossiers.json"), encoding="utf-8"))
# A LIVING PERSON IS NOT IN THE SEARCH INDEX: their page is noindex, and the standard
# takes a noindex page out of the sitemap and out of this. living.json is written by
# tools/livingflags.py from the kit's rule.
LIVING = {x["slug"] for x in json.load(open(os.path.join(DATA, "living.json"), encoding="utf-8"))["living"]}
for p in d["people"].values():
    if p["slug"] in LIVING: continue
    rows.append({"k": "Person", "t": p["n"], "s": f'{p["b"]} – {p["d"]} · {p["l"]}',
                 "x": p["r"], "h": f'/people/{p["slug"]}/'})   # one page per person (23 Nov 2026): the name pages are gone
pl = json.load(open(os.path.join(DATA, "places.json"), encoding="utf-8"))
for p in pl["places"]:
    rows.append({"k": "Place", "t": p["n"], "s": f'{p["k"]} · {p["r"]}',
                 "x": p["w"], "h": f'/places/{p["slug"]}/'})

SKIP = ("/who/", "/places/", "/search/")
for f in sorted(glob.glob(os.path.join(DIST, "**", "index.html"), recursive=True)):
    route = f[len(DIST):-len("index.html")] or "/"
    if any(route.startswith(s) for s in SKIP): continue
    # a page the build-time name linker has been over reads the same as one it has not (see nameforms.unlink)
    raw = unlink(open(f, encoding="utf-8").read())
    # A redirect page is an address that moved, not a page: it has no body to find,
    # and "Redirecting to: ..." was being offered as a search result for /log/ and
    # /changed/. It stays built so the old address keeps working.
    if 'http-equiv="refresh"' in raw[:600]: continue
    # a page that says noindex is not offered to a search box either (the living)
    if re.search(r'<meta name="robots" content="[^"]*noindex', raw[:6000]): continue
    title = clean((re.search(r"<title>(.*?)</title>", raw, re.S) or [None, ""])[1]).replace(" — The Booyzen Archive", "")
    body = re.sub(r"<(nav|footer)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    # The book's chapter REFERENCE ("I.2", "F.1") printed beside each title on /contents/ is navigation
    # furniture, like the running head and the foot, not something a reader searches for: left in, it
    # turned four /contents/ rows into "f.1 the cover ..." and drifted the committed index with no page changed.
    body = re.sub(r'<b class="bk-r"[^>]*>.*?</b>', " ", body, flags=re.S | re.I)
    dek = clean((re.search(r'<p class="dek"[^>]*>(.*?)</p>', body, re.S) or [None, ""])[1])
    rows.append({"k": "Page", "t": title, "s": route, "x": dek[:300], "h": route})
    # split the body at every <h2> so each heading takes the text that follows it,
    # however long the section is
    chunks = re.split(r"<h2[^>]*>", body, flags=re.I)[1:]
    for ch in chunks:
        parts = re.split(r"</h2>", ch, maxsplit=1, flags=re.I)
        if len(parts) != 2: continue
        head, tail = clean(parts[0]), clean(parts[1])
        if len(head) < 4 or len(head) > 160: continue
        rows.append({"k": "Section", "t": head, "s": title, "x": tail[:340], "h": route})
    for m in re.finditer(r"<h3[^>]*>(.*?)</h3>", body, re.S | re.I):
        head = clean(m.group(1))
        if 6 <= len(head) <= 140:
            rows.append({"k": "Section", "t": head, "s": title, "x": "", "h": route})

# THE LOG ENTRIES. Until 9 October 2026 each entry was an <h3> on /research-log/ and so
# was indexed by the loop above. That page folded into /changes/, whose entries are drawn
# by the kit's Changes component under one heading per DAY, so the entries stopped being
# headings and 140 findable rows would have vanished. They come from the data instead,
# which is also where /changes/ draws them: a reader searching for a finding still lands
# on the page that shows it.
for _e in json.load(open(os.path.join(DATA, "log.json"), encoding="utf-8"))["entries"]:
    _t = re.sub(r"[*`]+", "", _e.get("t", "")).strip()
    if 6 <= len(_t) <= 140:
        rows.append({"k": "Section", "t": _t, "s": "What changed", "x": re.sub(r"[*`]+", "", _e.get("w", ""))[:340], "h": "/changes/"})

seen, out = set(), []
for r in rows:
    key = (r["k"], r["t"], r["h"])
    if key in seen: continue
    seen.add(key); out.append(r)
json.dump(to_contract(out), open("site/public/searchindex.json", "w"), ensure_ascii=False)
from collections import Counter
print(f"{len(out)} rows ·", dict(Counter(r["k"] for r in out)))

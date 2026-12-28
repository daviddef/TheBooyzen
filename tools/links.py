#!/usr/bin/env python3
"""Check every internal link resolves to a built page, every local img exists,
and every built page is reachable from another page."""
import json, os, re, sys, collections

# ARCHIVE_OUT lets a session build somewhere of its own, because more than one
# session can build this repo at once and astro empties its outDir on the way in.
# Default stays site/dist - the deploy workflow uploads that exact path.
DIST = os.path.join("site", os.environ.get("ARCHIVE_OUT") or "dist")
# Empty since 12 October 2026: this archive moved to booyzen.defranceski.com and
# serves from the site root, so a correct internal link carries no prefix at all.
# It was "/TheBooyzen" while this was a project-pages site, and left at that it
# failed every link on the site as "not base-prefixed" - the checker agreeing with
# a base the site no longer had. With an empty prefix the base test below is
# always true, and a stray RELATIVE link still fails as "missing".
BASE = ""

pages, assets = set(), set()
for r, _, fs in os.walk(DIST):
    for f in fs:
        rel = os.path.relpath(os.path.join(r, f), DIST)
        if f == "index.html":
            d = os.path.dirname(rel)
            pages.add("/" + (d + "/" if d else ""))
        else:
            assets.add("/" + rel.replace(os.sep, "/"))

# THE ATTRIBUTE MUST SIT INSIDE A REAL TAG. This used to be
#     (?:href|src)="([^"]+)"
# which matches ANYWHERE IN THE BODY, including inside prose that quotes markup.
# Two pages here discuss markup: a searched row quoting a parked domain's
# redirect script, and a work-list row quoting an escaped <a class="ark"
# href="..."> out of another archive's register. Both were read as links, and
# one of them "linked" to /lander, a page nobody ever claimed existed.
#
# The shared kit's checkarchive.py had the identical fault and was fixed on
# 21 September, measured across five archives and 1.45 million internal hrefs:
# the tagged form misses NONE of them and drops only the quoted ones. Lerena
# alone carries 207 of the quoted shape on /register/. This is the same fix in
# this archive's own copy, which the kit change did not reach.
#
# [^<>]* cannot cross a tag boundary, so prose sitting between > and < can
# never match, and an escaped &lt;a href=...&gt; is text and not a tag.
HREF = re.compile(r'<[a-zA-Z][^<>]*?(?:href|src)="([^"]+)"[^<>]*>')
bad_links, bad_assets = [], []

# WHAT'S NEW KEEPS ITS OLDER DAYS IN FILES (Kit What's new v3, olderDaysRoute). A calendar square or a #d2026-.. link on /whats-new/ points at a day the page
# fetches when asked, so the id is in /whats-new-older/<day>.json (the same fragment the page draws), not in the page's own HTML. Those ids count as on /whats-new/.
OLDER_IDS = set()
_older = os.path.join(DIST, "whats-new-older")
if os.path.isdir(_older):
    for _f in sorted(os.listdir(_older)):
        if _f.endswith(".json"):
            OLDER_IDS |= set(re.findall(r'id="([^"]+)"', json.load(open(os.path.join(_older, _f), encoding="utf-8")).get("html", "")))
linked_from = collections.defaultdict(set)

for r, _, fs in os.walk(DIST):
    for f in fs:
        if f != "index.html": continue
        rel = os.path.relpath(os.path.join(r, f), DIST)
        d = os.path.dirname(rel)
        here = "/" + (d + "/" if d else "")
        html = open(os.path.join(r, f), encoding="utf-8").read()
        ids = set(re.findall(r'id="([^"]+)"', html))
        if here == "/whats-new/": ids |= OLDER_IDS
        for h in HREF.findall(html):
            if h.startswith(("http://", "https://", "mailto:", "data:", "//")): continue
            if "' +" in h or "${" in h or "+ base" in h: continue   # JS template, not a link
            if h.startswith("#"):
                if h[1:] and h[1:] not in ids: bad_links.append((here, h, "no such id"))
                continue
            if not h.startswith(BASE):
                bad_links.append((here, h, "not base-prefixed")); continue
            t = h[len(BASE):].split("?")[0]
            t, _, frag = t.partition("#")
            if t in pages:
                linked_from[t].add(here)
            elif t in assets:
                pass
            elif t + "/" in pages:
                linked_from[t + "/"].add(here)
                bad_links.append((here, h, "missing trailing slash"))
            else:
                (bad_assets if "." in os.path.basename(t) else bad_links).append((here, h, "missing"))

# A redirect page is SUPPOSED to have nothing linking to it — it exists so that a
# URL somebody already has keeps working after a rename. Astro writes those as a
# bare <meta http-equiv="refresh">, so they are cheap to recognise and must not be
# reported as orphans for the rest of the site's life.
def is_redirect(route):
    f = os.path.join(DIST, route.strip("/"), "index.html") if route != "/" else os.path.join(DIST, "index.html")
    try:
        head = open(f, encoding="utf-8").read(2000)
    except OSError:
        return False
    return 'http-equiv="refresh"' in head or "Redirecting to:" in head

orphans = sorted(p for p in pages
                 if p != "/" and not (linked_from[p] - {p}) and not is_redirect(p))

print(f"{len(pages)} pages · {len(assets)} assets")
for label, rows in (("BROKEN LINKS", bad_links), ("MISSING FILES", bad_assets)):
    print(f"\n{label}: {len(rows)}")
    for a, b, why in rows[:40]: print(f"  {a}  ->  {b}   ({why})")
print(f"\nORPHAN PAGES (nothing links to them): {len(orphans)}")
for o in orphans: print("  " + o)
sys.exit(1 if bad_links or bad_assets or orphans else 0)

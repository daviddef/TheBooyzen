#!/usr/bin/env python3
"""Twenty-eight checks on the registers this site is mostly made of.

(It said TWELVE until 27 September 2026, having grown to twenty-one without
anybody touching the first line. A file that miscounts itself is a small thing
and it is the same small thing as everything else here: a number written once
and never checked again. If you add a check, change this line.)

The atlas check was written on 15 September to catch one old mistake and caught
eighteen live ones on its first run. These are the same idea pointed at the
other registers, and they exist for the same reason every convention that has
held in this project held: a build refused when it slipped.

  1  doc-with-no-link    a person marked `doc` whose record links nowhere.
                         Documented is a claim. A claim with no visible
                         evidence is the Marico atlas line again, in the
                         register this site is mostly made of.

  2  correction-anchor   a corrections row whose href does not resolve to a
                         real page or anchor. A withdrawal nobody can read is
                         worse than not having published it.

  3  blocked-no-remedy   a searched.json row marked `blocked` whose note never
                         says what would unblock it. A block with no named
                         remedy is indistinguishable from an excuse, and the
                         difference between "searched" and "could not search"
                         is the distinction this archive keeps relearning.

  4  kin-vs-people       a name in kin.js that does not resolve in people.js.
                         On 15 September kin was right and people was wrong -
                         kin had Hermanus Pietersen and his son as two
                         households while people had them merged into one man
                         with a long name, and nothing compared them.

  5  stale-open          a work-list row open more than thirty days. The page
                         marks these; nothing reported them, so a thing blocked
                         in October would still be sitting there in December
                         looking like a thing raised this morning.

  11 evidence-dropped    a person the dossier says is discussed nowhere, whose
                         name the BUILT PAGES plainly carry. This is the Mazza
                         fault: the data is fine, the build eats it, and the
                         person's page ends up asserting that nothing is known
                         about somebody documented a hundred times over.

  12 marriage-orphan     a person whose marriage marriages.json holds and whose
                         page carries no record of it. marriages.json is keyed
                         to a husband and a wife by name and the person page
                         does not read it, so the dossier is the only thing
                         that can carry it across.

  6  kit-behind          the archive-kit pin, against the kit's own head. This
                         archive sat four commits behind and noticed only
                         because a component it needed was missing. An archive
                         silently behind on the shared kit is a convention
                         drifting with nobody watching.
"""
import os, re, sys, json, glob, argparse, datetime, subprocess, html, unicodedata, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "site", "src", "data")


def load(name):
    return json.load(open(os.path.join(D, name), encoding="utf-8"))


def anchors(dist):
    """every page path, and every id on it"""
    pages, ids = set(), set()
    for f in glob.glob(os.path.join(dist, "**", "index.html"), recursive=True):
        rel = os.path.relpath(os.path.dirname(f), dist).replace(os.sep, "/")
        p = "/" if rel == "." else "/" + rel + "/"
        pages.add(p)
        for m in re.finditer(r'id="([A-Za-z0-9_-]+)"', open(f, encoding="utf-8", errors="ignore").read()):
            ids.add(p + "#" + m.group(1))
    return pages, ids



def dslug(s):
    """The same slug dossiers.py builds, so a name can be looked up in it."""
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("\u00ff", "y").replace("\u0178", "Y")
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return s[:60]


def _dist_default():
    """ARCHIVE_OUT wins, matching the kit's own outdir.py convention. This
    tool's --dist default used to be a bare "site/dist", so a session that ran
    it any way other than through the one npm script wrapping the substitution
    got a silent read of whatever build was last left there. Found by the
    D'Arcy session hitting the same fault from the opposite direction three
    times in four days."""
    env = os.environ.get("ARCHIVE_OUT")
    if not env:
        return os.path.join(ROOT, "site", "dist")
    return env if os.path.isabs(env) else os.path.join(ROOT, "site", env)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", default=_dist_default())
    ap.add_argument("--warn-only", action="store_true")
    a = ap.parse_args()
    bad, warn = [], []

    people = load("people.json")["people"]
    pages, ids = anchors(a.dist)

    # 0 - IS THERE A SITE HERE AT ALL? This runs before every other check because
    # an empty or half-written dist makes ALL of them fail at once, and 205
    # failures is the least readable way possible to say "there are no pages".
    #
    # 21 SEPTEMBER 2026: this printed "351 people, 0 pages, 205 failing" while
    # another session's astro build emptied site/dist underneath it. astro clears
    # its outDir on the way in, and eight archives share this machine. Nothing was
    # wrong with the data and the whole run was noise.
    #
    # The remedy is ARCHIVE_OUT, which gives a session a dist of its own; the
    # remedy for a reader is being told which of the two they are looking at.
    if len(pages) < 200:
        print(f"  FAIL  registers  no-site            {len(pages)} page(s) under {a.dist} - this "
              f"archive builds ~800, so the site is missing or half-written and EVERY check "
              f"below would fail for that one reason. Nothing is wrong with the data.")
        print(f"        Another session may be building into the same directory; astro empties "
              f"its outDir on the way in. Rebuild, or give this session its own: "
              f"ARCHIVE_OUT=dist-verify sh build.sh")
        return 0 if a.warn_only else 1

    # 1 - a documented person with nowhere to look
    for p in people:
        if p.get("s") == "doc" and not (p.get("p") or []):
            bad.append(f"doc-with-no-link   {p['n']}: marked documented and links nowhere")

    # 2 - corrections that point at nothing. The hrefs are compared against the
    # page and anchor sets already harvested from the build, so they need no base:
    # a `base = "/TheBooyzen"` sat here until 13 October 2026, assigned and never
    # read. Harmless, and removed because a stale constant that looks load-bearing
    # is the thing somebody later trusts.
    for row in load("corrections.json")["rows"]:
        href = (row[4] or "").strip() if len(row) > 4 else ""
        if not href:
            bad.append(f"correction-anchor  {row[0]} {row[1][:44]}: no link at all")
            continue
        if not href.startswith("/"):
            continue
        page = href.split("#")[0]
        if page not in pages:
            bad.append(f"correction-anchor  {row[0]}: {href} - no such page")
        elif "#" in href and href not in ids:
            bad.append(f"correction-anchor  {row[0]}: {href} - page exists, anchor does not")

    # 3 - a block with no named way out
    OUT = re.compile(r"reading room|in person|depot|errand|sign|log ?in|subscription|letter|writ|"
                     r"telephone|order|film|register|archives|kew|roeland|pretoria|bloemfontein|"
                     r"would unblock|what is left|different route|another route|until", re.I)
    for s in load("searched.json")["sets"]:
        for r in s["rows"]:
            if len(r) > 3 and r[3] == "blocked" and not OUT.search(r[2] or ""):
                warn.append(f"blocked-no-remedy  {s['d']} {r[0][:48]}: nothing says what would unblock it")

    # 4 - kin against people
    src = open(os.path.join(D, "kin.js"), encoding="utf-8").read()
    known = {}
    for p in people:
        known.setdefault(p["n"], []).append(f"{p.get('b','')} {p.get('d','')}")
    # a word boundary, because kin.js also has a `warn:` field and `n:` matched it
    for raw in set(re.findall(r'(?<![A-Za-z])[hwn]:\s*"([^"]+)"', src)):
        bare, _, tok = raw.partition("|")
        if bare not in known:
            bad.append(f"kin-vs-people      kin.js names {bare!r} and people.js has no such person")
        elif tok and not any(tok in s for s in known[bare]):
            bad.append(f"kin-vs-people      kin.js says {raw!r} but no {bare} has {tok!r} in a date")

    # 7 - a letter drafted and never registered, or registered and never written
    req = os.path.join(ROOT, "requests")
    if os.path.isdir(req):
        letters = load("letters.json")["rows"]
        blob = " ".join((r.get("to", "") + " " + r.get("what", "")).lower() for r in letters)
        for f in sorted(os.listdir(req)):
            if not f.endswith(".md"):
                continue
            # the file name carries the institution; one distinctive word of it must appear
            words = [w for w in re.split(r"[-_.]", f[:-3]) if len(w) > 4]
            if words and not any(w.lower() in blob for w in words):
                warn.append(f"letter-unregistered {f}: drafted in requests/ and not in the letters register")

    # 8 - a searched set pointing at a page or anchor that does not exist
    for st in load("searched.json")["sets"]:
        href = (st.get("h") or "").strip()
        if not href.startswith("/"):
            continue
        page = href.split("#")[0]
        if page not in pages:
            bad.append(f"searched-anchor    {st.get('d')} {st.get('g','')[:38]}: {href} - no such page")
        elif "#" in href and href not in ids:
            bad.append(f"searched-anchor    {st.get('d')} {st.get('g','')[:38]}: {href} - anchor does not exist")

    # 9 - people.js and people.json, which drifted once and lost four people off the index
    src_js = open(os.path.join(D, "people.js"), encoding="utf-8").read()
    names_js = re.findall(r'\{\s*n:\s*"((?:[^"\\]|\\.)*)"', src_js)
    if len(names_js) != len(people):
        bad.append(f"people-drift       people.js has {len(names_js)} records, people.json has "
                   f"{len(people)} - the generated file is stale, rebuild")
    else:
        # NB: not `a` - that is the argparse namespace, and shadowing it here
        # hid a live AttributeError from every later check until 17 Sep 2026.
        in_js = set(x.replace('\\"', '"') for x in names_js)
        in_json = set(p["n"] for p in people)
        for miss in sorted(in_js - in_json)[:5]:
            bad.append(f"people-drift       {miss!r} is in people.js and not in people.json")
        for miss in sorted(in_json - in_js)[:5]:
            bad.append(f"people-drift       {miss!r} is in people.json and not in people.js")

    # 10 - a person who says in terms that the tree is the only source, marked documented
    # A record can be documented AND carry one detail that is not. The status field
    # holds one value and cannot say so, so the person carries a `tree` field
    # naming WHICH claim is untested - and the person page prints it. Reporting
    # the phrase and stopping there was half a check: it said something was wrong
    # without saying what, five times, every build.
    SAYS_TREE = re.compile(r"not from a document this archive has read", re.I)
    for p in people:
        if p.get("s") == "doc" and SAYS_TREE.search(p.get("r", "")) and not p.get("tree"):
            bad.append(f"doc-cites-tree     {p['n']}: marked `doc` and says a claim is not from a "
                       f"document - name which claim, in a `tree` field")

    # 11 - EVIDENCE THAT EXISTS AND NEVER REACHES THE PERSON
    #
    # 17 September 2026. The Mazza archive kept its evidence in two TSVs keyed to
    # a person and the per-person build script read neither, so twelve people
    # whose evidence had been read several times over got a page saying "No
    # record has been read for this person". The data was fine. The build
    # dropped it. Nothing refused.
    #
    # The same fault was live here, by a different route. dossiers.py dropped
    # any name that was a strict prefix of a longer person's name, so the
    # SETTLER - George Augustus Kolbe, named 155 times in the built pages -
    # scored zero mentions and his page said "not yet discussed on any page".
    # Seventeen people, including John Barry, George Mountjoy and Petrus
    # Jacobus Booysen.
    #
    # This gate is written against the SHAPE of the fault, not that one cause:
    # a person whose dossier says the site never mentions them, whose name the
    # built HTML plainly does mention. Any future gatherer that silently eats a
    # person trips it, however it eats them.
    try:
        doss = load("dossiers.json")["people"]
    except Exception:
        doss = None
    if doss:
        body = {}
        for f in glob.glob(os.path.join(a.dist, "**", "index.html"), recursive=True):
            rel = os.path.relpath(os.path.dirname(f), a.dist).replace(os.sep, "/")
            route = "/" if rel == "." else "/" + rel + "/"
            if route.startswith(("/who/", "/places/", "/people/")):
                continue          # these pages are generated FROM the dossier
            t = open(f, encoding="utf-8", errors="ignore").read()
            t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", t, flags=re.S | re.I)
            t = re.sub(r"<nav[^>]*>.*?</nav>", " ", t, flags=re.S | re.I)
            t = re.sub(r"<footer[^>]*>.*?</footer>", " ", t, flags=re.S | re.I)
            body[route] = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
        for d in doss.values():
            # `shared` is not an excuse: two people of one name still have to be
            # mentioned somewhere, and skipping them hid George Mountjoy and
            # Petrus Jacobus Booysen from the first run of this gate.
            if d.get("mentions", 0):
                continue
            pat = re.compile(r"(?<![A-Za-z\u00C0-\u024F])" + re.escape(d["n"])
                             + r"(?![A-Za-z\u00C0-\u024F])")
            where = [r for r, t in body.items() if pat.search(t)]
            if where:
                bad.append(f"evidence-dropped   {d['n']}: the dossier says this person is not "
                           f"discussed anywhere, and the built pages name them on "
                           f"{len(where)} page(s) ({', '.join(sorted(where)[:3])}). The build is "
                           f"throwing evidence away - fix the gatherer, do not silence this")

    # 12 - PERSON-KEYED EVIDENCE THE PERSON PAGE CANNOT SHOW
    #
    # marriages.json keys a marriage to a husband and a wife by name. The person
    # page does not read it, so the only thing that can carry it to the person is
    # the dossier - which means a married person with no mentions is a person
    # whose marriage this archive holds and whose page says nothing is known.
    for r in load("marriages.json")["rows"]:
        for side in ("h", "w"):
            nm = (r.get(side) or "").split("|")[0].strip()
            if not nm or doss is None:
                continue
            sl = dslug(nm)
            d = doss.get(sl)
            if d is not None and not d.get("mentions", 0):
                bad.append(f"marriage-orphan    {nm}: marriages.json holds their marriage "
                           f"({r.get('d','?')}, {r.get('p','?')}) and their page carries no "
                           f"record of it")

    # 13 - A SECTION THAT CANNOT BE LINKED TO, AND IS NOT IN ITS OWN CONTENTS
    #
    # 20 September 2026. /documents/ builds its table of contents by matching
    # <h2 id="...">, so a heading written without an id is silently left out of
    # it AND has no anchor for anything to link to. Thirty-five of them had
    # accumulated - the 1842 will, the 1819 sworn falsehood, the oldest document
    # in the archive - every one a full write-up of a document, none of them
    # reachable and none of them listed. The page rendered perfectly. Nothing
    # refused, because nothing was looking.
    #
    # This is the same shape as check 11: the material was there, the build
    # dropped it on the way to the reader, and the absence was invisible from
    # the inside. An index is only honest if something checks it against what
    # it is supposed to index.
    for fn in sorted(glob.glob(os.path.join(ROOT, "site", "src", "pages", "*.astro"))):
        src = open(fn, encoding="utf-8").read()
        if "matchAll(/<h2 id=" not in src:
            continue  # this page does not build a contents list from its headings
        loose = re.findall(r"<h2(?![^>]*\bid=)[^>]*>([\s\S]*?)</h2>", src)
        for raw in loose:
            txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", raw))).strip()
            bad.append(f"heading-unlinkable {os.path.basename(fn)}: <h2> with no id, so it is "
                       f"missing from the page's own contents and nothing can link to it "
                       f"- \"{txt[:52]}\"")

    # 14 - A CAUSE THAT EXISTS IN THE ROWS AND NOWHERE ELSE
    #
    # 20 September 2026, found by an end-to-end audit rather than by a gate.
    # corrections.json carries a `causes` dictionary and /corrections/ carries its
    # own short `label` map, and a row's cause has to be in BOTH. One row had been
    # sitting since 14 September with cause "reasoning", which was in neither - so
    # the page rendered it with an undefined severity heading and an empty
    # explanation, and said nothing about it.
    #
    # It is the same shape as check 11 and check 13: the data was right, the build
    # dropped it on the way to the reader, and nothing refused. A vocabulary that
    # lives in two files will drift unless something counts them against each other.
    corr = load("corrections.json")
    declared = set(corr.get("causes") or {})
    used = set(r[3] for r in corr["rows"] if len(r) > 3)
    for c in sorted(used - declared):
        bad.append(f"cause-undeclared   corrections.json uses cause {c!r}, which is not in "
                   f"its own `causes` - the page shows no explanation for those rows")
    page = os.path.join(ROOT, "site", "src", "pages", "corrections.astro")
    if os.path.exists(page):
        src = open(page, encoding="utf-8").read()
        m = re.search(r"const label = \{(.*?)\};", src, re.S)
        if m:
            labelled = set(re.findall(r"(\w+)\s*:", m.group(1)))
            for c in sorted(used - labelled):
                bad.append(f"cause-unlabelled   cause {c!r} is used but has no entry in the "
                           f"`label` map on /corrections/ - its heading renders undefined")

    # 15 - A DATA FILE THAT NOTHING READS
    #
    # 20 September 2026, found by an end-to-end audit. A hand-written name-fold file
    # had sat in src/data for weeks and NOTHING imported it - not a page, not a
    # tool, not a script. Its 38 pairs had been merged into the live fold map, so
    # the search was correct and no reader lost anything. But a live-looking data
    # file that nothing reads is the Mazza trap with the safety catch off: the next
    # person to add a fold pair would add it there, the site would not change, and
    # nothing would say so.
    #
    # NB: this check scans tool source, so DO NOT NAME A DATA FILE IN A COMMENT
    # HERE - the first version of this check named its own example and therefore
    # always found it referenced, and passed while the fault was in front of it.
    #
    # A file may declare itself out of service with a top-level "superseded" key
    # saying what replaced it. Anything else unread is a failure.
    data_dir = os.path.join(ROOT, "site", "src", "data")
    srctext = ""
    for pat in ("site/src/**/*.astro", "site/src/**/*.js", "site/src/**/*.mjs",
                "tools/*.py", "tools/*.mjs", "build.sh", "site/package.json",
                # the shared kit's own checkers read data files too, and leaving
                # them out of this scan reported a live file as unread within an
                # hour of another session adding one.
                "site/node_modules/@daviddef/archive-kit/kit/tools/*.py"):
        for fn in glob.glob(os.path.join(ROOT, pat), recursive=True):
            try:
                srctext += open(fn, encoding="utf-8", errors="ignore").read()
            except OSError:
                pass
    for fn in sorted(glob.glob(os.path.join(data_dir, "*.json"))):
        base = os.path.basename(fn)
        if base in srctext:
            continue
        try:
            blob = json.load(open(fn, encoding="utf-8"))
        except Exception:
            blob = {}
        if isinstance(blob, dict) and blob.get("superseded"):
            continue
        bad.append(f"data-unread        site/src/data/{base} is imported by no page, tool or "
                   f"script - either wire it in, delete it, or give it a \"superseded\" key "
                   f"saying what replaced it")

    # 16 - THE GENERATOR READING ITS OWN OUTPUT
    # tools/dossiers.py scrapes the BUILT site, and [slug].astro prints every
    # excerpt the generator stored. For as long as the tool had run, person
    # pages were input: 7,307 of 9,008 excerpts - 81% - were harvested from
    # them, so four fifths of the corpus was the previous cycle re-rendered,
    # and the mention count each page PUBLISHED was near double the real one.
    # Two consecutive runs could not catch it, because both read the same dist.
    #
    # THE TEST IS CHEAP AND EXACT, and it is the landing-site session's: what
    # the file STORES for a person must equal what the page PRINTS for them.
    # A rendering filter can only ever print fewer; a person printing MORE than
    # the file holds means dist and dossiers.json are different generations.
    # Either way the number under somebody's name is not the number behind it.
    # Since kit pin 63f1390 (PR #48, the shared text scale) the kit wraps a paragraph's text in <span class="ts-p">, so the
    # pattern must let the span stand between the <p> and the ellipsis; without it 317 pages "printed fewer" than they stored.
    P_EXCERPT = re.compile(r'<p style="font-size:14\.5px;line-height:1\.66;margin:0">(?:<span class="ts-p">)?\u2026.*?\u2026(?:</span>)?</p>', re.S)
    try:
        doss = load("dossiers.json")["people"]
    except Exception:
        doss = {}
    gap = []
    for sl, v in doss.items():
        f = os.path.join(a.dist, "people", sl, "index.html")
        if not os.path.exists(f):
            continue
        printed = len(P_EXCERPT.findall(open(f, encoding="utf-8").read()))
        stored = len(v.get("hits") or [])
        if printed != stored:
            gap.append(f"{sl} stores {stored} prints {printed}")
    if gap:
        bad.append(f"dossier-drift      {len(gap)} person page(s) print a different number of "
                   f"excerpts than dossiers.json holds - dist and the data are different "
                   f"generations, so the mention count under the name is not the number "
                   f"behind it. Rebuild, or regenerate: " + "; ".join(sorted(gap)[:4]))

    # 17 - A VERDICT THE SEARCH REGISTER CANNOT RENDER
    # searched.astro keys a `badge` map on the verdict and reads badge[k][1].
    # A verdict outside that map is not a bad chip, it is `undefined` indexed
    # at [1], so the page throws and the WHOLE BUILD dies with "Cannot read
    # properties of undefined (reading '1')" against /searched/ and no clue
    # which row did it. That happened on 21 September: one row carried the
    # verdict "NOT READ" where the schema's word for it is `blocked`, and
    # three builds were spent before the row was found by hand. A one-word
    # typo should refuse the build by name, not crash the renderer.
    VERDICTS = ("yes", "no", "part", "blocked", "void")
    try:
        sets = load("searched.json")["sets"]
    except Exception:
        sets = []
    for st in sets:
        for i, r in enumerate(st.get("rows") or []):
            if not isinstance(r, list) or not r:
                bad.append(f"searched-shape     set {st.get('n','?')!r} row {i} is not a row")
                continue
            if r[-1] not in VERDICTS:
                bad.append(f"searched-verdict   set {st.get('n','?')!r} row {i} ends {r[-1]!r}, "
                           f"which searched.astro cannot render - it must be one of "
                           f"{', '.join(VERDICTS)}")

    # 18 - A PIN THAT INHERITED SOMEBODY ELSE'S COORDINATE AND DOES NOT SAY SO
    # Found by the D'Arcy session, 21 September, on their own atlas: TWENTY-ONE
    # places shared the single point 52.53102,-1.26491 - the geocode for the
    # word "England" - carrying 34 people, and every one was stamped exact.
    # Berkeley, the place that archive is about, sat on it beside London,
    # Portsmouth and eighteen more. It repeats down the levels: five on the
    # Queensland centroid, four on Gloucestershire, three on Staffordshire.
    #
    # THE KIT'S checkplaces.py CANNOT SEE THIS AND IS NOT MEANT TO. It refuses a
    # pin outside the country its own text names - a wrong-COUNTRY test. An
    # inherited pin is in the RIGHT country at the wrong precision, so it passes
    # that gate cleanly. Two orthogonal faults, two checks.
    #
    # WHAT IS ACTUALLY WRONG IS NOT SHARING A COORDINATE - it is sharing one
    # while claiming to be exact. This archive has two shared points and both are
    # honest: Manorowen, a farm, sits on Barkly East and Wodehouse, a district,
    # sits on Dordrecht, and in each case the borrower is flagged `approx`. That
    # is a pin saying "about here", which is true. So the test is: share a point
    # with somebody and be silent about it, and the build stops.
    #
    # The second half is the D'Arcy session's own detector, and it is the better
    # one because it names the cause: a place whose coordinate equals that of
    # another place whose whole name is a COMMA-TAIL of its own has inherited
    # that pin. Decided on the recorded string, never on the coordinate alone,
    # so it cannot accuse two towns that genuinely sit close together.
    try:
        _pl = load("places.json")
        _pl = _pl if isinstance(_pl, list) else (_pl.get("rows") or _pl.get("places") or [])
    except Exception:
        _pl = []
    _at = {}
    for _p in _pl:
        if _p.get("lat") is None or _p.get("lon") is None:
            continue
        _at.setdefault((round(_p["lat"], 5), round(_p["lon"], 5)), []).append(_p)
    for _pt, _group in sorted(_at.items()):
        if len(_group) < 2:
            continue
        _mute = [g for g in _group if not g.get("approx")]
        if len(_mute) > 1:
            bad.append("pin-shared-exact   " + ", ".join(repr(g.get("n")) for g in _mute) +
                       f" all sit on {_pt} and none is flagged approx - one of them owns that "
                       f"point and the others are guessing. Flag the borrowers `approx`, or pin them")
        _names = {g["n"].strip().lower(): g for g in _group}
        for g in _group:
            for _t in [t.strip().lower() for t in g["n"].split(",")[1:]]:
                if _t in _names and _names[_t] is not g:
                    bad.append(f"pin-inherited      {g['n']!r} sits on exactly the point of "
                               f"{_names[_t]['n']!r}, which is its own comma-tail - it has inherited "
                               f"the wider place's pin rather than been found")

    # 19 - ONE PERSON, TWO WEDDINGS, AND NO FUNERAL BETWEEN
    # 23 September 2026, and the error was this archive's own. A civil marriage
    # index entered the Commandant's widow under her FIRST husband's surname -
    # "Anna Jacoba Kolbe" - which is how a widow is recorded, and a person was
    # created here for her as though she were a daughter. The archive then held
    # Francis McCabe marrying an Anna Jacoba van der Merwe "about April 1871" on
    # a tree, and an Anna Jacoba Kolbe on 13 July 1871 from a register. SAME
    # GROOM, THREE MONTHS APART, and it sat on the published site for a day.
    #
    # THE TELL WAS ARITHMETIC, NOT PALAEOGRAPHY, which is exactly the kind of
    # thing a machine does better than a reader at midnight: nobody had to look
    # at handwriting, only to add two dates together. So it is a gate now.
    #
    # WHAT IT DOES NOT DO is refuse remarriage. Remarriage is ordinary and this
    # family is full of it - the same woman married in 1843 and again in 1871,
    # twenty-eight years and one funeral apart, and that must pass. The test is
    # a second wedding inside a YEAR to a DIFFERENT person, with no death of the
    # first partner recorded in between. Where the archive holds that death, the
    # pair is honest and passes; where it does not, the build stops and asks.
    #
    # It reads people.json for the deaths rather than trusting the marriage rows,
    # because the whole failure mode is a marriage row being about somebody the
    # archive has misidentified.
    _died = {}
    for _p in people:
        _m = re.search(r"\b(1[6-9]\d\d|20\d\d)\b", str(_p.get("d") or ""))
        if _m:
            _died[_p["n"].strip().lower()] = int(_m.group(1))
    try:
        _mar = load("marriages.json")
        _mar = _mar["rows"] if isinstance(_mar, dict) else _mar
    except Exception:
        _mar = []
    for _side, _other in (("h", "w"), ("w", "h")):
        _by = {}
        for _r in _mar:
            _who, _ds = str(_r.get(_side) or "").strip(), str(_r.get("ds") or "")
            if not _who or _who in ("—", "-") or not re.match(r"^\d{4}-\d\d-\d\d$", _ds):
                continue
            _by.setdefault(_who.lower(), []).append(
                (datetime.date(*map(int, _ds.split("-"))), _who, str(_r.get(_other) or "").strip()))
        for _key, _rows in _by.items():
            _rows.sort()
            for (_d1, _who, _p1), (_d2, _, _p2) in zip(_rows, _rows[1:]):
                if _p1.lower() == _p2.lower() or (_d2 - _d1).days > 366:
                    continue
                _dy = _died.get(_p1.lower())
                if _dy and _d1.year <= _dy <= _d2.year:
                    continue          # widowed in between: ordinary, and documented
                bad.append(f"married-twice      {_who!r} marries {_p1!r} on {_d1} and {_p2!r} "
                           f"on {_d2}, {(_d2 - _d1).days} days apart, and this archive records "
                           f"no death of {_p1!r} between them - one of these two is the same "
                           f"person under another name, or a date is wrong")

    # 20 - QUOTING A DOCUMENT THE ARCHIVE DOES NOT HOLD
    # 23 September 2026. FOUR PAGES OF THIS SITE WERE QUOTING TWO DOCUMENTS AT
    # LENGTH - the 1830 Kolbe letter, NLSA MSB 751, and Schoeman's 1992 DSAB
    # typescript - which existed nowhere but a Downloads folder. Both had been
    # read at full resolution, transcribed, tested line by line and cited, and
    # the archive held neither. It was found by an end-to-end audit and could
    # not have been found any other way, because CUSTODY WAS NOT WRITTEN DOWN
    # ANYWHERE A TOOL COULD READ IT.
    #
    # WHAT WAS TRIED FIRST AND THROWN AWAY, because the failure is instructive.
    # The obvious gate reads the BUILT PAGES for long quotations near an archival
    # reference and demands a file for each. Measured before being written, it
    # produced 54 references and would have failed 40 of them - and nearly every
    # one of those 40 is this archive being honest: MHG 5155/51 and MOOC 7/1/104
    # are quoted precisely BECAUSE they are wanted and not held. A gate that
    # fires on the healthy case is learned as noise inside a week. Tightening it
    # to prose that CLAIMS custody ("read here", "is held here") still left 21,
    # most of them false, because no pattern distinguishes reading an index entry
    # from reading a document.
    #
    # SO CUSTODY IS A FACT AND NOT AN INFERENCE, and it lives in custody.json.
    # This check does the part a machine can actually do: the register and the
    # directory must agree, in both directions. It says plainly what it does not
    # do - it cannot tell whether a sentence claiming to have READ something is
    # true, and no check here should pretend to.
    try:
        _cust = load("custody.json")
        _store = os.path.join(ROOT, _cust.get("store") or "sources/archive-scans")
        _listed = {e["file"] for e in _cust.get("held") or []}
        _ondisk = {f for f in os.listdir(_store)} if os.path.isdir(_store) else set()
        if not os.path.isdir(_store):
            bad.append(f"custody-no-store   custody.json names {_cust.get('store')!r} and there "
                       f"is no such directory - the register describes a store that is not here")
        else:
            for _f in sorted(_listed - _ondisk):
                bad.append(f"custody-missing    custody.json says this archive holds {_f!r} and "
                           f"the file is not in {_cust.get('store')} - it was moved, renamed or "
                           f"never arrived, and a page may be quoting it")
            for _f in sorted(_ondisk - _listed):
                bad.append(f"custody-unlisted   {_f!r} sits in {_cust.get('store')} and is not in "
                           f"custody.json - a document nobody has written down is one nobody can "
                           f"cite, and the register is how this archive knows what it holds")
        for _e in _cust.get("held") or []:
            if not (_e.get("what") or "").strip():
                bad.append(f"custody-nameless   {_e.get('file')!r} is held and the register does "
                           f"not say what it is")
        # the store must not leak: nothing published may point into it
        # A LINK, not a mention. The first draft of this matched the bare string
        # and failed the build over /worklist/, which merely TALKS about the store
        # in a row note - the same error the attribution tool made an hour earlier
        # on the same afternoon, and worth a second line rather than a quiet fix.
        _leak = re.compile(r'(?:href|src|srcset)="[^"]*archive-scans')
        for _f in glob.glob(os.path.join(a.dist, "**", "index.html"), recursive=True):
            if _leak.search(open(_f, encoding="utf-8", errors="ignore").read()):
                _rel = os.path.relpath(os.path.dirname(_f), a.dist).replace(os.sep, "/")
                bad.append(f"custody-published  /{_rel}/ references the custody store, which is "
                           f"library-supplied material kept so a quotation can be checked, not "
                           f"so it can be redistributed")
    except FileNotFoundError:
        bad.append("custody-no-register no custody.json - this archive cannot say what it holds, "
                   "which is the state it was in when it quoted two documents it did not have")

    # 21 - A KEY COLUMN WITH TWO TYPES IN IT
    # 27 September 2026. Row 196 of the work list was written by another session
    # with its number as the STRING "196"; the other 199 were integers. It broke
    # a max() in this session within minutes, and it would break any sort, any
    # lookup by row number, and any check that compares them. Nothing said so:
    # JSON is happy, the page renders, and the build was green.
    #
    # THE COST IS NOT THE ONE ROW, it is that every consumer must now defend
    # itself. One mixed column turns `max(r["n"] for r in rows)` - the obvious,
    # correct-looking line - into a crash on unrelated data written days later
    # by somebody who never saw it.
    _wl = load("worklist.json")["rows"]
    _odd = [r.get("n") for r in _wl if not isinstance(r.get("n"), int)]
    if _odd:
        bad.append(f"worklist-key-type  {len(_odd)} work list row(s) number themselves with "
                   f"something other than an integer: {_odd[:4]!r} - one mixed key column makes "
                   f"every sort and lookup in every session defend itself, and none of them will")
    _dupes = [n for n, c in collections.Counter(
        r.get("n") for r in _wl).items() if c > 1]
    if _dupes:
        bad.append(f"worklist-key-dupe  work list row number(s) {_dupes!r} used more than once - "
                   f"two rows answering to one number means a link to either reaches the wrong one")

    # 22 - THE SAME SEARCH SET PUBLISHED TWICE
    # 27 September 2026, and this archive did it to itself within the hour. A
    # script appended a set to searched.json, SAVED IT, and then crashed on a
    # later unrelated line - a max() over a work-list column that another
    # session had typed as a string. The crash message was about the work list;
    # the damage was in searched.json, already written. The corrected re-run
    # appended the same set a second time, and the page published it twice.
    #
    # NOTHING WOULD HAVE SAID SO. Two identical sets are valid JSON, render
    # perfectly, and read as though the archive searched the same thing twice on
    # the same day - which is a claim about the work, and a false one.
    #
    # THE GENERAL SHAPE, worth the lines because it will happen again: a script
    # that writes several files is not atomic, so a failure in the LAST one
    # leaves the earlier ones committed. Re-running it is not idempotent unless
    # somebody made it so. The gate is cheaper than the discipline.
    _sig = collections.Counter((s.get("g"), s.get("d")) for s in load("searched.json")["sets"])
    for (_g, _d), _c in _sig.items():
        if _c > 1:
            bad.append(f"searched-dupe-set  {_c} sets share the heading {str(_g)[:44]!r} on {_d} "
                       f"- a set published twice reads as the same ground searched twice, which "
                       f"is a claim about the work and a false one")

    # 23 - A CHILD BORN BEFORE THE MARRIAGE IT IS DRAWN UNDER
    # 28 September 2026, and it is the THIRD time this shape has bitten. The
    # archive dated John Augustus Barry I's marriage "about 1850 at Burghersdorp"
    # on the word "probably", written by their son on a death notice sixty-five
    # years later - the same son who had written "Unknown" on his mother's notice
    # three months before. Drawn under that marriage in kin.js, the whole time,
    # was JOHN AUGUSTUS BARRY II, BORN 13 MARCH 1847. Nobody added them up.
    #
    # It is the Anna Jacoba fault again: two dates on one page, published,
    # contradicting each other, and found by a stranger's letter rather than by
    # this archive. Arithmetic is the cheapest evidence there is and it is the
    # kind a machine should be doing.
    #
    # WHAT IT DOES NOT DO. It does not moralise about children born before a
    # wedding, which is ordinary and well documented. It compares a marriage
    # against the children the ARCHIVE ITSELF has drawn under it, and a year is
    # enough slack for a December wedding and a January baby. What it catches is
    # a household whose own numbers cannot both be true.
    _by_year = {}
    for _p in people:
        _m = re.search(r"\b(1[6-9]\d\d)\b", str(_p.get("b") or ""))
        if _m:
            _by_year[_p["n"].strip().lower()] = int(_m.group(1))
    _kin_src = open(os.path.join(D, "kin.js"), encoding="utf-8").read()
    _house = {}
    for _m in re.finditer(r'\{ h: "([^"]+)", w: "([^"]+)".*?kids: \[(.*?)\] \}', _kin_src, re.S):
        _kids = re.findall(r'\{ n: "([^"]+)"', _m.group(3))
        _house[(_m.group(1).split("|")[0].strip().lower(),
                _m.group(2).split("|")[0].strip().lower())] = _kids
    for _r in _mar:
        _y = re.match(r"^(\d{4})", str(_r.get("ds") or ""))
        if not _y:
            continue
        _my = int(_y.group(1))
        _kids = _house.get((str(_r.get("h") or "").strip().lower(),
                            str(_r.get("w") or "").strip().lower()))
        for _k in (_kids or []):
            _ky = _by_year.get(_k.split("|")[0].strip().lower())
            if _ky and _ky < _my - 1:
                bad.append(f"child-before-wedding {_k!r} is born {_ky} and this archive draws "
                           f"them under the marriage of {_r.get('h')} and {_r.get('w')} dated "
                           f"{_r.get('d')} - the household's own two numbers cannot both be true, "
                           f"so the marriage date, the birth date or the parentage is wrong")

    # 24 - A PAGE CLAIMING A SOURCE THAT IS NOT IN THE REGISTER
    # 9 October 2026. Until today this archive had 0 of 41 pages declaring what
    # they rest on, against Defranceski's 39 - row 186 - and the reason was that
    # sources.json had no per-source IDS to declare. It has them now, derived
    # from each row's own words rather than its position, and four pages use
    # them.
    #
    # THE COMPONENT FAILS SILENTLY BY DESIGN, which is why this check exists.
    # SourceBlock DROPS an id that does not resolve and renders the rest, so a
    # page can claim six sources, show five, and look perfectly correct. What it
    # does instead of complaining is count the dropped ones onto `data-missing`,
    # and that attribute is for a gate to read. Nothing was reading it.
    #
    # A page that says "this rests on X" where X is not in the register is worse
    # than a page that says nothing: it is a claim of provenance that cannot be
    # followed, which is the whole fault the sources work exists to fix.
    for _f in glob.glob(os.path.join(a.dist, "**", "index.html"), recursive=True):
        _t = open(_f, encoding="utf-8", errors="ignore").read()
        _m = re.search(r'<section class="srcblock"[^>]*data-missing="(\d+)"', _t)
        if _m:
            _rel = os.path.relpath(os.path.dirname(_f), a.dist).replace(os.sep, "/")
            bad.append(f"source-id-missing  /{_rel}/ declares {_m.group(1)} source id(s) that do "
                       f"not resolve in sources.json - SourceBlock dropped them and rendered the "
                       f"rest, so the page looks right and is claiming provenance it cannot show")

    # 25 - A PAGE NOBODY HAS DECIDED ABOUT
    # 9 October 2026, finishing row 186. The row counted pages that DECLARE what
    # they rest on - 0 here against Defranceski's 39 - and the obvious fix was a
    # SourceBlock on all 41. That would have been worse than the problem. A
    # process page listing documents claims to rest on evidence it does not use;
    # an index page would carry one list across three hundred generated pages
    # whether it applied or not; and /sources/ would point every id at a row
    # three inches below it.
    #
    # SO THE REAL FAULT WAS NEVER "UNDECLARED", IT WAS "UNCONSIDERED". Seventeen
    # pages now declare, and twenty-five record WHY they do not, each with a
    # reason. This check refuses a page that is in neither list, so a page added
    # next month cannot quietly join the 0 again.
    _pages_dir = os.path.join(ROOT, "site", "src", "pages")
    _ex = load("provenance.json")["exempt"]
    for _p in sorted(glob.glob(os.path.join(_pages_dir, "**", "*.astro"), recursive=True)):
        _rel = os.path.relpath(_p, _pages_dir).replace(os.sep, "/")
        _declares = "SourceBlock" in open(_p, encoding="utf-8", errors="ignore").read()
        if _declares or _rel in _ex:
            continue
        bad.append(f"provenance-undecided {_rel} neither declares what it rests on nor is listed "
                   f"in provenance.json with a reason not to - a page that nobody has thought "
                   f"about looks exactly like a page that honestly rests on nothing")

    # 26 - A LOG KIND THE CHANGES PAGE CANNOT RENDER
    # 9 October 2026, and it is check 17 all over again, in a different file.
    # research-log.astro keys `kind` on the entry's `k` and reads kind[x.k][1].
    # A `k` outside that map is `undefined` indexed at [1], so the page throws
    # and the build dies with "Cannot read properties of undefined (reading
    # '1')" - the SAME message check 17 was written for, naming a different
    # page and no field. This session wrote k:"method" because find/work/back
    # is nowhere stated in the data file, and spent a build finding out.
    #
    # WHY THIS ONE READS THE PAGE AND CHECK 17 DOES NOT. Check 17 hardcodes its
    # five verdicts, so it is a SECOND opinion about what searched.astro will
    # accept and the two can drift apart silently - the gate would keep passing
    # a verdict the page had stopped rendering. This parses the map out of
    # research-log.astro itself, so the gate cannot be right about a page that
    # has changed underneath it. If the parse finds nothing the check says so
    # and fails, rather than quietly checking against an empty set, which is
    # the shape that lets a gate pass by testing nobody.
    # 9 October 2026: the research log folded into changes.astro, which draws the same log.json
    # through its own KIND map, so the gate reads THAT page.
    _rl = os.path.join(ROOT, "site", "src", "pages", "changes.astro")
    try:
        _src = open(_rl, encoding="utf-8").read()
    except Exception:
        _src = ""
    _m = re.search(r"const\s+KIND\s*=\s*\{([^}]*)\}", _src)
    KINDS = tuple(re.findall(r'(\w+)\s*:\s*"', _m.group(1))) if _m else ()
    if not KINDS:
        bad.append("log-kinds-unreadable could not parse the `kind` map out of "
                   "site/src/pages/changes.astro, so this check has nothing to test "
                   "against and is refusing rather than passing everything")
    else:
        for i, e in enumerate(load("log.json")["entries"]):
            if e.get("k") not in KINDS:
                bad.append(f"log-kind           entry {i} ({e.get('d','?')}) has k={e.get('k')!r}, "
                           f"which changes.astro cannot render - it must be one of "
                           f"{', '.join(KINDS)}")

    # 27 - A GATE WIRED TO READ SOMEBODY ELSE'S BUILD
    # 10 October 2026, and it is a REGRESSION of something fixed on 22 September.
    # Eight archives share one working tree, so build.sh offers ARCHIVE_OUT and
    # every --dist script is supposed to pass "${ARCHIVE_OUT:-dist}". On
    # 22 September that was fixed across the estate and Booyzen was one of the
    # archives already clean. On 9 October a new check:nav was added wired
    # `--dist dist`, hardcoded, and it spent a day grading site/dist: 807 pages
    # from 27 September, 352 people, missing both people added the day before,
    # while reporting "conforms" on an 843-page build it had never opened.
    #
    # MEASURED BEFORE BUILDING, as this archive requires. Across the estate the
    # fault stands at 23 scripts in 8 archives; in THIS archive it is now 0, so
    # this is a ratchet against the next one rather than a pile of work. The
    # convention is not self-enforcing - a single new script reintroduces it,
    # and nothing downstream notices because the gate still prints ok.
    #
    # It reads package.json rather than keeping a list of script names, so a
    # script added tomorrow is covered without anybody remembering this check.
    try:
        _pkg = json.load(open(os.path.join(ROOT, "site", "package.json"), encoding="utf-8"))
        _scripts = _pkg.get("scripts") or {}
    except Exception as _e:
        _scripts = {}
        bad.append("outdir-unreadable  could not read site/package.json to check that the build's "
                   "gates read the build you made (%s)" % _e)
    for _name, _cmd in sorted(_scripts.items()):
        if "--dist" in _cmd and "ARCHIVE_OUT" not in _cmd:
            bad.append("outdir-hardcoded   script %s passes --dist without ARCHIVE_OUT, so it grades "
                       "site/dist whatever directory this session actually built into - pass "
                       '--dist "${ARCHIVE_OUT:-dist}" as every other script here does' % _name)

    # 5 - open too long
    today = datetime.date.today()
    for r in load("worklist.json")["rows"]:
        if r.get("state") in ("running", "next", "blocked") and r.get("since"):
            try:
                age = (today - datetime.date.fromisoformat(r["since"])).days
            except ValueError:
                continue
            if age > 30:
                warn.append(f"stale-open         row {r['n']} {r['state']} for {age} days - "
                            f"still true, or should it be struck? {r['what'][:44]}")

    # 6 - the shared kit
    try:
        pin = json.load(open(os.path.join(ROOT, "site", "package.json"), encoding="utf-8")
                        )["dependencies"]["@daviddef/archive-kit"].split("#")[-1]
        head = subprocess.run(["git", "ls-remote", "https://github.com/daviddef/TheArchiveKit", "HEAD"],
                              capture_output=True, text=True, timeout=25).stdout.split()[0]
        # the pin is often abbreviated, so compare on the shorter of the two
        if head and not head.startswith(pin) and not pin.startswith(head):
            warn.append(f"kit-behind         pinned {pin[:9]}, kit head is {head[:9]} - "
                        f"check what changed before bumping, then bump")
    except Exception:
        pass  # offline is not a failure

    for w in warn:
        print("  warn  registers  " + w)
    for b in bad:
        print("  FAIL  registers  " + b)
    print(f"  {'FAIL' if bad else 'ok  '}  registers  {len(people)} people, {len(pages)} pages, "
          f"{len(bad)} failing, {len(warn)} advisory")
    return 1 if bad and not a.warn_only else 0


if __name__ == "__main__":
    sys.exit(main())

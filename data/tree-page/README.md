# Roots & Routes (the tree page)

Ten views of the people this archive records as having died, drawn from its own people, households and marriages: hourglass, fan, whole-tree and close-family
maps, Atlas map, movements, kinship, place lanes, eras, lifespans, surnames, an Orphans tab with a "Not drawn yet" list, and the five animated views (Night sky,
Ink ledger, Household, Generations, Where they lived).

**23 Nov 2026: the page at `/roots/` is gone** (David: "roots and routes, remove it"); the address redirects to `/tree/` (`site/astro.config.mjs`) and the Tree Canvas on recordatlas.org replaces it. What stays, because something else reads it: `tree.json` (the Record Atlas Tree Canvas's data), `roots.html` and the bare viewer `/roots/view.html` (`site/src/pages/roots/view.html.js`, framed by the "Where they lived" panel on each person's page), and `site/public/roots-links.json`. `roots.embed.html` (the fragment the old page used) is no longer committed or read; `tools/build-tree-page.py` still writes it, and is left as it is because editing it would make `tree.json` read as stale (the builder is part of the hash), so drop those lines the next time the tree page is rebuilt.

| File | What it is | Edit by hand? |
|---|---|---|
| `tree.json` | people, parent links (with the grade of each), years, places, the "Not drawn yet" list | no, generated |
| `place_map.json` | each place string with coordinates, country and Record Atlas id; a string with no coordinates is unresolved | no, generated (see below) |
| `place-additions.json` | place strings decided by hand, each with its reason | yes, with a reason |
| `atlas-data.json` | the Record Atlas slice: outlines, regimes, flags, events, collections | no, generated |
| `roots.html` | the viewer, whole: served bare as `/roots/view.html` for framing on a person's page (`roots.embed.html`, the fragment for the old `/roots/` page, is no longer committed) | no, generated |
| `site/public/roots-links.json` (written beside these) | the tree ids Roots & Routes draws (P + position in people.json); a person's page offers "Where they lived" for those, through `site/src/pages/roots/view.html.js` | no, generated |
| `tree.report.json` | counts, and the places not yet resolved | read it |
| `people.ged`, `slugs.json` | intermediates, not committed (a GEDCOM is never published) | no |

## Rebuild

```bash
python3 tools/build-tree-page.py --accept-unique   # rebuild everything and run the page's own checks
python3 tools/build-tree-page.py --check           # exit 1 if the page is older than the data it was built from
```

Needs the Record Atlas checkout (`RECORD_ATLAS`, default `~/Projects/Family Projects/Record Atlas`), read only. The skill's scripts are vendored in `tools/tree-page/`
(the family-tree-page skill 1.7.5), so CI and other sessions do not depend on `~/.claude`.

Two vendored files carry local changes, to be kept when the skill is next brought over (three-way merge from the skill commit they came from, then parse every `<script>` of the built page and open it):

- `check_tree_page.py`: the block that checks living rows.
- `tree-views.template.html`: living rows are not loaded into the maps; the "Not drawn yet" list, its summary and its panel also say "no death recorded" and "no birth year", and a row's place is labelled as a birth place.

## Where each thing comes from

- **People**: `site/src/data/people.json`. **Parent, child and spouse links**: the households in `site/src/data/kin.js` (a person's first household as a child is the one their page
  draws; a second is not drawn) and the marriages in `site/src/data/marriages.json` (only where each name is borne by one person). Nothing else links anyone.
- **Sex** is kept only where the archive's own data states or entails it, never from a first name: a husband or a wife in a household or marriage; a note that opens "Daughter of ...", "His wife", "Her elder
  son"; or a married woman's birth name in the variants field ("born Mountjoy", "geboren Dormehl"). Everything else is unknown (`u`), and the viewer (skill 1.7.0) then says parent, child, spouse,
  sibling and "uncle or aunt". `tree.report.json` (`adapter.sex_by_source_drawn`) counts each source.
- **Dates and places** are the archive's born and died fields, read the way `tools/familylines.mjs` reads them (`field()` is ported into `tools/build-tree-page.py` and was checked against
  the JavaScript on every person: no difference). A year the field qualifies (c., bef., aft., bapt.) is drawn as an estimate.
- **A place of death is the died field's, or none** (skill 1.7.4). Not a birth place, not a burial place ("buried ..."), not the place on a gravestone or in a burial register (`NOT_A_PLACE_OF_DEATH`), and not one the field gives as "probably". With none, `tree.json` carries `dpu`, and `dpt` (the record's words) where the field names a place the map cannot show.
- **An exact year is one the record gives.** `bye` / `dya` ("c.") mark a birth or death year that is approximate, bounded ("before"), doubted, taken from a baptism or burial, or listed in `BIRTH_YEAR_UNSURE` / `DEATH_YEAR_UNSURE` (an estate reference, an age at death, a stone matched by name). `dye` ("?") is only for no recorded year of death, or only a year the person outlived ("after"). Nobody born after 1920 may lose it without a decision: the Record Atlas Canvas reads it.
- **The three tables** in `tools/build-tree-page.py` are keyed by the person and the opening words of the field; if the record changes, the build stops until the entry is decided again.
- **Estimates the converter makes** are flagged on the page: "c. 1760" is a birth taken from a child, parent or spouse; "1760–?" is a death not recorded. They are estimates for drawing, not findings.
- **Evidence grade of a parent link** is the household's `via` for the child: read in a record or the direct line (`doc`, `line`) is 2, inferred (`inf`) is 1, the family tree (`tree`) is 0 and is drawn dashed.
- **Colour** is the archive's own line (the `l` of a person in people.json: the seven with most people drawn, the rest together), not a surname spelling. Which spellings are one name is the
  Record Atlas catalogue's to say; nothing here lists them.

## Full dates (bd, dd)

`tree.json` carries two optional fields per person, for the Record Atlas Tree Canvas: `bd` (full birth date) and `dd` (full death date), each as the person page prints the date: `"23 Mar 1850"` (day not padded, English month abbreviation), cut from the front of `people.json`'s own `b` / `d`. The place and the rest of the field are not part of it. A field is present only when a day is known: a year alone, a year and month, an approximate date (`c. 1850`, `bef.`), a baptism (`bapt. 4 Jul 1810`), a burial, or a date the record doubts gets none (`by` / `dy` and the `bye` / `dya` / `dye` flags carry those). Only people the converter draws can have one, so never a living person. Written by `tools/build-tree-page.py` (`FULLDATE`).

## Corrections (cx)

`tree.json` carries one more optional field per person, `cx`: how many of this archive's corrections name that person, an integer of at least 1, left out when there are none. The Record Atlas Tree Canvas shows it as a small pencil and count linking to `/corrections/`. It is a count only; nothing a correction says is in it. It is read from `site/src/data/corrections-who.json`, the file `tools/correctionswho.py` derives (a person is attached only when their whole held name appears, less what `corrections-who-deny.json` refuses) and `check:corrections` holds current, so the number is the one a reader sees on the corrections page. A correction naming two people counts for each. Only the people the converter draws can have one, so never a living or held-out person. Written by `tools/build-tree-page.py`.

## Everyone is in tree.json (`undrawn`)

`tree.json` lists every published person, drawn or not (David, 17 Nov 2026: what the archive publishes, the Record Atlas Tree Canvas draws). The people the maps can draw are in `people`. The rest are in `undrawn`, each with `why`: `year` or `place` (a recorded death the maps could not place) or `death` (no death recorded, and older than the living line, so not living by the estate rule), and the details the Canvas draws an unplaced card from: `given`, `sur`, `sex`, `by`, `dy`, `bye`, `dya`, `dye`, `b` (a birth year only), `place` (a birth place only), `bd`, `dd`, `cx`, `slug`, `page`, and `father`, `mother`, `spouse`, `kids` (tree ids, only of people who are themselves in the file; the links run from an undrawn person to the people around them, and a drawn person's own lists are not extended, so the maps do not change). Living and held-out people are never listed (see "Who is not here"). A register row that is a stand-in ("Unnamed Child Booijsen", "Unknown ...") and not a person with a page is listed as a plain `Unknown` card with `placeholder: true` and no dates, places or page (derived from `register.json`; one today). The register's other index lines are source lines, not people, and are not listed.

## Who is not here

- **No living person is written into the GEDCOM at all**: whoever `tools/livingflags.py` (the kit's `living_rule.py`) calls living or holds out is dropped before the converter sees them. The
  converter then adds its floor: nobody with no death recorded and a birth year in the last 110 years. The page's own gate fails the build on a living person's name.
- **The "Not drawn yet" list names only people with a recorded death** (their name and the link to their own page, which the archive already publishes). Anyone with no death recorded who is not
  drawn is counted in `tree.report.json` (`not_drawn_not_listed_no_death_recorded`) and never named.

## Places are never guessed

1. `data/era-ground.tsv` and `data/era-towns.tsv`: the town and point already decided for a place string (this archive's own `places.json` point, or a hand-written centre); the country is the
   Atlas's `geo.country_of` on the point.
2. `place-additions.json`: strings decided by hand with a reason. A town the Atlas names once (in South Africa, and no other place of that name anywhere in the Atlas) is the Atlas's own place;
   a farm, street, institution or district **inside** a town the Atlas knows is drawn at that town or district seat, and the reason says so (the pin is the town, not the spot); `Cape Colony` and
   `Cape Province` are drawn at the Atlas's own point for the region, and say so.
3. A place the Atlas names once in the country the string names (`--accept-unique`). None of these arose.
4. Everything else is unresolved, listed in `place_map.json` and `tree.report.json`. A person with no place of their own is drawn at a relative's birth place and the page marks it with `*`
   (place taken from a relative, not recorded); with no relative placed, they are not drawn and are listed under "Not drawn yet".

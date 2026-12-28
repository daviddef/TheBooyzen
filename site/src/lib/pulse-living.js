/* The living guard for What's new (Kit buildPulse's `living` option, kit/docs/whats-new.md item 4): the people this archive withholds, read from the SAME file its
   person pages read (src/data/living.json, written by tools/livingflags.py from the kit's living_rule.py), never from a list typed here.
     paths       the person page of each withheld person: /people/<slug>/
     slugs       their slugs
     names       their names as the archive holds them (a chip or a feed line that carries one is refused)
     cutoffYear  the living line, the kit's cutoff_year() (1946 in 2026), which livingflags.py writes next to the list: a was / now chip with a year on or after it is refused
   `living` and `heldOut` are both withheld. A held-out slug is a plain string, a living entry an object {slug, n, w}. */
export function livingGuard(L) {
  const rows = [...((L && L.living) || []), ...((L && L.heldOut) || [])];
  const slugs = rows.map((x) => (typeof x === "string" ? x : x && x.slug)).filter(Boolean);
  const names = rows.map((x) => (x && typeof x === "object" ? x.n : "")).filter(Boolean);
  return { paths: slugs.map((s) => `/people/${s}/`), slugs, names, cutoffYear: (L && +L.cutoffYear) || 0 };
}

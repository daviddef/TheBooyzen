/* Turn the households in data/kin.js into the three tiers a person page draws:
   parents, self + spouses, children — plus siblings. Nothing here invents a
   relationship; it only rearranges the ones written down. */
import { families } from "../data/kin.js";
import pj from "../data/people.json";

const people = pj.people;

export const slugify = (n) =>
  n.normalize("NFD").replace(/[̀-ͯ]/g, "")
   .replace(/[‘’“”"']/g, "")
   .toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");

/* A reference is "Name" or "Name|token"; the token must appear in that person's
   birth or death string. Ambiguity is an error worth seeing, not swallowing. */
export function resolve(ref) {
  if (!ref) return null;
  const [name, token] = ref.split("|");
  let hits = people.filter(p => p.n === name);
  if (token) hits = hits.filter(p => (p.b || "").includes(token) || (p.d || "").includes(token));
  if (hits.length === 0) return { n: name, missing: true, slug: slugify(name) };
  return { ...hits[0], slug: slugify(hits[0].n), key: hits[0].n + "|" + (hits[0].b || "") };
}

const keyOf = (p) => p.n + "|" + (p.b || "");
const same = (a, b) => a && b && keyOf(a) === keyOf(b);

/* A DATE FIELD HERE DOES NOT ALWAYS HOLD A DATE, and the two that do not were
   both being rendered as though they did. Tersia Booyzen is recorded b =
   "living" — the archive saying she is alive in the field a birth would occupy —
   and her chart read «b. living». Elizabeth Margarietha Booijzen is recorded
   d = "a minor, bef. 1904", and taking the text before the comma produced
   «d. a minor», throwing away the only dated part of the field.

   So a rendered date must contain a digit. The short form is preferred, the
   whole string is used when only it carries the digit, and a field with no digit
   anywhere — "living", "deceased" — yields nothing, which for a living person is
   also the estate rule rather than a coincidence. */
export function dates(p) {
  const has = (s) => /\d/.test(s || "");
  const pick = (s) => {
    const v = (s && s !== "—" ? String(s).trim() : "");
    if (!v) return "";
    const head = v.split(",")[0].trim();
    return has(head) ? head : has(v) ? v : "";
  };
  const b = pick(p.b), d = pick(p.d);
  if (b && d) return b + " – " + d;
  if (b) return "b. " + b;
  if (d) return "d. " + d;
  return "";
}

/* How ONE parent's link to a child is known: the child's own `via` (never the household's, which is how the MARRIAGE is
   known), and for the mother the child's `mum` where only her link is weaker (data/kin.js). */
export const linkVia = (kid, mother) => (mother && kid.mum) || kid.via;

/* Every household this person appears in, in each of the three roles. */
export function householdsFor(person) {
  const out = { asChild: [], asParent: [] };
  for (const f of families) {
    const h = resolve(f.h), w = resolve(f.w);
    if (same(h, person) || same(w, person)) out.asParent.push({ f, h, w });
    for (const k of f.kids) {
      if (same(resolve(k.n), person)) { out.asChild.push({ f, h, w, via: k.via, kid: k }); break; }
    }
  }
  return out;
}

export function treeFor(person) {
  const { asChild, asParent } = householdsFor(person);
  const origin = asChild[0] || null;
  const siblings = origin
    ? origin.f.kids.map(k => ({ ...resolve(k.n), via: k.via }))
        .filter(x => !same(x, person))
    : [];
  const unions = asParent.map(({ f, h, w }) => {
    const mother = same(w, person), spouse = same(h, person) ? w : h;
    /* a child's mark on a parent's chart is how the link to THAT parent is known */
    return { f, spouse, kids: f.kids.map(k => ({ ...resolve(k.n), via: linkVia(k, mother) })) };
  });
  const pair = origin ? [[origin.h, linkVia(origin.kid, false)], [origin.w, linkVia(origin.kid, true)]].filter(([p]) => p) : [];
  return {
    parents: pair.map(([p]) => p),
    parentVias: pair.map(([, v]) => v),
    origin,
    siblings,
    unions,
  };
}

/* How much of what is drawn rests on a record, and how much on the tree. */
export function provenance(t) {
  const vias = [];
  if (t.origin) { vias.push(...t.parentVias); vias.push(t.origin.via); }
  for (const s of t.siblings) vias.push(s.via);
  for (const un of t.unions) {
    if (un.spouse) vias.push(un.f.via);
    for (const k of un.kids) vias.push(k.via);
  }
  const n = vias.length;
  const doc = vias.filter(v => v === "doc" || v === "line").length;
  const tree = vias.filter(v => v === "tree").length;
  const inf = vias.filter(v => v === "inf").length;
  return { n, doc, tree, inf };
}

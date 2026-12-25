/* WHERE A PERSON IS DATED, for the «What was happening around them» section (kit eventsAroundStops).
 *
 * Only what this archive's own record says, and only a place the Record Atlas slice (data/tree-page/atlas-data.json) holds, because the section
 * can only speak of events at a place the Atlas knows. A place counts as a stop when the record puts the person there IN A YEAR:
 *   the place named in the Born line (a baptism «at X» takes the year written before it), the place of a marriage record, the place named in the Died line.
 * A date that is not plain is no date: «bef. 1863», «aft.», «abt.», «c.», «between», or a year with a question mark gives no stop. A place named only after
 * a dash («— buried at X») is not the place of the death. Nothing is guessed from a name, a surname, a line or a neighbour.
 *
 * Between two dated places the Kit's window runs from the year they were reached to the year of the next, which is its own rule for every archive. The
 * last stop's window ends at the last year the record dates, never at this year, so a person whose death year is not recorded is not carried to today.
 *
 *   whereabouts(p, marriages, slice) -> null | { stops: [{ name, from }], born, end }
 *   p          the dossier (p.b and p.d are the archive's Born and Died lines)
 *   marriages  this person's marriage rows (marriages.json: { p: place, d: date as written })
 */
const YEAR = /\b(1[5-9]\d\d|20[0-2]\d)\b/g;
const QUALIFIED = /\b(bef|before|aft|after|abt|about|circa|between)\b|\bc\.|\?/i;

const yearsIn = (s) => { const out = []; let m; YEAR.lastIndex = 0; while ((m = YEAR.exec(s))) out.push({ y: +m[1], i: m.index, end: m.index + 4 }); return out; };

/* the Atlas places a line names, in the order written, each with the year the line dates it; the longest names are taken first so «East London» is not «London» */
export function datedPlaces(line, slice) {
  const s = String(line || "");
  const head = s.split(/\s[—–-]\s|—/)[0];
  const names = slice.places.map((p) => p.n).sort((a, b) => b.length - a.length);
  let rest = head;
  const found = [];
  for (const n of names) {
    const rx = new RegExp("(^|[^A-Za-z])" + n.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "(?![A-Za-z])", "g");
    let m;
    while ((m = rx.exec(rest))) {
      found.push({ name: n, i: m.index + m[1].length });
      rest = rest.slice(0, m.index + m[1].length) + " ".repeat(n.length) + rest.slice(m.index + m[1].length + n.length);
      rx.lastIndex = m.index + m[1].length + n.length;
    }
  }
  found.sort((a, b) => a.i - b.i);
  const ys = yearsIn(head);
  const out = [];
  for (const f of found) {
    const before = ys.filter((y) => y.end <= f.i);
    const y = before.length ? before[before.length - 1] : ys[0];
    if (!y) continue;
    const lead = head.slice(0, y.i), tail = head.slice(y.end, y.end + 2);
    if (QUALIFIED.test(lead) || /^\s*\?/.test(tail) || tail.startsWith("?")) continue;
    out.push({ name: f.name, year: y.y });
  }
  return out;
}

export function whereabouts(p, marriages, slice) {
  const dated = [];
  for (const x of datedPlaces(p.b, slice)) dated.push({ ...x, k: 0 });
  for (const m of marriages || []) for (const x of datedPlaces(`${m.d}, ${m.p}`, slice)) dated.push({ ...x, k: 1 });
  for (const x of datedPlaces(p.d, slice)) dated.push({ ...x, k: 2 });
  if (!dated.length) return null;
  dated.sort((a, b) => a.year - b.year || a.k - b.k);
  const stops = [];
  for (const x of dated) if (!stops.length || stops[stops.length - 1].name !== x.name) stops.push({ name: x.name, from: x.year });
  return { stops, born: stops[0].from, end: dated[dated.length - 1].year };
}

// What's new's living guard: the gate for site/src/lib/pulse-living.js (kit/docs/whats-new.md, item 4).
//   node ../tools/check_pulse_living.mjs        (from site/; it is a step of `npm run check:tools`, in `npm run build`)
// 1. A MADE-UP living fixture (no real person): a living person, a held-out person and a was / now chip that names one or carries a year on or after the living line.
//    Whichever way the Kit reads them (the people strip, the rows' own «found for» list, the feed lines, the Atom document), the fixture person is never there, and the
//    same data WITHOUT the guard does show them (so the test can fail), and a person who is not withheld still shows (so the guard is not just blanking everything).
// 2. The archive's REAL list (src/data/living.json, as the person pages read it) and REAL log: the guard is built from every living and held-out person and the
//    cutoff year, and nobody on it is in the strip or the feed made from the real searched.json and corrections.json. Nothing about a person is printed.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
const root = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const site = path.join(root, "site");
const kit = (f) => import(pathToFileURL(path.join(site, "node_modules/@daviddef/archive-kit/kit/lib", f)).href);
const { livingGuard } = await import(pathToFileURL(path.join(site, "src/lib/pulse-living.js")).href);
const { buildPulse } = await kit("pulse.js");
const { peopleOf, feedEntries, atomFeed } = await kit("wn.js");

let n = 0, bad = 0;
const ok = (label, cond, detail = "") => { n++; if (!cond) { bad++; console.log(`  FAIL  ${label}${detail ? "\n        " + detail : ""}`); } };
const day = "2026-12-20";

/* ---- 1. the made-up fixture */
const L = { living: [{ slug: "zz-fixture-living", n: "Quillon Zzfixture", w: "" }], heldOut: ["yy-fixture-held"], cutoffYear: 1946 };
const g = livingGuard(L);
ok("the guard has the fixture's page, slug and name and the line", g.paths.includes("/people/zz-fixture-living/") && g.paths.includes("/people/yy-fixture-held/") && g.slugs.length === 2 && g.names.length === 1 && g.cutoffYear === 1946);
const searched = [
  { when: day, outcome: "found", src: "Fixture Register - Town, Baptisms 1850-1860", what: "A baptism read", for: [["/people/zz-fixture-living/", "Quillon Zzfixture"], ["/people/ab-fixture-dead/", "Ambrose Fixture"], ["/people/yy-fixture-held/", "Held Fixture"]] },
  { when: day, outcome: "found", src: "Fixture Register - Town, Burials", what: "A burial read", for: [["/people/zz-fixture-living/", "Quillon Zzfixture"]] },
  { when: day, outcome: "nil", src: "Fixture Index", what: "Nothing for Quillon Zzfixture here" },
];
const corrections = [
  { when: day, what: "The tree said one thing; the register says another", wasChip: "Born 1950 in Town", nowChip: "Born 1851 in Town", for: [["/people/zz-fixture-living/", "Quillon Zzfixture"]] },
  { when: day, what: "A second correction", wasChip: "Quillon Zzfixture, son", nowChip: "a daughter", for: [["/people/ab-fixture-dead/", "Ambrose Fixture"]] },
  { when: day, what: "A third correction", wasChip: "Born 1851", nowChip: "Born 1852", for: [["/people/ab-fixture-dead/", "Ambrose Fixture"]] },
];
const feedOf = (p) => atomFeed(feedEntries(p, { guard: p.guard, at: () => "https://example.test/whats-new/#d" + day }), { site: "https://example.test/", title: "Fixture", self: "https://example.test/whats-new.atom", page: "https://example.test/whats-new/" });
const shown = (p) => JSON.stringify([peopleOf(p.entries, p.guard), p.entries.map((e) => e.people && e.people.list), p.entries.map((e) => [e.wasChip, e.nowChip]), feedOf(p)]);
const withG = buildPulse({ searched, corrections, today: day, living: g });
const without = buildPulse({ searched, corrections, today: day });
const S = shown(withG), N = shown(without);
ok("with the guard, the living and the held-out person are not in the strip, the rows, the chips or the feed", !/zz-fixture-living|yy-fixture-held|Quillon|Zzfixture|Held Fixture/.test(S), S.slice(0, 300));
ok("without the guard the fixture person does show (the test can fail)", /zz-fixture-living/.test(N) && /Quillon/.test(N));
ok("a person who is not withheld still shows in the strip", peopleOf(withG.entries, withG.guard).some(([h]) => h === "/people/ab-fixture-dead/"));
ok("a chip with a year on or after the living line is withheld with its partner (say both or neither)", withG.entries.filter((e) => e.kind === "corrected").every((e) => (e.wasChip && e.nowChip) || (!e.wasChip && !e.nowChip)));
ok("a chip with no living year or name stays", withG.entries.some((e) => e.wasChip === "Born 1851" && e.nowChip === "Born 1852"));
ok("the feed is Atom with entries", /<feed xmlns="http:\/\/www\.w3\.org\/2005\/Atom">/.test(feedOf(withG)) && /<entry>/.test(feedOf(withG)));

/* ---- 2. the real list and the real log */
const data = (f) => JSON.parse(fs.readFileSync(path.join(site, "src/data", f), "utf8"));
const R = data("living.json");
const rg = livingGuard(R);
const nLiving = (R.living || []).length + (R.heldOut || []).length;
ok("the real guard has one page and one slug for each living and held-out person in living.json", rg.paths.length === nLiving && rg.slugs.length === nLiving);
ok("the real guard has the living line (living.json cutoffYear, written by livingflags.py from the kit's rule)", rg.cutoffYear >= 1900 && rg.cutoffYear <= new Date().getFullYear(), `cutoffYear ${rg.cutoffYear}`);
const rows = data("corrections.json").rows.map((r) => ({ when: r[0], what: r[1] }));
const real = buildPulse({ searched: data("searched.json"), corrections: rows, living: rg });
const forceAll = JSON.stringify([peopleOf(real.entries, real.guard), real.entries.map((e) => e.people && e.people.list), feedOf(real)]);
const leaks = rg.slugs.filter((s) => forceAll.includes(s));
ok("nobody on the archive's living or held-out list is in the real strip, rows or feed", leaks.length === 0, `${leaks.length} slug(s) found`);

console.log(`${bad ? "FAIL" : "ok  "}  pulse-living: ${n - bad} of ${n} checks hold (${nLiving} real living and held-out people guarded)`);
process.exit(bad ? 1 : 0);

// «What was happening around them»: the gate for lib/whereabouts.js and site/src/data/atlas-events.json.
//   node ../tools/check_world.mjs        (from site/; it is a step of `npm run build`)
// 1. whereabouts.js: which places a Born / Died / marriage line dates a person at, on the lines this archive really writes (no place is guessed, a qualified
//    date gives none, a place after a dash is not the death place, «East London» is not «London»).
// 2. atlas-events.json holds every event the Roots & Routes slice says touches a place, each in full. Offline, so CI can run it.
// 3. Where the Record Atlas checkout is present (a developer's machine), kit tools/build_atlas_events.py --check: the file is what the slice and the Atlas
//    give. CI has no Atlas checkout, so it reads «skipped» there; atlas-events.json is rebuilt by hand with the kit tool, like era-snapshot.json.
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath, pathToFileURL } from "node:url";
const root = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const site = path.join(root, "site");
const { datedPlaces, whereabouts } = await import(pathToFileURL(path.join(site, "src/lib/whereabouts.js")).href);
const { eventsAroundStops } = await import(pathToFileURL(path.join(site, "node_modules/@daviddef/archive-kit/kit/lib/personstory.js")).href);
const slicePath = path.join(root, "data/tree-page/atlas-data.json");
const slice = JSON.parse(fs.readFileSync(slicePath, "utf8"));
const eventsPath = path.join(site, "src/data/atlas-events.json");
const events = JSON.parse(fs.readFileSync(eventsPath, "utf8"));

let n = 0, bad = 0;
const eq = (label, got, want) => { n++; if (JSON.stringify(got) !== JSON.stringify(want)) { bad++; console.log(`  FAIL  ${label}\n        got  ${JSON.stringify(got)}\n        want ${JSON.stringify(want)}`); } };
const dp = (s) => datedPlaces(s, slice);

eq("a plain birth line", dp("4 Jan 1882, Rustenburg"), [{ name: "Rustenburg", year: 1882 }]);
eq("a year and a place", dp("1878, Dordrecht"), [{ name: "Dordrecht", year: 1878 }]);
eq("a baptism «at X» takes the year written before it", dp("15 Sep 1891, baptised 8 Nov 1891 at Barkly East"), [{ name: "Barkly East", year: 1891 }]);
eq("a place in a long death line", dp("14 Jun 1898, her husband’s residence, Barkly East — aged 20"), [{ name: "Barkly East", year: 1898 }]);
eq("a place the Atlas slice does not hold is not a stop", dp("8 Oct 1959, Kempton Park"), []);
eq("a place after the dash is not the place of the death", dp("8 Oct 1959, Kempton Park — buried 12 Oct, Pretoria"), []);
eq("«East London» is not «London»", dp("3 May 1900, East London"), [{ name: "East London", year: 1900 }]);
eq("«London» alone is London", dp("2 Feb 1803, London"), [{ name: "London", year: 1803 }]);
eq("before: no date, no stop", dp("bef. 1863, Indwe"), []);
eq("about: no date, no stop", dp("abt 1840, Colesberg"), []);
eq("a year with a question mark: no stop", dp("1850?, Cradock"), []);
eq("no year, no stop", dp("Bloemfontein"), []);
eq("nothing", dp("—"), []);

eq("born, married and died at dated places: three stops, in order", whereabouts({ b: "4 Jan 1882, Rustenburg", d: "8 Oct 1959, Johannesburg" }, [{ d: "9 Mar 1905", p: "Pretoria" }], slice),
   { stops: [{ name: "Rustenburg", from: 1882 }, { name: "Pretoria", from: 1905 }, { name: "Johannesburg", from: 1959 }], born: 1882, end: 1959 });
eq("the same place twice in a row is one stop", whereabouts({ b: "1878, Dordrecht", d: "1920, Dordrecht" }, [], slice), { stops: [{ name: "Dordrecht", from: 1878 }], born: 1878, end: 1920 });
eq("a marriage place alone starts the window at the marriage, not at the birth", whereabouts({ b: "4 Jan 1790", d: "—" }, [{ d: "9 Mar 1817", p: "Graaff-Reinet" }], slice),
   { stops: [{ name: "Graaff-Reinet", from: 1817 }], born: 1817, end: 1817 });
eq("a marriage with a qualified date gives no stop", whereabouts({ b: "—", d: "—" }, [{ d: "bef. 1828", p: "Graaff-Reinet" }], slice), null);
eq("no dated place gives null", whereabouts({ b: "4 Jan 1790", d: "bef. 1863" }, [], slice), null);

{ // the 1918 influenza at Barkly East reaches someone dated there in 1910 and 1925, and does not reach someone dated there in 1930
  const ids = (w) => eventsAroundStops(w.stops, w.born, w.end, slice, events).map((e) => e.id);
  const early = whereabouts({ b: "1910, Barkly East", d: "1925, Barkly East" }, [], slice);
  eq("someone dated at Barkly East 1910 to 1925: the 1918 influenza", ids(early).includes("influenza-1918"), true);
  const late = whereabouts({ b: "1930, Barkly East", d: "1940, Barkly East" }, [], slice);
  eq("someone dated at Barkly East 1930 to 1940: not the 1918 influenza", ids(late).includes("influenza-1918"), false);
  const alone = whereabouts({ b: "1850, Barkly East", d: "—" }, [], slice);
  eq("one dated year: only events that touch that year", ids(alone), []);
}

// atlas-events.json holds every event the slice names, in full
const want = [...new Set(slice.places.flatMap((p) => p.ev || []))].sort();
eq("atlas-events.json has every event the slice says touches a place", Object.keys(events).sort(), want);
for (const id of want) {
  const e = events[id] || {};
  eq(`event ${id} is whole (name, years, says)`, [!!e.name, Number.isInteger(e.from), Number.isInteger(e.to), !!e.says], [true, true, true, true]);
}

let full = "skipped (no Record Atlas checkout)";
const atlas = process.env.RECORD_ATLAS || path.join(os.homedir(), "Projects/Family Projects/Record Atlas");
const atlas2 = "/Volumes/DJ - Crucial - 4TB-SSD/Claude Projects/Family Projects/Record Atlas";
const A = [atlas, atlas2].find((x) => fs.existsSync(path.join(x, "data/mass-death-events.json")));
if (A) {
  const r = spawnSync("python3", [path.join(site, "node_modules/@daviddef/archive-kit/kit/tools/build_atlas_events.py"), "--slice", slicePath, "--out", eventsPath, "--atlas", A, "--check"], { encoding: "utf8" });
  full = r.status === 0 ? "ok against the Atlas" : "FAIL";
  if (r.status !== 0) { bad++; console.log("  FAIL  build_atlas_events.py --check\n" + r.stdout + r.stderr); }
}
if (bad) { console.log(`  FAIL  ${bad} of ${n} checks`); process.exit(1); }
console.log(`  ok    ${n} checks: whereabouts.js and atlas-events.json (${Object.keys(events).length} events; full check ${full})`);

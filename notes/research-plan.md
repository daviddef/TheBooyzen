# Research plan, December 2026

Written 22 December 2026 for David. A plan, not a result: no search was run to write it. What it rests on is
named under each step (the audit brief of 30 November, the open questions, the work list, `letters.json`,
`requests/`, and the Record Atlas catalogues and waypoints as they stood on 22 December).

## What is different now

- The direct line is straight (PR #47): the first wife, who died on 26 February 1944, is no longer the mother of the
  two infants of 1946 and 1947. They are under the second marriage, with their mother **inferred**. Nothing the
  archive holds reads that marriage. Every step below that touches the second wife is about replacing an inference
  with a record.
- The search log's last row is 12 October. Ten weeks without a logged search, and, when the audit counted on 30 November, one row in the
  whole log had walked pages. Both are the fault this plan is built to repair: **walk pages, and log each walk with its waypoint.**
- David cannot take on more payment now (letters of 21 and 22 September). Every step below is free unless it says
  otherwise, and nothing that spends money or sends a letter is started without his word.

## Rules for every step (they are David's, from his standing instructions)

1. **Names first, from the Atlas.** Before a search, run `surname_variants.py terms`, `given_name_variants.py terms`
   and `place_names.py at PLACE YEAR`; before writing a nil, run `cover`; add any new form with its evidence;
   publish once at the end. Keep no table here.
2. **FamilySearch: use the `familysearch-volume-sweep` skill.** David signs in. Never enter credentials, never work
   round a block, one sweeper per account. An **index nil** and a **walked-pages nil** are different claims and the
   row must say which. Local copies of images go to `Family Projects/_scans/<WAYPOINT>/` only.
3. **Record the waypoint, not just the film.** Each finished search gets a `searched.json` row (with `ev` and `for` or
   `nobody`, so the What's new gate passes) and goes back to the Atlas through the `record-atlas-feedback` skill.
4. **Living people:** a living person gets a name and a relationship. No search below needs one.

## The steps, in the order I would do them

### 1. The second marriage and the second wife

**Why first.** It settles two things the audit raised (who the infants' mother was; whether the second wife is a wife
or a sister), gives her page a record to stand on, and is the only gap on the direct line that is within reach.

**Known.** His 1947 death notice names her as his widow, born Kinnear, married in community of property, and names
Anna Pretorius as the spouse who died before him on 26 February 1944. So the marriage is after that date and before
11 December 1947. The infants' registrations say 1946 and 1947, so the marriage is almost certainly between
1944 and 1946. The 1946 registration gives 85 Rheeder Street, Forest Hill, as the mother's address, which is the
house where the first wife died. No marriage record has been read. The search log has no row for her surname.

**Terms (Atlas, 22 December).**
- Surname **Kinnear**: not in the surname catalogue. Search it as written and its typography forms only. Spellings
  such as Kinneir or Kinnier are not in the catalogue and would be **leads**, never findings, until a record shows
  one; if one does, `add` it with the record as evidence.
- Husband: **Booyzen**, and the catalogue's forms Booysen, Booÿsen, and (seen on this line) Booijsen, Booijzen.
- Her given names: **Gertruida** sits in the catalogue's Gertrude family, forms there are leads only (Geertruida,
  Gertrude, Gertrud, Gertruda and others). **Alexandra** likewise. The husband's sister has the same two forenames
  (the archive notes that the two may be one woman and has not merged them), so a Gertruida Alexandra Booyzen in a
  record before 1944 may be the sister and not the wife.
- Place: **Johannesburg** is not in the place-name catalogue (it may never have changed; not established). Add
  Germiston and Forest Hill as the places of the family's records.

**Routes, free first.**
- a. **FamilySearch, South Africa, Civil Marriage Records 1801–1974** (collection 2821281 in the Atlas's list; covers
  1944–46). Index search under Kinnear with husband Booyzen, then under her given names, then a walked read of the
  Johannesburg register for the likeliest year if the index is silent. Index nil first, walked nil second, and say
  which on the row.
- b. **Her death or a later marriage.** She was a widow in 1947 and may have married again, so search her given names
  and Kinnear and Booyzen as a married name, in the death collections the Atlas lists for the Transvaal (Transvaal
  Civil Death 1869–1954, collection 2998108; Civil Death Registration 1953–1967, collection 3732506).
- c. **George's own estate file, TAB MHG 1095/48.** It should name the widow and her address. It was asked for in the
  13 September letter to Pretoria and the six files were held off on cost. Our own request note says the films from
  1946 on in the Pretoria estates collection (2520237) refused to serve images (HTTP 403). **Re-test one image
  before assuming that is still true.** If it opens, this single file may answer step 1 and cost nothing.
- d. **A church register, walked.** The Atlas lists Transvaal volumes of the Dutch Reformed collection (1478678) that
  cover the window: **Turffontein Marriages 1931–1956, Jeppe Marriages 1942–1952, Brixton Marriages 1931–1951**, and
  Johannesburg-Wes Baptisms 1931–1948. Forest Hill is in the southern suburbs, so Turffontein and Jeppe are the
  first two to walk. This is a long shot (the family is not known to have been Dutch Reformed in Johannesburg), so do
  it after a, b and c, and a nil from it says "walked these three volumes" and nothing wider.

**Done when.** The marriage is read (date, place, her age, her parents' names) or three independent routes are
walked and the row says so. Then: grade the infants' mother and the marriage in `kin.js` from `inf` to `doc`
(`mum` field), add the row to `marriages.json`, and rewrite the pedigree entry.

### 2. Open question 0: the baptism of 21 September 1788, and a claim to check first

**The claim to check before any search.** Question 0 says the 1788 entry is "not reachable through FamilySearch,
that collection begins in 1843", while the search log's own source lines call the collection "South Africa, Dutch
Reformed Church Registers (Cape Town Archives), 1660–1994" (collection 1478678). **The Atlas's waypoint list for
1478678 has volumes covering that date**: Cape Town Baptisms 1780–1794 and 1786–1795, and Stellenbosch Baptisms
1779–1788 and 1788–1815 (the Atlas lists waypoints, so each is a volume to open; whether every image opens I have
not tried). The statement on the question is therefore very probably wrong, or true of a different thing (for
example the index, not the images). Open one waypoint and see.

**Plan.** Resolve the contradiction (an hour). If images open, walk the September 1788 pages in the Cape Town volumes
and the Stellenbosch volumes (Drakenstein baptisms are carried in neighbouring registers; the Atlas lists none under
that name, which is an Atlas gap to pass on). Terms: Booysen and its forms; given names Petrus, Jacobus,
Gerthardus/Gerhardus, Lodewikus/Lodewicus/Lodewyk; sponsors' names may include de Beer. Then correct the question's
text and the "door" wording on the errands and work-list pages.

**Done when.** The page is walked for the date and the row says so, whether it finds the entry or not.

### 3. Open question 14 and the second van der Merwe marriage (1825–28)

**Known.** Elizabetha van der Merwe exists in the archive only on her son's 1908 death notice. Three index searches
on 13 September found nothing: her daughter, her children, and the son's baptism. The question says the registers
for the district have to be read page by page.

**Plan.** After step 2 has shown the Cape register waypoints open, walk the volumes the Atlas lists for the
1820s–30s: Stellenbosch Baptisms 1822–1833 and 1818–1834, and Marriages 1802–1847. The towns the Atlas lists for this
collection are Brixton, Cape Town, Ceres, Jeppe, Johannesburg-Wes, Keetmanshoop, Paarl, Richmond, Stellenbosch,
Tulbagh and Turffontein: **no Graaff-Reinet, Cradock, Colesberg or Middelburg volume**. The couple's likeliest
district is therefore a gap in the Atlas's list: pass it to the Atlas session, and do not write a nil for it. Terms as in step 2, plus van der Merwe and the Hendrik Stefanus
forms.

**Done when.** The volumes the Atlas lists are walked and the gap is reported.

### 4. The letters: ten drafted, none sent

**Known.** `letters.json` has 23 rows; ten are drafted and unsent. `requests/OUTBOX.md` (11 October) says the three
most worth sending are: SOAS (four journals, the only archive on the list one could walk into), a thank-you to the
NLSA librarian (a live correspondence going cold), and the Free State Archives (three references, one a memoir
with a family voice). Also drafted: Edinburgh, MuseumAfrica, Kew (two), Pietermaritzburg (six Natal estate files),
Albany Museum, and a chase to the Western Cape Archives.

**Plan.** This is David's. I will not send any. What I can do is check each draft against the archive as it stands
(some name pages or facts that have since changed), shorten the three, and list for each what it costs to the
recipient and what we would do with the answer. **Pietermaritzburg and any request that asks the recipient to
search or copy at a fee wait until David says money is available.**

### 5. Open question 1: the two Barry men on the Cape rebel register

**Known (from the question's own text).** The Anglo-Boer War Museum's rebel register returns no Booyzen, and 26
Booysens, all from the Northern Cape or Griqualand West. It returns four Barrys, of whom two are in this family's
own district: a farmer of Ivanhoe, tried in June 1901, and a farmer of Jerpoint, whom the question identifies as
Kathleen Barry's brother (the same man who signed his mother's 1915 death notice). The register gives no birth
dates or parents, so **identity is not proven**. The question's title also names three Transvaal prisoners of war;
read `/rebels/` before starting, because that is where they are told.

**First task (free, one sitting).** Close the identification of the two Barry men.
- a. Re-read their two register entries and write down, from the entry and nothing else, what each says (name as
  printed, farm, district, date tried, outcome).
- b. Search NAAIRS (Atlas provider `naairs`) for trial or rebel files for the Barkly East and Wodehouse districts,
  1901, under Barry and the farm names. **NAAIRS has two endpoints that can disagree; a nil must name which one
  was used and on what date.** Record the file references found, whether or not they name the two men.
- c. Compare each man's age or details in any file found with what the archive holds for the brother. If a file
  gives an age or a parent, that is the identification. If not, the row says "not proven" and what would prove it.

**Not free, so not started.** Reading the files themselves is in the Western Cape Archives reading room (Atlas
provider `wcars-western-cape-archives`), and the published three-volume Rebel Record is a purchase or a library
visit. Both wait on David.

**Done when.** The two men are matched to the brother or ruled out, or the row names the file that would decide it.
The Atlas lists no provider for the Cape rebel trial files themselves (my keyword search of the provider list
found NAAIRS and the Cape Town repository only), so a row should be passed on to the Atlas as a gap.

### 6. Open question 11: where the farm went between 1879 and 1905

**Known.** He is a farmer of Lady Grey at his 1879 marriage and a mason at his death in 1905; something took the land
between. Two earlier searches were void, and the question says why: the Farm List is an Orange Free State land roll,
so a Cape farm not appearing in it says nothing. The War Losses Compensation Commission (Cape, 1902) files are
catalogued by sub-commissioner and volume, not by claimant, and the control searches (Smit, Schoeman, Barry) also
returned nothing, so a name search cannot reach them.

**First task (free, one sitting).** Do not search the Commission again. Find out what *can* be searched for the
farm, and write down the answer before searching any name.
- a. Ask what name-indexed land record exists for the Barkly East, Lady Grey and Wodehouse districts for 1860 to
  1905 (Cape quitrent and freehold registers, the Deeds Registry), and who holds it. The Atlas lists no such
  provider, so this is a research step before it is a search, and its output is a **provider the Atlas lacks**.
- b. Use the three farm names the archive already holds (Caerlaverock, Manorowen, Wolwekloof) as search terms in
  NAAIRS, with a **control search** of a farm that is known to exist in the same district, so that a nil can
  be read: a nil without a control that returns something is void, as the question's own history shows.
- c. Log the row either way, with the control result beside it.

**Done when.** One name-indexed record series for the district is identified and a control search shows it can
return a farm, or the row says plainly that no such series is reachable from here.

### 7. Holds, not steps

- **Pretoria estates (six files)** are held on cost. Step 1c is the only one worth a free retest, and it costs one
  image view.
- **The private researcher** has been told not to travel and is released. Nothing is owed or to be ordered.
- **Questions 1 and 11** are steps 5 and 6 above, each reduced to a first task that is free and can be finished.

### 8. Things this plan deliberately leaves out

- Any search for a living person or for the two testers.
- The two sisters' deaths (audit J2) and the five people held under the 80-year rule: David has ruled, and the
  decisions are in `living-policy.json`.
- Anything that needs credentials, payment, or a letter going out.

## How I would run it

One step at a time, each as its own branch and draft pull request, each ending with a `searched.json` row and an Atlas
feedback entry. I would start with step 2's one-hour check, because it is cheap and its answer decides how much of
steps 2 and 3 is walking and how much is letters, and then step 1, which has the most to gain.

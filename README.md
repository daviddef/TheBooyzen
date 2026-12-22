# The Booyzen Archive

An evidence-first family archive for the **Booyzen** family — of Graaff-Reinet and Cradock, of
**Barkly East** and Dordrecht, and of Johannesburg.

> *Booyzen* is borne by **646 people in the whole world**. *Booysen* is borne by **53,764**.
> The family says one of its men changed the spelling during the Anglo-Boer War so as not to be taken
> for a Booysen who fought on the British side. **The distribution data agrees with them**, and it was
> not collected to.

## The site

Published at **https://booyzen.defranceski.com/**, built with Astro. No count is written here: the home page's
numbers panel is drawn from the data at every build (people, searches, corrections, documents), and a number in this file
was out of date within weeks the last time one was kept.

| | |
|---|---|
| **[Our line, drawn](https://booyzen.defranceski.com/tree/)** | An ancestor chart with the walls marked, and why each one is different |
| **[The timeline](https://booyzen.defranceski.com/timeline/)** | Dated events, each with a document behind it |
| **[The atlas](https://booyzen.defranceski.com/atlas/)** | The places, plotted from latitude and longitude |
| **[Everyone](https://booyzen.defranceski.com/people/)** | Every person, each with a page gathering every mention of them on the site |
| **[The places](https://booyzen.defranceski.com/places/)** | Each place, with what happened there and who the archive puts there |
| **[The plates](https://booyzen.defranceski.com/gallery/)** | The document images, with a lightbox |
| **[What was searched](https://booyzen.defranceski.com/searched/)** | Every query, with its exact wording and what it returned |
| **[What changed](https://booyzen.defranceski.com/changes/)** | The work and the retractions, newest first |
| **[Search](https://booyzen.defranceski.com/search/)** | One box over people, places, pages and section headings |

Person names link themselves to that person's page **when the site is built**, not in the browser
(`npm run autolink`, the kit's `autolink.py`, run right after `astro build`): the first mention of each
person in each section of a page. `tools/namesindex.py` decides which names are safe — a full name only
one person bears, or a recorded spelling of it that is still a full name; a name several people bear goes
to the page or the search that shows all of them; a living or held-out person is never linked — and
`npm run check:links` holds the count (`site/.linkfloor.json`) so it can only improve. The person pages,
the name pages and the register are left alone (`data-no-autolink`, set in `Base.astro`).

**The linking standard** (the kit's `checkstandard.py`, `site/standard.json`, the floor `site/.standardfloor.json`; `npm run check:standard`,
last in the build) holds the twelve research narratives to five things, and only ever lets a number go down: a named dead person has an
entry (L2), a passage that cites a record links to it (L3), a scan may sit beside its passage where the archive may show it (L4), a bare
given name is written in full in its section (L5), and the first mention is linked (L1). How each is met here:

- **L2, the second source of names.** `data/read-names.tsv` is the reviewed list of names the pages use that the archive read in a
  FamilySearch index row and holds in no family file; `tools/readnames.py` makes `site/src/data/readnames.json` from it and
  `register.json`, and holds a name out if the living rule (or David's hold-out of rows after 1945 with no death event), a person who already
  bears the name, or more than four rows say so. `tools/namesindex.py` feeds them to the linker and `/who/<slug>/` draws each (`ReadName.astro`).
  `npm run check:readnames` fails if the committed file is not what the list and the register give.
- **L3, the records table.** `tools/build_records.py` makes `site/src/data/records.json` (plates, scans, `/sources/` entries, FamilySearch ids
  the pages write out and the data holds, a film with one image address); every plate figure carries `id="plate-<stem>"`. `<Rec id="...">the
  author's words</Rec>` (`src/components/Rec.astro`, the kit's Rec with that table) gives those words the link; an id the table does not hold
  stops the build. The open questions are data, so their links are listed in `src/data/rec-links.json`. `tools/check_rec.py` holds every link
  in the built site to its row. Where no address is held the words stay plain and are counted in the floor.
- **L4.** No scan is placed beside a passage: the 207 published images are MyHeritage-sourced or of no recorded provenance and David has not
  ruled on MyHeritage terms, so every typed record pattern is in `scans.link_only` in `standard.json` (take an id out of that list and L4
  counts it). **Tables** are not read (`tables: skip`; the reason is in the config's `_why`).
- **L5.** A ratchet only. `tools/dossiers.py` and `tools/searchindex.py` take the Rec anchor out as they take the autolink out
  (`tools/nameforms.unlink`), so what they write is the same whether the citations are linked or not.

### One page per person, and the old name pages

A person has one page, `/people/<slug>/`. When other people in the archive carry the same name (the rule the old name pages used, in
`site/src/lib/namesets.js`: accents and case folded, "George Mountjoy of Kokstad" a bearer of "George Mountjoy"), the page ends with an
"Others of the same name" section (`#namesakes`, the list inside it at `#others-of-this-name`): each a link to that person's own page, with
the life span and places the name page showed. A living person is a name and a town there, as before.

The old name addresses `/who/<name>/` are static redirects made by `astro.config.mjs` from the same file: a name one person bears goes to
that person's page; a name several bear goes to its first bearer's page at `#others-of-this-name` (the earliest born who is not living,
else slug order). `/who/` ("Every Name") is still an alphabetical list of names and links each to the person page(s) of that name. What
still has a page under `/who/` is a name the archive only READ in a FamilySearch index row (`readnames.json`): no person page exists to send it to.
`npm run check:namesakes` (`tools/checknamesakes.py`, with its own planted faults) derives the sets again from the built person pages and
fails when a page's list is not exactly the other bearers of its name, when an old address lands nowhere or on the wrong section, or when
`/who/` links a name page.

### Building it

```sh
./build.sh
```

The indexes are derived from the built pages, so the order is **build → derive → build again**.
`tools/dossiers.py`, `tools/gallery.py` and `tools/searchindex.py` all read `site/dist`.

## Where this one starts

**Unusually well.** The Lerena archive began with almost nothing documented. This one begins with a
MyHeritage tree of **15,643 people** in which the Booyzen line already runs back **seven generations**,
much of it citing Dutch Reformed Church registers and Cape and Transvaal probate records.

That changes the job. The work here is not to find the family — it is to **test what has been assembled**,
because a tree that good will be believed, and parts of it are demonstrably wrong.

## What the family remembers

Recorded on the tree from **Tersia Booyzen**, as told to her by her father:

> "They were living in the Cape Colony and were rebels fighting on the side of the Boer republics … but
> there were some Booysens who were joiners, fighting on the side of the British, so our great grandfather
> changed the spelling to Booyzen so as not to be associated with them. Our great great grandfather was
> shot and killed by the British and all the women and children were put in a concentration camp and the
> family farm in the Eastern Cape was burned to the ground … After the war our great great grandmother
> (with nothing but a pumpkin to eat) put herself and her kids on a train to Johannesburg where the boys
> initially all got jobs on the mines."

## What the documents said

The tree's photo store held **civil records nobody had transcribed** — not snapshots. Reading them on
9 September 2026 corrected three dates, killed one family legend, and caught the surname changing.

- **Willem Hermanus Booysen died of an ULCER OF THE STOMACH** at Doorn Street, Indwe, on **13 September
  1905**, after **fourteen months** of illness, under a doctor's care, his eldest son present.
  **He was not shot by the British.** The tree's *"To be confirmed, not sure"* is retired — the date was
  right, the legend was not.
- **On that same form the clerk writes BOOYSEN and the son signs BOOYZEN**, four lines apart, three years
  after the war. That is as close to a photograph of the name changing as we will get.
- **But the groom's own 1879 signature may already show a z** — which would move the break back twenty
  years and make the joiners a remembered motive rather than the original one. *The reading is not
  certain, and the archive says so.* This is now the most consequential open question here.
- **He was a *Boer* (farmer) in 1879 and a *Mason* in 1905.** Something took the land away in between.
  First documentary support the burned-farm claim has ever had — and it is circumstantial.
- **George Downing Mountjoy Booyzen died on 11 December 1947, not 21 February.** "21 February" is when the
  notice was *signed* — in **1948**. His employer was the **South African Railways and Harbours**.
- **John Barry's 1915 death notice** types his birthplace as **"At sea (exact whereabouts unknown),
  British"** and his mother as **"born Neagle"**. His farm is **Manorowen** — one word, *a village in
  Pembrokeshire, Wales* — and he **owned no immovable property**.
- **A duplicate person resolved:** "Kathleen Mary Barry (Booysen)" is the same woman as Catherine Maria
  Sophia "Kathleen" Barry. The claim of "two Barry sisters married Booysens" is **withdrawn**.

## The Kolbe and Downing documents

A second extraction, from the 1820 Settler's own profile and his wife's:

- **The gravestone still stands at Burgersdorp** and names them both: *"…DIED AT HIS FARM **WURTHEMBURG**,
  DIVISION OF ALBERT, 1 DECEMBER 1844. ALSO HIS RELICT **MARGARET DOWNING**…"*
- **The estate reference this archive had listed as "not yet ordered" was in the tree all along.**
  Estate **7698** — KAB MOOC 6/9/35 (1845). Value **about £1000 sterling**. His condition in life is
  given not as missionary but as **AGRICULTURIST**.
- **The 1819 marriage allegation is a sworn falsehood.** George Kolbe swore he was *"a Bachelor of the age
  of Twenty-one Years and upwards"* and Margaret Downing *"a Spinster"* of the same. **He was sixteen.
  She was fifteen.** Under Hardwicke's Marriage Act a minor could not marry by licence without a parent's
  consent. He sailed for Africa eleven months later.
- **Margaret's 1867 death notice solved a problem this archive had raised.** It lists *"Mary Elizabeth
  (dead) who was married to George F. Enslin"* — confirming the archive's own guess that the impossible
  Enslin marriage and children belonged to **Margaretha's sister**, not to Margaretha.
- **A photograph is misattributed.** The carte-de-visite captioned *"Margaret Elizabeth Georgina Downing
  and George Kolbe"* shows a bustle and a full beard — costume of **c. 1875–1885**. They died in 1844 and
  1867. Probably their son **George Augustus Kolbe (b. 1836)** and his wife.
- **The lines go deeper than the tree view showed:** **Kolbe to 1699** in Württemberg (Jung, Larman) and
  **Downing to 1683** in England — through **Trick**, **Heard** and **Hooper**, all Devon surnames.
  Untested, and Margaret's death notice names neither of her parents.

## The will of a Bond Street tailor

A third extraction, from Johan Gottlieb Kolbe's profile — his will, his death certificate and his burial
register. It corrected the tree twice and opened a financial thread across two continents.

- **The will** (Prerogative Court of Canterbury, signed 25 May 1842, proved 23 February 1846) shows not a
  jobbing tailor but a **firm**: a partner, **Mr Richard Davies**, and capital directed to stay in the
  **partnership business of Tailors for fourteen years** after his death.
- **His daughter Marian Kolbe was named Executrix**, and sworn at probate as *"Marian Kolbe Spinster the
  daughter."*
- Profits for those fourteen years went to daughters **"as shall continue sole and unmarried"** — a
  share **ceasing entirely on marriage** and passing to the unmarried sisters.
- The residue went to **all children living at his death, with the issue of any dead child taking that
  child's share**. **George Augustus Kolbe died eleven months before his father.**
  ⇒ On paper, **a line of money runs from a Bond Street estate to the Barkly East family**. Untested.
- **CORRECTION — he did not die in Lamb's Conduit Street.** His death certificate gives **34 Conduit
  Street**, registered at **May Fair**; the burial register says *"Conduit Street, Regent Street"*; his
  will says *"of Conduit Street, Bond Street."* Lamb's Conduit Street is in Bloomsbury, in the Holborn
  district. **The tree's photograph of "34 Lamb's Conduit Street" is the wrong building.**
- **CORRECTION — he was not buried in Warwickshire.** The register reads **"St John Baptist, in the
  GERMAN SAVOY CHURCH, in the County of Middlesex"** — the German Lutheran chapel in the Strand, not the
  parish church at Leamington. It is the same congregation that already holds five of his children and
  his wife. **The correction makes the family more coherent, not less.**
- Cause of death: **"Decay of Nature."** Buried 26 November 1845, Grave 7, by **Revd Dr Steinkopff**.

## Barry, Pretorius and Schoeman

A fourth extraction, from Kathleen Barry's, Anna Pretorius's and Margarietha Barry's profiles.

- **The 1901 wartime marriage register gives the Schoeman his initials.** The wedding was held
  *"in woonhuis D. Schoeman te Caerlaverock"* — and the witness signs in full: **D. W. SCHOEMAN**.
  Set that against **Commandant D. Schoeman**, who held Labuschagne's Nek with ~400 Cape Rebels in
  March 1900, one district away. A specific, searchable identity where there was only an initial.
  **Still not proof.**
- **More British farm names.** The bride was of **Caerlaverock** (Dumfriesshire), beside John Barry's
  **Manorowen** (Pembrokeshire); the groom's farm reads as **"Arundale"**, though that word is genuinely
  ambiguous. British place-names on the farms of families siding with the republics.
- **A family photograph, c. 1909** — **Anna Johanna Maria Pretorius aged about four**, with her brother
  Dirk and her parents. Apparently the only picture of Petrus Jacobus Pretorius and Margarietha Barry
  together, eight years after they married in Schoeman's house.
- **Kathleen Barry's 1940 death certificate names her a "MILITARY PENSIONER".** Her husband had been
  dead thirty-five years and died of an ulcer, so it is not his service — most likely a son's, in the
  First World War, and no son of hers has ever been looked for in a service record. A family that
  remembers fighting the British ends with its matriarch on a military pension in a British dominion.
- Two smaller gains from the same document: she died at **No. 1, Fifteenth Avenue, Mayfair** — the archive
  had only "Mayfair" — of **carcinoma of the uterus** after thirteen months, and she is buried at
  **Brixton Cemetery**, which the tree does not record at all.

## The line that justifies the archive

In 1915 a man at Barkly East filled in his own mother's death notice. Asked for her parents' names,
he wrote:

> **"Father: Kolbe, thinks James was christian name. Mother: Unknown."**

His grandfather was **George Augustus Kolbe** — married at sixteen on a sworn lie in Shoreditch, sailed
on the *Nautilus* as an **1820 Settler**, preached across the Orange River, named a Karoo farm after his
father's Württemberg. His grandmother was **Margaret Downing** of London. **Both lie under a cut-stone
monument at Burgersdorp, about forty miles from where that notice was written.**

The family forgot them inside seventy years, with the headstone still standing. Everything on this site
was recovered from documents **already in the family's own tree** — scanned, attached, never transcribed.

Two more findings from the same pass:

- **She died with nothing.** Movable property *No*, immovable *No*, estate *Nil*, no will — in her son's
  house at Manorowen. Her mother had left a house and a farm; her great-grandfather a Bond Street
  partnership. **The Kolbe money did not last three generations.**
- **The Schoemans are named at last.** Anna Johanna Maria Schoemann's 1923 *Sterfkennis* gives her
  parents as **Ruben Schoeman** and **Magdalena Johanna Botha**, *both of Barkly Oost* — a named Schoeman
  family in exactly the right district and generation to hold **D. W. Schoeman** of Caerlaverock.
  The notice is signed **"D. Booyzen"** — Dorothea Regina Barry, who married Henry James Booyzen.

## The London end, closed

**The 1803 baptism register of St Anne's, Soho** was the last big one, and it did exactly what it needed
to. Under FEBRUARY 1803:

> **"1802 Dec: 7 — George Augustus Kolbe of John Gottlob & Mary — 2"**

- **Born 7 December 1802** — matching, to the day, the inscription cut on the Burgersdorp monument:
  *"BORN IN LONDON 7 DECEMBER 1802."* A Westminster register and a Karoo gravestone, ninety years and
  six thousand miles apart, in exact agreement.
- **His parents are named in an original register.** The link from the 1820 Settler to **John Gottlob
  Kolbe**, tailor of Conduit Street, and **Mary Larman** is no longer taken on the tree's word.
- **And a correction of emphasis.** The register says *John Gottlob*. So does his will, his death
  certificate and his burial entry. **Four documents, and not one says "Johan Gottlieb"** — the German
  original the tree leads with. This archive now follows the documents.

## The last four documents — and two corrections of my own

- **Anna Pretorius was born in 1906, not 1905.** Her **baptism register** gives *"geb. 3 Oct. 1906"*, five
  weeks before her christening; the tree gives 1905 and a thirteen-month gap, having taken the christening
  date from that very register. Her **1944 death form** independently gives her age as **37**, which
  agrees. Two documents against the tree.
- **She is buried at West Park Cemetery** — the same ground as her husband; the tree gives only
  "Johannesburg". Her cause of death in full: *"Haemorrhage due to Ruptured Tubal Pregnancy
  (extra-uterine). Not 1st child."*
- **Margarietha Barry's 1961 form** confirms her birth as **16.3.1880** exactly, gives her death as uraemia
  and hypertensive congestive cardiac failure at the General Hospital, Germiston, and records her
  allowance as **Old Age** — which is what makes Kathleen Barry's **Military** pension exceptional.
- **The 1901 original register** confirms the duplicate in every particular, including the witnesses
  **J. J. Parsons** and **D. W. Schoeman**.

**And two errors of this archive's own, both found by these documents:**

1. **The groom's farm is not "Armadale."** At full magnification the word is genuinely ambiguous —
   *"Arundale"*, possibly *Armsdale*. The archive had built a small argument on the Scottish reading.
   **Withdrawn.**
2. **Catherine was orphaned at eighteen, not seventeen.** That figure came from the *wrong* death date for
   her father, which this archive had itself corrected to 11 December 1947 without carrying the fix
   through to her age. **Corrected in all four places.**

## The 1851 baptism, and the two Gertrudes

- **Willem Hermanus was born 4 May 1851** — documented, entry 2809, baptised 31 October at
  *achter Sneeuwberg*. That **settles the age question**: the 1905 death registration (55) is right within
  a year, and **the 1879 marriage entry is wrong by six years** — he was 28, not 22.
- **His parents are confirmed from the register**: Petrus Jacobus Booysen and Johanna Catharina Mountjoy.
- **He was named for his godfather.** The first witness is **Willem Hermanus Pietersen** — one of his
  mother's Pietersen half-brothers, sons of Anna Catharina Schleher by her first marriage. The archive
  had them only as names in a list; here one stands at the font and the child takes his name.
- **A qualification the archive owes itself.** At 9× the father's surname shows *the same ambiguous
  medial letter* as the 1879 signature: in this hand a long **s** and a **z** are not separable from an
  image. **The ambiguity is systematic.** So the 1879 question cannot be settled from photographs at all
  — and some of the apparent Booysen/Booyzen variation may be *reading* rather than change. What survives
  untouched is the 1905 form (both spellings unambiguous, four lines apart) and the distribution data.
  **The change is real; its date is not established, and no scan will establish it.**
- **THE TWO GERTRUDES WERE TWO CHILDREN.** Both certificates exist and differ in every particular —
  entries 4256 and 3920, ages **four days** and **six hours**, Queen Victoria Hospital and Turf Club
  Nursing Home, two doctors, buried at **West Park** and at **Primrose, Germiston**. The shared **11 May**
  birthday, a year apart, is real coincidence. Both were badly premature.
- Which means the household lost **a mother, two infants and a father inside three years and ten months**.

## The last of the photo store

- **The 1819 marriage entry.** *"Margaret Downing † **her mark**."* **She could not write her own name**
  — at fifteen, having that morning been sworn to be twenty-one and upwards. The *"with Consent of"* line
  is left blank: the visible consequence of the lie. Forty-eight years later she died at Burgersdorp
  owning a house and a farm. **The steepest arc in this archive begins with a cross in a Shoreditch
  register.** A witness signs **"John Paul"** — the name the groom's own father also went by.
- **The portrait of George Augustus Kolbe is a painting**, photographed under glass, in the dress of the
  1820s–30s — exactly as the archive had cautioned it must be for a man who died in 1844.
- **1924: George was a BOOMKWEKER — a tree nurseryman**, living at Evaton. And Anna is **18** on the
  register, with **parental consent** recorded: a **third** independent document putting her birth in
  **1906**, not 1905.
- **George's death registration** confirms **11 December 1947** a second time, and gives his occupation
  legibly at last: **Clerk, South African Railways, Johannesburg**. It also vindicates the tree's
  strangest note — *"Cause: HEART ATTACK 1946"* — with **chronic myocarditis of eleven months ending in
  coronary thrombosis**. A garbled memory, but a true one.
- **1889: the godparents were the child's own grandparents** — **John Barry** and **Margaret Wilhelmina
  Elizabeth Kolby**, standing together at a font in Barkly East. Twenty-six years before their grandson
  told a magistrate he thought his grandfather's name was *James*.
- **And on the facing page, by accident: MOUNTJOYS.** Hercules Johannes, Jakobus Jonathan and Maria Sophia
  Mountjoy, baptising at Barkly Oost in 1889 — a named, searchable cluster in the right district for a
  family the archive had as little more than a surname.

## The Cape Rebel rolls, searched

The **Anglo-Boer War Museum** (Bloemfontein) publishes fifteen registers, including **Cape Rebels —
12,792 records**. Searched 9 September 2026.

**No Booysen of this district is on the roll.** Twenty-six Booysens appear — all of them from the
**Northern Cape and Griqualand West** (Kenhardt, Campbell, Koopmansfontein, Daniel's Kuil, Aberdeen).
**Not one** from Barkly East, Dordrecht, Wodehouse, Indwe, Lady Grey or Elliot. *"Booyzen"* returns
nothing at all — though the z-form is 83× rarer, so its absence proves nothing on its own.

The **Joiners** register (952 names) holds **exactly one Booysen** — **J. J. Booysen of Heilbron**,
Orange Free State. Not a Cape colonist, not this district. The "joiners" claim is neither confirmed nor
refuted.

**But searching the farm name instead of the surname returned this:**

> **SCHOEMAN, DANIEL WILLEM** — plaasboer — **tried as a Cape Rebel, JUNE 1901** — **CAERLAVEROCK** —
> district **Wodehouse–Barkly East**
> **KLOPPER, CHRISTIAAN F.** — plaasboer — **JUNE 1901** — **CAERLAVEROCK** — same district

And the marriage register already transcribed here reads: **8 July 1901**, Petrus Jacobus Pretorius
married Magrita Barry *"in **woonhuis D. Schoeman** te **Caerlaverock**"*, witnessed and signed by
**D. W. SCHOEMAN**.

**The family married in a Cape Rebel's house the month after his treason trial, and he signed the
register.** A second rebel farmed the same place and was tried the same month. **Caerlaverock was a
rebel farm.**

**What it does not establish:** the rebel here is the *host*, not the family — no Booysen or Barry is on
any roll. And it does not prove he was *Commandant* D. Schoeman of Labuschagne's Nek: the Commando field
is blank, and there is a cluster of D. W. Schoemans in the same division.

## The Farm List — a negative result that turned out to be void

Searched for **Caerlaverock** and **Manorowen** in the museum's **Farm List (10,282 records)**. Both
returned **zero**. That looked like a negative result for the burned-farm claim. **It is not a result at
all.**

The register's fields are *farm number, morgen, square roods, number of owners* — **a land and property
roll**, not a record of destruction. And sampling **≈1,280 records** across the full set, every district
is in the **Orange Free State**: Winburg, Fauresmith, Vrede, Rouxville, Bethlehem, Bloemfontein,
Hoopstad, Kroonstad, Philippolis. A control confirms it — **"Dordrecht" returns 670 Cape Rebels and 0
farms.**

> The Farm List is an **Orange Free State land register**. Caerlaverock and Manorowen are **Cape** farms.
> Their absence carries **no information whatever** — a category error, not a finding.

**The burned-farm claim therefore remains completely untested**, and this database was never capable of
testing it. It needs Cape compensation claims and the post-war farm-burning returns.

*(Manorowen returns nothing in any of the fifteen registers — so John Barry's farm, unlike Caerlaverock,
has no wartime record here at all.)*

## The WWI search — the guess was wrong

Kathleen Barry's 1940 certificate calls her a **"Military Pensioner"**, and this archive guessed a **son
killed in the First World War**. Searched — and **the guess does not hold**.

- **No Booyzen among the First World War dead.** The South Africa War Graves Project's two Booyzens died
  in **1944** (SAAF, Alamein Memorial) and **1993**.
- **Thirteen Booysen deaths in 1914–18**, and **not one matches a son by forename**. Most are in the
  **South African Native Labour Corps**, **Cape Coloured Labour Regiment** and **Military Labour
  Bureau/Corps** — units not open to a family recorded as **"European"** on every certificate read here.
  The nearest echo, *"Fred Booysens"* (Military Labour Bureau, Tanzania 1916), has the wrong unit and
  would have been seventeen.
- **Decisively: all her identifiable sons survived** — dying in 1932, 1952, 1956, 1966 and 1980. A
  dependant's pension for a killed son does not fit this family at all.

⇒ **The pension belongs to a man who served and came home** — a disabled son with his mother as
dependant, or another entitlement entirely.

**Where it goes next:** the **SANDF Documentation Centre, Pretoria**, which holds Union Defence Force
attestation, personnel and pension files from 1912. **None of it is online.** Noted also: the CWGC site
is behind a bot check and was not searched, and FamilySearch's South African Defence collection is
browse-by-image, not name-indexed.

## The Mountjoys of Barkly Oost — identified

The accidental find on the facing page of an 1889 register turned out to be **family**, and it adds a
whole branch.

**George Mountjoy (b. 11 June 1823, Cradock), saddle maker**, was **Johanna Catharina Mountjoy's younger
brother**. He married **Maria Sophia Botha** at Cradock on 20 August 1848 and had **thirteen children**.
Two of them are the men on that register page:

- **James Jonathan Mountjoy** (1854, Burgersdorp – 1937, **Barkly East**) — the witness *"Jakobus
  Jonathan Mountjoy"*
- **Hercules Johannes Mountjoy** (c.1866 – 1941, Wodehouse) — the father, who married **Maria Sophia van
  Niekerk** at **Dordrecht on 8 October 1888**; their first child **George** was born 21 July 1889 and
  baptised at Barkly Oost that October.

**And the two baptisms sit three weeks apart in the same register.** Johanna Catharina Booyzen was born
20 June 1889 and baptised 15 September; George Mountjoy was born 21 July 1889 and baptised 6 October.
**They were second cousins**, their fathers first cousins — and the Booyzen daughter was christened
*Johanna Catharina*, after the great-aunt who is the link between them.

**The Mountjoys stayed.** James Jonathan died at Barkly East in 1937, Hercules Johannes in Wodehouse in
1941, Maria Sophia van Niekerk in 1961 — half a century after the Booyzens took the train to
Johannesburg.

**Four corrections it offers our own tree:** Anna Catharina is recorded as **Slier**, not Schleher; her
marriage to James Mountjoy is dated **9 March 1817 at Graaff-Reinet**; **Thomas Jacobus lived to 1827**,
not 1818; and there is a sibling the tree lacks entirely — **Jacoba Catharina Mountjoy (1820–1842)**.

## What this archive found

- **The name change is on the record.** MyHeritage carries *"Former name: Booysen"* as a formal fact on
  **Willem Hermanus "William Henry" Booyzen (1851–1905)**.
- **The surname statistics corroborate the story independently.** Booyzen is **83× rarer** than Booysen,
  and — unlike its parent name, which is a Cape name — it concentrates in **Gauteng (45%)**. A small group
  broke off a Cape name and reproduced on the Rand.
- **They lived inside the rebellion.** Burgersdorp produced **1,048** Cape Rebels; Barkly East and
  Dordrecht about **550** before Stormberg, with a commando of their own. The family married, bore
  children and was buried across all of those districts.
- **A lead worth chasing.** The family married on **8 July 1901**, mid-war, *"at the home of D Schoeman,
  'Caerlaverock', Barkly East"* — and a **Commandant D. Schoeman** led ~400 Cape Rebels at Labuschagne's
  Nek in March 1900. The bride's mother was a **Schoemann**.
- **The 1820 Settler is Kolbe, not Barry.** **George Augustus Kolbe** sailed on the ***Nautilus*** from
  Gravesend on 3 Dec 1819 in **Owen's party** and landed at **Algoa Bay on 14 Apr 1820** — a London
  tailor's son who became an LMS missionary and died in 1844 on a Karoo farm he had named **"Wurtemburg"**
  after his father's German homeland.
- **Every forename in "George Downing Mountjoy Booyzen" is a woman's surname** — Kolbe, Downing, Mountjoy.
- **It is a cousin marriage.** George Booyzen and Anna Pretorius were **first cousins once removed**, so
  Catherine Mary Sophia Booyzen descends from John Augustus Barry I and Margaretha Kolbe **twice**.
- **The line stops at seven generations**, on a man with no dates and no parents.
- **The Barry line above 1819 is broken** — one profile has a man **buried in Yorkshire five days before
  he died in the Eastern Cape**.

## The blocking question

**Gerthardus Lodewikus Booysen has no parents, no dates, and no records.** See `notes/QUEUE.md` § 0.

## Method

| | |
|---|---|
| **Documented** | A named source with a reference, and where possible the scan. |
| **Inferred** | A reasoned conclusion from documented facts, with the reasoning written out so it can be overturned. |
| **Superseded** | Asserted in the family record, and now displaced by a document that says otherwise. |
| **Disputed** | Asserted in the record and contradicted elsewhere in it. All fourteen are listed. |
| **Family lore** | Told, remembered, not corroborated. Kept because it is precious; labelled because pretending otherwise is how family myths become family history. |

**A living person (80 or younger, with no death recorded) is named with their relationships and their town and country, and nothing more.**
Their page is not indexed and carries no dates, records, photograph or structured data; possible minors are not published at all.
Who counts as living is decided by the shared kit's `living_rule.py` (`tools/livingflags.py` writes `site/src/data/living.json`; `tools/checkliving2.py` recomputes it and fails the build if a page shows more).
A removal request is honoured within days, without argument and without requiring a reason.

## Running it

```bash
cd site
npm install
npm run dev      # http://localhost:4324
npm run build    # static output in site/dist
```

Deploys to GitHub Pages on every push to `main`.

## Layout

```
data/                  direct-line.tsv, surname-distribution.tsv, provincial-split.tsv
notes/                 documents-transcribed.md, raw-myheritage.md, the-name-change.md, the-barry-conflation.md,
                       john-augustus-barry.md, the-1820-settler.md, the-kolbe-line.md,
                       the-cousin-marriage.md, the-name-george-downing-mountjoy.md, QUEUE.md
site/src/pages/        the archive itself
sources/booyzen-photos/ full-resolution civil records extracted from MyHeritage
requests/              drafted archive and record requests
```

## Sibling archives

**The Defranceski** (Istria), **The Falco** (Arienzo, Campania) and **The Lerena** (Rosario, the Cape,
Brisbane) — same method, same author. **Catherine Mary Sophia Booyzen's marriage to Nuno Fernando
Lerena** at St Joseph's, Mayfair, in 1949 is the hinge between this archive and the Lerena one.

## Sources

MyHeritage *Defranceski Family Site (23andMe)* · FamilySearch (DRC registers; Cape and Transvaal probate;
Transvaal civil registration) · FindMyPast · Forebears · Wikipedia (*Booysen*) · Hilary Anne Shearing,
*The Cape Rebel of the South African War, 1899–1902* · The Van Plettenberg Historical Society ·
angloboerwar.com · family testimony from Tersia Booyzen and David Defranceski.

Identified and not yet worked: NAAIRS · Cape Archives (KAB) MOOC · Transvaal Archives (TAB) ·
Anglo-Boer War camp and rebel registers · *Suid-Afrikaanse Geslagsregisters* · Witwatersrand mining
employment registers · Cape deeds and quitrent records.

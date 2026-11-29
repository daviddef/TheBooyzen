#!/usr/bin/env python3
"""Which of this archive's published pictures are record pages, for /snapshots/.

    python3 tools/snapshot_rows.py            write sources/snapshots.records.json and the people list
    python3 tools/snapshot_rows.py --check    fail if sources/snapshots.records.json is stale or a rule is broken

THE RULE. A picture is shown only if it is listed in ROWS below. It must already be published here (it is in
site/src/data/gallery.json), and it must be a record page, or one entry on it: a register act, a civil registration,
a death notice or estate paper, a will, an estate index leaf, a burial register, a headstone. One row for each
record or entry: `entry` is the crop of the entry where the site has one, `page` the whole page or sheet.
Left out, with the reason beside each in LEFT_OUT: portraits and family photographs, places, printed books and
periodicals, second copies of a sheet already shown, further close-ups of a record already shown, a crop that does
not show what its caption says, and one picture held back in doubt. Nothing that names a living person goes in.
A picture added to the gallery later is NOT shown until somebody looks at it and lists it in one of the two; the
script says how many are waiting.

The words are the archive's own, from its captions, readings and source notes on /documents/, /barry/, /kolbe/ and
/sources/. Nothing is transcribed afresh here. A viewer link is given only where the section that shows the picture
cites that record AND the archive's data holds its address; the script reads the address from that data.
`slugs` is blank throughout: no data here ties a picture to a person's page.

New finds are added by hand in sources/snapshots.psv, not here.

It also writes private/snapshots-people.json (ignored by git, rebuilt on every run): the published people who are
not living, taken from dossiers.json less everyone living.json or the dossier marks living. The kit reads it, so a
row can never be attached to a living person.
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "site", "src", "data")
OUT = os.path.join(ROOT, "sources", "snapshots.records.json")
PEOPLE_OUT = os.path.join(ROOT, "private", "snapshots-people.json")

# ---------------------------------------------------------------- the books and holdings (the page groups by these)
CAPE = "Cape probate papers: death notices and estate accounts"
KIMB = "South Africa, Cape, Kimberley, Probate Records of the Supreme Court, 1871–1937"
TVL = "Transvaal estate papers: Weeskamer and Master of the Supreme Court"
UNION = "Union of South Africa Sterfkennis (holding not recorded here)"
DCAPE = "Civil death registrations, Cape Colony"
DTVL = "Civil death registrations, Transvaal and the Union of South Africa"
MARR = "Marriage registers, Cape and Transvaal"
CHURCH = "South African church registers"
BURIAL = "City of Johannesburg burial registers"
INDEX = "Cape Master's Index of Estates, 1834–1912 (FamilySearch film 007844477)"
STONE = "Burgersdorp Old Cemetery, Eastern Cape"
LMA = "London Metropolitan Archives: Diocese of London marriage allegations"
LONDON = "London parish registers"
GRO = "General Register Office, England"
KEW = "The National Archives, Kew"


def row(rid, film, title, where, says, page="", entry="", ark=""):
    return {"id": rid, "entry": entry, "page": page, "title": title, "film": film, "where": where, "says": says,
            "ark": ark}


ROWS = [
    # ------------------------------------------------------------ England
    row("kolbe-baptism-1803", LONDON, "Baptism of George Augustus Kolbe, St Anne's, Soho, 1803",
        "Westminster parish records, FindMyPast reference GBPRS_WSMTN_005109304_00342; under February 1803, second entry",
        "“1802 Dec: 7 — George Augustus Kolbe of John Gottlob & Mary — 2”: born 7 December 1802, baptised 2 February 1803.",
        page="kolbe-baptism-register-1803", entry="detail-1803-baptism-entry"),
    row("kolbe-allegation-1819", LMA, "Marriage allegation of George Kolbe and Margaret Downing, 20 January 1819",
        "London Diocese marriage allegation of 20 January 1819; read as an image on FindMyPast",
        "George Kolbe swears that he is “of the age of Twenty-one Years and upwards”, and the same of Margaret Downing. "
        "Both ages are false: he was sixteen and she fifteen.",
        page="kolbe-marriage-allegation-1819", entry="kolbe-allegation-age-detail"),
    row("kolbe-marriage-1819", LONDON, "Marriage of George Kolbe and Margaret Downing, St Leonard's Shoreditch, 1819",
        "St Leonard's Shoreditch marriage register, No. 858",
        "Married by licence on 20 January 1819 by Thomas Baxter, minister. He signed; she made her mark. The line for "
        "consent is left empty.", page="kolbe-marriage-entry-1819"),
    row("kolbe-will-1842-opening", KEW, "Will of John Gottlob Kolbe, 1842: the opening",
        "PROB 11, Prerogative Court of Canterbury register copy; the first page shown",
        "“This is the last Will and Testament of me John Gottlob Kolbe of Conduit Street, Bond Street” in the county of "
        "Middlesex.", page="kolbe-will-1"),
    row("kolbe-will-1842-bequest", KEW, "Will of John Gottlob Kolbe, 1842: the bequest in trust",
        "PROB 11 register copy; the second page shown",
        "A tailor, he leaves all his estate to Timothy Duke, Christian William Kent and his daughter Marian Kolbe upon "
        "trust.", page="kolbe-will-2"),
    row("kolbe-will-1842-residue", KEW, "Will of John Gottlob Kolbe, 1842: the residue",
        "PROB 11 register copy; the page with the residue clause",
        "The residue goes in equal shares to the children living at his death, with the issue of any child who had died "
        "taking that child's share.", page="kolbe-will-3"),
    row("kolbe-will-1842-probate", KEW, "Will of John Gottlob Kolbe: signature and probate, 1846",
        "PROB 11 register copy; the signature and probate page",
        "Signed “J. G. Kolbe” on 25 May 1842 and witnessed by two clerks to Mr Duke. Proved at London on 23 February "
        "1846.", page="kolbe-will-5"),
    row("kolbe-death-certificate-1845", GRO, "Death certificate of John Gottlob Kolbe, 1845",
        "Entry 206, district of May Fair within St George Hanover Square",
        "Died 18 November 1845 at 34 Conduit Street, aged 80, a tailor; cause of death “Decay of Nature”.",
        page="kolbe-death-certificate-1845"),
    row("kolbe-burial-1845", KEW, "Burial of John Gottlob Kolbe, German Savoy Church, 1845",
        "RG 4, German Savoy Church non-parochial registers; page 7, entry No. 55",
        "Mr John Gottlob Kolbe of Conduit Street, Regent Street; died 18 November, buried 26 November 1845, aged 81; "
        "ceremony by the Revd Dr Steinkopff; grave 7, rows 1–2.", page="kolbe-burial-register-1845"),
    # ------------------------------------------------------------ the stone
    row("kolbe-grave-burgersdorp", STONE, "The headstone of George Augustus Kolbe and Margaret Downing",
        "The standing monument, Burgersdorp Old Cemetery",
        "“Sacred to the memory of George Augustus Kolbe, born in London 7 December 1802, and died at his farm "
        "Wurthemburg, division of Albert, 1 December 1844. Also his relict Margaret Downing, born in London 23 February "
        "1803, and died at Burghersdorp 25 November 1867.”",
        page="kolbe-grave-monument", entry="kolbe-grave-inscription"),
    # ------------------------------------------------------------ the estate index
    row("estate-index-barry-232", INDEX, "Index of Estates, Barry: page 232",
        "Page 232, A to H",
        "Barry entries A to H: two Fredericks, Johannes and William; no Fortunatus.", page="index-estates-barry-p232"),
    row("estate-index-barry-233", INDEX, "Index of Estates, Barry: page 233",
        "Page 233, the Johns",
        "Five plain Johns, then Charles, Daniel, Henry, Henry, Joseph and William; no John Augustus.",
        page="index-estates-barry-p233"),
    row("estate-index-barry-234", INDEX, "Index of Estates, Barry: page 234",
        "Page 234, M to W, then Barsby",
        "Two Richards, 1836 and 1858; no Richard Peter, and no Margaretha.", page="index-estates-barry-p234"),
    # ------------------------------------------------------------ Cape probate papers
    row("death-notice-1840-montjoy", CAPE, "Death notice of James Montjoy, filed 1840",
        "KAB MOOC 6/9/21, reference 4393; FamilySearch film 007844936, image 339",
        "A saddler born in “Europe”, about 45, who died in September 1827 in the village of Cradock, leaving four "
        "children, all minors, and a house and erf worth £90. Names of his parents: “Not Known”.",
        page="death-notice-1840-james-montjoy", ark="QP4Z-WK68"),
    row("death-notice-1843-booyzen", CAPE, "Death notice of Johanna Booyzen, Cape Town, 1843 (not this family)",
        "KAB MOOC 6167; filed at Cape Town 21 June 1843",
        "Widow of Charles du Plessis, died 16 June 1843 in Roze Street, aged 89 years, 2 months and 26 days; parents "
        "“both dead”. The archive does not count her as this family.",
        page="death-notice-1843-johanna-booyzen"),
    row("death-notice-1844-kolbe", CAPE, "Death notice of George Augustus Kolbe, 1845",
        "KAB MOOC 6/9/35 no. 7698",
        "Made at Colesberg in January 1845 and signed by his widow. Born in London, aged 42, an agriculturist; died "
        "1 December 1844 at Knapdaar, district of Colesberg; property about £1000 sterling.",
        page="kolbe-death-notice-1844-zoom"),
    row("death-notice-1863-montjoy", CAPE, "Death notice of Johanna Catharina Montjoy, wife of P. J. Booysen, 1863",
        "KAB MOOC 6/9/104, reference 499; filed 25 July 1863",
        "Born at Graaff-Reinet, daughter of James Montjoy and Anna Catharina Sleer; aged 44 years and 19 days; died "
        "19 May 1863 at Zevenfontein, Brak River. One child of age and seven minors.",
        page="death-notice-1863-johanna-catharina"),
    row("death-notice-1867-downing", CAPE, "Death notice of Margaret Downing, widow Kolbe, filed 1868",
        "Estate 4094; filed 30 January 1868",
        "Born in London; died 25 November 1867 at her own residence in Burgersdorp, aged 64 years, 9 months and 2 days; "
        "parents “Both dead”. She left a house in Burgersdorp and a farm in the division of Albert.",
        page="downing-death-notice-1867"),
    row("death-notice-1884-booysen", CAPE, "Death notice of Petrus Jacobus Booysen, senior, 1884",
        "KAB MOOC 8907; filed 1 August 1884",
        "Born in the district of Graaff-Reinet, aged 72, a farmer; died 30 March 1884 at Zevenfontein, district "
        "Middelburg. “Mother's name, not known”; moveables only.",
        page="death-notice-1884-petrus-jacobus"),
    row("death-notice-1902-van-niekerk", CAPE, "Death notice of Carolina van Niekerk, born Botha, filed 1903",
        "Kennisgeving van Sterfgeval filed 3 January 1903; found through the Cape probate index",
        "Died at her own house at Dordrecht on 18 December 1902. Fifth in her list of eleven children: a daughter "
        "married to Hercules Johannes Mountjoy.", page="death-notice-1902-van-niekerk"),
    row("death-notice-1915-john-barry", CAPE, "Death notice of John Barry, prepared 1915",
        "Estate 925, Grahamstown; stamped 18 April 1915",
        "Born “At sea (exact whereabouts unknown), British”; a carpenter and builder of Manorowen, Barkly East, about "
        "83; died 3 August 1903. Eight children are listed. Signed by James H. Barry, “Son (second)”.",
        page="death-notice-1915-john-barry-full"),
    row("death-notice-1930-coetzee", CAPE, "Death notice of Isabella Fredrika Booyzen, born Coetzee, filed 1943",
        "KAB 84992; stamped 12 April 1943",
        "Born at Middelburg; died 31 March 1930 in Church Street, Middelburg, aged 55. Parents Pieter Coetzee and "
        "Isabella Fredrika Coetzee, both deceased.", page="death-notice-1943-isabella-coetzee"),
    row("death-notice-1937-mountjoy", CAPE, "Death notice of James John Mountjoy, filed 1938",
        "KAB MOOC 6/9/5047, estate 58379",
        "A retired builder of Barkly East who died on 22 December 1937, aged 83 years and 6 months.",
        page="death-notice-1937-james-john-mountjoy"),
    row("death-notice-1934-kumm", CAPE, "Death notice of Maria Louisa Bertha Mountjoy, born Kumm, filed 1938",
        "KAB MOOC 6/9/5047, estate 58380",
        "Died 3 July 1934, aged 73 years and 9 months: “death not reported”. Dated at Barkly East on 19 February 1938.",
        page="death-notice-1938-maria-kumm"),
    row("liquidation-1938-mountjoy", CAPE, "Mountjoy estate, 1938: the liquidation account",
        "KAB MOOC, estate 58379: the debit side",
        "Costs and debts of £87 19s 2d, among them a burial society, a doctor and Barkly East traders.",
        page="liquidation-1938-mountjoy"),
    row("distribution-1938-mountjoy", CAPE, "Mountjoy estate, 1938: the distribution account",
        "KAB MOOC, estate 58379: the distribution",
        "Eleven heirs, and a balance of £212 3s 11d shared out to the penny.", page="distribution-1938-mountjoy"),
    row("death-notice-1912-kolbe-barry", KIMB, "Death notice of Margaret Barry, born Kolbe, filed 1915",
        "Estate 1291, probate granted at Grahamstown 1915; Form 52C stamped 25 May 1915",
        "Died 2 August 1912 at Manorowen, about 84. Father: “Kolbe, thinks James was Christian name”; mother: "
        "“Unknown”. Nine children, all of age; no estate. Signed by her son R. P. Barry.",
        page="death-notice-1915-margaretha-kolbe"),
    # ------------------------------------------------------------ Transvaal estate papers
    row("sterfkennis-1876-booijsen", TVL, "Sterfkennis of Petrus Jacobus Booijsen, 1876",
        "Sterfkennis 678, written at the farm Brakfontein, 14 September 1876",
        "Born at Graaff-Reinet, 88, a farmer; died 1 September 1876 in the district of Rustenburg. Parents entered as "
        "“Gerthardus Lödewikus Booijsen” and “Magdalena de Beer”; eight children, all of age; nothing left.",
        page="sterfkennis-1876-petrus-jacobus"),
    row("sterfkennis-1891-olivier", TVL, "Sterfkennis of Anna Johanna Booijzen, born Oliefier, 1891",
        "Sterfkennis 6332",
        "Born in the district of Cradock; parents Ocken Johannes Oliefier and Anna Johanna Botha; died 9 May 1891 on "
        "the farm Brakfontein, district Rustenburg, aged 67. Seven children, all of age.",
        page="sterfkennis-1891-anna-olivier", ark="QPTM-SCPJ"),
    row("sterfkennis-1891-nicolaas", TVL, "Sterfkennis of Hendrick Stefanes Booijsen, 1891",
        "Sterfkennis 6361; torn across below question eleven",
        "Born on a farm in the district of Rustenburg, unmarried, a farmer of 29; died 14 May 1891 on Brakfontein. "
        "Parents Hendrick Stefanus Booijsen and Anna Catrena, born Oliefier.",
        page="sterfkennis-1891-hendrik-nicolaas", ark="QPRB-R43G"),
    row("death-notice-1900-marais", TVL, "Death notice of Elizabetha Margaretha Booijzen, born Marais, filed 1904",
        "Death notice 4795; FamilySearch film 007897354, image 00802",
        "Born in the district of Cradock; married at Lady Grey; died 1 June 1900 in a zinc building in Market Street, "
        "Pretoria. Movables: “none. Compensation claim filed.” Signed by D. S. Booijzen.",
        page="death-notice-1900-elizabetha-marais", ark="QPLV-G1R4"),
    row("death-notice-1902-dormehl", TVL, "Death notice of Charlotta Elizabetta Booysen, born Dormehl, 1902",
        "Death notice 844; FamilySearch film 007897350, image 00906",
        "Born at Graaff-Reinet; died 6 February 1902 at Driefontein, Marico, aged 60. Two earlier husbands, van Staden "
        "and Roos, and six children of those marriages. Signed at Zeerust by H. S. Booysen.",
        page="death-notice-1902-charlotta", ark="7FTM-QD6Z"),
    row("death-notice-1905-lowies", TVL, "Death notice of Charles Petrus Barend Lowies, 1905",
        "Death notice 7081; filed 28 October 1905",
        "A hawker of Goedehoop, Pretoria, born in the district of Cradock; died 5 June 1905 in the Pretoria asylum, "
        "leaving twelve children. His widow later married David Schalk Booyzen.",
        page="death-notice-1905-lowies", ark="QLQ7-PFC4"),
    row("death-notice-1908-booysen", TVL, "Death notice of Hendrik Stephanus Booysen, stamped 1909",
        "Estate 14380",
        "Born in the Cape Colony, a farmer aged 79; mother “Elizabetha Booysen, born van der Merwe”; married at "
        "Zeerust; died 11 May 1908 at Koedoesfontein, district Rustenburg. Signed by O. J. S. Booysen, his son.",
        page="death-notice-1908-hendrik-stephanus"),
    row("sterfkennis-1935-booysen", TVL, "Sterfkennis of Diederik Arnoldus Booysen, 1935",
        "Sterfkennis 87882; FamilySearch film 007897967, image 00898",
        "A transport rider born at Zwartruggens, died 1 March 1935 in the district of Rustenburg. Parents Ockert "
        "Johannes Stephanus Booysen and Elizabeth Johanna Sophia Booysen, born Myburgh, both dead.",
        page="sterfkennis-1935-diederik-arnoldus", ark="QPKJ-LLZQ"),
    row("sterfkennis-1940-booyzen", TVL, "Sterfkennis of Stephanus Francois Booyzen, 1940",
        "TAB MHG 2428/40; filed at Pretoria 29 July 1940",
        "Born in the Cape Province, a mason of East Lynne, Pretoria, aged 65; died 14 May 1940. Parents: “Vader: "
        "oorlede. Moeder: oorlede.”", page="sterfkennis-1940-stephanus-francois"),
    row("death-notice-1942-daschner", TVL, "Death notice of Joseph Heinrich Daschner, 1942",
        "TAB MHG 1928/42; stamped 13 May 1942",
        "Born at Stutterheim, a pensioned electrician of Johannesburg; died 19 April 1942. His wife, born Booyzen, "
        "married him at Indwe; eleven children are listed.", page="death-notice-1942-daschner"),
    row("sterfkennis-1944-pretorius", TVL, "Sterfkennis of Anna Johanna Maria Booyzen, born Pretorius, 1944",
        "TAB MHG 2945/44",
        "Born at Barkly East; died 26 February 1944 at Forest Hill, Johannesburg, aged 37. Both parents are named, "
        "living then at Germiston. Signed by her husband.", page="sterfkennis-1944-anna-pretorius"),
    row("death-notice-1947-booyzen", TVL, "Death notice of George Downing Mountjoy Booyzen, signed 1948",
        "TAB MHG 1095/48",
        "A railways employee of Forest Hill, Johannesburg, aged 46; died 11 December 1947. Signed at Johannesburg on "
        "21 February 1948.", page="death-notice-1947-george"),
    row("sterfkennis-1923-schoeman", UNION, "Sterfkennis of Anna Johanna Maria Barry, born Schoeman, 1923",
        "Sterfkennis for a death of 24 February 1923 at Evaton, district Potchefstroom",
        "Born at Queenstown; father Ruben Schoeman and mother Magdalena Johanna Botha, both of Barkly East; husband "
        "Hendrik Nicolaas Barry.", page="schoeman-barry-sterfkennis-1923"),
    # ------------------------------------------------------------ civil death registrations
    row("death-1903-john-barry", DCAPE, "Death registration of John Barry, 1903",
        "District Barkly East, entry 74; registered 28 October 1903",
        "A carpenter of Manor Owen, aged 84 years 2 months, died 25 August 1903. Race: “Irishman born in Ireland”. "
        "Informant Richard Barry, “Son present at death”.", page="death-registration-1903-john-barry"),
    row("death-1905-booysen", DCAPE, "Death registration of Willem Hermanus Booysen, Indwe, 1905",
        "Sub-district Indwe, district Wodehouse, entry 299; registered 14 September 1905",
        "A mason of Doorn Street, Indwe, aged 55, who died on 13 September 1905 of an ulcer of the stomach after "
        "fourteen months. The clerk writes Booysen; the son informing signs Booyzen.",
        page="death-1905-willem-hermanus"),
    row("death-1912-harriet-barry", DCAPE, "Death registration of Harriet Louisa Barry, 1912",
        "District Barkly East; registered 5 November 1912",
        "Aged 18, died 7 September 1912 of typhoid at Cherry Ville and buried at Manor Owen. Race: “Dutch, born in the "
        "District of Barkly East”. Informant her father.", page="death-registration-1912-harriet-barry"),
    row("death-1918-richard-peter", DTVL, "Death registration of Richard Peter Booyzen, Johannesburg, 1918",
        "Ordinance 19 of 1906, no. 11487; entry 4983, registered 27 October 1918",
        "Born at the Cape of Good Hope, 24, married; died 25 October 1918 at Turffontein of influenza and pneumonia "
        "after eleven days. No parents are asked for.", page="sterfgeval-1918-richard-peter", ark="7D96-H9N2"),
    row("death-1932-william-herman", DTVL, "Death registration of William Herman Booyzen, Johannesburg, 1932",
        "Entry 4009, registered 30 July 1932; FamilySearch film 007731503, image 01056",
        "Aged 47, born in the Cape Province, married, “Ex Miner (told) Underground”; died 29 July 1932 in the "
        "Johannesburg Hospital. Informant an officer of the hospital.",
        page="sterfgeval-1932-william-herman", ark="736J-96W2"),
    row("death-1940-barry", DTVL, "Death registration of Catherine Mary Sophia Booyzen, born Barry, 1940",
        "Act 17 of 1923, district Johannesburg, entry 5970",
        "A widow of 82 who died at 1 Fifteenth Avenue, Mayfair; occupation home duties; “Military Pensioner”; to be "
        "buried at Brixton.", page="kathleen-barry-death-1940"),
    row("death-1944-anna", DTVL, "Death registration of Anna Johanna Maria Booyzen, 1944",
        "Johannesburg, entry 2045",
        "Aged 37, died at Rheeders Street, Forest Hill; the surname typed Booysen. Intended burial West Park.",
        page="anna-death-form-1944"),
    row("death-1946-gertrude", DTVL, "Death registration of Gertrude Elizabeth Booyzen, 1946",
        "Entry 4256, registered 16 May 1946",
        "An infant of four days, born prematurely; died 15 May 1946 at the Queen Victoria Hospital.",
        page="gertrude-1-death-1946"),
    row("death-1947-gertrude", DTVL, "Death registration of Gertrude Booyzen, 1947",
        "Entry 3920, registered 13 May 1947",
        "An infant of six hours, born prematurely; died 11 May 1947 and buried at Primrose Cemetery, Germiston.",
        page="gertrude-2-death-1947"),
    row("death-1947-george", DTVL, "Death registration of George Downing Mountjoy Booyzen, 1947",
        "Johannesburg, entry 10,899; registered 12 December 1947",
        "A railways clerk who died on 11 December 1947 at Forest Hill; coronary thrombosis and chronic myocarditis.",
        page="george-death-registration-1947"),
    row("death-1961-margarietha", DTVL, "Death registration of Margarietha Barry, Germiston, 1961",
        "District Germiston, entry 180/61",
        "Aged 81, born 16 March 1880 at Barkly East; died 1 April 1961 in the General Hospital, Germiston; drawing an "
        "old age allowance.", page="margarietha-death-form-1961"),
    # ------------------------------------------------------------ marriage registers
    row("marriage-1879-booysen-barry", MARR, "Marriage of Willem Hermanus Booysen and Catharine Mary Barry, 1879",
        "Duplicaat Origineel Register, Barkly, entry 15, 22 December 1879",
        "Married after banns in the Nederduits Gereformeerde Kerk at Barkly. He is entered as a farmer of Lady Grey. "
        "The spelling of the groom's signature is not certain.", page="marriage-1879-booysen-barry"),
    row("marriage-1892-zeerust", MARR, "Marriage of Hendrik Stefanus Booijsen and Charlotta Elizabeth Roos, 1892",
        "Huwelijks-Bevestiging te Zeerust, district Marico, entry 13; FamilySearch film 007747932, image 01608",
        "On 14 April 1892: he 63, a widower of Brakfontein; she 51, a widow born Dormehl, of Driefontein. Both born at "
        "Graaff-Reinet. He signs H. S. Booysen.",
        page="huwelijk-1892-zeerust", entry="detail-1892-entry-13", ark="QPH1-9CX8"),
    row("marriage-1901-caerlaverock", MARR, "Marriage of Petrus Jacobus Pretorius and Magrita Barry, 1901",
        "Book 4584, entry 5, 8 July 1901",
        "Married in the house of D. Schoeman at Caerlaverock, Barkly East, by a minister of the Gereformeerde Kerk. "
        "Witnesses J. J. Parsons and D. W. Schoeman.", page="marriage-1901-caerlaverock"),
    row("marriage-1905-mosselbaai", MARR, "Marriage of Stefanus Francois Booyzen and Beatrix Boshoff, Mosselbaai, 1905",
        "Duplicaat Origineel Register, Mosselbaai, entry 1318, 5 September 1905",
        "He 30, a bachelor and mason living at Pretoria; she 16, of Mosselbaai, with her parents' consent. No parents "
        "or birthplaces are asked for.",
        page="huwelijk-1905-mosselbaai", entry="detail-1905-woonplaats-pretoria", ark="6ZH5-CQZW"),
    row("marriage-1905-pretoria", MARR, "Marriage of David Schalk Booyzen and Johanna Elena Lowies, Pretoria, 1905",
        "Duplicate Original Register, Pretoria, entry 105 (RM 524), 27 November 1905",
        "He 56, a widower born at Cradock; she 51, a widow born Stols. The remarks cite the Master's remarriage "
        "certificates 4795 and 7081.",
        page="huwelijk-1905-pretoria", entry="detail-1905-entry-105", ark="QGR1-Q7WY"),
    row("marriage-1908-indwe", MARR, "Marriage of William Hermanus Booyzen and Susanna Adriana Roodt, Indwe, 1908",
        "Duplicaat Origineel Register, Indwe, district Wodehouse, certificate 13, reference 3857, 21 September 1908",
        "He 22, a mine worker; she 16, with her parents' consent; both of Dugmore Mijn.",
        page="marriage-1908-indwe", entry="detail-1908-mijnwerker", ark="6ZHR-PCSV"),
    row("marriage-1924-vereeniging", MARR, "Marriage of George Booyzen and Anna Pretorius, Vereeniging, 1924",
        "Vereeniging, district Heidelberg, No. 15/24",
        "He 24, a tree nurseryman; she 18, with her parents' consent; both living at Evaton.",
        page="marriage-1924-vereeniging"),
    # ------------------------------------------------------------ church registers
    row("marriage-1817-graaff-reinet", CHURCH, "Marriage of James Montjoy and Anna Catharina Slier, Graaff-Reinet, 1817",
        "Graaff-Reinet marriage register, folios 60–61, 9 March 1817",
        "“James Montjoy — Met · Anna Catharina Slier, weduwe van Harmanus Pieterze[n]”. Against his name, where others "
        "have a place of origin, there is a ruled dash.",
        page="marriage-register-1817-graaff-reinet", entry="detail-1817-montjoy-entry"),
    row("baptism-1824-olivier", CHURCH, "Baptism of Anna Johanna Olivier, Cradock, 1824",
        "Cradock baptism register, 1824; baptised 4 October 1824",
        "Anna Johanna Olivier, born 10 September 1824, daughter of Ockert Johannes Stephanus Olivier and Anna "
        "Catharina Botha.", page="doopregister-1824-cradock", ark="6KRN-K37Y"),
    row("marriage-1850-potchefstroom", CHURCH, "Marriage of Hendrik Stephanus Booijzen and Anna Johanna Olivier, 1850",
        "Potchefstroom marriage register, Netherdutch Reformed Church (Pretoria Archive), entry 206",
        "He 23 and she 25, married on 3 July 1850.",
        page="huwelijksregister-1850-potchefstroom", entry="detail-1850-entry-206", ark="Q29M-ZJPM"),
    row("baptism-1851-willem-hermanus", CHURCH, "Baptism of Willem Hermanus Booyzen, 1851",
        "Graaff-Reinet register, entry 2809 (the opening shows entries 2808–2815)",
        "Born 4 May 1851, baptised 31 October 1851; father Petrus Jacobus Booyzen, mother Johanna Catharina Mountjoy.",
        page="baptism-register-1851", entry="detail-1851-baptism-entry"),
    row("baptism-1853-burgersdorp", CHURCH, "Two baptisms at Burgersdorp, 23 October 1853",
        "Burgersdorp, Het Jaar 1853, entries 2186 and 2187",
        "A son of John Barry and Margareth Kolbe, and two entries above, a son of George Frederick Enslin and Mary "
        "Elizabeth Kolbe.", page="doopregister-1853-burgersdorp", entry="detail-1853-two-sisters", ark="6FWQ-6YHH"),
    row("baptism-1870-gert-jacobus", CHURCH, "Baptism of Gert Jacobus Booyzen, 1870",
        "Register opening, pages 1296–1297; low on the right-hand page",
        "Born 19 January 1870, baptised 19 June 1870; parents Petrus Jacobus Booyzen and Johanna Margaritha Pretorius.",
        page="doopregister-1870-gert-jacobus", entry="detail-1870-second-wife"),
    row("baptism-1889-barry-godparents", CHURCH, "Baptism of Johanna Catharina Booijsen, Barkly East, 1889",
        "Doop Register, Barkly Oost, entry 40, 15 September 1889",
        "Born 20 June 1889 to Willem Hermanus Booijsen and Catharina Maria Sophia Barry; witnesses John Barry and "
        "Margaret Wilhelmina Elizabeth Kolby.", page="doopregister-1889-barkly", entry="detail-1889-godparents"),
    row("baptism-1889-mountjoy", CHURCH, "Baptism of George Mountjoy, Barkly East, 1889",
        "Doop Register, Barkly Oost, 6 October 1889",
        "George, born 21 July 1889 to Hercules Johannes Mountjoy and Maria Sophia van Niekerk.",
        entry="detail-1889-mountjoy"),
    row("baptism-1891-barkly", CHURCH, "Baptism of Catharina Maria Sophia Booysen, Barkly East, 1891",
        "Doop Register, Barkly Oost, pages 262–263, entry 120",
        "Born 22 April 1891, baptised 24 May 1891; parents Willem Hermanus Booysen and Catharina Maria Sophia Barry.",
        page="doopregister-1891-barkly", entry="detail-1891-baptism-entry"),
    row("baptism-1906-anna", CHURCH, "Baptism of Anna Johanna Maria Pretorius, 1906",
        "Gereformeerde Kerk baptism register, entry 29, under 11 November 1906",
        "Born 3 October 1906 to Petrus Jacobus Pretorius and Margaretha Wilhelmina Elizabeth Berry.",
        entry="detail-1906-anna-baptism"),
    row("lidmaten-1907-indwe", CHURCH, "Confirmation class at Indwe, 1907",
        "Lidmaten Register, Gemeente Indwe, page 456; accepted 31 May 1907",
        "Thirty-two young people, number 8 of them “Booijzen, Willem Hermanus”, aged 21.",
        page="lidmaten-1907-indwe", entry="detail-1907-booijzen-21"),
    row("baptism-1908-indwe", CHURCH, "Baptism of Willem Hermanus Booyzen, Indwe, 1908",
        "Doop Register, Gemeente Indwe, page 381, entry 15",
        "Born 31 May 1908, baptised 6 December 1908, to Willem Hermanus Booyzen and Susanna Adriana Roodt; third "
        "godparent Catharina Maria Sophia Barry. Entered “onecht”.",
        page="doopregister-1908-indwe", entry="detail-1908-barry-godmother"),
    row("baptism-1910-indwe", CHURCH, "Baptism of Catharina Willemina Levina Booyzen, Indwe, 1910",
        "Doop Register, Gemeente Indwe, the 1910–1911 book, entry 12",
        "Born 8 February 1909, baptised 22 September 1910, to Willem Hermanus Booyzen and Catharina Maria Elizabeth "
        "Roodt. Entered “onecht”.", page="doopregister-1910-indwe", entry="detail-1910-second-roodt"),
    # ------------------------------------------------------------ burial registers
    row("burial-1914-grave-2472", BURIAL, "Burial of Anna J. Mary Booyzen, Brixton, 1914",
        "Burial register entry, 23 January 1914; Dutch Reformed section, grave 2472",
        "Aged six months, in a private grave. The 6 stands in the Months column.",
        entry="detail-1914-grave-2472", ark="6N3M-21Y6"),
    row("burial-1916-grave-2951", BURIAL, "Burial of John Barry Booyzen, Brixton, 1916",
        "Burial register entry, 28 December 1916; Dutch Reformed section, grave 2951",
        "A child of two.", entry="detail-1916-grave-2951", ark="6N3H-JL26"),
    row("burial-1918-grave-1119", BURIAL, "Burial of Richard Peter Booyzen, Brixton, 1918",
        "Burial register, 1918, page 58; Dutch Reformed section, grave 1119",
        "Aged 24, buried on the 27th, one of thirty-nine surnames beginning with B on a page covering three weeks.",
        page="begraafregister-1918-brixton", entry="detail-1918-grave-1119", ark="6NS6-229Q"),
    row("burial-1925-grave-4410", BURIAL, "Burial of George Downing Daschner, Brixton, 1925",
        "Burial register entry, 20 June 1925; Dutch Reformed section, grave 4410",
        "Aged three months and five days.", entry="detail-1925-grave-4410", ark="6N3S-3D2X"),
    row("burial-1940-grave-9760", BURIAL, "Burial of Catherine M. S. Booyzen, New Cemetery, 1940",
        "City of Johannesburg register of persons buried at New Cemetery; FamilySearch film 107663873, image 00020",
        "“Booyzen Catherine M.S.”, 82, buried 6 September 1940, Dutch Reformed section, grave 9760.",
        page="begraafregister-1940-new-cemetery", entry="detail-1940-grave-9760", ark="6NBS-NR1Q"),
    row("burial-1942-west-park-50", BURIAL, "Burial of Joseph Heinrich Daschner, West Park, 1942",
        "West Park burial register, page 136; graves 50 and 51",
        "Aged 58, buried 21 April 1942, Dutch Reformed section: “Buried in 50. Private Folio 69.”",
        entry="detail-1942-grave-50-51", ark="6XQR-BDSG"),
    row("burial-grave-numbers-50-51", BURIAL, "Graves 50 and 51 in the consecutive grave numbers",
        "Consecutive grave-number register, page 2",
        "Braced as one plot: 50, Joseph H. Daschner; 51, Catherine M. S. Daschner.",
        entry="detail-grave-50-and-51", ark="6NRC-B9DK"),
    row("burial-1947-grave-2171", BURIAL, "Burial of George Downing M. Booyzen, West Park, 1947",
        "West Park burial register, page 54; Dutch Reformed section, grave 2171",
        "Aged 46, buried 14 December 1947.",
        page="begraafregister-1947-west-park", entry="detail-1947-grave-2171", ark="661J-JNBM"),
    row("burial-1956-grave-7110", BURIAL, "Burial of Henry James Booyzen, 1956",
        "City of Johannesburg cemetery register, entry 163",
        "Buried 12 December 1956, Dutch Reformed section, grave 7110/1.",
        entry="detail-1956-grave-7110", ark="6N19-R9HH"),
    row("burial-1956-death-and-order", BURIAL, "Henry James Booyzen, 1956: the death and the burial order",
        "City of Johannesburg cemetery register, entry 163, right-hand page",
        "Died 8 December 1956 at the Florence Nightingale Nursing Home, aged 69, usually resident in Mayfair; burial "
        "order 5013.", entry="detail-1956-cause-of-death", ark="6N19-R9HH"),
    row("burial-grave-6889", BURIAL, "Grave 6889 in the consecutive grave numbers",
        "Town Council of Johannesburg, consecutive grave numbers; grave 6889, folio 49",
        "“Boysen, William”, and beneath him “Susanna Adriana Booyzen”, 29 August 1968.",
        entry="detail-1968-grave-6889"),
]

# ---------------------------------------------------------------- what the gallery holds and this page does not
PORTRAIT = "a portrait or family photograph"
PLACE = "a building or place"
PRINTED = "a page of a printed book or periodical, not counted as a record page without David's say"
CLOSEUP = "a further close-up of a record already shown"
COPY = "a second copy of a sheet already shown"
MISMATCH = "the picture does not show what its caption says"
DOUBT = "held back in doubt: a much later note stands beside an entry"

LEFT_OUT = {}
for reason, names in (
    (PORTRAIT, """photo-george-isaak-transkei photo-untitled-43 photo-untitled-45 photo-untitled-46
        photo-pretorius-family-c1909 kolbe-couple-misattributed downing-margaret-portrait kolbe-george-portrait
        kolbe-george-painted-portrait"""),
    (PLACE, "st-annes-soho st-leonards-shoreditch kolbe-wrong-building"),
    (PRINTED, """evangelical-magazine-1833-p410-kolbe-journal evangelical-magazine-1833-p411-kolbe-journal
        evangelical-magazine-1833-p412-kolbe-journal basutoland-records-p436-cronje-deposition
        moodie-1888-p93-kolbe-report hofstede-1876-p232-commandant-kolbe hofstede-1876-p160-jan-colbe"""),
    (MISMATCH, """kolbe-burial-detail kolbe-burial-heading kolbe-will-4 detail-1908-indwe-entry-13
        detail-1915-john-barry-1904 detail-1915-kolbe-parents detail-1915-nothing-at-all"""),
    (COPY, """kolbe-death-notice-1844 death-notice-1915-john-barry kolbe-barry-death-notice-1912
        huwelijk-1908-indwe"""),
    (DOUBT, "begraafregister-1959-roodepoort"),
    (CLOSEUP, """detail-1840-children detail-1840-death-1827 detail-1840-first-husband
        detail-1840-married-pietersen detail-1840-parents-not-known detail-1840-saddler detail-1843-age-89
        detail-1843-both-dead detail-1851-father-booyzen detail-1851-pieterzen-control detail-1863-children
        detail-1863-parents detail-1863-signature detail-1876-eight-children detail-1876-niets-nagelaten
        detail-1876-parents-named detail-1879-groom-signature detail-1884-children detail-1884-mother-not-known
        detail-1884-moveables detail-1891-anna-brakfontein detail-1891-anna-children
        detail-1891-anna-name-parents detail-1891-nicolaas-brakfontein detail-1891-nicolaas-parents
        detail-1891-the-maiden-name detail-1892-signatures detail-1900-compensation-claim detail-1900-lady-grey
        detail-1900-marais-parents detail-1900-seven-children detail-1901-witnesses detail-1902-name-father
        detail-1902-six-children detail-1902-three-husbands detail-1902-wagon-and-will detail-1903-carpenter
        detail-1903-irishman detail-1903-richard-son detail-1905-certificate-4795 detail-1905-clerk-booysen
        detail-1905-goedehoop detail-1905-lunatic-asylum detail-1905-signature-booyzen detail-1907-confirmation-class
        detail-1908-elizabetha-van-der-merwe detail-1908-zeerust detail-1912-dutch detail-1912-father-unknown
        detail-1915-eight-children detail-1915-kolbe-died-1912 detail-1915-nine-children
        detail-1918-influenza-pneumonia detail-1930-married-and-died detail-1932-ex-miner detail-1935-parents
        detail-1935-two-families detail-1937-kumm-not-reported detail-1937-parents-deceased
        detail-1938-died-intestate detail-1940-address-burial detail-1940-messelaar
        detail-1940-military-pensioner detail-1940-ouers-oorlede detail-1942-born-booyzen
        detail-1942-daschner-parents detail-1942-eleven-children detail-1943-coetzee-parents
        detail-1944-parents-named detail-1944-six-children detail-1947-children detail-1947-death-date
        detail-1947-occupation detail-1947-spouses"""),
):
    for n in names.split():
        assert n not in LEFT_OUT, n
        LEFT_OUT[n] = reason


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def held_links():
    """record id -> the address the archive's own data holds for it."""
    links = {}
    for name, key, field in (("records.json", "records", "url"), ("register.json", None, "u")):
        data = load(name)
        if isinstance(data, list):
            rows = data
        else:
            rows = data[key] if key else max((v for v in data.values() if isinstance(v, list)), key=len)
        for r in rows:
            url = str(r.get(field) or "")
            if url.startswith("https://") and "/ark:/61903/1:1:" in url:
                links.setdefault(url.split("/1:1:")[1].split("?")[0], url)
    return links


def build():
    """(rows, problems, gallery pictures not yet sorted)."""
    problems = []
    gallery = {}
    for item in load("gallery.json")["items"]:
        gallery[os.path.splitext(os.path.basename(item["src"]))[0]] = item["src"]
    links, used, ids, rows = held_links(), set(), set(), []
    for r in ROWS:
        if r["id"] in ids:
            problems.append("%s: listed twice" % r["id"])
        ids.add(r["id"])
        paths = {}
        for field in ("entry", "page"):
            name = r[field]
            paths[field] = ""
            if not name:
                continue
            if name in LEFT_OUT:
                problems.append("%s: %s is both shown and left out" % (r["id"], name))
            if name in used:
                problems.append("%s: %s is shown twice" % (r["id"], name))
            used.add(name)
            if name not in gallery:
                problems.append("%s: %s is no longer a published picture (gallery.json)" % (r["id"], name))
                continue
            paths[field] = gallery[name]
        rows.append({"id": r["id"], "entry": paths["entry"], "page": paths["page"], "title": r["title"],
                     "film": r["film"], "where": r["where"], "view": links.get(r["ark"], ""), "says": r["says"],
                     "slugs": [], "captured": "", "note": ""})
    waiting = sorted(set(gallery) - used - set(LEFT_OUT))
    return rows, problems, waiting


def people():
    """Published people who are not living: the only ones a row may be attached to."""
    dossiers = load("dossiers.json")["people"]
    marked = load("living.json")
    living = {r["slug"] for r in marked["living"]}
    living |= {h if isinstance(h, str) else h.get("slug") for h in marked.get("heldOut", [])}
    return [{"slug": p["slug"], "name": p["n"]} for p in dossiers.values()
            if p["slug"] not in living and str(p.get("b")) != "living" and str(p.get("d")) != "living"]


def render(data):
    return json.dumps(data, ensure_ascii=False, indent=1) + "\n"


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    rows, problems, waiting = build()
    write(PEOPLE_OUT, render(people()))
    reasons = {}
    for why in LEFT_OUT.values():
        reasons[why] = reasons.get(why, 0) + 1
    shown = sum(1 for r in rows for k in ("entry", "page") if r[k])
    print("snapshot rows: %d finds from %d pictures; %d pictures left out; %d not yet sorted"
          % (len(rows), shown, len(LEFT_OUT), len(waiting)))
    for why, n in sorted(reasons.items(), key=lambda x: -x[1]):
        print("  %3d  %s" % (n, why))
    for name in waiting:
        print("  not yet sorted (not shown): %s" % name)
    for p in problems:
        print("  FAIL", p)
    if problems:
        return 1
    text = render(rows)
    if a.check:
        have = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else None
        if have != text:
            print("  FAIL sources/snapshots.records.json is %s: run python3 tools/snapshot_rows.py and commit it"
                  % ("missing" if have is None else "stale"))
            return 1
        return 0
    write(OUT, text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

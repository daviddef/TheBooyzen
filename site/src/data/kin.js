/* Who belongs to whom, and on whose word.
 *
 * Every household below is a claim with a source. The `via` on a household is
 * how the marriage is known; the `via` on a child is how THAT child's place in
 * it is known. They differ often, which is the point of recording them apart.
 *
 *   line  the archive's own direct line, argued on /direct-line/
 *   doc   stated in a record this archive has read
 *   inf   inferred from a record — the record does not say it
 *   tree  from the family tree, unverified
 *
 * A child's `via` is how its place under BOTH parents is known. Where the father is
 * stated and the mother is not, the child also carries `mum`: how the MOTHER's link
 * is known (almost always "inf"). A person is listed as a child in ONE household.
 *
 * Names must match site/src/data/people.js exactly. Where a name is carried by
 * more than one person, add "|token" and the token must appear in that person's
 * birth or death string: "Petrus Jacobus Booysen|1788".
 */
export const families = [
  { h: "Gerthardus Lodewikus Booysen", w: "Magdelena Elisabeth de Beer", via: "doc",
    why: "Named together in line 3 of their son's 1876 Sterfkennis — the oldest document this archive has read.",
    src: ["The 1876 Sterfkennis", "/documents/#sterfkennis-1876"],
    kids: [{ n: "Petrus Jacobus Booysen|1788", via: "line" }] },

  { h: "David Schalk Booijsen", w: "Adriana Christina Viljoen", via: "doc",
    why: "Named together on their daughter's baptism of 13 September 1835. The daughter is ANNA MARIA, called after his own mother — the naming ran up the female line in this generation as it did in the Oliviers'.",
    src: ["The 1806 baptism", "/documents/#anna-maria-1806"],
    kids: [{ n: "Anna Maria Booijsen of 1835", via: "doc" }] },

  { h: "Petrus Jacobus Booysen|1788", w: "Anna Maria van der Merwe", via: "doc",
    why: "Married 1805 at Graaff-Reinet. NO LONGER TREE-SOURCED: a Dutch Reformed baptism of 4 January 1807 names her as the mother of DAVID SCHALK BOOIJZEN, born 12 December 1806, who is first of the eight on the 1876 Sterfkennis. She died before March 1825 and he died a widower in 1876, so at least one later marriage is missing from this row — and the 1908 notice supplies it.",
    warn: "The 1876 notice lists eight children and names no mother for any of them. Only David Schalk's baptism names her. The others listed here are drawn under this marriage by inference, and their link to her is marked inferred; the 1812 man's is the one the direct line turns on, and it is not proved. Hendrik Stefanus, the seventh on that notice, is drawn under the second marriage: his own death notice names that mother, and this one died before he was born.",
    src: ["The 1876 Sterfkennis", "/documents/#sterfkennis-1876"],
    kids: [
      { n: "David Schalk Booijsen", via: "doc" },
      { n: "Magdalena Johanna Booijsen", via: "doc", mum: "inf" },
      { n: "Petrus Jacobus Booysen of 1812", via: "line", mum: "inf" },
      { n: "Anna Eliezabet Booijsen", via: "doc", mum: "inf" },
      { n: "Jan Gerthardus Lodewikus Booijsen", via: "doc", mum: "inf" },
      { n: "Eliezabet Cornelia Booijsen", via: "doc", mum: "inf" },
      { n: "Anna Maria Booijsen", via: "doc", mum: "inf" }] },

  { h: "Petrus Jacobus Booysen|1788", w: "Elizabetha van der Merwe", via: "doc",
    why: "A second marriage, and a second van der Merwe. Named as the mother on their son Hendrik Stephanus's 1908 death notice — his age puts his birth about June 1828, three years after the first wife died. It resolves the contradiction this archive had marked Serious, and it means the eight children on the 1876 Sterfkennis cannot all belong to one mother.",
    src: ["The 1908 death notice", "/documents/#hendrik-1908"],
    kids: [{ n: "Hendrik Stefanus Booijsen", via: "doc" }] },

  { h: "Jacob Dormehl", w: null, via: "doc",
    why: "Named as her father on her 1902 death notice. Her mother is entered UNKNOWN by a husband of ten years.",
    src: ["Her 1902 death notice", "/documents/#charlotta-1902"],
    kids: [{ n: "Charlotta Elizabetha Dormehl", via: "doc" }] },

  { h: "Jacob van Staden", w: "Charlotta Elizabetha Dormehl", via: "doc",
    why: "Her first marriage, named on her 1902 death notice with the date of his death entered unknown. Two sons, both of age by 1902, braced apart on the form from the four Roos children below them.",
    src: ["Her 1902 death notice", "/documents/#charlotta-1902"],
    kids: [
      { n: "Jacob Alewyn van Staden", via: "doc" },
      { n: "Coenrad Sybert van Staden", via: "doc" }] },

  { h: "Matthys Roos", w: "Charlotta Elizabetha Dormehl", via: "doc",
    why: "Her second marriage, and the reason the Zeerust register of 1892 writes her in as Charlotta Elizabeth ROOS, geboren Dormehl. Four children, all of age by 1902.",
    src: ["Her 1902 death notice", "/documents/#charlotta-1902"],
    kids: [
      { n: "Gert Johannes Roos", via: "doc" },
      { n: "Matthys Johannes Roos", via: "doc" },
      { n: "Johannes Sybert Roos", via: "doc" },
      { n: "Anna Francisa Roos", via: "doc" }] },

  { h: "Gert Johannes Laubeschagne", w: "Anna Francisa Roos", via: "doc",
    why: "Married in community of property — the only marriage of the six step-children that the 1902 notice records.",
    src: ["Her 1902 death notice", "/documents/#charlotta-1902"], kids: [] },

  { h: "Hendrik Stefanus Booijsen", w: "Charlotta Elizabetha Dormehl", via: "doc",
    why: "His second marriage: entry 13 at ZEERUST in the district of Marico, 14 April 1892. He was 63 and a widower of Brakfontein, Rustenburg; she was 51 and a widow of Driefontein, Marico, and both were born at Graaff-Reinet. They made mutual wills, and she died before him.",
    warn: "NO CHILDREN BY HIM. This archive drew his four children here for a month because it could name this marriage and not the other. She was fifty-one at the wedding; and her own 1902 death notice lists SIX children — two van Stadens and four Rooses — and not one Booysen.",
    src: ["The 1892 marriage register", "/documents/#huwelijk-1892"],
    kids: [] },

  { h: "Hendrik Stefanus Booijsen", w: "Anna Catharina Johanna Olivier", via: "doc",
    why: "Married at POTCHEFSTROOM on 3 JULY 1850, entry 206 — he 23 and she 25. His first marriage, and the one that produced every child. She died on 9 May 1891 at BRAKFONTEIN, district Rustenburg — the family farm — still married, aged 67 years 8 months and 1 day, and her own Sterfkennis 6332 lists SEVEN children, all of age. Her husband remarried at Zeerust eleven months later. The four on his 1908 notice are the four of these seven who were still alive in 1908.",
    warn: "This archive filed her for a week as a stranger called Anna Johanna Booijzen BORN ALBERTS who died at BOEKFONTEIN. Both readings were wrong, and together they kept a documented wife and two documented children off this family.",
    src: ["The 1891 notices", "/documents/#brakfontein-1891"],
    kids: [
      { n: "Petrus Jacobus Booysen of Rustenburg", via: "doc" },
      { n: "Ockert Johannes Stephanus Booysen", via: "doc" },
      { n: "Anna Johanna Maria Booijsen", via: "doc" },
      { n: "Elesabettha Maria Cornelya Booijsen", via: "doc" },
      { n: "Aletta Catharina Johanna Venter", via: "doc" },
      { n: "Magdalena Johanna Booijsen of Brakfontein", via: "doc" },
      { n: "Hendrik Stefanus Nicolaas Booijsen", via: "doc" }] },

  { h: "Ockert Johannes Stephanus Booysen", w: "Elisabetta Johanna Sophia Myburgh", via: "doc",
    why: "Named together as the parents on their son's baptism at Rustenburg, 30 January 1882 — an index entry with no image — and again, readably, on the 1935 Sterfkennis of their son Diederik Arnoldus, where both are entered oorlede.",
    src: ["The 1935 Sterfkennis", "/documents/#diederik-1935"],
    kids: [
      { n: "Hendrik Stephanus Nicolaas Booyen", via: "doc" },
      { n: "Diederik Arnoldus Booysen", via: "doc" }] },

  { h: "Diederik Arnoldus Booysen", w: "Elizabeth Anna Bronkhorst", via: "doc",
    why: "Married in community of property. She was a widow Joubert; her two Joubert children are on his 1935 Sterfkennis with a pencil note in the margin marking them as not his.",
    src: ["The 1935 Sterfkennis", "/documents/#diederik-1935"],
    kids: [{ n: "Ockert Johannes Stephanus Booysen of 1927", via: "doc" }] },

  { h: "Petrus Jacobus Booysen of Rustenburg", w: "Anna Catharina Sophia Benadie", via: "doc",
    why: "Named together on two baptisms at Rustenburg, in 1889 and 1894. Both entries are indexed and neither image is available.",
    src: ["The Rustenburg register", "/documents/#rustenburg-register"],
    kids: [
      { n: "Petrus Jacobus Booijsen of 1889", via: "doc" },
      { n: "Ockert Johannes Stefanus Booysen of 1894", via: "doc" }] },

  { h: "David Schalk Booysen", w: "Elizabetha Margaretha Marais", via: "doc",
    why: "Married at LADY GREY near Aliwal North — the same small Cape church where his brother Willem Hermanus married Kathleen Barry in 1879. Her 1900 death notice, filed at Pretoria nearly four years late, names eight children and gives their whole household, which this archive did not have at all.",
    src: ["A zinc building in Market Street", "/documents/#marais-1900"],
    kids: [
      { n: "Petrus Jacobus Booijzen of Pretoria", via: "doc" },
      { n: "Johanna Margaretha Delport", via: "doc" },
      { n: "Magdalena Johanna Vogel", via: "doc" },
      { n: "Rachel Margaretha Williamse", via: "doc" },
      { n: "Anna Susanna Booijzen", via: "doc" },
      { n: "Elizabeth Margarietha Booijzen", via: "doc" },
      { n: "David Schalk Booijzen the younger", via: "doc" }] },

  { h: "Charles Petrus Barend Lowies", w: "Johanna Elena Stols", via: "doc",
    why: "Her first marriage, at Pretoria. He was a HAWKER of GOEDEHOOP — the same address David Schalk Booysen gave when he married her — born in the district of Cradock about October 1848, within four months of David Schalk and in the same district, and dead in the Pretoria Lunatic Asylum on 5 June 1905. TWELVE children, SIX OF THEM STILL MINORS. Estate 7081, which the marriage register cites beside David Schalk's 4795.",
    src: ["Estate 7081", "/documents/#estate-7081"],
    kids: [
      { n: "Jan Jacobus Lowies", via: "doc" },
      { n: "Johanna Elena Lowies the younger", via: "doc" },
      { n: "Gabriel Jacobus Lowies", via: "doc" },
      { n: "Carl Petrus Barend Lowies", via: "doc" },
      { n: "Willem Jacobus Lowies", via: "doc" },
      { n: "Gideon Daniel Rudolph Lowies", via: "doc" },
      { n: "Elizabetha Maria Lowies", via: "doc" },
      { n: "Matthys Andries Lowies", via: "doc" },
      { n: "Radolph Lodewyk Lowies", via: "doc" },
      { n: "Abel Hermanus Gerhardus Lowies", via: "doc" },
      { n: "Lourens Daniel Albertus Lowies", via: "doc" },
      { n: "Johannes Jacobus Lowies", via: "doc" }] },

  { h: "Jan Lowies", w: "Elisabetha Maria Lubbe", via: "doc",
    why: "Named as his parents on estate 7081, and that is the whole of what this archive holds on them.",
    src: ["Estate 7081", "/documents/#estate-7081"],
    kids: [{ n: "Charles Petrus Barend Lowies", via: "doc" }] },

  { h: "David Schalk Booysen", w: "Johanna Elena Stols", via: "doc",
    why: "His second marriage, at Pretoria on 27 November 1905 — he 56 and a widower of Goede Hoop, she 51 and a widow Lowies of Skinners Court. The register's Remarks column cites his remarriage certificate from the Master, No. 4795, which is the estate number of his FIRST wife's death notice: the two documents cite each other.",
    src: ["The 1905 marriage", "/documents/#pretoria-1905"], kids: [] },

  { h: "Stephanus Francois Marais", w: "Elizabetha Margaretha Marais the elder", via: "doc",
    why: "Named together as her parents on the 1900 death notice — mother and daughter carrying the same two forenames, which is how the name Stephanus Francois gets into a Booijzen household.",
    src: ["A zinc building in Market Street", "/documents/#marais-1900"],
    kids: [{ n: "Elizabetha Margaretha Marais", via: "doc" }] },

  { h: "Ockert Johannes Stephanus Olivier", w: "Anna Catharina Botha", via: "doc",
    why: "MARRIED AT GRAAFF-REINET ON 8 DECEMBER 1816 — the same small Karoo town where Petrus Jacobus Booysen was baptised in 1788 and his son born in 1812. Four children documented, all baptised at Cradock between 1820 and 1826. Named together on two of those baptisms, in 1823 and 1824, and again on their daughter's 1891 Sterfkennis where a bad hand turns the surname into something this archive read as Alberts. HIS THREE NAMES are why a Booysen grandson in the Transvaal was called Ockert Johannes Stephanus, and HER daughter Aletta Catharina is why there is an Aletta Catharina Johanna a generation on.",
    src: ["The Olivier line", "/documents/#olivier-line"],
    kids: [
      { n: "Gert Cornelis Olivier", via: "doc" },
      { n: "Aletta Catharina Olivier", via: "doc" },
      { n: "Anna Catharina Johanna Olivier", via: "doc" },
      { n: "Ockert Johannes Stephanus Olivier the younger", via: "doc" }] },

  { h: "Petrus Jacobus Booysen of 1812", w: "Johanna Catharina Mountjoy", via: "doc",
    why: "Married at Cradock 4 November 1838. He signed her death notice in 1863; it names her parents and their eight surviving children.",
    src: ["The 1863 death notice", "/documents/"],
    kids: [
      { n: "Jacobus Nicholas Booysen", via: "doc" },
      { n: "Johanna Catharina Booysen", via: "doc" },
      { n: "Petrus Jacobus Booysen of 1839", via: "doc" },
      { n: "Anna Catharina Booysen", via: "doc" },
      { n: "David Schalk Booysen|1848", via: "doc" },
      { n: "Willem Hermanus “William Henry” Booyzen", via: "line" },
      { n: "Magdalena Johanna Francina Booysen", via: "doc" },
      { n: "Jan Gerhardus Lodewicus Booysen", via: "doc" },
      { n: "Jacoba Catharina Booysen", via: "doc" }] },

  { h: "Petrus Jacobus Booysen of 1812", w: "Johanna Margaritha Pretorius", via: "doc",
    why: "The second marriage, unnamed on his own 1884 death notice and finally named by a christening: the 1870 Doop Register enters the parents as “Petrus Jacobus Booyzen en Johanna Margaritha Pretorius”.",
    src: ["The second wife, named at last", "/documents/"],
    kids: [
      { n: "Gerrit Jacobus Booÿsen", via: "doc" },
      { n: "Stephanus Francois Booyzen", via: "inf" }] },

  { h: "Jan Gerthardus Lodewikus Booijsen", w: null, via: "doc",
    why: "Named as her father on her 1920 Sterfkennis at Vaalbank — the same farm in the district of Lichtenburg where he had died thirty-five years earlier.",
    src: ["The 1885 estate, corrected", "/documents/#o2899"],
    kids: [{ n: "Magdalena Susanna Maria van den Berg", via: "doc" }] },

  { h: "Gerrit Jacobus Booÿsen", w: "Isabella Frederika Coetsee", via: "doc",
    why: "Married at Middelburg, 23 March 1896.",
    kids: [
      { n: "Isabella Fredrika du Plessis", via: "doc" },
      { n: "Petrus Jacobus Booyzen|1904", via: "doc" },
      { n: "Gerhardus Jacobus Booyzen", via: "doc" }] },

  { h: "Pieter Coetzee", w: "Isabella Fredrika Coetzee", via: "doc",
    why: "Named together in line 3 of their daughter's 1943 death notice, both already dead.",
    src: ["The 1943 notice", "/documents/#coetzee-1943"],
    kids: [{ n: "Isabella Frederika Coetsee", via: "doc" }] },

  { h: "Willem Hermanus “William Henry” Booyzen", w: "Catherine Maria Sophia “Kathleen” Barry", via: "doc",
    why: "Married 22 December 1879 — the marriage register that carries the disputed signature.",
    src: ["The name", "/name/"],
    kids: [
      { n: "John Barry Booyzen", via: "doc" },
      { n: "Willem Hermanus Booyzen of Indwe", via: "inf" },
      { n: "David Kolbe Booyzen", via: "tree" },
      { n: "Henry James Booyzen", via: "tree" },
      { n: "Gertruida Alexandra Booyzen", via: "tree" },
      { n: "Johanna Catharina Booyzen|1889", via: "doc" },
      { n: "Catharina Maria Sophia Booysen", via: "doc" },
      { n: "Richard Peter Booyzen", via: "inf" },
      { n: "George Downing Mountjoy Booyzen", via: "line" }] },

  { h: "Willem Hermanus Booyzen of Indwe", w: "Susanna Adriana Roodt", via: "doc",
    why: "Married at Indwe on 21 September 1908, certificate 13 — he 22 and a mijnwerker, she 16 and her parents consenting, both living at Dugmore Mijn.",
    src: ["Indwe, 1907–1910", "/documents/#indwe-1907"],
    kids: [{ n: "Willem Hermanus Booyzen of Dugmore", via: "doc" }] },

  { h: "Willem Hermanus Booyzen of Indwe", w: "Catharina Maria Elizabeth Roodt", via: "doc",
    why: "Not a marriage. She is named as the mother on the Indwe baptism of 22 September 1910, and the entry is marked onecht. She was confirmed in the same class as him and as Susanna Adriana Roodt on 31 May 1907.",
    src: ["Indwe, 1907–1910", "/documents/#indwe-1907"],
    kids: [{ n: "Catharina Willemina Levina Booyzen", via: "doc" }] },

  { h: "George Downing Mountjoy Booyzen", w: "Anna Johanna Maria Pretorius", via: "doc",
    why: "Married at Vereeniging, 30 December 1924 — a tree nurseryman and a girl of eighteen who were first cousins once removed.",
    src: ["The cousin marriage", "/cousins/"],
    kids: [
      { n: "Willem Hermanus “Willy” Booyzen", via: "doc" },
      { n: "Margaretha Wilhelmina Elizabeth “Maggie” Booyzen", via: "doc" },
      { n: "Catherine Mary Sophia Booyzen", via: "line" },
      { n: "Anna Johanna Maria Booyzen (Vermaak)", via: "doc" },
      { n: "Georgina Jeanette Booyzen (Boshoff)", via: "doc" },
      { n: "Petrus Jacobus “Piet” Booyzen", via: "doc" }] },

  { h: "George Downing Mountjoy Booyzen", w: "Gertruida Alexandra Kinnear", via: "doc",
    why: "His second marriage, at Johannesburg. His death notice names her as the surviving spouse, born Kinnear, married in community of property, and names Anna Pretorius as the spouse who died before him, on 26 February 1944. So this marriage came after that day; no record of it has been read here, and its date is not known.",
    warn: "Both infants were born after his first wife died, and both death registrations name him as the father. Neither names the mother, and his death notice says there were no children of the last marriage, which is what it would say if both had died before him. That Gertruida was their mother is an inference from the dates, not a reading.",
    src: ["The 1947 death notice", "/documents/#georges-death-notice-1947"],
    kids: [
      { n: "Gertrude Elizabeth Booyzen", via: "doc", mum: "inf" },
      { n: "Gertrude Booyzen", via: "doc", mum: "inf" }] },

  { h: "Nuno Fernando Lerena", w: "Catherine Mary Sophia Booyzen", via: "doc",
    why: "Married 15 January 1949 at St Joseph's, Mayfair — the hinge to the Lerena archive.",
    kids: [{ n: "Cheryl Anne Lerena", via: "tree" }] },

  /* A LIVING PERSON'S HOUSEHOLD carries no `why` and no `src`: those are records, and a
     living person is shown with their relationships and nothing more. */
  { h: "Cheryl Anne Lerena", w: null, via: "tree",
    kids: [{ n: "David Defranceski", via: "tree" }] },

  { h: "Petrus Jacobus Pretorius", w: "Margarietha Wilhelmina Elizabeth Barry", via: "doc",
    why: "Named together as parents in the 1906 Gereformeerde Kerk baptism register, and again on their daughter's 1944 Sterfkennis with their address — 96 James Street, Germiston.",
    src: ["1944, the parents line filled in", "/documents/"],
    kids: [{ n: "Anna Johanna Maria Pretorius", via: "doc" }] },

  { h: "Stephanus Francois Booyzen", w: "Beatrix Magdalena Catharina Boshoff", via: "doc",
    why: "Married at MOSSELBAAI on 5 September 1905, certificate 1318 — he 30 and a jonkman of PRETORIA, she SIXTEEN with her parents consenting. ELEVEN children are named on his 1940 estate, which she signed and on which she could not name his parents; two of them carry her own parents' names entire. TWELVE are cut on their gravestone at Silverton, by their household names — and matching the two lists leaves one over, a child called only BABA who was dead before the estate was written.",
    src: ["The pillar at Silverton", "/documents/#silverton-pillar"],
    kids: [
      { n: "David Schalk Booyzen of 1940", via: "doc" },
      { n: "Susanna Fredrika Aletta Booyzen", via: "doc" },
      { n: "Elizabeth Magrieta Booyzen", via: "doc" },
      { n: "Beatrix Magdalena Catharina Booyzen", via: "doc" },
      { n: "Johanna Catharina Booyzen of 1940", via: "doc" },
      { n: "Ewert Philippus Booyzen", via: "doc" },
      { n: "Stephanus Francois Booyzen the younger", via: "doc" },
      { n: "Willem Hendrik Booyzen", via: "doc" },
      { n: "Petrus Jacobus Booyzen of 1940", via: "doc" },
      { n: "Johan Abraham Frederik Booyzen", via: "doc" },
      { n: "Hendrik Rudolph Philippus Booyzen", via: "doc" },
      { n: "Baba Booyzen", via: "doc" }] },

  { h: "Evert Philip Boshoff", w: "Susanna Frederika Aletta Meyer", via: "doc",
    why: "Named together on their daughter's baptism at Mossel Bay, 16 February 1890. Two of her eleven children are called after them — Ewert Philippus and Susanna Fredrika Aletta.",
    src: ["Two hard ones", "/documents/#two-hard-ones"],
    kids: [{ n: "Beatrix Magdalena Catharina Boshoff", via: "doc" }] },

  { h: "Hermanus Pietersen", w: "Anna Catharina Sleer", via: "doc",
    why: "Her first husband, married 5 April 1807. De Villiers gives his own parents as unknown. This household used to carry the father and the son under one name; the book separates them.",
    src: ["Slier and Pietersen", "/documents/#slier-pietersen"],
    kids: [{ n: "Willem Hermanus Pietersen", via: "doc" },
           { n: "Johan Christiaan Pietersen", via: "doc" }] },

  { h: "James Montjoy", w: "Anna Catharina Sleer", via: "doc",
    why: "Married at Graaff-Reinet, 9 March 1817 — on a page where the clerk recorded everyone else's origin and left his blank.",
    src: ["The 1817 marriage register", "/documents/"],
    kids: [
      { n: "Thomas Jacobus Mountjoy", via: "doc" },
      { n: "Johanna Catharina Mountjoy", via: "line" },
      { n: "Jacoba Catharina Mountjoy", via: "doc" },
      { n: "George Mountjoy|1823", via: "doc" },
      { n: "James Mountjoy|1826", via: "doc" }] },

  { h: "George Mountjoy|1823", w: "Maria Sophia Botha", via: "doc",
    why: "Married at Cradock, 20 August 1848, certificate 735. THIRTEEN children, of whom this archive could name one until the Dutch Reformed baptism registers were read. Seven more are here, and the places track the family across the Cape–Free State border: Graaff-Reinet in 1858, Burgersdorp in 1860, Smithfield in 1862 and 1864.",
    warn: "A Petronella Christina Aletta baptised at SWELLENDAM in 1871 carries both parents' names and is NOT adopted — Swellendam is six hundred miles west of everywhere else this family stood.",
    src: ["The thirteen Mountjoy children", "/documents/#mountjoy-thirteen"],
    kids: [
      { n: "Anna Catharina Mountjoy", via: "doc" },
      { n: "Maria Elizabeth Mountjoy", via: "doc" },
      { n: "Johanna Catharina Mountjoy of Burgersdorp", via: "doc" },
      { n: "George Herkules Johannes Mountjoy", via: "doc" },
      { n: "Elsje Petronella Frederika Mountjoy", via: "doc" },
      { n: "Hercules Johannes Mountjoy", via: "doc" },
      { n: "Jacoba Regina Mountjoy", via: "doc" }] },

  { h: "William Henry Keys", w: "Johanna Catharina Mountjoy of Burgersdorp", via: "doc",
    why: "Eight children baptised at Dordrecht, Barkly East and Barkly West between 1878 and 1898. She is George Mountjoy's daughter, baptised at Burgersdorp on a leap day in 1860 — which is the question this archive has been asking since the Keys index was read.",
    src: ["The thirteen Mountjoy children", "/documents/#mountjoy-thirteen"],
    kids: [
      { n: "Robert Byron Keys", via: "doc" },
      { n: "William Henry Keys the younger", via: "doc" },
      { n: "James Jonathan Keys", via: "doc" },
      { n: "George Keys", via: "doc" },
      { n: "Lancelott Byron Keys", via: "doc" },
      { n: "Cecil Frederik Keys", via: "doc" },
      { n: "Rachel Anna Maria Keys", via: "doc" },
      { n: "Herklaas Edward Johannes Keys", via: "doc" }] },

  { h: "Hercules Johannes Mountjoy", w: "Maria Sophia van Niekerk", via: "doc",
    why: "Married at Dordrecht, 8 October 1888, aged 22 and 20.",
    src: ["Two grandparents at a font", "/documents/"],
    kids: [
      { n: "George Mountjoy of 1889", via: "doc" },
      { n: "Jan Dirk Abraham Francois Mountjoy", via: "inf" },
      { n: "Fritz Johannes Mountjoy", via: "inf" },
      { n: "Carolina Isabella Margaretha Aletta Mountjoy", via: "inf" },
      { n: "Maria Sophia Mountjoy of Dordrecht", via: "inf" },
      { n: "Carolina Isabella Margaretha Aletta Mountjoy the second", via: "inf" },
      { n: "Herklaus Johannes Mountjoy", via: "inf" },
      { n: "Willem Hermanus Mountjoy", via: "inf" }] },

  { h: "Jan Dirk Abram Frans van Niekerk", w: "Carolina Deybella Margrietta Alletta Botha", via: "doc",
    why: "He signed her death notice at Dordrecht on 29 December 1902 as “nablyvende echtgenoot”. It lists eleven children.",
    src: ["The 1902 van Niekerk notice", "/documents/#van-niekerk-1902"],
    kids: [
      { n: "Carolina Deybella Margrietta Alletta van Niekerk", via: "doc" },
      { n: "Cornelius van Niekerk", via: "doc" },
      { n: "Maria Francina Cecilia Olivier", via: "doc" },
      { n: "Jan Dirk Abram Frans van Niekerk the younger", via: "doc" },
      { n: "Maria Sophia van Niekerk", via: "doc" },
      { n: "Hercules Johannes van Niekerk", via: "doc" },
      { n: "Christiaan Jacobus van Niekerk", via: "doc" },
      { n: "Cornelia Elizabeth Gertruida Ross", via: "doc" },
      { n: "Benjamin Jacobus van Niekerk", via: "doc" },
      { n: "Pieter Jacobus van Niekerk", via: "doc" },
      { n: "Philip Rudolph van Niekerk", via: "doc" }] },

  { h: "Philip Rudolph Botha", w: null, via: "doc",
    why: "Named in line 3 of his daughter's 1902 death notice at Dordrecht, with her mother, who carried the same four names as she did.",
    src: ["The 1902 van Niekerk notice", "/documents/#van-niekerk-1902"],
    kids: [{ n: "Carolina Deybella Margrietta Alletta Botha", via: "doc" }] },

  { h: "James Jonathan Mountjoy", w: "Maria Louisa Bertha Kumm", via: "doc",
    why: "Married in community of property at Dordrecht. Their two death notices were written on the same afternoon in February 1938, hers three and a half years late.",
    src: ["Barkly East, 1938", "/documents/#mountjoy-58379"],
    kids: [
      { n: "George Mountjoy of Barkly East", via: "doc" },
      { n: "Maria Sophia Diesel", via: "doc" },
      { n: "Annie Louisa Nepgen", via: "doc" },
      { n: "Ellen Sophia Schmidt", via: "doc" },
      { n: "Charles Mountjoy", via: "doc" },
      { n: "James John Mountjoy the younger", via: "doc" },
      { n: "Emma Jane Mountjoy", via: "doc" },
      { n: "Mathilda Elizabeth Shooter", via: "doc" },
      { n: "Lena Millie Frachet", via: "doc" },
      { n: "Louisa Elizabeth Diesel", via: "doc" }] },

  { h: "Ferdinand Kumm", w: null, via: "tree",
    why: "Entered as her father on the family tree. His own 1903 death notice at Stutterheim is the document an external source mistook for James Jonathan's.",
    kids: [{ n: "Maria Louisa Bertha Kumm", via: "tree" }] },

  { h: null, w: "Louisa Elizabeth Diesel", via: "doc",
    why: "Married out of community of property to Evelyn Wilfred Diesel and dead fourteen years before her father. Her two children took her tenth share between them.",
    src: ["The distribution account", "/documents/#mountjoy-58379"],
    kids: [
      { n: "Gwendoline Diesel", via: "doc" },
      { n: "Aubrey Diesel", via: "doc" }] },

  { h: "Joseph Daschner", w: "Sophia Daschner", via: "doc",
    why: "Both named, and both “Deceased”, in line 3 of their son's 1942 death notice.",
    src: ["The 1942 Daschner notice", "/documents/#daschner-1942"],
    kids: [{ n: "Joseph Heinrich Daschner", via: "doc" }] },

  { h: "Joseph Heinrich Daschner", w: "Catharina Maria Sophia Booysen", via: "doc",
    why: "Married at Indwe — the same village where her father died in 1905. His 1942 notice enters her as “born Booyzen”, with a z.",
    src: ["The 1942 Daschner notice", "/documents/#daschner-1942"],
    kids: [
      { n: "Catherine Mary Sophia Daschner", via: "doc" },
      { n: "Joseph Charles Daschner", via: "doc" },
      { n: "Margaret Wilhelmina Elizabeth Jeanette van Jaarsveld", via: "doc" },
      { n: "William Herman Daschner", via: "doc" },
      { n: "Martha Magdeline van Deventer", via: "doc" },
      { n: "John Frederick Daschner", via: "doc" },
      { n: "Richard Peter Daschner", via: "doc" },
      { n: "Albert Alfred Daschner", via: "doc" },
      { n: "Edith Dorothy Daschner", via: "doc" },
      { n: "Henry James Daschner", via: "doc" },
      { n: "Yvonne Muriel Daschner", via: "doc" }] },

  { h: "John Barry", w: null, via: "tree",
    via_note: "disputed",
    why: "Entered on the family tree as the father. This archive does not accept the profile: it holds a Yorkshire farmer buried at Bilsdale on 3 January 1853 and a man who died at de Bruins Poort in the Cape five days later.",
    warn: "This is the archive's clearest example of two men merged into one profile. The link below him is drawn because the tree draws it, and for no other reason.",
    src: ["Disputed", "/disputed/"],
    kids: [{ n: "John Augustus Barry I", via: "tree" }] },

  { h: "George Frederick Enslin", w: "Mary Elizabeth Kolbe", via: "doc",
    why: "The marriage this archive spent weeks proving was NOT Margaretha's. Their son Augustus Kolbe was baptised at Burgersdorp on 23 October 1853, two entries above Margaretha's son William Fredrik Barry — the two sisters on one page, on one afternoon.",
    src: ["The Barry fonts", "/documents/#barry-fonts"],
    kids: [{ n: "Augustus Kolbe Enslin", via: "doc" }] },

  { h: "John Augustus Barry I", w: "Margaretha Wilhelmina Elizabeth Mary Kolbe", via: "doc",
    why: "Married 23 FEBRUARY 1846 at COLESBERG — entry 735, read at the page on 9 October 2026, where the clerk writes the groom JOHN BERRY and the groom signs JOHN BARRY. Residence STORMBERG SPRUIT; after banns; by Thomas Reid. THE CONSENT COLUMN NAMES HER MOTHER AND NOBODY OF HIS: «de Weduwe Kolbe, moeder», where the entries above and below each name two fathers. THIS FILE SAID “about 1850 at BURGHERSDORP” until 28 September 2026 and drew a son born in 1847 underneath it. The 1850 was the word “probably” on the 1915 death notice, written by the son who had put “Unknown” on his mother's notice three months earlier; the 1846 is in this archive's own people file, and a correspondent supplied the exact date and place from Pama in 1999. His 1903 registration says they had ELEVEN children; his own death notice names EIGHT; HER death notice, estate 1291, names NINE. The ninth is WILLIAM, who appears on nothing else. Two are still missing.",
    src: ["The Barrys", "/barry/"],
    kids: [
      { n: "John Augustus Barry II", via: "doc" },
      { n: "William Barry", via: "doc" },
      { n: "James Henry Barry", via: "doc" },
      { n: "George Augustus Barry", via: "doc" },
      { n: "Hendrik Nicholaas Barry", via: "doc" },
      { n: "Frederick Fortunatus Barry", via: "doc" },
      { n: "Richard Peter Barry", via: "doc" },
      { n: "Margaret Mary Bedford", via: "doc" },
      { n: "Catherine Maria Sophia “Kathleen” Barry", via: "line" },
      { n: "Kathleen Mary Barry", via: "doc" }] },

  { h: "John Augustus Barry II", w: "Alida Jacoba van Ellinckhuizen", via: "inf",
    why: "A household this archive did not have. John Augustus Barry II was a name on his parents' two death notices and nothing else — no wife, no children. Asking the index for every Barry child of a father called JOHN AUGUSTUS, rather than for him, returned NINE, baptised at Burgersdorp and then Dordrecht between 1871 and 1889. The eldest is a third Catherine Mary Sophia; the seventh carries KOLBE into a fourth generation.",
    warn: "FROM THE INDEX — no image has been read, and the mother's surname is spelled five different ways across the entries.",
    src: ["The Barrys", "/barry/"],
    kids: [
      { n: "Catherine Mary Sophia Barry of 1871", via: "inf" },
      { n: "John Augustus Barry III", via: "inf" },
      { n: "Margaret Elizabeth Annie Barry", via: "inf" },
      { n: "Jacobus Ellinckhuizen Barry", via: "inf" },
      { n: "Clarence Barry", via: "inf" },
      { n: "George Alphonso Barry", via: "inf" },
      { n: "Anton Rector Kolbe Barry", via: "inf" },
      { n: "Alida Eduarda Barry", via: "inf" },
      { n: "Miny Barry", via: "inf" }] },

  { h: "Hendrik Nicholaas Barry", w: "Anna Johanna Maria Schoeman", via: "doc",
    why: "The second Barry–Schoeman link, and part of why the 1924 marriage was between cousins. Four of their children are in the baptism registers at Dordrecht, Slang River and Barkly West between 1888 and 1900, and he signed his eldest daughter's death registration in 1912 as “Father present when died”.",
    src: ["Harriet's registration, 1912", "/documents/#harriet-1912"],
    kids: [
      { n: "Margarietha Wilhelmina Elizabeth Barry", via: "doc" },
      { n: "Ruben Jacobus Hosea Barry", via: "inf" },
      { n: "Dorothea Regina Barry of Slang River", via: "inf" },
      { n: "Harriet Louisa Barry", via: "doc" },
      { n: "Ellen Hendrika Barry", via: "inf" }] },

  { h: "Richard Peter Barry", w: "Jeannie Maria Catharina Botha", via: "doc",
    why: "Named together on their son's baptism at Barkly West, 26 April 1898.",
    src: ["The 1903 registration", "/documents/#barry-1903"],
    kids: [{ n: "Richard Pieter Kolbe Barry", via: "doc" }] },

  { h: "George Augustus Kolbe", w: "Margaret Downing", via: "doc",
    why: "Married 1819 — both were sixteen, and the Nautilus passenger roll of 1820 overstates both their ages by four years.",
    src: ["The Kolbes", "/kolbe/"],
    kids: [
      { n: "Margaretha Wilhelmina Elizabeth Mary Kolbe", via: "line" },
      { n: "Mary Elizabeth Kolbe", via: "doc" },
      { n: "John Kolbe", via: "inf" },
      { n: "George Kolbe", via: "inf" },
      { n: "Catharine Sophia Maria Kolbe", via: "inf" },
      { n: "Marian Kolbe", via: "doc" },
      { n: "Julia Kolbe", via: "doc" },
      { n: "Frederik Fortunatus Kolbe", via: "doc" },
      { n: "Johan Casimir Kolbe", via: "doc" },
      /* WAS `doc` AND IS NOT. He is in NO document this archive holds: absent
         from his father's 1845 death notice, which names ten children, and from
         his mother's of 1867, which names the survivors. Everything about him
         is compiled, including the forename — the family list spells it
         "Keetor", which is not a name, where a 2012 report gives "Rector",
         which is. Corrected 23 September; people.js had him as `lore` while
         this file claimed a record for him. */
      { n: "Peter Benjamin Kolbe", via: "tree" }] },

  { h: "John Gerson Eliezar Kolbe", w: "Anna Jacoba van der Merwe", via: "doc",
    why: "Married 3 April 1843; he died on the same date twenty-five years later, leaving her with twelve children — eight sons and four daughters, which is his obituary's own count. NONE OF THE TWELVE WAS NAMED IN A DOCUMENT HERE UNTIL 27 SEPTEMBER 2026, when the Free State and Cape Dutch Reformed baptism registers were searched on HER name rather than on his. ELEVEN OF THE TWELVE ARE BELOW, and ten of them are named as this couple's by a baptism register or a civil death registration — not by a tree. THE TENTH CAME LAST AND IS THE FIRST IN ORDER: CATHARINA WILHELMINA, born 1844 in the Cape Colony, whose own 1909 death registration names this father and this mother and states that she had been married to a PIENAAR before the ANDERSON she died as — which is what turned a probable sixth child into the documented eldest. They are drawn in birth order, which is also the order the fonts move: Colesberg in 1846, Fauresmith in 1848 and 1849, then Bloemfontein from 1860, so the register records this household's move to the town without anybody writing it down. ONE IS STILL MISSING and the obituary is the authority for there being twelve. BOTH OF THE LAST TWO CAME OUT OF THE FREE STATE CIVIL DEATH REGISTERS ON ONE AFTERNOON, found by searching that index for their FATHER rather than for themselves — which is how a daughter filed under a married surname this archive had never heard of, and a son whose forenames run two of his brothers' together, were both reached.",
    warn: "Frederik Fortunatus is here on a user tree's word and nothing else. His death registration names no parents — that line of the form is completed only for a deceased under ten — and the register of his baptism has not been found. He is drawn in because two of his children were baptised to a McCabe mother in the same congregation, which is corroboration and not proof.",
    src: ["What Was Searched", "/searched/"],
    kids: [
      { n: "Catharina Wilhelmina Kolbe", via: "doc" },
      { n: "George Augustus Kolbe of 1845", via: "doc" },
      { n: "Williem Johannes Kolbe of Panfontein", via: "doc" },
      { n: "Jan Hendrik Kolbe", via: "doc" },
      { n: "Petrus Jacobus Kolbe of 1852", via: "doc" },
      { n: "Margaretha Elizabeth Kolbe of 1854", via: "doc" },
      { n: "Andries Frederick Kolbe of Leeuwberg", via: "doc" },
      { n: "Anna Susanna Kolbe of 1860", via: "doc" },
      { n: "Johan Hendrik Cassimir Kolbe", via: "doc" },
      { n: "Anna Jacoba Kolbe of 1864", via: "doc" },
      { n: "Frederik Fortunatus Kolbe of Bloemspruit", via: "tree" }] },

  { h: "Johan Gottlieb Kolbe", w: null, via: "doc",
    why: "A tailor of Conduit Street, Mayfair. Four independent documents call him John Gottlob; the family tree calls him Johan Gottlieb, and this archive follows the documents.",
    src: ["The Kolbes", "/kolbe/"],
    kids: [
      { n: "George Augustus Kolbe", via: "doc" },
      { n: "John Gottlob Kolbe", via: "doc" }] },

  { h: "George Augustus Kolbe of Wakkerstroom", w: "Martha Sophia Klopper", via: "doc",
    why: "The Wakkerstroom household, and it was written out in this archive's prose for weeks before any file would draw it. Married about 1885, she seventeen; their eldest was born at Wakkerstroom in 1886. THREE DOCUMENTS NAME THE COUPLE AND NONE OF THEM IS A TREE: Maria Johanna's 1953 estate file gives FATHER George Augustus Kolbe, MOTHER Martha Sophia Klopper; Daniel's death registration carries the words \u201cG A KOLBE'S SON\u201d; and from 9 October 2026 Frederik Fortunatus Downing's own death notice, TAB MHG 40293, names both parents outright. THE MOTHER'S NAME IS WHAT MAKES THIS SAFE. Two men called George Augustus Kolbe are buried in one cemetery at Wakkerstroom, born two years apart, and this archive has already had to withdraw a claim within the hour over exactly that. The other man's wife was Susanna Margaretha; only this one married a Klopper, and all three documents say Klopper.",
    warn: "Three children, not the whole family. These are the three the archive holds documents for. The old man died in 1954 aged 91 having outlived at least two of his sons by thirty-six years, and nothing here claims the household was this size.",
    src: ["What Was Searched", "/searched/"],
    kids: [
      { n: "Maria Johanna Kolbe", via: "doc" },
      { n: "Frederik Fortunatus Downing Kolbe", via: "doc" },
      { n: "Daniel Jakobus Kolbe", via: "doc" }] },

  { h: "Frederik Fortunatus Downing Kolbe", w: "Hester Gertina Susanna Joubert", via: "doc",
    why: "Married at Volksrust, he twenty-one, IN COMMUNITY OF PROPERTY \u2014 which his death notice states and which is why the estate was wound up at all. The one child is named on that notice: \u201cGeorge Augustus Kolbe. Minderjarig, geboren 2 Julie 1914\u201d. Their mutual will of 30 May 1914, in the same file, was signed five weeks before the boy was born and provides for them dying childless.",
    src: ["What Was Searched", "/searched/"],
    kids: [
      { n: "George Augustus Kolbe of 1914", via: "doc" }] },

  { h: "David Schalk van der Merwe", w: "Jacoba Catharina Mountjoy", via: "doc",
    why: "Married at Cradock, 24 March 1838 — eight months before her sister married Petrus Jacobus Booysen in the same town.",
    src: ["The women", "/women/"], kids: [] },

  { h: "Ruben Schoeman", w: "Magdalena Johanna Botha", via: "doc",
    why: "Named together on the 1901 marriage record kept in a rebel's house under martial law.",
    src: ["The documents", "/documents/"], kids: [] },

  { h: "John Paul Downing", w: null, via: "tree",
    why: "Margaret's father ON THE TREE AND IN NO DOCUMENT. Carried as «doc» — a record " +
         "read — until 13 October 2026, when the person was regraded to testimony and this " +
         "relationship was left behind: her 1868 death notice enters her parents as «Both " +
         "dead» and names neither, and the 1819 marriage allegation gives her no father. " +
         "FamilySearch cannot hold him steady either, 1769–1839 in one tree and 1765–1839 " +
         "in another. The matching mother, Mary P King, was never given a record here at all.",
    kids: [{ n: "Margaret Downing", via: "tree" }] },
];

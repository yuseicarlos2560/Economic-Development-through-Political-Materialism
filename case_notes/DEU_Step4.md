# Germany Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** Annual rows are merged into
`data_clean/regime_structural.csv`. DEU is the Federal Republic of Germany (FRG),
including its continuation after 3 October 1990. The German Democratic Republic
(GDR) is not part of the DEU constitutional series. No economic outcome, V-Dem,
Polity, or CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **30 country-years**: 1945, 1948, 1949, 1951,
  1953–1956, 1967–1970, 1972, 1975, 1976, 1983, 1988, 1990, 1992,
  1994, 1998, 2002, 2006, 2008, 2009, 2011–2013, 2015, and 2017.
- `StructuralChange = 1` in **1949, 1953, 1957, 1969, and 1994 only**, for
  **PS-DEU-01 [1949,1949]**, **PS-DEU-02 [1951,1953]**,
  **PS-DEU-03 [1954,1957]**, **PS-DEU-04 [1967,1969]**, and
  **PS-DEU-05 [1992,1994]**, respectively.
- CCP records **one new constitution and 37 amendment years**. Eighteen CCP
  years qualify through national political content and 20 CCP amendment years
  are excluded. Excluded CCP years 1951, 1953, 1954, 1955, and 2002 nevertheless
  have positive annual codes because separate national statutes qualify.
- Reunification extended the existing Basic Law to the acceding Länder. The GDR's
  1949, 1968, and 1974 constitutions and its other constitutional events are not
  DEU events. The FRG's 1990 Unification Treaty qualifies only through its own
  national Bundesrat-composition rule; territorial extension and Bundesrat seat
  arithmetic do not establish a structural dimension.
- The annual rows are stored in `data_clean/regime_structural.csv`.

## Source register

S1 and S2 were screened for every CCP year and non-event. S2 was read with
`read_stata(..., convert_categoricals=False)`. CCP content rows reproduce the
constitutional order at successive events; they do not provide the legal text of
each amendment. The official amendment record and the cited legal instruments
therefore decide content. Elections and alternation are used only as operative
corroboration where specified.

- **S1 — Comparative Constitutions Project, Chronology v6, German Federal
  Republic rows:** local file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  COW-code 260 has 71 rows for 1949–2019 and no rows for 1945–1948.
- **S2 — Comparative Constitutions Project, Content v3:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, Germany event rows;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — Deutscher Bundestag, official amendment content, dates, and text
  comparisons:** [Änderungen des Grundgesetzes seit 1949, WD 3–380/09](https://www.bundestag.de/resource/blob/422928/0c2af6de554124edbda05a08e4fee334/wd-3-380-09-pdf-data.pdf);
  [75 Jahre Grundgesetz — Änderungen seit 1949](https://www.bundestag.de/resource/blob/995980/dc7cf6b9b7a0b10c71f0870582847ed4/75-Jahre-Grundgesetz-Aenderungen-des-Grundgesetzes-seit-1949.pdf).
  The [amendment index](https://www.verfassungen.de/gg-index.htm) was used only
  as a navigation aid to the official record.
- **S4 — Occupation and constituent authority:** [Declaration Regarding the
  Defeat of Germany and Assumption of Supreme Authority, 5 June 1945](https://avalon.law.yale.edu/wwii/ger01.asp),
  a primary-text reproduction of the US Department of State treaty compilation;
  [Library of Congress, Enactments and Approved Papers of the Control Council](https://tile.loc.gov/storage-services/service/ll/llmlp/61035888_Volume-I/61035888_Volume-I.pdf),
  including Control Council Law No. 2 terminating and liquidating Nazi
  organizations; [Frankfurt Documents, authorization for a constituent assembly,
  1 July 1948](https://germanhistorydocs.org/en/occupation-and-the-emergence-of-two-states-1945-1961/authorization-for-convocation-of-a-constituent-assembly-in-the-trizone-july-1-1948);
  [Bundestag, adoption and promulgation of the Basic Law](https://www.bundestag.de/dokumente/textarchiv/1949-05-23-grundgesetz-641776).
- **S5 — Basic Law, first national election, and operative FRG institutions:**
  [official Basic Law](https://www.gesetze-im-internet.de/gg/BJNR000010949.html);
  [Bundestag, first Federal Election Law and 14 August 1949 election](https://www.bundestag.de/dokumente/textarchiv/1949-05-10-bundeswahlgesetz-274506);
  [Bundestag, first parliamentary term and 7 September 1949 sitting](https://www.bundestag.de/dokumente/textarchiv/wahlperioden-01-199526);
  [Bundestag, Adenauer's election on 15 September 1949](https://www.bundestag.de/dokumente/textarchiv/1949-09-15-adenauer-erster-bundeskanzler-1016592);
  [Occupation Statute primary-text reproduction, Federal Register](https://archives.federalregister.gov/issue_slice/1949/12/13/7456-7458.pdf).
- **S6 — Federal Constitutional Court:** [official institutional history](https://www.bundesverfassungsgericht.de/EN/TheFederalConstitutionalCourt/History/history_node.html),
  recording the Court Act's entry into force on 17 April 1951, the start of work,
  first decision on 9 September, the 1971 tenure reform, and later operation;
  [official Federal Constitutional Court Act](https://www.gesetze-im-internet.de/bverfgg/BJNR002430951.html).
- **S7 — National election legislation:** [Bundestag, Wahlgesetze und
  Wahlrechtsregelungen](https://www.bundestag.de/resource/blob/196084/Kapitel_01_01_Wahlgesetze_und_Wahlrechtsregelungen.pdf);
  [Bundestag, official history of the 1953 and 1956 election laws](https://www.bundestag.de/dokumente/textarchiv/2023/kw14-wahlrechtsausschuesse-940198);
  [official Federal Election Act](https://www.gesetze-im-internet.de/bwahlg/BJNR003830956.html).
- **S8 — 1954–1958 party-directed tax finance:** [BVerfG, Judgment of 24 June
  1958, 2 BvF 1/57, primary-text reproduction](https://www.servat.unibe.ch/dfr/bv008051.html).
  The judgment reproduces the 16 December 1954 tax statute, the 1955 income- and
  corporation-tax implementing ordinances, their party-eligibility rules, and
  their actual use through intermediary organizations. See also the official
  [1993 Bundestag expert commission on party finance](https://dserver.bundestag.de/btd/12/044/1204425.pdf).
- **S9 — Parliamentary defense checks:** [Bundestag institutional chronology](https://webarchiv.bundestag.de/archive/2008/1010/geschichte/chronik_btg/index.html);
  [Defense Committee's 1957 investigative report](https://dserver.bundestag.de/btd/03/000/0300005.pdf);
  [Bundestag, first Parliamentary Commissioner for the Armed Forces in 1959](https://www.bundestag.de/dokumente/textarchiv/1959-02-19-grolman-592780);
  [official duties and investigative powers of the Defense Committee](https://www.bundestag.de/ausschuesse/verteidigung/arbeit-aufgaben-de-1096618).
- **S10 — Parties Act and the 1966–1969 finance transition:** [official Parties
  Act](https://www.gesetze-im-internet.de/partg/BJNR007730967.html);
  [BVerfG, Judgment of 19 July 1966](https://www.bundesverfassungsgericht.de/SharedDocs/Entscheidungen/EN/1966/rs19660719_2bvf000165en.html),
  documenting general party subsidies from 1959 and their termination;
  [1993 Bundestag expert commission](https://dserver.bundestag.de/btd/12/044/1204425.pdf),
  documenting the 1967 Parties Act, campaign-cost reimbursement, recurring advance
  payments, and the 1968 judgment.
- **S11 — Emergency constitution and its institutional implementation:**
  [Bundestag, 1968 emergency legislation and 28 June entry into force](https://www.bundestag.de/dokumente/textarchiv/1968-05-30-notstandsgesetze-556672);
  [official Rules of Procedure for the Joint Committee, 2 July 1969](https://www.bundestag.de/parlament/aufgaben/rechtsgrundlagen/geschaeftsordnung-gemeinsamer-ausschuss-867506);
  [Bundestag, Bundesrat consent on 10 July 1969 and the Committee's composition](https://www.bundestag.de/webarchiv/textarchiv/2017/kw45-go-gemeinsamer-ausschuss-531030).
- **S12 — Reunification and FRG continuity:** [official Unification Treaty
  provisions on Basic Law entry into force and accession-related amendments](https://www.gesetze-im-internet.de/gg/anhang_ev.html);
  [official publication of the GDR accession decision](https://www.gesetze-im-internet.de/einigbeitrbesbek/BJNR020570990.html);
  [Bundestag, the Article 23 accession route rather than a new Article 146
  constitution](https://www.bundestag.de/dokumente/textarchiv/deutsche-einheit-202098).
- **S13 — Maastricht parliamentary checks and implementation:** [Bundestag,
  official comparison of Maastricht and Lisbon implementation](https://www.bundestag.de/resource/blob/503572/3e5158bb47bc86a4aa4a03a10e5e1bcb/Gesetze-zum-Vertrag-von-Lissabon.pdf);
  [1993 EUZBBG legislative record](https://dip.bundestag.de/vorgang/gesetz-%C3%BCber-die-zusammenarbeit-von-bundesregierung-und-deutschem-bundestag-in/154529);
  [official EUZBLG](https://www.gesetze-im-internet.de/euzblg/BJNR031300993.html);
  [29 October 1993 federal–Land implementation agreement](https://www.verwaltungsvorschriften-im-internet.de/bsvwvbund_29101993_E05.htm);
  [Bundestag chronology, first appointment of the constitutionally mandated EU
  committee in December 1994](https://webarchiv.bundestag.de/archive/2008/1010/geschichte/chronik_btg/index.html).
- **S14 — 1994 general party finance and later Parties Act amendments:**
  [Bundestag, statutory party-finance history](https://www.bundestag.de/parlament/praesidium/parteienfinanzierung/die_staatliche_parteienfinanzierung/01_grundlagen-249374);
  [1999 official expert implementation review](https://dserver.bundestag.de/btd/14/006/1400637.pdf),
  including annual payments from 1994 and the distinction between the old campaign
  reimbursement and continuing general activity finance;
  [2002 official amending act](https://www.bgbl.de/xaver/bgbl/start.xav?start=%2F%2F*%5B%40attr_id%3D%27bgbl102s2268.pdf%27%5D);
  [2015 coercive-fine and party-status review](https://dserver.bundestag.de/btd/18/107/1810710.pdf);
  [2018 Bundesrat bill and explanatory record](https://www.bundesrat.de/SharedDocs/TO/969/erl/2.pdf?__blob=publicationFile&v=1).
- **S15 — Later electoral and adjudication statutes:** [Bundestag, 2011 Federal
  Election Act amendment](https://www.bundestag.de/webarchiv/textarchiv/2011/35830868_kw39_angenommen_abgelehnt-206350);
  [Bundestag, 2012 pre-election party-recognition and election-review remedies](https://www.bundestag.de/webarchiv/textarchiv/2012/39131399_kw21_de_rechtsschutz_wahlrecht-208640);
  [Bundestag, 2013 replacement seat-allocation procedure](https://www.bundestag.de/resource/blob/194382/Das_neue_Wahlrecht.pdf).
- **S16 — Parliamentary intelligence oversight:** [Bundestag, Article 45d and
  the Parliamentary Oversight Panel](https://www.bundestag.de/webarchiv/Ausschuesse/ausschuesse20/weitere_gremien/parlamentarisches_kontrollgremium/einfuehrung-867432).

## 1. National scope, occupation, and continuity

The formal code requires a new general rule directly governing national political
access or authority. Fiscal equalization, tax revenue, public administration,
transport, military organization without a political check, rights, asylum,
ordinary court organization, subnational devolution, and technical implementation
do not qualify by themselves. Party-finance statutes qualify when they create or
change general rules for national party competition, continuing organizations,
eligibility, or accountability. Annual appropriations and one-off amount changes
without a new general mechanism are screened separately below.

For 1945–1949 the series records the occupation and formation of the western FRG,
not a fictional operation of the Basic Law before 1949. The 1945 Declaration
displaced the German central government and transferred supreme authority; Control
Council Law No. 2 dissolved the Nazi party-state organization. The 1948 Frankfurt
Documents authorized a constituent assembly and a federal constitutional order,
and the Parliamentary Council began work that year. Those are formal political
events, but no elected national FRG legislature or operative FRG checking order
yet existed. Land constitutions and Land elections in 1946–1947 remain subnational.

The 1949 Basic Law, first Federal Election Law, and Occupation Statute are collapsed
into one annual event. Reserved Allied powers are recorded as a limitation on the
new order, not treated as proof that no national political rule changed. The 1955
termination of the occupation regime changed external sovereignty but did not
itself enact a new national rule of selection, representation, or interbranch
authority.

On 3 October 1990 the GDR acceded to the Basic Law's existing territory under old
Article 23. The Article 146 route of adopting a new all-German constitution was not
used. Thus the DEU baseline remains the 1949 FRG order. Unification Treaty Article
4 altered Article 51(2)'s general Bundesrat vote-allocation rule, which is enough
for the formal event. The territorial extension, transitional provisions, deletion
of old Article 23, and population-driven distribution of votes do not establish
independent representation, party–state change, or a new capacity to control rulers.

## 2. Accepted formal-event ledger

For CCP rows, S1+S2 supply the event and S3 plus the cited legal text establishes
content. For non-CCP additions, S1+S2 record the absence of a CCP amendment/new
event and the listed official or primary legal source supplies the act.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-DEU-01 | 1945 | No CCP row/event | Berlin Declaration: no German central government and Allied assumption of all governmental powers; Control Council Law No. 2 terminated Nazi national party organizations | S1, S2, S4 |
| RC-DEU-02 | 1948 | No CCP row/event | Frankfurt Documents authorized a constituent assembly and federal constitutional order; the Parliamentary Council acquired and exercised constituent authority | S1, S2, S4 |
| RC-DEU-03 | 1949 | New | Basic Law: national suffrage, parties, Bundestag/Bundesrat, federal executive, legislative responsibility, emergency constraints and constitutional adjudication; first Federal Election Law supplied national selection rules | S1, S2, S3, S5 |
| RC-DEU-04 | 1951 | Amendment excluded; statute accepted | Federal Constitutional Court Act: general composition, selection, tenure, independence, jurisdiction and binding decision rules for the national constitutional court | S1, S2, S3, S6 |
| RC-DEU-05 | 1953 | Amendment excluded; statute accepted | Second Federal Election Law: separate second vote, nationwide five-percent representation rule, direct/list selection and national-minority exception | S1, S2, S3, S7 |
| RC-DEU-06 | 1954 | Amendment excluded; statute accepted | Tax Reorganization Act extended general deductible contributions to political purposes, including party-directed donations, directly changing national party-finance competition | S1, S2, S3, S8 |
| RC-DEU-07 | 1955 | Amendment excluded; legal instruments accepted | Income- and corporation-tax ordinances created general eligibility and intermediary rules for party-directed tax-supported donations | S1, S2, S3, S8 |
| RC-DEU-08 | 1956 | Amendment | Wehrverfassung: Articles 45a/45b gave the Defense Committee investigative powers and created the parliamentary armed-forces commissioner; Article 65a allocated defense command; permanent Federal Election Act also changed national selection | S1, S2, S3, S7, S9 |
| RC-DEU-09 | 1967 | Non-event | Parties Act: national party definition, legal status, internal democratic organization, public accountability, campaign finance and recurring advance payments | S1, S2, S10 |
| RC-DEU-10 | 1968 | Amendment | Emergency constitution: Joint Committee, state of defense, emergency legislation, executive command and interbranch controls; other judicial/procedural amendments collapse into the year | S1, S2, S3, S11 |
| RC-DEU-11 | 1969 | Amendment | Articles 93/94 constitutionalized individual and municipal constitutional complaints and judicial-procedure authority; budget and legislative rules also changed national institutional authority; Joint Committee rules implemented the emergency legislature | S1, S2, S3, S11 |
| RC-DEU-12 | 1970 | Amendment | Article 38 reduced national voting age to 18 and candidacy age to majority; Federal Constitutional Court Act reform separately imposed twelve-year nonrenewable judicial tenure from 1971 | S1, S2, S3, S6 |
| RC-DEU-13 | 1972 | Amendment | Article 35(2) added national emergency/public-order support powers; Articles 73 and 87 changed federal authority for protection of the constitutional order | S1, S2, S3 |
| RC-DEU-14 | 1975 | Amendment | Article 45c and implementing legislation gave the Petitions Committee independent investigative, information and file-access powers | S1, S2, S3, S9 |
| RC-DEU-15 | 1976 | Amendment | Article 39 changed legislative tenure so a Bundestag continues until the new Bundestag convenes, eliminating a parliament-free interval; related national committee rules collapse into the year | S1, S2, S3, S9 |
| RC-DEU-16 | 1983 | Amendment | Article 21 required public accounting for party assets as well as revenue and expenditure; the accompanying Parties Act/tax reform recast national party finance and competition | S1, S2, S3, S8, S10 |
| RC-DEU-17 | 1988 | Non-event | Fifth Parties Act amendment and related tax laws replaced general party-finance arrangements, including the *Chancenausgleich*, donation incentives and accountability | S1, S2, S8, S10 |
| RC-DEU-18 | 1990 | Amendment | Unification Treaty Article 4 changed Article 51(2), the general allocation of Bundesrat votes; the Basic Law itself continued and extended to the acceding Länder | S1, S2, S3, S12 |
| RC-DEU-19 | 1992 | Amendment | Articles 23, 45, 50 and 52 created binding Bundestag/Bundesrat participation, information and committee authority in EU affairs and changed emergency consent rules | S1, S2, S3, S13 |
| RC-DEU-20 | 1994 | Amendment | Article 93(1)(2a) created national judicial review of federal legislative necessity; Articles 76/77 changed legislative participation; Parties Act replacement created recurring general activity finance | S1, S2, S3, S14 |
| RC-DEU-21 | 1998 | Amendment | Article 39 changed the general national election window while retaining four-year tenure; the separate Article 13 surveillance amendment is not needed for qualification | S1, S2, S3 |
| RC-DEU-22 | 2002 | Amendments excluded; statute accepted | Eighth Parties Act amendment substantively changed national party accounting, finance, sanctions and enforcement; constitutional animal-protection and ordinary judicial-organization amendments are excluded | S1, S2, S3, S14 |
| RC-DEU-23 | 2006 | Amendment | Federalism reform reduced the Bundestag minority needed to initiate abstract constitutional review from one third to one quarter and altered national institutional participation | S1, S2, S3 |
| RC-DEU-24 | 2008 | Amendment | Lisbon amendment added parliamentary subsidiarity standing and expanded national constitutional-review/EU-participation rules; formal year is 2008 although effectiveness was deferred to 2009 | S1, S2, S3, S13 |
| RC-DEU-25 | 2009 | Amendment | Article 45d constitutionalized the Bundestag's standing intelligence-oversight body; fiscal, transport and administrative amendments alone would not qualify | S1, S2, S3, S16 |
| RC-DEU-26 | 2011 | Non-event | Federal Election Act replaced national list-linkage/seat-selection rules; Parties Act introduced durable indexation and a new allocation sequence for general party finance | S1, S2, S14, S15 |
| RC-DEU-27 | 2012 | Amendment | Article 93(1)(4c) and implementing laws created pre-election constitutional review of party-recognition denials and expanded national election-review standing/remedies | S1, S2, S3, S15 |
| RC-DEU-28 | 2013 | Non-event | Twenty-second Federal Election Act amendment replaced list linkage and the national seat-allocation/compensation procedure used for the 2013 Bundestag election | S1, S2, S15 |
| RC-DEU-29 | 2015 | Non-event | Tenth Parties Act amendment added coercive fines and loss-of-party-status sanctions and changed continuing national party-finance/accountability rules | S1, S2, S14 |
| RC-DEU-30 | 2017 | Amendment | Article 21(3)–(4) created exclusion of anti-constitutional parties from state finance and Federal Constitutional Court jurisdiction over that exclusion | S1, S2, S3, S14 |

All other years have `regime_change = 0`. Multiple acts in an accepted year remain
one annual event.

## 3. Complete CCP-event disposition

| CCP year and event | Disposition and legal reason |
|---|---|
| 1949 new, evntid 431 | **Accepted — RC-DEU-03:** replacement national constitutional order |
| 1951 amendment, evntid 2287 | **Excluded:** repeal of transitional Article 143 through criminal-law legislation; no new national political rule. Separate Court Act accepted as RC-DEU-04 |
| 1952 amendment, evntid 2288 | **Excluded:** Article 120a governed equalization-of-burdens administration and finance |
| 1953 amendment, evntid 2289 | **Excluded:** Article 107 merely extended a fiscal transition date. Separate election law accepted as RC-DEU-05 |
| 1954 amendment, evntid 2290 | **Excluded:** Articles 73, 79 and 142a concerned defense-treaty legislative arrangements, without a new national political selection/check. Separate party-donation tax statute accepted as RC-DEU-06 |
| 1955 amendment, evntid 2291 | **Excluded:** Articles 106/107 allocated tax receipts and fiscal equalization. Separate party-finance ordinances accepted as RC-DEU-07 |
| 1956 amendment, evntid 1157 | **Accepted — RC-DEU-08:** parliamentary investigative and defense-oversight authority; separate revenue amendment adds no event |
| 1957 amendment, evntid 2292 | **Excluded:** Article 135a concerned old obligations and transitional liabilities |
| 1959 amendment, evntid 2293 | **Excluded:** nuclear-energy legislative and administrative competence (Articles 74/87c) |
| 1961 amendment, evntid 2294 | **Excluded:** air-traffic administration and routine federal/military court organization |
| 1965 amendment, evntid 2295 | **Excluded:** war-victims welfare and allocation of war-related expenditure |
| 1967 amendment, evntid 2296 | **Excluded:** Article 109 macroeconomic budget constraints; no direct national political access/check. Separate Parties Act accepted as RC-DEU-09 |
| 1968 amendment, evntid 1158 | **Accepted — RC-DEU-10:** emergency legislative/executive authority and interbranch controls |
| 1969 amendment, evntid 2297 | **Accepted — RC-DEU-11:** constitutional adjudication and national legislative/budget authority |
| 1970 amendment, evntid 2298 | **Accepted — RC-DEU-12:** national voting and candidacy age |
| 1971 amendment, evntid 2299 | **Excluded:** public-service remuneration, framework legislation, and animal/plant-protection competence |
| 1972 amendment, evntid 2300 | **Accepted — RC-DEU-13:** national emergency/public-order and constitutional-protection authority |
| 1975 amendment, evntid 2301 | **Accepted — RC-DEU-14:** parliamentary petition investigation/checking powers |
| 1976 amendment, evntid 2302 | **Accepted — RC-DEU-15:** general Bundestag tenure/continuity rule; explosives-law competence alone would not qualify |
| 1983 amendment, evntid 2303 | **Accepted — RC-DEU-16:** national party financial accountability and competition |
| 1990 amendment, evntid 2304 | **Accepted — RC-DEU-18:** general Bundesrat composition/vote rule; accession itself is continuity |
| 1992 amendment, evntid 1575 | **Accepted — RC-DEU-19:** national parliamentary EU participation/checks; air-traffic amendment alone would not qualify |
| 1993 amendment, evntid 433 | **Excluded:** asylum rights and railway privatization/administration; no qualifying national political rule |
| 1994 amendment, evntid 1159 | **Accepted — RC-DEU-20:** new national constitutional-review jurisdiction and legislative participation; postal/administrative provisions not needed |
| 1995 amendment, evntid 1160 | **Excluded:** Article 106 tax-distribution settings |
| 1997 amendment, evntid 1161 | **Excluded:** municipal fiscal guarantees and Article 106 tax distribution; subnational/fiscal content |
| 1998 amendment, evntid 1162 | **Accepted — RC-DEU-21:** national legislative election timing/tenure; Article 13 rights/surveillance provisions alone would not qualify |
| 2000 amendment, evntid 1163 | **Excluded:** extradition and women’s voluntary military service; rights/service rules without a national political-access/authority change |
| 2001 amendment, evntid 1576 | **Excluded:** staffing and organization of tax administration |
| 2002 amendment, evntid 434 | **Excluded:** animal-protection state objective and routine judicial organization. Separate Parties Act amendment accepted as RC-DEU-22 |
| 2006 amendment, evntid 3703 | **Accepted — RC-DEU-23:** minority access to abstract constitutional review and national institutional participation |
| 2008 amendment, evntid 3704 | **Accepted — RC-DEU-24:** national parliamentary EU and constitutional-adjudication authority |
| 2009 amendment, evntid 3705 | **Accepted — RC-DEU-25:** Article 45d intelligence oversight; debt, revenue, rail and administrative amendments alone would not qualify |
| 2010 amendment, evntid 3942 | **Excluded:** Article 91e administrative cooperation in employment services |
| 2012 amendment, evntid 3943 | **Accepted — RC-DEU-27:** national pre-election party-recognition adjudication |
| 2014 amendment, evntid 10007 | **Excluded:** Article 91b education/science cooperation and finance |
| 2017 amendment, evntid 10143 | **Accepted — RC-DEU-30:** party-finance exclusion and national adjudication; the separate fiscal/administrative federalism act alone would not qualify |
| 2019 amendment, evntid 10225 | **Excluded:** Articles 72/105 legislative/tax competences and Articles 104b–125c financial assistance; no direct national political selection or check |

This accounts for all **37 CCP amendment years** and the **1949 new constitution**.
The content file's 1945 inherited-Weimar row is not treated as an FRG formation
event, and no GDR rows or events are imported.

## 4. Other screened formal candidates rejected

| Act/window | Determination |
|---|---|
| 1946–1947 Land constitutions, Land elections and municipal restoration | Subnational political authority only; no national FRG rule yet |
| 1948 Bizone Economic Council and currency/economic legislation | Zonal economic administration, not a general national political order |
| 1949 Occupation Statute; 1955 General Treaty/end of occupation statute | Important constraints and later external sovereignty, collapsed into the 1949 event where relevant; the 1955 change did not itself rewrite national selection or interbranch political rules |
| Annual general party subsidies beginning in 1959 | Operative party–state evidence, but annual appropriations were not a new general statute; not a separate RegimeChange |
| 1952 SRP and 1956 KPD prohibition judgments; 1958, 1966, 1968 and 1992 finance judgments | Judicial operation/reinterpretation used for legal and operative history, not treated as new general formal legislation |
| 1956 recognition of the individual *Staatsbürgerliche Vereinigung* | Individual implementation under the 1955 general ordinance, not another general rule; the year is already positive through RC-DEU-08 |
| 1980 donation-ceiling adjustment; 1999 and 2018 changes to the aggregate financing ceiling | General finance amounts screened, but these one-off amount adjustments did not establish a new access, eligibility, organizational or checking rule |
| 2004 Parties Act reporting modifications | Accounting/technical modifications without a demonstrated new general party-competition or institutional authority rule |
| Routine Federal Election Act amendments on deadlines, district boundaries, statistics and administration | Ordinary electoral administration or technical implementation unless a substantive selection/access rule was identified |
| 1990 special transitional all-German election rules | Transitional implementation collapsed into the 1990 annual event where relevant; not a durable new general electoral order |
| Individual appointments, successions, constructive no-confidence votes and government formation | Operation of existing rules, not a new general rule |
| 1969, 1982, 1998 and later alternations | Corroborate competition under existing institutions; no independent formal event |

## 5. Accepted StructuralChange episodes

### PS-DEU-01 — interval [1949,1949], principal panel year 1949

**Confidence: high.** This detects an operative change from occupation without a
national FRG legislature to a functioning parliamentary and directly representative
order. It does not assert complete sovereignty or democratic completion.

- **Dimension (a), separation/checking — legal anchor:** Basic Law Articles 20,
  38–45, 50–78 and 92–94 distributed legislative, executive and judicial authority,
  including government responsibility and constitutional adjudication (S5).
- **Effective date and operative evidence:** the Bundestag convened on **7 September
  1949** and elected the chancellor on **15 September**. The new institutions
  actually assumed national legislative and executive functions (S5).
- **Dimension (b), independence of representation — legal anchors:** Article 38's
  general, direct, free, equal and secret election and the first Federal Election
  Law's territorial constituencies plus Land lists (S5).
- **Effective date and operative evidence:** voters elected the national Bundestag
  on **14 August 1949**, and those representatives convened in September. This was
  a new direct national representative relationship, not a calculation of seats.

Both dimensions were effective in 1949; the second, operative parliamentary
authority, was complete by September. The Occupation Statute's reserved powers
remain part of the interval's context and prevent any inference of complete
sovereignty.

### PS-DEU-02 — interval [1951,1953], principal panel year 1953

**Confidence: medium-high.** Direction is mixed: a new effective national check
combined with narrower access to parliamentary representation for smaller parties.

- **Dimension (a), operative constitutional adjudication — legal anchors:** Basic
  Law Articles 92–94 and the Federal Constitutional Court Act (S6).
- **Effective date and operative evidence:** the Court began work in September 1951
  and issued its first decision on **9 September 1951**, suspending a planned Land
  referendum. It exercised binding constitutional authority rather than merely
  existing on paper (S6).
- **Dimension (b), opposition exclusion in national representation — legal anchor:**
  the 1953 Federal Election Law replaced the Land-level threshold with a nationwide
  five-percent rule, subject to a direct-mandate route and an express national-
  minority exception (S7).
- **Effective date and operative evidence:** the **6 September 1953** Bundestag
  election was conducted under this rule; party lists' access to national
  representative seats was actually determined by the nationwide exclusion rule.
  Parties remained free to contest elections, and direct territorial constituencies
  survived, but access of smaller opposition organizations to parliamentary
  representation changed. This is a substantive exclusion rule, not the resulting
  seat count alone (S7).

The effective pair satisfies `1953 - 1951 = 2`; **1953** is the year the second
dimension became effective. The 1956 change from one to three direct-mandate
exceptions is not used to move or repeat this episode.

### PS-DEU-03 — interval [1954,1957], principal panel year 1957

**Confidence: medium-high.** The episode combines durable indirect party–state
financial integration with an actually exercised parliamentary defense check.

- **Dimension (c), party–state relationship — legal anchors:** the 16 December
  1954 Tax Reorganization Act and the 1955 income-/corporation-tax ordinances made
  qualifying donations to permanent political parties tax supported and regulated
  party eligibility and intermediary organizations (S8).
- **Effective date and operative evidence:** the general implementing ordinances
  operated in **1955**; the Constitutional Court's 1958 record documents the party-
  directed mechanism and its use through the *Staatsbürgerliche Vereinigung*, which
  received formal recognition in 1956 (S8).
- **Durable-integration finding:** this was rule-based support for continuing party
  organizations, not a candidate's reimbursement or a single annual grant. Direction
  is mixed: parties obtained durable indirect public support while the mechanism
  privileged parties able to attract wealthier donors, as the Court later found.
- **Dimension (a), separation/checking — legal anchors:** the 1956 Wehrverfassung
  gave the Defense Committee the powers of an investigative committee, including a
  one-quarter minority trigger, and created the parliamentary armed-forces
  commissioner (Articles 45a/45b) (S3, S9).
- **Effective date and operative evidence:** the Defense Committee actually used
  the investigative arrangement in **1957**, documented in its official report (S9).
  Appointment of the first commissioner in 1959 is later corroboration of the new
  oversight complex and is not needed for the threshold.

The operative dimensions are 1955 (c) and 1957 (a), satisfying `1957 - 1955 = 2`.
The full formal/effective interval is [1954,1957], with **1957** as principal year.
The first commissioner's later appointment does not substitute an individual
appointment for the already operative committee check.

### PS-DEU-04 — interval [1967,1969], principal panel year 1969

**Confidence: medium.** This is a direction-mixed transformation. The party-finance
change ended general subsidies while retaining durable election-linked support;
the emergency order created reserve concentration with parliamentary safeguards.
The emergency powers were never activated, and no claim of their actual emergency
use is made.

- **Dimension (c), party–state relationship — legal anchors:** the 1966 judgment
  voided general annual subsidies for parties' whole political activity; the 24 July
  1967 Parties Act then supplied the general national party statute, campaign-cost
  reimbursement and advance-payment mechanism (S10).
- **Effective date and operative evidence:** the replacement general regime took
  effect in **1967**. The 1968 Constitutional Court decision reviewed the operating
  reimbursement regime, and the official party-finance record documents recurring
  advances in pre-election years and operation around the 1969 election (S10).
- **Durable-integration finding:** election reimbursement alone would not satisfy
  the test. The finding rests on the documented replacement of general permanent-
  activity subsidies with a statutory, recurring advance-payment relationship for
  continuing parties. Direction is mixed: less unrestricted general integration but
  continuing rule-based election-linked integration.
- **Dimension (a), separation/concentration — legal anchors:** the 1968 emergency
  constitution created the Joint Committee and the state-of-defense legislative and
  executive arrangements (Articles 53a, 80a and 115a–115l) (S3, S11).
- **Effective date and operative evidence:** the Bundestag adopted the Joint
  Committee's rules on **2 July 1969**, with Bundesrat consent on **10 July 1969**,
  specifying its 22 Bundestag and eleven Land members and procedures (S11). This
  institutionally implemented the new reserve legislature. Nonactivation means the
  code rests on instituted capacity, not on an asserted emergency exercise.

The effective pair satisfies `1969 - 1967 = 2`; **1969** is the principal year.
A candidate ending in 1968 would rely on promulgation before the Joint Committee's
institutional implementation and is therefore not used.

### PS-DEU-05 — interval [1992,1994], principal panel year 1994

**Confidence: high.** Two separate acts and organizational changes supply the
dimensions; no single act is relabelled twice.

- **Dimension (c), durable general party finance — legal anchors:** the Parties
  Act replacement of 28/31 January 1994 substituted general state co-financing of
  parties' continuing constitutional activities for the previous separate election-
  cost reimbursement, with annual vote/donation allocation and absolute/relative
  limits (S14).
- **Effective date and operative evidence:** the new rule applied from **1 January
  1994**. The official implementation review records actual general co-financing
  payments for 1994 and subsequent even annual payments under the new mechanism,
  rather than payments only after individual elections (S14).
- **Durable-integration finding:** beneficiaries were continuing parties and their
  general activities. Direction is mixed: permanent organizations became durably
  integrated into annual public finance while social-rootedness and self-financing
  constraints limited that integration.
- **Dimension (a), parliamentary checking in EU authority — legal anchors:** the
  1992 Maastricht amendment's Articles 23, 45, 50 and 52; the 1993 EUZBBG/EUZBLG;
  and the 29 October 1993 federal–Land agreement requiring information, statements,
  participation and negotiation coordination (S13).
- **Effective date and operative evidence:** the implementing statutes took effect
  with the EU's founding on 1 November 1993, and the constitutionally mandated
  Bundestag EU committee was first appointed in **December 1994**. The committee
  and the federal–Land procedures made the new parliamentary participation an
  operating institutional capacity (S9, S13).

The effective pair is completed in **1994**, and the full formal/effective interval
is [1992,1994]. Reunification is not used for either dimension.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1948 | Nazi party liquidation, Allied supreme authority, Land elections and constituent authorization | At most party–state dissolution plus externally concentrated occupation authority; no operative national FRG representation or checking pair. Land/subnational restoration does not qualify |
| 1949–1951 extension | Basic Law, first election and Constitutional Court | PS-DEU-01 is complete in 1949. The Court supplies a new (a) in PS-DEU-02, while persistence of 1949 representation is not a new (b) |
| 1953–1956 | Nationwide threshold, permanent election law and defense checks | Accepted pairs are PS-DEU-02 and PS-DEU-03. The change from one to three direct-mandate exceptions is incremental seat-access design and does not create an additional independent-representation episode |
| 1955 sovereignty | End of the Occupation Statute and external sovereignty | No new national representative, party–state or checking dimension by itself |
| 1957–1959 | Operative defense oversight and direct general party subsidies from annual budgets | 1957 completes PS-DEU-03. The 1959 subsidies are another (c) form, while persistence of the defense check cannot supply a new (a); no new episode |
| 1959–1962 | General party subsidies and Television judgment | (c) candidate plus a court operating existing constitutional review; the judgment does not create a second new checking dimension |
| 1963–1966 | Continuing party subsidies and the 1966 judgment | Party–state change at most; no distinct new effective representation or control dimension |
| 1966–1968 alternative emergency dating | End of general subsidies and promulgated emergency constitution | Rejected as the accepted dating basis: emergency institutional implementation occurred in 1969. PS-DEU-04 uses effective 1967 (c) and 1969 (a) |
| 1970–1971 | Voting-age expansion and nonrenewable Constitutional Court tenure | Franchise access is not automatically (b); judicial tenure strengthens (a), not control of political rulers under (d). No second dimension |
| 1972–1976 | Emergency/public-order authority, petition investigation and legislative continuity | Repeated national checking/authority variants within (a); no distinct (b), new (c), or new capacity to remove/control rulers |
| 1978–1980 | Intelligence oversight and electoral/party rules | Additional (a) oversight; no qualifying second effective dimension |
| 1983–1988 | Party-assets transparency, 1983 finance reform and 1988 *Chancenausgleich* | Repeated party–state integration/regulation under (c); no new separate checking, representation or ruler-control dimension |
| 1990 reunification | Accession, territorial extension and Bundesrat vote allocation | Territorial scope and vote/seat arithmetic do not establish (b); existing FRG institutions continued, so no two-dimension transformation |
| 1992–1993 early endpoint | Maastricht text and implementing statutes before EU committee appointment | Not separately coded before operative committee implementation; accepted PS-DEU-05 uses effective 1994 |
| 1994–1998 | Federalism judicial review, election-window change and intelligence/surveillance rules | Additional checking/procedure under (a); election timing does not establish independent representation or ruler control |
| 1999–2004 | Financing-ceiling adjustment, 2002 sanctions and 2004 reporting | Continuing party–state integration/accountability under (c), with no new separate effective dimension |
| 2006–2009 | Lower minority-review threshold, Lisbon rights and intelligence panel | Repeated strengthening within (a); routine oversight and elections cannot supply (d), and no new (b)/(c) is shown |
| 2011–2013 | Party-finance indexation, seat-allocation reforms and pre-election review | 2012 supplies (a); 2011 modifies an already integrated finance regime. The 2013 proportional compensation/seat arithmetic preserves direct territorial representation and does not establish (b) |
| 2015–2019 | Party-status sanctions, 2017 finance exclusion and 2018 ceiling | Repeated party–state/competition regulation under (c); no second distinct effective dimension |
| Elections and alternation throughout | Competitive elections, no-confidence votes and changes of governing coalition | Corroborate operation of existing institutions only; they neither supply dimensions nor move threshold dates |

All remaining candidate windows have at most one supported dimension, lack operative
implementation, or fall outside the `effective_end_year - effective_start_year <= 2`
rule. In particular, a 1956-to-1959 pairing would fail because `1959 - 1956 = 3`.

## 7. Annual construction and interpretation

`data_clean/regime_structural.csv` contains exactly 75 rows, 1945–2019 inclusive:

- `regime_change = 1` for RC-DEU-01 through RC-DEU-30, otherwise 0;
- `structural_change = 1` only in 1949, 1953, 1957, 1969 and 1994;
- `regime_event_id` carries the sequential annual RC-DEU ID, empty in zero years;
- `structural_episode_id` appears only in the principal threshold year.

These are partial, direction-mixed effective transformations, not scores of
democratic quality. Formal amendment frequency, effective structural change, and
later electoral persistence remain separate measurements.

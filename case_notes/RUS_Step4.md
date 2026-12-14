# Russia Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** This country file applies the revised
Mexico methodology in `docs/Coding_Protocol.md` §§3–4.1. Annual rows are merged into
`data_clean/regime_structural.csv`. No economic outcome, V-Dem, Polity, or CHISOLS
evidence was used.

## Result

- `RegimeChange = 1` in **30 country-years**: 1947, 1957–1958, 1966,
  1977, 1981, 1988–1996, 1998–2006, 2008–2009, 2011–2012, 2014, and 2016.
- `StructuralChange = 1` in **1990, 1991, 2004, and 2016 only**, for
  **PS-RUS-01 [1988,1990]**, **PS-RUS-02 [1991,1991]**,
  **PS-RUS-03 [2001,2004]**, and **PS-RUS-04 [2014,2016]**.
- CCP records **35 amendment years and two new-constitution years** in 1945–2019.
  Sixteen event years enter the annual formal ledger and 21 are excluded on legal
  content or dating. The 1996 and 2001 CCP `amendment` rows are not treated as proof
  that the 1993 Constitution's text changed; qualifying national statutes in those
  years independently support the annual events.
- The accepted structural episodes are partial and direction-mixed. Elections and
  alternation corroborate implementation only. Seat arithmetic alone is not used as
  dimension (b), subnational centralization is not a national structural dimension,
  and party finance is used only where permanent party organizations are durably
  integrated into an operative public-financing regime.

## Source register

S1 supplies the complete CCP chronology and non-events. S2 supplies the CCP content
fields and was read with `convert_categoricals=False`; sparse or imputed fields were
not treated as legal evidence. The legal texts and institutional records below decide
content, formal dates, and operative effect.

- **S1 — Comparative Constitutions Project, Chronology v6, Russia (Soviet Union)
  rows:** local file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — Comparative Constitutions Project, Content v3:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, RUS event rows, read with
  `convert_categoricals=False`; [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — Garant, complete sequence of consolidated USSR Constitution 1936 versions:**
  https://constitution.garant.ru/history/ussr-rsfsr/1936/red_1936/ ; State Archive
  baseline text: https://statearchive.ru/465
- **S4 — Museum of Contemporary History of Russia, primary amendment texts,
  1941–1972:** http://museumreforms.ru/node/13822
- **S5 — Garant, USSR Constitution 1977, implementation act, versions and amending
  laws:** https://constitution.garant.ru/history/ussr-rsfsr/1977/ ; official published
  1977 text with the 1981 addition, Presidential Library: https://www.prlib.ru/item/420912 ;
  1981 Law 5154-X archival record: https://docs.historyrussia.org/ru/nodes/347491-zakon-soyuza-sovetskih-sotsialisticheskih-respublik-24-iyunya-1981-g-o-vnesenii-dopolneniya-v-statyu-132-konstitutsii-osnovnogo-zakona-sssr
- **S6 — USSR Law 9853-XI of 1 December 1988, constitutional and electoral redesign:**
  http://museumreforms.ru/node/14012 ; Garant legal record:
  https://constitution.garant.ru/history/ussr-rsfsr/1977/zakony/185466/
- **S7 — USSR Law 961-I of 20 December 1989, Congress/Supreme Soviet procedure and
  government no-confidence:** https://constitution.garant.ru/history/ussr-rsfsr/1977/zakony/185462/ ;
  Law 974-I of 23 December 1989 on constitutional supervision:
  https://constitution.garant.ru/history/ussr-rsfsr/1977/zakony/185460/
- **S8 — USSR Law 1360-I of 14 March 1990, presidency and replacement of the CPSU
  monopoly in Articles 6, 7 and 51:** https://constitution.garant.ru/history/ussr-rsfsr/1977/zakony/185465/ ;
  Law 1861-I of 26 December 1990 on presidential government, legislative consent,
  Control Chamber and courts: https://constitution.garant.ru/history/ussr-rsfsr/1977/zakony/185464/
- **S9 — Inter-Parliamentary Union, official 1989 USSR parliamentary record:** the
  popular election, Congress, and election of the standing 542-member Supreme Soviet:
  http://archive.ipu.org/parline-e/reports/arc/2263_89.htm ; detailed record:
  http://archive.ipu.org/parline-e/reports/arc/USSR_1989.PDF
- **S10 — USSR Law on Public Associations, adopted 9 October 1990:** Library of
  Congress legal review and source text discussion:
  https://tile.loc.gov/storage-services/service/ll/llglrd/2019670030/2019670030.pdf
- **S11 — RSFSR Law 1326-I of 24 May 1991:** official legal-portal record:
  http://pravo.gov.ru/proxy/ips/?docrefs.xml=&oid=102023781&refs=1 ; primary-text
  reproduction with omitted passages marked: http://museumreforms.ru/node/14037
- **S12 — Presidential Library, official history and decrees terminating CPSU/CP
  RSFSR activity in 1991:** https://www.prlib.ru/en/history/619693 ; Constitutional
  Court Judgment 9-P of 30 November 1992 reviewing the decrees and documenting the
  property/organizational measures: https://www.garant.ru/products/ipo/prime/doc/10006113/
- **S13 — Conference of Constitutional Jurisdictions of Africa, Russian
  Constitutional Court institutional record:** election of judges 29–30 October and
  first working session 30 October 1991: http://cjca-conf.org/en/russia/
- **S14 — Garant, RSFSR/Russian Federation Constitution 1978 as amended through
  December 1992:** https://constitution.garant.ru/history/ussr-rsfsr/1978/red_1978/183126/
- **S15 — Russian Constitution adopted 12 December 1993:** official text:
  http://pravo.gov.ru/proxy/ips/?docbody=&nd=102027595 ; Presidential Decree 1400 of
  21 September 1993 and transitional federal electoral rules:
  http://www.kremlin.ru/acts/bank/4364
- **S16 — Federal Constitutional Law 1-FKZ of 21 July 1994 on the Constitutional
  Court:** https://www.consultant.ru/document/cons_doc_LAW_4172/
- **S17 — Official Duma electoral statutes:** Law 90-FZ of 21 June 1995:
  http://www.kremlin.ru/acts/bank/7989 ; Law 121-FZ of 24 June 1999:
  http://www.kremlin.ru/acts/bank/14022
- **S18 — Federal Constitutional Law 1-FKZ of 31 December 1996 on the judicial
  system:** http://www.kremlin.ru/acts/bank/10449 ; Law 7-FZ of 8 January 1998 on the
  Judicial Department: http://www.kremlin.ru/acts/bank/11863 ; official Judicial
  Department institutional history and operation: https://cdep.ru/?id=41 and
  https://cdep.ru/?id=203
- **S19 — Law 228-FZ of 31 December 1999 on presidential elections:**
  http://www.kremlin.ru/acts/bank/14852 ; Law 133-FZ of 5 July 1999 on national
  parliamentarians' status: http://www.kremlin.ru/acts/bank/14084
- **S20 — Law 113-FZ of 5 August 2000 on formation of the Federation Council:**
  https://base.garant.ru/182380/ ; official presidential summary, including the
  1 January 2002 formation deadline: http://en.kremlin.ru/events/president/news/38872
- **S21 — Law 95-FZ of 11 July 2001 on Political Parties:** official text:
  http://www.kremlin.ru/acts/bank/17169 ; permanent party financing, Articles 33–35:
  https://constitution.garant.ru/act/right/183523/chapter/79232c367b45a2128d6a8d7ae0217075/ ;
  operative 2004 federal-budget line for party financing, Law 136-FZ:
  http://www.kremlin.ru/acts/bank/21643/page/72
- **S22 — Law 30-FZ of 14 March 2002 on Judicial Community Bodies:**
  http://www.kremlin.ru/acts/bank/17915 ; Council of Judges legal text:
  https://www.ssrf.ru/dokumienty/pravovaia-osnova/29946 ; 2002 Council decisions:
  https://ssrf.ru/dokumienty/postanovlieniia?page=16 ; Supreme Court's operative 2002
  application of the new disciplinary-review rules: https://vsrf.ru/files/10259/
- **S23 — National electoral statutes of 2002:** Law 67-FZ of 12 June on basic
  electoral rights: http://www.kremlin.ru/acts/bank/18173 ; Law 175-FZ of 20 December
  on Duma elections: http://www.kremlin.ru/acts/bank/18960
- **S24 — Law 19-FZ of 10 January 2003 on presidential elections:**
  http://www.kremlin.ru/acts/bank/19006
- **S25 — Law 168-FZ of 20 December 2004, national party-membership and regional-
  organization requirements:** amendments recorded in the official consolidated text:
  http://www.kremlin.ru/acts/bank/17169/page/3
- **S26 — Law 51-FZ of 18 May 2005 on Duma elections:**
  http://www.kremlin.ru/acts/bank/22402 ; official operative account of the first wholly
  proportional election in 2007: http://en.kremlin.ru/events/president/transcripts/24203
- **S27 — Law 107-FZ of 12 July 2006 abolishing the national “against all” vote:**
  official gazette publication: https://rg.ru/documents/2006/07/15/golosovanie.html ;
  legal text: https://www.consultant.ru/document/cons_doc_LAW_61452/ ; 2006 removal of
  turnout thresholds is collapsed into the same annual event in the consolidated
  electoral laws (S21, S23, S26).
- **S28 — Constitutional Amendments 6-FKZ and 7-FKZ of 30 December 2008:**
  presidential term: http://www.kremlin.ru/acts/bank/28713 ; Duma term and governmental
  reporting: https://constitution.garant.ru/main/law_const/194634/
- **S29 — Laws 94-FZ and 95-FZ of 12 May 2009:** parliamentary-party rights and equal
  state-media guarantees; official Law 95-FZ text: http://www.kremlin.ru/acts/bank/29271 ;
  Law 94-FZ is identified in the official consolidated electoral/party statutes (S21,
  S23, S26).
- **S30 — Federal Constitutional Law 1-FKZ of 7 February 2011 on Courts of General
  Jurisdiction:** http://www.kremlin.ru/acts/bank/32659
- **S31 — Law 28-FZ of 2 April 2012 on Political Parties:**
  http://www.kremlin.ru/acts/bank/35025 ; Law 157-FZ of 2 October 2012 on parties and
  electoral guarantees: http://www.kremlin.ru/acts/bank/36101
- **S32 — 2014 judicial constitutional package:** Constitutional Amendment 2-FKZ:
  http://publication.pravo.gov.ru/document/0001201402060001 ; Federal Constitutional
  Law 3-FKZ: http://publication.pravo.gov.ru/Document/View/0001201402060007 ; official
  presidential record: http://en.kremlin.ru/events/president/news/20168
- **S33 — Law 20-FZ of 22 February 2014 restoring mixed Duma selection:**
  http://www.kremlin.ru/acts/bank/38146 ; official summary:
  http://en.kremlin.ru/events/president/news/20332 ; Central Electoral Commission 2016
  election record: http://old.cikrf.ru/analog/vib_d16/2016/resh/01-2.pdf
- **S34 — Law 452-FZ of 19 December 2016 increasing annual party financing:**
  official presidential act summary: http://kremlin.ru/acts/news/53512 ; effective-date
  and operative-funding record: https://www.rcoit.ru/news/37871/

## 1. Continuity and national-scope convention

RUS is one continuous panel unit following **USSR → Russian Federation succession**.
Before the 1991 transition, the national legal order is the **all-Union** order. Thus
the 1978 RSFSR Constitution and other union-republic acts that merely reproduced the
all-Union settlement do not create separate pre-transition national events. The
union-republic level becomes directly relevant in 1990–1992 because RSFSR sovereignty,
its directly elected presidency, its Constitutional Court, and its 1992 constitutional
settlement are the institutional predecessors of the successor Russian Federation.
All-Union and RSFSR acts in the transition are recorded together but collapsed to one
annual ID. From 1993 onward the unit is unambiguously the Russian Federation.

A CCP amendment qualifies only when its content directly changes national voting or
candidacy, party registration/competition, selection/composition/tenure/removal of
national executive or legislative officers, national emergency/decree authority, or
checks among national institutions. Ministry inventories, territorial boundaries,
rights/policy, education, ordinary public administration, technical renaming, and
implementation under existing rules do not qualify by themselves. A mixed act qualifies
through one substantive national component. National statutes supplement CCP where they
create new general political rules; constitutional status is neither necessary nor
sufficient.

## 2. Accepted formal-event ledger

For CCP rows, S1+S2 were screened and the cited legal source decides content. For
non-CCP additions, S1 records the non-event year and the official/primary act supplies
the legal basis.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-RUS-01 | 1947 | Amendment | Law of 25 February changed national candidacy wording in Article 135, Presidium composition and authority, national treaty/emergency powers, legislative procedure and executive organization | S1, S2, S3, S4 |
| RC-RUS-02 | 1957 | Amendment | Law of 12 February rewrote Articles 104–105: USSR Supreme Court competence, five-year election by the Supreme Soviet, and ex-officio membership of union-republic court chairs | S1, S2, S3, S4 |
| RC-RUS-03 | 1958 | Amendment | Law of 25 December changed Article 48's composition of the USSR Supreme Soviet Presidium, including one deputy chair from each union republic | S1, S2, S3, S4 |
| RC-RUS-04 | 1966 | Amendment | Laws of 3 August changed Article 48's Presidium membership and Article 35's union-republic representation norm in the Council of Nationalities | S1, S2, S3, S4 |
| RC-RUS-05 | 1977 | New | Replacement USSR Constitution: national representative, executive, judicial, emergency and amendment rules, including Article 6's formal party-state position | S1, S2, S5 |
| RC-RUS-06 | 1981 | Amendment | Law 5154-X of 24 June supplemented Article 132 on the composition of the Presidium of the USSR Council of Ministers | S1, S2, S5 |
| RC-RUS-07 | 1988 | Amendment | Congress of People's Deputies; direct territorial and national-territorial election plus public-organization seats; standing Supreme Soviet; candidacy; tenure; judicial selection; Constitutional Supervision Committee | S1, S2, S6 |
| RC-RUS-08 | 1989 | Amendment | Laws 961-I and 974-I changed legislative voting/renewal, recall of leading officers, government no-confidence and operative constitutional supervision | S1, S2, S7 |
| RC-RUS-09 | 1990 | Amendment | March law ended the constitutional CPSU monopoly, recognized other parties, and created the USSR presidency; December law recast presidential/legislative appointment, audit and judicial authority | S1, S2, S8, S10 |
| RC-RUS-10 | 1991 | Amendment | All-Union transitional reorganization plus RSFSR Law 1326-I: directly elected president/vice-president, decree/veto/emergency powers, removal/succession, Constitutional Court and arbitration courts; CPSU/CP RSFSR organizational termination | S1, S2, S9, S11, S12, S13 |
| RC-RUS-11 | 1992 | Amendment | RSFSR/Russian Federation constitutional revisions to Congress/Supreme Soviet, presidency, government, Constitutional Court and national institutional authority | S1, S2, S14 |
| RC-RUS-12 | 1993 | New | Decree 1400 and new Constitution replaced national executive-legislative rules, emergency/decree authority, Federal Assembly selection, impeachment and constitutional adjudication | S1, S2, S15 |
| RC-RUS-13 | 1994 | Non-event | New general composition, appointment, jurisdiction and decision rules for the national Constitutional Court | S1, S2, S16 |
| RC-RUS-14 | 1995 | Non-event | Law 90-FZ supplied a new general national Duma election, nomination, competition and seat-selection regime | S1, S2, S17 |
| RC-RUS-15 | 1996 | Amendment row; statute accepted | Law 1-FKZ established the general national judicial system, judicial independence, court organization and the Judicial Department basis; no 1993 constitutional-text amendment is inferred | S1, S2, S18 |
| RC-RUS-16 | 1998 | Non-event | Law 7-FZ transferred national court resource/organizational support to a Judicial Department within the judicial branch | S1, S2, S18 |
| RC-RUS-17 | 1999 | Non-event | New Duma and presidential election statutes plus national parliamentarians' tenure/status rules | S1, S2, S17, S19 |
| RC-RUS-18 | 2000 | Non-event | Law 113-FZ replaced selection of the national Federation Council: regional executive/legislative heads no longer sat ex officio; each branch selected a representative | S1, S2, S20 |
| RC-RUS-19 | 2001 | Amendment row; statute accepted | Law 95-FZ created national party registration, organizational, competition, suspension/dissolution, accounting and recurring state-finance rules; no constitutional-text amendment is inferred | S1, S2, S21 |
| RC-RUS-20 | 2002 | Non-event | Law 30-FZ supplied national judicial self-governance/discipline rules; Laws 67-FZ and 175-FZ replaced general electoral-rights and Duma-selection rules | S1, S2, S22, S23 |
| RC-RUS-21 | 2003 | Non-event | Law 19-FZ replaced the general presidential nomination, registration, party-competition and electoral-administration regime | S1, S2, S24 |
| RC-RUS-22 | 2004 | Non-event | Law 168-FZ raised the national party membership threshold to 50,000 and tightened nationwide regional-organization/registration requirements | S1, S2, S25 |
| RC-RUS-23 | 2005 | Non-event | Law 51-FZ replaced mixed Duma selection with 450 national party-list seats and changed party access/threshold rules | S1, S2, S26 |
| RC-RUS-24 | 2006 | Non-event | Law 107-FZ removed “against all” from national ballots; related 2006 electoral amendments removed turnout requirements | S1, S2, S27 |
| RC-RUS-25 | 2008 | Amendment | Amendments 6-FKZ/7-FKZ extended presidential and Duma terms and required annual government reporting to the Duma | S1, S2, S28 |
| RC-RUS-26 | 2009 | Non-event | Laws 94-FZ/95-FZ changed parliamentary-party mandate/media guarantees and national electoral competition | S1, S2, S29 |
| RC-RUS-27 | 2011 | Non-event | Law 1-FKZ created a new general national system of cassation and appellate courts of general jurisdiction and their authority | S1, S2, S30 |
| RC-RUS-28 | 2012 | Non-event | Law 28-FZ reduced party membership requirements to 500 and liberalized national registration; Law 157-FZ changed party/electoral commission rules | S1, S2, S31 |
| RC-RUS-29 | 2014 | Amendment | Constitutional Amendment 2-FKZ and Law 3-FKZ merged the supreme courts and changed prosecutorial/national judicial authority; Law 20-FZ restored 225 single-member territorial Duma districts alongside 225 list seats | S1, S2, S32, S33 |
| RC-RUS-30 | 2016 | Non-event | Law 452-FZ increased annual statutory state financing of permanent parties and widened eligibility from the 2017 budget cycle | S1, S2, S34 |

All other years have `regime_change = 0`. Multiple qualifying acts in a year collapse to
one annual ID. In particular, the 2016 structural threshold rests on the 2014 electoral
statute, while RC-RUS-30 rests on the separate 2016 party-finance statute.

## 3. Complete CCP-event disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1947 amendment, evntid 2828 | **Accepted — RC-RUS-01:** candidacy, Presidium composition, national emergency/treaty and interinstitutional rules; territorial/policy components are not the basis |
| 1949 amendment, evntid 4381 | **Excluded:** CCP's content row is imputed and the complete official/legal version sequence has a 4 February 1948 amendment followed by 17 June 1950, with no verified 1949 all-Union amendment. No qualifying 1949 act was established |
| 1950 amendment, evntid 2829 | **Excluded:** Council of Ministers and ministry-list amendments (Articles 70, 77, 78), without a new national political-access rule or independent check |
| 1953 amendment, evntid 2830 | **Excluded:** March ministry reorganization and August replacement of the party's name in Article 126 following the party congress; public administration and technical renaming |
| 1954 amendment, evntid 2831 | **Excluded:** Crimea's territorial transfer and union-republic ministry-list content |
| 1955 amendment, evntid 2832 | **Excluded:** ministries, state committees and territorial inventories |
| 1956 amendment, evntid 2833 | **Excluded:** ministries, territorial composition and education; no qualifying national political component |
| 1957 amendment, evntid 2834 | **Accepted — RC-RUS-02:** the February Supreme Court selection/composition/competence act qualifies; transport and ministry changes alone do not |
| 1958 amendment, evntid 2835 | **Accepted — RC-RUS-03:** Article 48 directly changed the national Presidium's composition; education and ministry components are excluded as independent grounds |
| 1960 amendment, evntid 1661 | **Excluded:** ministry/state-committee and administrative-territorial changes |
| 1961 amendment, evntid 2836 | **Excluded:** Council of Ministers/state-committee organization only |
| 1962 amendment, evntid 2837 | **Excluded:** state-committee and ministry organization only |
| 1963 amendment, evntid 2838 | **Excluded:** Law 2000-VI ratified governmental/administrative reorganizations and removed administrative articles; no new national access or checking rule |
| 1964 amendment, evntid 2839 | **Excluded:** creation of the Civil Aviation Ministry and amendment of the ministry list |
| 1965 amendment, evntid 848 | **Excluded:** industrial administration, ministry lists and replacement of Party-State Control by People's Control; executive/administrative control is not relabelled an independent national political check |
| 1966 amendment, evntid 2840 | **Accepted — RC-RUS-04:** national Presidium composition and Council of Nationalities representation rules |
| 1967 amendment, evntid 2841 | **Excluded:** medical-industry and construction ministry additions |
| 1968 amendment, evntid 2842 | **Excluded:** governmental/ministry reorganization, including Law 3402-VII |
| 1969 amendment, evntid 2843 | **Excluded:** July/December ministry and state-committee transformations; health administration alone does not qualify |
| 1970 amendment, evntid 2844 | **Excluded:** July/December ministry and government-composition amendments |
| 1972 amendment, evntid 2845 | **Excluded:** cinematography, publishing and construction administration/ministry lists |
| 1973 amendment, evntid 2846 | **Excluded:** Laws 5189-VIII/5190-VIII concern executive/administrative organization |
| 1974 amendment, evntid 2847 | **Excluded:** territorial composition and ministry-list amendments |
| 1975 amendment, evntid 2848 | **Excluded:** ministry/government-composition amendments |
| 1976 amendment, evntid 2849 | **Excluded:** Law 4694-IX and related acts concern executive/ministry organization |
| 1977 new, evntid 1663 | **Accepted — RC-RUS-05:** replacement all-Union constitution |
| 1981 amendment, evntid 2850 | **Accepted — RC-RUS-06:** Article 132 national executive composition |
| 1988 amendment, evntid 850 | **Accepted — RC-RUS-07:** representative selection, candidacy, legislative organization and constitutional supervision |
| 1989 amendment, evntid 2851 | **Accepted — RC-RUS-08:** national legislative removal/no-confidence and constitutional-supervision rules |
| 1990 amendment, evntid 851 | **Accepted — RC-RUS-09:** party competition, presidency, legislative/executive and judicial/checking authority |
| 1991 amendment, evntid 1664 | **Accepted — RC-RUS-10:** transition-period all-Union and RSFSR national executive, judicial and party-organizational changes |
| 1992 amendment, evntid 1662 | **Accepted — RC-RUS-11:** successor-state constitutional allocation of national authority |
| 1993 new, evntid 852 | **Accepted — RC-RUS-12:** replacement Russian Constitution |
| 1996 amendment, evntid 2852 | **Accepted as annual RC-RUS-15 through Law 1-FKZ:** the qualifying content is the national judicial-system statute; the CCP label is not evidence of a 1993 constitutional-text amendment |
| 2001 amendment, evntid 2853 | **Accepted as annual RC-RUS-19 through Law 95-FZ:** national party registration/competition/finance qualifies; the CCP label is not evidence of a 1993 constitutional-text amendment |
| 2008 amendment, evntid 3686 | **Accepted — RC-RUS-25:** national executive/legislative tenure and Duma checking authority |
| 2014 amendment, evntid 4160 | **Accepted — RC-RUS-29:** supreme-court/prosecutorial revision; separate Duma election act collapses into the same annual event |

This accounts for all **37** CCP events: **16 accepted event years and 21 excluded
amendment years**. CCP non-events were separately screened for major national statutes.

## 4. Other screened formal candidates rejected

| Act/window | Determination |
|---|---|
| 1946 renaming of people's commissariats; individual leadership successions | Renaming and individual replacement under existing rules, not a new general national rule; the qualifying 1947 text is coded in its official year |
| 1978 RSFSR Constitution | Union-republic restatement under the all-Union national order; no separate RUS national event before the sovereignty transition |
| 1990 Declaration of State Sovereignty and 1991 dissolution of the USSR by themselves | Sovereignty/succession context, not substitutes for the specific national access/authority rules coded in RC-RUS-09/10 |
| 1993 individual violent confrontation and inauguration of later officeholders | Not independent formal acts beyond Decree 1400, the transitional electoral decree and the Constitution |
| Annual federal budgets, including the 2004 party-finance appropriation | Operative evidence for permanent financing, not new general annual rules |
| 2000 federal districts and 2004 replacement of direct regional-executive elections | Subnational administration/devolution alone; excluded unless a distinct national rule is present. The 2000 Federation Council law qualifies separately because it changes the national chamber |
| Routine electoral constituency boundaries, election dates, signature mechanics and administrative amendments without a demonstrated substantive access/authority change | Ordinary/technical administration rather than a new general national political rule |
| 2011 new court system's later implementation and 2019 commencement of new cassation/appellate courts | Formal statute is coded in 2011; delayed implementation is relevant to structural effectiveness and does not create another formal event |
| 2015 restoration of “against all” for municipal/local elections | Subnational-only restoration; no general national ballot rule restored |
| 2017 operation of the 2016 party-finance amendment | Formal event remains 2016 under promulgation dating; operative effect supports the continuing finance regime, not an additional formal year |

## 5. Accepted StructuralChange episodes

### PS-RUS-01 — process interval [1988,1990], effective pair 1989–1990, principal year 1990

**Confidence: medium-high.** This is an all-Union episode: a new operative legislative/
checking organization plus the end of the constitutionally exclusive party-state
relationship. It does not assert complete party-state separation or democratic completion.

#### Dimension (a): separation/concentration — operative standing legislature and review

- **Formal anchors:** Law 9853-XI created the Congress, a continuing bicameral Supreme
  Soviet with legislative/control authority, and a Constitutional Supervision Committee
  whose adverse conclusion suspended unconstitutional acts (S6). The 1989 laws refined
  recall, no-confidence and review (S7).
- **Effective date:** **1989**, when the new institutions began operating.
- **Operative evidence:** the IPU record documents the March popular election, the
  Congress's first session and its election of the standing 542-member Supreme Soviet.
  This was an actual replacement of the prior legislative organization, not a later
  election result being used as a dimension (S9). Constitutional-supervision operation
  in 1990 further corroborates (a), but is not needed as another dimension.

#### Dimension (c): party–state relationship — pluralization beyond the CPSU monopoly

- **Formal anchors:** on 14 March 1990, revised Articles 6, 7 and 51 recognized the CPSU
  **and other political parties**, guaranteed citizen association in political parties,
  and removed the CPSU's unique constitutional leading position (S8). The October Law on
  Public Associations supplied an organizational legal framework (S10).
- **Effective date:** **1990**, when non-CPSU political association acquired general
  constitutional/legal capacity and parties could organize under their own programs and
  statutes rather than only inside the constitutionally privileged party-state framework.
- **Operative evidence and direction:** the new legal regime governed actually organizing
  political associations during 1990; electoral participation corroborates only. The
  direction is toward party-state separation, while state institutions and the CPSU
  apparatus remained extensively intertwined.

The effective pair satisfies `1990 - 1989 = 1`; **1990** is the second-dimension year.
The 1991 organizational dissolution in the RSFSR is a distinct successor-republic process,
not used to backdate this all-Union episode.

### PS-RUS-02 — interval [1991,1991], principal year 1991

**Confidence: high.** This episode concerns the RSFSR institutional order inherited by
the Russian Federation. It combines new executive/judicial organization with an actual
dismantling of the incumbent party-state apparatus.

#### Dimension (a): separation/concentration — presidency and Constitutional Court operating

- **Formal anchors:** Law 1326-I created a directly elected president/vice-president,
  allocated decree, veto, appointment, emergency and succession powers, prohibited
  presidential dissolution of the elected Soviets, and established a Constitutional Court
  and arbitration courts (S11).
- **Operative evidence:** the Constitutional Court's judges were elected on 29–30 October
  and held their first working session on **30 October 1991** (S13). The presidency was
  also filled and exercising its new constitutional authority. These institutional acts
  demonstrate new capacity; the presidential election itself is corroboration.
- **Effective date:** **1991**.

#### Dimension (c): party–state relationship — organizational dismantling and asset transfer

- **Formal anchors:** the August/November presidential decrees suspended and then
  terminated CPSU and CP RSFSR activity, dissolved their organizational structures and
  addressed party property (S12).
- **Operative evidence:** the 6 November decree ordered organizational structures
  disbanded and state executive bodies to implement the termination/property measures.
  The Constitutional Court's 1992 judgment records and reviews those concrete measures;
  it is evidence of the organizational acts, not an election or expert rating (S12).
- **Effective date:** **6 November 1991**, the second qualifying dimension.
- **Direction:** away from incumbent party-state fusion. It does not imply that later
  parties were separated from all public support or that competitive control was complete.

Both dimensions were effective in 1991, so `1991 - 1991 = 0`. The 1993 Constitution is
later reorganization/consolidation and does not move this threshold backward or create a
repeated persistence event.

### PS-RUS-03 — process interval [2001,2004], effective pair 2002–2004, principal year 2004

**Confidence: medium-high.** The direction is mixed: stronger statutory judicial
self-governance plus durable integration of permanent parties into public finance.

#### Dimension (a): separation/checking — statutory judicial-community authority

- **Formal anchor:** Law 30-FZ of 14 March 2002 established the general national system
  of judicial congresses/conferences, councils of judges and qualification collegiums,
  including representation, organizational support, judicial-career and disciplinary
  functions (S22).
- **Effective date:** **2002**.
- **Operative evidence:** the Council of Judges issued operative decisions in December
  2002, and the Supreme Court's 2002 review applied Article 26 to actual disciplinary
  decisions of the High Qualification Collegium (S22). This demonstrates use of the new
  statutory authority rather than formal autonomy on paper. The 1998 Judicial Department
  is an earlier (a) reform and is not used to satisfy this pair.

#### Dimension (c): party–state relationship — permanent public financing

- **Formal anchor:** Law 95-FZ Articles 33–35 established federal-budget financing for
  political parties, continuing financial reports and state audit. Article 33 was to be
  operative no later than 1 January 2004 (S21).
- **Effective date:** **2004**, when the financing chapter and budget mechanism operated.
- **Operative evidence:** the 2004 federal budget expressly contained the line for funds
  to finance parties that had participated in Duma elections (S21). Recipients were
  continuing party organizations; support was not limited to candidate reimbursement.
- **Durable-integration finding:** permanent parties received rule-based public support
  and continuing accounting/audit obligations. Direction is mixed: organizational support
  for plural parties and durable party-state integration, alongside constraints on private
  funding. Election results determine eligibility but do not themselves supply (c).

The effective pair satisfies `2004 - 2002 = 2`; the principal panel year is **2004**.
Later increases in amounts continue this integration and do not generate a new episode.

### PS-RUS-04 — interval [2014,2016], principal year 2016

**Confidence: high.** This episode combines an actual transfer/consolidation of supreme
judicial authority with restoration of direct territorial representation. The 2008 term
extension is not part of the qualifying pair.

#### Dimension (a): separation/concentration — operative supreme-court merger

- **Formal anchors:** Constitutional Amendment 2-FKZ and Federal Constitutional Law
  3-FKZ abolished the separate Supreme Arbitration Court, transferred its jurisdiction
  to a reconstituted Supreme Court, and changed related national judicial/prosecutorial
  arrangements (S32).
- **Effective date:** **6 August 2014**, when the new Supreme Court framework entered
  into force and the former high court ceased separate operation.
- **Operative evidence:** the implementing package transferred economic-dispute
  jurisdiction, judicial personnel/functions and supporting administration to the unified
  court. This was an actual transfer of authority, not a change in court name or a routine
  decision under existing rules (S32).

#### Dimension (b): independence of representation — restoration of territorial districts

- **Formal anchor:** Law 20-FZ of 22 February 2014 replaced the wholly federal party-list
  Duma with 225 deputies elected in single-member territorial districts and 225 by federal
  party lists (S33).
- **Effective date:** **2016**, when the new representative relationship was implemented
  for the seventh Duma.
- **Operative evidence:** the Central Electoral Commission record documents the 18
  September 2016 election under that framework (S33). The statute supplies the dimension;
  the election is operative corroboration. The finding rests on displacement of the
  all-list arrangement by direct territorial constituencies, not on proportional seat
  arithmetic or resulting party shares.

The effective years satisfy `2016 - 2014 = 2`; **2016** is the second-dimension year.
No structural flag is placed in 2014 merely because the electoral statute was promulgated.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1947–1950 | Candidacy wording, Presidium and ministry changes | Formal national change, but no operative second dimension under continuing CPSU organizational monopoly; territorial/ministry changes excluded |
| 1953–1958 | Party renaming, Supreme Court redesign, Presidium composition | Court/checking evidence remains (a); Presidium seat/composition arithmetic is not independent representation, and party renaming is not a new party-state relationship |
| 1960–1966 | Industrial administration, People's Control, Presidium and Council representation | Administrative machinery is outside §4; 1966 seat arithmetic alone is not (b); no effective pair |
| 1977–1981 | New Constitution's Article 6, Soviets and executive composition | Article 6 largely constitutionalized an already operating party-state relationship; no two new effective dimensions demonstrated. Formal replacement remains RC-RUS-05 |
| 1988–1989 before pluralization | Congress, standing Supreme Soviet, constitutional supervision | Accepted (a) start of PS-RUS-01, but (c) was not effective until 1990; no early 1989 flag |
| 1988–1990 `(a)+(b)` alternative | Direct territorial seats plus public-organization seats | Episode is accepted on independently demonstrated `(a)+(c)`. One-third corporate/public-organization seats and seat arithmetic preclude treating the electoral design as an unqualified independent-representation dimension |
| 1990–1991 all-Union/RSFSR overlap | Article 6 repeal, sovereignty, RSFSR presidency and CPSU dissolution | PS-RUS-01 is all-Union and PS-RUS-02 is the RSFSR successor institutional order. Their distinct legal/organizational acts are retained without duplicating annual regime IDs |
| 1991–1993 extension | 1991 party dismantling, 1992 amendments, 1993 Constitution | PS-RUS-02 was complete in 1991. Later constitutional replacement is (a) reorganization/consolidation; no new distinct effective dimension justifies a 1993 structural flag |
| 1993–1996 | New Federal Assembly, Constitutional Court restart and 1994/1996 judicial laws | Mixed PR/single-member selection did not newly eliminate direct territorial representation; repeated judicial/checking changes remain (a). No second dimension |
| 1996–1998 | Judicial-system law and Judicial Department | Both strengthen/transfer judicial support within (a); no distinct (b), (c) or (d) effective within the window |
| 1999–2000 | Electoral statutes and Federation Council reconstitution | National chamber selection changed, but territorial Duma representation persisted; no demonstrated independence-of-representation transformation or second dimension |
| 2001–2004 | Judicial-community law and permanent party finance | **Accepted as PS-RUS-03**; the annual party budget alone is not a second dimension and the 1998 department is outside the effective pair |
| 2004–2007 | Party registration restrictions, regional-executive appointment and all-list Duma | Party exclusion and removal of direct territorial districts are both representation/(b) evidence; subnational executive appointment is excluded. No independent national second effective dimension, so no 2007 flag |
| 2005–2007 `(b)+(c)` alternative | All-list election and continuing/increased party finance | Durable integration had already become operative in PS-RUS-03. Continuing finance/persistence is not relabelled a new transformation to manufacture a pair |
| 2008–2010 | Longer presidential/Duma terms and government reporting | Term extension is at most (d); government reporting/checking is (a) candidate evidence, but an operative new checking capacity was not sufficiently demonstrated. One act is not split into two dimensions by description |
| 2008–2012 | Presidential-term extension and 2011 court-system law | The term rule's application to a later presidency and delayed court implementation cannot be bridged by using the 2012 election/alternation to move a threshold. No qualifying effective pair |
| 2011–2014 | New cassation/appellate court framework and 2014 merger | The 2011 framework had delayed implementation; repeated judicial reorganization remains (a). PS-RUS-04 instead uses the operative 2014 merger and distinct 2016 representation change |
| 2012–2014 party liberalization | 500-member parties and electoral-commission changes | Easier registration expands access but does not by itself establish independence of representatives; no separate new effective party-state integration or checking pair |
| 2014–2016 | Supreme-court merger and restoration of single-member districts | **Accepted as PS-RUS-04**; proportional seat arithmetic is not the basis |
| 2016–2019 | Higher party subsidies, later elections and new courts beginning operation | Finance continues PS-RUS-03; courts/elections operate existing rules. No new two-dimension transformation; routine control and alternation are not new (d) |

## 7. Annual construction and interpretation

`data_clean/regime_structural.csv` contains exactly 75 rows, 1945–2019 inclusive:

- `regime_change = 1` for the 30 ledger years, otherwise 0;
- `structural_change = 1` only in 1990, 1991, 2004 and 2016;
- `regime_event_id` carries the sequential annual RC-RUS ID and is empty in zero years;
- `structural_episode_id` appears only in each episode's principal threshold year.

The formal series measures changes in national political rules. The structural series
measures effective two-dimension transformations within three calendar years. Neither is
a democracy score, and structural persistence is not coded repeatedly.

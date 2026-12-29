# Uzbekistan Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The coding applies
`docs/Coding_Protocol.md` §§3–4.1 and `docs/STEP4_CODING_WORKFLOW.md` §§1–15 and
§17. The validated annual rows are merged into `data_clean/regime_structural.csv`,
the canonical panel. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.
Elections and succession are used as operative corroboration only, not as independent
structural dimensions.

## Result

- `RegimeChange = 1` in **30 country-years**: 1959, 1978–1979, 1981,
  1989–2004, 2007–2008, 2011–2012, and 2014–2019.
- `StructuralChange = 1` in **1990, 1991, 1997, 2005, 2009, 2011, and 2019 only**,
  for **PS-UZB-01 [1989,1990]**, **PS-UZB-02 [1990,1991]**,
  **PS-UZB-03 [1992,1997]**, **PS-UZB-04 [2002,2005]**,
  **PS-UZB-05 [2007,2009]**, **PS-UZB-06 [2011,2011]**, and
  **PS-UZB-07 [2019,2019]**.
- CCP chronology has explicit coverage in 1991–2019 and nine events: 1992 new;
  amendments in 1993, 2003, 2007, 2011, 2014, 2017, 2018, and 2019. The content
  extract has the first seven, omitting 2018 and 2019. Seven chronology event years
  enter the formal ledger on their constitutional content; 2018 is excluded as a
  local-self-government amendment but the year is accepted through a separate national
  public-control statute; 2019 is accepted on the official texts. Empty pre-1991 rows
  are missing coverage, not CCP non-events.
- The accepted structural episodes concern republican institutional and representative
  pluralization; direct presidential election plus party-state separation; operative
  constitutional review plus party-access regulation; bicameral checking plus durable
  permanent-party financing; parliamentary-opposition rights plus a reserved corporate
  representative channel; government accountability plus a changed presidential term;
  and cabinet approval plus restored direct territorial representation and expanded
  suffrage. None rests on personal continuity, economic performance, seat arithmetic
  alone, or persistence of an earlier transformation.

## Source register

S1 and S2 are candidate sources only. Their supplied Uzbekistan extracts were used
instead of reloading the full files. The original raw paths, rather than the temporary
extracts, are cited here. Official legal texts decide content and formal dates;
institutional records and actual operation decide effectiveness. CCP amendment rows
after 1992 reproduce the 1992 baseline through imputation and do not independently
prove content.

- **S1 — Comparative Constitutions Project, Chronology v6:** original raw file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  Uzbekistan has 75 chronology rows with an explicit coverage flag, but substantive
  coverage begins in 1991. Event IDs are retained below.
- **S2 — Comparative Constitutions Project, Content v3:** original raw file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with
  `pandas.read_stata(..., convert_categoricals=False)` for the supplied event extract;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  It contains seven UZB rows, 1992–2017, and no 2018 or 2019 row.
- **S3 — Pre-period and replacement constitutional baselines:** Presidential Library,
  [Uzbek SSR Constitution of 1937](https://www.prlib.ru/item/719340);
  [Uzbek SSR Constitution adopted 19 April 1978](https://www.prlib.ru/item/1416153);
  [1989 official publication](https://www.prlib.ru/books_collection/467111);
  Uzbekistan's constitutional portal, [1978 text record](https://constitution.uz/ru/list/articles?sa=X&ved=2ahUKEwjFi_7RwZXnAhUL_CoKHeL8ACMQ0gIwAHoECAIQBQ&page=4&per-page=10).
- **S4 — Early recall and judicial legislation:** Lex.uz, [1992 implementation act
  identifying the 19 November 1959 national-recall law and its 24 July 1979 revision](https://lex.uz/docs/55237?ONDATE=18.03.1992);
  [1993 implementation act identifying the judicial-organization law of
  27 November 1981](https://lex.uz/docs/133572);
  [primary-text catalogue identifying the 21 May 1959 judicial-organization law](https://docs.cntd.ru/document/901874555).
  The 30 July 1960 local-deputy recall act is separately identified in S4 and is
  outside national scope.
- **S5 — 1989 electoral reform and its operation:** University of Illinois Uzbek
  bibliography, [official-publication record of the Election Law of
  20 October 1989](https://uzbekbibliography.library.illinois.edu/Content/PDFs/12.1989.pdf.ocr_letopispechati.pdf);
  Garant, [nationally relevant all-Union constitutional redesign of 1 December 1988](https://constitution.garant.ru/history/ussr-rsfsr/1977/zakony/185466/);
  Inter-Parliamentary Union, [February 1990 Supreme Soviet election and 1994–1995
  successor legislature](http://archive.ipu.org/parline-e/reports/arc/2343_94.htm).
  The 1989 language law is a separate, excluded act:
  [Lex.uz, Law 3561-XI](https://lex.uz/ru/docs/108915).
- **S6 — 1990 presidency, sovereignty, constitutional supervision and government:**
  primary-text reproduction of [Law 4-XII of 24 March 1990 establishing the presidency](https://nrm.uz/contentf?doc=289807_zakon_respubliki_uzbekistan_ot_24_03_1990_g_n_4-xii_ob_uchrejdenii_posta_prezidenta_respubliki_uzbekistan_i_vnesenii_izmeneniy_i_dopolneniy_v_konstituciyu_(osnovnoy_zakon)_respubliki_uzbekistan&products=1_vse_zakonodatelstvo_uzbekistana);
  Lex.uz, [Declaration of Sovereignty of 20 June 1990](https://lex.uz/ru/docs/185389);
  [Law 93-XII on Constitutional Supervision](https://lex.uz/docs/96164?ONDATE=30.09.1991);
  [implementation order, including operation from 1 July 1990](https://www.lex.uz/uz/docs/140417?ONDATE=01.07.1990);
  [Law 156-XII of 1 November 1990 reorganizing executive authority](https://lex.uz/docs/957016);
  President of Uzbekistan, [record of Karimov's election by the Supreme Soviet on
  24 March 1990](https://www.president.uz/uz/lists/view/33).
- **S7 — 1991 associations, independence, referendum and presidential election:**
  Lex.uz, [Law 223-XII on Public Associations](https://lex.uz/docs/111827) and
  [its entry into force on 1 March 1991](https://lex.uz/uz/docs/235736);
  [Law 336-XII on the Foundations of State Independence](https://lex.uz/docs/127879);
  [Law 358-XII giving that act constitutional status](https://lex.uz/docs/139416);
  [Law 414-XII on Presidential Elections](https://lex.uz/docs/111840);
  [Law 417-XII on Referendum](https://lex.uz/ru/docs/75631);
  [Law 297-XII revising the Supreme Council's constitutional operation](https://lex.uz/docs/139785).
- **S8 — 1991 party-state separation:** Lex.uz, [Presidential Decree 237 of
  25 August 1991](https://lex.uz/docs/188455), immediately transferring national
  coercive institutions and ordering their departization, and
  [Decree 260 of 17 September 1991](https://lex.uz/ru/docs/188427?ONDATE=17.09.1991),
  immediately extending that prohibition to the state apparatus and education;
  CSCE, [December 1991 independence referendum and direct presidential election](https://www.csce.gov/sites/evo-subsites/csce.house.gov/files/migrated/uploads/2016/05/The-Referendum-on-Independence-and-Presidential-Elections-in-Uzbekistan.pdf).
- **S9 — 1992 Constitution and implementing political rules:** Lex.uz,
  [Constitution adopted 8 December 1992](https://lex.uz/docs/35869?ONDATE=08.12.1992%2000);
  [Law 494-XII of 4 January 1992 replacing the vice-presidency with a prime minister](https://www.lex.uz/docs/2524);
  S4's replacement general recall procedure.
- **S10 — 1993 formal amendment and national institutional statutes:** Lex.uz,
  [Law 989-XII of 28 December 1993 amending Constitution Article 77](https://lex.uz/uz/docs/47931?ONDATE=24.01.1994%2000);
  [Law 990-XII on Oliy Majlis Elections](https://www.lex.uz/acts/70553?ONDATE=20.08.1999%2000);
  [Law 924-XII on Courts](https://lex.uz/ru/docs/68417);
  [Law 820-XII on the Constitutional Court](https://lex.uz/docs/95543);
  [Law 818-XII on the Cabinet of Ministers](https://lex.uz/docs/11823).
- **S11 — 1994 parliamentary and electoral rules:** Lex.uz,
  [Constitutional Law 2011-XII on the Oliy Majlis](https://lex.uz/docs/160209);
  [Law 1051-XII on Guarantees of Citizens' Electoral Rights](https://lex.uz/docs/112104?ONDATE=26.06.2019);
  S5's IPU institutional record. Local election Law 1050-XII was screened separately:
  [official text](https://www.lex.uz/acts/67440).
- **S12 — 1995 institutions and excluded succession referendum:** Lex.uz,
  [Law 103-I on the Constitutional Court](https://lex.uz/docs/114131);
  [Law 66-I on the Status of Deputies](https://lex.uz/docs/114210);
  [Oliy Majlis Rules of 5 May 1995](https://www.lex.uz/docs/136082);
  [Resolution 25-I calling the 26 March 1995 referendum on the incumbent's term](https://lex.uz/docs/242433).
- **S13 — Constitutional Court operation and party regulation:** Lex.uz,
  [1996 implementation support for the Court](https://lex.uz/docs/388064);
  the Court's [5 July 1996 Rules](https://nrm.uz/contentf?doc=359514_reglament_konstitucionnogo_suda_respubliki_uzbekistan_(utverjden_resheniem_ks_ruz_ot_05_07_1996_g_n_1)&products=1_vse_zakonodatelstvo_uzbekistana);
  [25 February 1997 judgment exercising constitutional review](https://lex.uz/ru/docs/1251430);
  [Law 337-I of 26 December 1996 on Political Parties](https://lex.uz/docs/57033);
  [entry-into-force act 338-I](https://lex.uz/docs/51056);
  OSCE/ODIHR, [legal review identifying the 20,000-signature/eight-region registration rule and its operative party field](https://odihr.osce.org/sites/default/files/f/documents/1/1/561158_1.pdf).
- **S14 — 1997 Ombudsman and associations:** Lex.uz,
  [Law 392-I of 24 April 1997 establishing a parliamentary human-rights check](https://lex.uz/ru/docs/1940);
  [Law 421-I amending public-association and party rules](https://www.lex.uz/docs/36291).
- **S15 — 1998–2000 electoral administration and access:** Lex.uz,
  [Law 613-I of 30 April 1998 on the Central Election Commission](https://lex.uz/docs/9012);
  [Law 809-I of 19 August 1999 changing national election and referendum rules](https://www.lex.uz/ru/docs/22952);
  [Law 82-II of 26 May 2000 changing national electoral rules](https://www.lex.uz/ru/docs/43455);
  OSCE/ODIHR, [1999 parliamentary-election legal/operative review](https://aceproject.org/ero-en/regions/asia/UZ/uzbekistan-final-report-parliamentary-elections-of/view).
- **S16 — 2001–2002 referendum and national institutional rules:** Lex.uz,
  [Law 265-II of 30 August 2001 replacing the Referendum Law](https://lex.uz/docs/82205);
  [Law 257-II of 29 August 2001 on the Procuracy](https://www.lex.uz/acts/105533);
  [Constitutional Law 350-II of 4 April 2002 implementing the referendum and allocating state authority](https://lex.uz/ru/docs/51399);
  [Constitutional Law 432-II on the Senate](https://lex.uz/docs/52006);
  [Constitutional Law 434-II on the Legislative Chamber](https://lex.uz/docs/52069).
- **S17 — 2003 constitutional and parliamentary implementation:** Lex.uz,
  [Law 470-II of 24 April 2003 amending the Constitution](https://lex.uz/docs/48063);
  [Law 522-II, Legislative Chamber Rules](https://www.lex.uz/ru/docs/40283);
  [Law 523-II, Senate Rules](https://lex.uz/ru/mact/60217);
  [Law 518-II amending the Oliy Majlis election statute](https://www.lex.uz/uz/acts/71045);
  [Law 524-II replacing the Cabinet statute](https://www.lex.uz/ru/docs/52278).
- **S18 — 2004 party finance and institutional legislation:** Lex.uz,
  [Law 617-II of 30 April 2004 on Financing Political Parties](https://lex.uz/docs/168377);
  [Law 621-II changing association, party and related rules](https://lex.uz/ru/docs/206712);
  [Law 714-II changing electoral and association rules](https://lex.uz/docs/389228);
  [Law 669-II replacing the Ombudsman statute](https://lex.uz/docs/276155);
  [Law 704-II on national deputies' and senators' status](https://www.lex.uz/mact/486437);
  [Law 708-II on recall of national and local representatives](https://lex.uz/docs/504006).
- **S19 — Operative bicameralism and permanent-party finance:** Lex.uz,
  [Senate Resolution 1-I recording its first sitting on 27 January 2005](https://lex.uz/uz/docs/5229794);
  [Cabinet Resolution 86 of 16 March 2005 establishing annual allocation, transfer,
  reporting and control of state support for parties' statutory activity](https://lex.uz/ru/docs/641795);
  US State Department, [2005 institutional account of that financing mechanism](https://2009-2017.state.gov/j/drl/rls/hrrpt/2005/61684.htm);
  IPU, [2005 Senate formation record](https://data.ipu.org/election-summary/HTML/2344_05.htm).
- **S20 — 2007 party/parliamentary and constitutional reforms:** Lex.uz,
  [Constitutional Law ZRU-88 of 11 April 2007](https://lex.uz/docs/1164598?type=pdf),
  establishing operative opposition rights, parliamentary appointment and confidence
  procedures from 1 January 2008;
  [Law ZRU-89 amending the President's constitutional position](https://lex.uz/docs/1164976?type=pdf).
- **S21 — 2008 representation reform and 2009 operation:** Lex.uz,
  [Law ZRU-194 of 25 December 2008](https://lex.uz/ru/docs/1421433),
  effective 1 July 2009 and assigning 15 Legislative Chamber mandates to the
  Ecological Movement; IPU, [2014 record confirming the operative indirect ecological
  channel](https://data.ipu.org/parliament/UZ/UZ-LC01/election/UZ-LC01-E20141221);
  Uzbekistan Parliament's [institutional election history](https://parliament.gov.uz/en/tags/ozbekiston-parlamenti).
- **S22 — 2011 constitutional package:** Lex.uz,
  [Law ZRU-284 of 18 April 2011](https://lex.uz/ru/docs/1773893),
  changing prime-ministerial nomination, cabinet responsibility, no-confidence,
  dissolution and succession;
  [Law ZRU-285 implementing it](https://lex.uz/docs/1774388);
  [Law ZRU-305 of 12 December 2011 reducing the presidential term from seven to five
  years and applying it to the subsequently elected President](https://www.lex.uz/docs/2216248);
  [Law ZRU-306 supplying corresponding statutory rules](https://www.lex.uz/ru/docs/2216278).
- **S23 — 2012–2016 electoral, transparency and checking statutes:** Lex.uz,
  [Law ZRU-340 of 19 December 2012](https://lex.uz/docs/2103581),
  changing national candidacy, campaigning, voting and electoral-administration rules;
  [Law ZRU-369 of 5 May 2014 on transparency of state authority](https://lex.uz/docs/2381138);
  [Law ZRU-396 of 29 December 2015](https://lex.uz/docs/2851503),
  changing national electoral competition and party-finance mechanisms;
  [Law ZRU-403 of 11 April 2016 on Parliamentary Control](https://lex.uz/docs/2929475);
  [2 May 2016 implementation plan](https://lex.uz/docs/3209469) and
  [a 2016 parliamentary inquiry](https://lex.uz/docs/3104988).
- **S24 — 2014 constitutional reallocation and CEC operation:** Lex.uz,
  [Law ZRU-366 of 16 April 2014](https://lex.uz/acts/2371165),
  establishing parliamentary control, government reporting and a permanent,
  chamber-elected CEC;
  [Law ZRU-367 implementing those changes](https://lex.uz/ru/docs/2371371).
- **S25 — 2017 judicial and constitutional adjudication:** Lex.uz,
  [Law ZRU-426 of 6 April 2017](https://lex.uz/docs/3154851),
  merging the supreme courts and creating the Supreme Judicial Council;
  [Law ZRU-427 on the Supreme Judicial Council](https://lex.uz/acts/3153671);
  [Law ZRU-430 of 31 May 2017](https://lex.uz/docs/3221491),
  changing Court nomination, preliminary treaty review and annual reporting;
  [replacement Law ZRU-431 on the Constitutional Court](https://www.lex.uz/ru/docs/3221765).
  Local-government Law ZRU-439 was screened separately:
  [official consolidated record](https://lex.uz/ru/docs/112168).
- **S26 — 2018 local amendment and separate national public-control act:** Lex.uz,
  [Law ZRU-498 of 15 October 2018](https://lex.uz/docs/3988131),
  confined to citizens' self-government and aksakal elections;
  [Law ZRU-474 of 12 April 2018 on Public Control](https://lex.uz/docs/3679099),
  creating national rights, duties, inquiry and response mechanisms.
- **S27 — 2019 government, electoral, franchise and audit reforms:** Lex.uz,
  [Law ZRU-527 of 5 March 2019](https://lex.uz/docs/4227181),
  effective 1 April and requiring Legislative Chamber approval of cabinet nominees;
  [Law ZRU-544 of 25 June 2019 adopting the Electoral Code](https://lex.uz/ru/docs/4386822);
  [Law ZRU-563 of 4 September 2019](https://lex.uz/docs/4497117),
  changing succession, prisoner voting, referendum and representative rules;
  [Law ZRU-546 of 1 July 2019 on the Audit Chamber](https://lex.uz/docs/4394326);
  [Law ZRU-522 of 18 February 2019 changing national security-service appointment and Senate consent](https://lex.uz/ru/docs/4502443).
- **S28 — 2019 operative representation and cabinet evidence:** IPU,
  [22 December 2019 election under the new Code, abolishing the reserved ecological
  channel and restoring all 150 seats to direct territorial selection](https://data.ipu.org/parliament/UZ/UZ-LC01/election/UZ-LC01-E20191222);
  National News Agency, [2019 account of the new ministerial-approval rule](https://uza.uz/ru/posts/vybory-v-zakonodatelnuyu-palatu-oliy-mazhlisa-2019-goda-novy-16-12-2019);
  contemporaneous [22 January 2020 approval of cabinet nominees](https://www.gazeta.uz/ru/2020/01/22/cabinet/),
  used only as corroboration of the capacity established in April 2019;
  [report of prisoner voting in the December 2019 election](https://for.kg/news-628558-en).

## 1. Continuity, national scope and formal dating

UZB is one continuous panel country covering the Uzbek SSR's operative order, the
1990 sovereignty transition, 1991 independence, the 1992 Constitution and later
orders. The 1937 Constitution is a pre-period baseline, not an event redated to 1945.
It supplies the Supreme Soviet, Presidium, Council of Ministers, judicial, franchise
and candidacy baseline (S3). The 1978 text replaces that order within the same series.
The 1992 Constitution is another replacement, not another panel country.

USSR-to-Uzbekistan succession is distinct from RUS. All-Union acts were screened but
were not copied. Measures only reorganizing central USSR organs are not UZB events
because Uzbek SSR delegates participated. The nationally relevant 1988 all-Union
redesign is assessed together with the Uzbek SSR's own 20 October 1989 election law,
not substituted for it. The 1977 USSR Constitution is context for the operative 1978
Uzbek text. The 1990 sovereignty declaration and the August/September 1991 independence
acts establish the republic's controlling legal supremacy; thereafter the panel follows
Uzbekistan rather than USSR/RUS (S3–S9).

A formal event requires a new general rule directly governing national political access
or authority. Local offices and self-government, territorial rules, rights or policy
without a national access/checking component, ordinary criminal/civil procedure,
technical administration, individual succession and failed proposals are excluded.
National party registration and competition, permanent-party finance, national
selection and tenure, executive-legislative authority, emergency/decree powers,
constitutional adjudication, ombudsman, audit and substantive parliamentary checking
qualify. Formal promulgation or official entry into force controls the annual code;
operative implementation separately controls StructuralChange.

## 2. Accepted formal-event ledger

“Non-event” means CCP records no constitutional event in a covered year. “No CCP
coverage” is used before 1991. Multiple qualifying acts collapse into one annual ID.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-UZB-01 | 1959 | No CCP coverage | General judicial-organization rules supplied national judicial selection, organization and authority; the 19 November law supplied a general procedure for recalling Supreme Soviet deputies | S4 |
| RC-UZB-02 | 1978 | No CCP coverage | Replacement Uzbek SSR Constitution and implementing election act recast national franchise, candidacy, Supreme Soviet selection/authority, executive composition, judicial selection, procuracy and amendment rules | S3, S5 |
| RC-UZB-03 | 1979 | No CCP coverage | The 24 July revision replaced the general national deputy-recall procedure | S4 |
| RC-UZB-04 | 1981 | No CCP coverage | The 27 November judicial-organization statute replaced general court organization, judicial selection/tenure and related authority | S4 |
| RC-UZB-05 | 1989 | No CCP coverage | The 20 October republican election law supplied new national nomination, competitive-candidacy and representative-selection rules in conjunction with the nationally applicable all-Union redesign | S5 |
| RC-UZB-06 | 1990 | No CCP coverage | Law 4-XII created the republican presidency; the sovereignty declaration allocated constitutional authority to the republic; Law 93-XII created constitutional supervision; Law 156-XII recast presidential, cabinet, legislative-appointment, decree and emergency authority | S6 |
| RC-UZB-07 | 1991 | CCP non-event | Independence acquired constitutional status; public-association, referendum and presidential-election statutes supplied national party access, lawmaking access and direct selection; Supreme Soviet revisions and operative departization changed national authority and party-state relations | S1, S2, S7, S8 |
| RC-UZB-08 | 1992 | New, evntid 1053 | Replacement Constitution recast national selection, presidential tenure/succession, legislative authority, parties, emergency/decree powers and constitutional adjudication; separate prime-minister and recall acts supplied general national rules | S1, S2, S9 |
| RC-UZB-09 | 1993 | Amendment, evntid 3990 | Law 989-XII changed Constitution Article 77's rule for determining Oliy Majlis composition; new election, court, Constitutional Court and Cabinet statutes supplied general national selection and institutional authority | S1, S2, S10 |
| RC-UZB-10 | 1994 | CCP non-event | Constitutional Law 2011-XII supplied Oliy Majlis composition, authority and procedure; Law 1051-XII supplied national electoral rights, candidacy, administration and judicial protection | S1, S2, S11 |
| RC-UZB-11 | 1995 | CCP non-event | Law 103-I supplied general Constitutional Court jurisdiction, appointment, standing and decision rules; the deputy-status act and parliamentary rules supplied national tenure and substantive checking rules | S1, S2, S12 |
| RC-UZB-12 | 1996 | CCP non-event | Law 337-I replaced national party creation, registration, nationwide organization, rights, finance, suspension and dissolution rules | S1, S2, S13 |
| RC-UZB-13 | 1997 | CCP non-event | Law 392-I created a national Ombudsman with parliamentary-control authority; Law 421-I changed public-association and party operation and termination rules | S1, S2, S14 |
| RC-UZB-14 | 1998 | CCP non-event | Law 613-I supplied the national CEC's composition, appointment, tenure and authority; related amendments changed national electoral administration and competition | S1, S2, S15 |
| RC-UZB-15 | 1999 | CCP non-event | Law 809-I changed national presidential/parliamentary and referendum rules, including access, commission and campaign provisions | S1, S2, S15 |
| RC-UZB-16 | 2000 | CCP non-event | Law 82-II changed national presidential/parliamentary selection and associated electoral rights and administration | S1, S2, S15 |
| RC-UZB-17 | 2001 | CCP non-event | Law 265-II replaced national referendum initiation, administration and decision rules; Law 257-II supplied general national procuratorial organization and supervisory authority | S1, S2, S16 |
| RC-UZB-18 | 2002 | CCP non-event | Constitutional Law 350-II implemented the referendum by establishing bicameral organization and a seven-year presidential term; Laws 432-II and 434-II supplied the chambers' selection, composition, authority and checking rules | S1, S2, S16 |
| RC-UZB-19 | 2003 | Amendment, evntid 3991 | Law 470-II recast bicameral selection, legislative authority, presidential tenure, emergency, judicial and government rules; replacement chamber, election and Cabinet acts supplied general implementing rules | S1, S2, S17 |
| RC-UZB-20 | 2004 | CCP non-event | Law 617-II created durable public financing of permanent parties' statutory activity and related campaign finance, reporting and control; Laws 621-II/714-II changed association, party and electoral access; the Ombudsman and national-status/recall acts changed checking and tenure | S1, S2, S18 |
| RC-UZB-21 | 2007 | Amendment, evntid 3992 | ZRU-88 established parliamentary-opposition, prime-ministerial appointment and confidence rules; ZRU-89 changed the President's position and relations with other state organs | S1, S2, S20 |
| RC-UZB-22 | 2008 | CCP non-event | ZRU-194 changed Legislative Chamber selection by adding a distinct Ecological Movement channel, its representative relationship and recall mechanism | S1, S2, S21 |
| RC-UZB-23 | 2011 | Amendment, evntid 3994 | ZRU-284 recast prime-ministerial nomination, cabinet responsibility, no-confidence, dissolution and succession; ZRU-305/306 changed presidential tenure and corresponding statutory rules | S1, S2, S22 |
| RC-UZB-24 | 2012 | CCP non-event | ZRU-340 changed national electoral competition, campaigning, early voting and electoral administration | S1, S2, S23 |
| RC-UZB-25 | 2014 | Amendment, evntid 10011 | ZRU-366 established parliamentary control, annual government reporting and a permanent chamber-elected CEC, and recast executive authority; ZRU-367 supplied implementing rules; ZRU-369 supplied general transparency obligations for state authority | S1, S2, S23, S24 |
| RC-UZB-26 | 2015 | CCP non-event | ZRU-396 changed national presidential/parliamentary electoral competition, campaign access and durable party-finance administration | S1, S2, S23 |
| RC-UZB-27 | 2016 | CCP non-event | ZRU-403 supplied a general parliamentary-control regime, including inquiries, investigations, responses and a procuracy-control commission | S1, S2, S23 |
| RC-UZB-28 | 2017 | Amendment, evntid 10103 | ZRU-426/427 transferred judicial governance and merged the supreme courts; ZRU-430/431 changed Constitutional Court nomination, jurisdiction, preliminary review and reporting | S1, S2, S25 |
| RC-UZB-29 | 2018 | CCP amendment excluded; separate statute accepted | ZRU-498 is local-only. ZRU-474 independently created a general national public-control regime with inquiry, information, response and judicial-review rights | S1, S2, S26 |
| RC-UZB-30 | 2019 | Amendment, evntid 10365, chronology-only | ZRU-527 required legislative approval of cabinet nominees and quarterly reporting; the Electoral Code restored direct territorial selection throughout the lower chamber; ZRU-563 changed succession, prisoner franchise, referendum and representative rules; ZRU-546 and ZRU-522 changed national audit and appointment/Senate-consent rules | S1, S2, S27, S28 |

All other years have `regime_change = 0`.

## 3. Complete CCP disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1992 new, evntid 1053 | **Accepted — RC-UZB-08:** replacement national access, selection, tenure, authority and checking rules. S2 has substantive 1992 coding. |
| 1993 amendment, evntid 3990 | **Accepted — RC-UZB-09:** Law 989-XII removed the fixed constitutional number and changed the rule for composing the national legislature; separate national statutes collapse into the same annual event. S2's later content is imputed from 1992 and is not the legal basis. |
| 2003 amendment, evntid 3991 | **Accepted — RC-UZB-19:** Law 470-II directly replaces bicameral, presidential, emergency, judicial and governmental rules. |
| 2007 amendment, evntid 3992 | **Accepted — RC-UZB-21:** ZRU-88/89 directly change national executive-legislative and party-checking authority. |
| 2011 amendment, evntid 3994 | **Accepted — RC-UZB-23:** ZRU-284 and ZRU-305 directly change national government responsibility, succession and presidential tenure. |
| 2014 amendment, evntid 10011 | **Accepted — RC-UZB-25:** ZRU-366 directly changes parliamentary control, executive authority and CEC selection/permanence. |
| 2017 amendment, evntid 10103 | **Accepted — RC-UZB-28:** ZRU-426 and ZRU-430 directly change national judicial governance and constitutional adjudication. Local-government ZRU-439 is not the qualifying component. |
| 2018 amendment, evntid 10364, chronology-only | **CCP amendment excluded; annual event accepted separately as RC-UZB-29:** ZRU-498 concerns only self-government and aksakal selection; ZRU-474 supplies the qualifying national rule. |
| 2019 amendment, evntid 10365, chronology-only | **Accepted — RC-UZB-30:** ZRU-527 and ZRU-563 directly change cabinet formation, succession, national franchise and representative selection. |

This accounts for all nine chronology events and all seven content rows. The 2018 and
2019 events are preserved rather than dropped because content omits them. Every covered
non-event year was screened for national electoral, party/party-finance,
constitutional/judicial, emergency and parliamentary-checking instruments.

## 4. Additional candidates and rejected formal acts

| Candidate/year(s) | Decision |
|---|---|
| 1937 Uzbek SSR Constitution | Pre-period baseline; not redated into 1945 (S3). |
| 1945–1958 | No additional qualifying national act was established from the baseline, recall/judicial and institutional records screened. Missing CCP coverage does not create an inference of no event. |
| 1960 local-deputy recall | Excluded as subnational-only; the separate 1959 national act is accepted (S4). |
| 1978–1979 implementing and recall acts | 1978 collapses with the replacement Constitution; the distinct general 1979 recall revision is separately accepted. |
| 1989 language law | Language/public-policy content does not directly change national political access or authority; excluded. The separate 20 October election law is accepted (S5). |
| 1990 land, property, economic and administrative acts | Policy/administration without a qualifying national political component; excluded. Presidency, sovereignty, supervision and executive-authority acts are accepted (S6). |
| Karimov's 1990 indirect and 1991 direct personal elections | Personal succession under existing rules is not a separate event. The 1990 office-creation and 1991 general selection statute are the formal acts (S6–S8). |
| 1993 local-government Law 913-XII | Local offices/devolution alone are excluded; the year's accepted national acts are separately identified (S10). |
| 1994 local-election Law 1050-XII | Subnational selection alone is excluded; national Oliy Majlis and electoral-rights statutes qualify (S11). |
| 1995 referendum extending Karimov's term to 2000 | Individual continuation, not a new general succession or tenure rule; excluded. Court, status and parliamentary acts are separately accepted (S12). |
| 2000 referendum extending incumbent officeholder arrangements | Individual/transitional continuity alone is excluded; Law 82-II supplies the qualifying general electoral change (S15). |
| Annual budgets, including later party-finance appropriations | Annual implementation is not a new general rule; the 2004 permanent mechanism and substantive 2015 amendment are accepted instead (S18, S19, S23). |
| 2005–2010 administrative/election implementation and the 2010 reform Concept | Routine operation and a policy program without itself creating a new general rule are excluded. Constitutional ZRU-88 is dated formally to 2007 although effective in 2008 (S20). |
| 2013 self-government and local institutional amendments | Subnational-only; no national component established. |
| 2016 Karimov succession and Mirziyoyev's appointment/election | Individual succession under existing rules; excluded. ZRU-403 is separately accepted (S23). |
| 2017 local-government ZRU-439 | Local appointment/devolution only; it does not supply an additional formal event. National judicial acts qualify (S25). |
| 2018 ZRU-498 | Local self-government/aksakal selection only; the CCP amendment is excluded. National ZRU-474 is independently accepted (S26). |
| 2019 provisions commencing in 2020 | Formal acts remain dated to 2019 under their publication/adoption provisions. Delayed operation is not redated formally and is not used to create a structural event retroactively (S27). |

## 5. Accepted StructuralChange episodes

### PS-UZB-01 — process interval [1989,1990], effective pair 1990–1990, principal year 1990

**Confidence: medium-high. Direction: expanded institutional and representative
pluralism, with continuing party dominance.** The episode does not assert democratic
completion.

#### Dimension (a): separation/checking — new republican presidency and constitutional supervision

- **Legal anchors:** Law 4-XII created the presidency and its national authority;
  Law 93-XII created a Constitutional Supervision Committee elected by the Supreme
  Soviet; Law 156-XII subsequently recast the presidential/cabinet and legislative
  appointment relationship (S6).
- **Effective date:** **1990**, including the presidency's operation from 24 March and
  the supervision regime's operative phase from 1 July.
- **Operative evidence:** the Supreme Soviet actually elected the President on
  24 March; the implementation act brought the Committee's constitutional-supervision
  functions into operation. These are institutional acts, not economic or electoral
  outcome evidence (S6).

#### Dimension (b): independence of representation — competitive national nomination and selection

- **Legal anchor:** the 20 October 1989 Uzbek SSR election law, assessed with the
  nationally relevant 1988 all-Union redesign, supplied competitive nomination and
  direct representative selection (S5).
- **Effective date:** **1990**, when the new Supreme Soviet was selected.
- **Operative evidence:** the February 1990 election and the resulting 12th Supreme
  Soviet actually operated and constituted the presidency. The election corroborates
  the changed representative rule; winners and seat shares do not supply the dimension
  (S5, S6).

The effective years satisfy `1990 - 1990 = 0`. The process interval retains the 1989
legal anchor. An interpretation emphasizing only the election law without an operative
new institutional capacity would leave one dimension; the operative presidency and
constitutional-supervision implementation resolve it.

### PS-UZB-02 — process interval [1990,1991], effective pair 1991–1991, principal year 1991

**Confidence: medium-high. Direction: direct electoral control and party-state
separation, with no claim of lasting pluralism.**

#### Dimension (c): party-state relationship — operative departization

- **Legal anchors:** Decrees 237 and 260 ordered departization of the security,
  interior, procuracy, justice and broader state/education apparatus and prohibited new
  party organizational structures in them (S8).
- **Effective date:** **25 August and 17 September 1991**, immediately upon signature.
- **Operative evidence:** the decrees directly reorganized institutional jurisdiction
  and required dissolution/prohibition of party structures and measures for affected
  personnel. They supply organizational implementation rather than a later election
  inference (S8).

#### Dimension (d): control of rulers — direct national presidential selection

- **Legal anchor:** Law 414-XII supplied direct popular selection of the President,
  replacing selection solely by the Supreme Soviet (S7).
- **Effective date:** **29 December 1991**, when direct election became operative.
- **Operative evidence:** the presidential election was actually held under that rule
  alongside the independence referendum. It corroborates the new electoral control;
  Karimov's personal victory is not a separate dimension (S7, S8).

The effective years satisfy `1991 - 1991 = 0`. The 1990 presidency is process context,
not a reused 1990 (a) dimension.

### PS-UZB-03 — process interval [1992,1997], effective pair 1996–1997, principal year 1997

**Confidence: medium-high. Direction: institutionalized constitutional checking combined
with restrictive national party access.** The long process interval reflects delayed
implementation; only the effective pair is used for the three-year test.

#### Dimension (a): separation/checking — operative Constitutional Court

- **Legal anchors:** the 1992 Constitution supplied review of legislative and executive
  acts; Law 103-I of 30 August 1995 replaced the 1993 framework and supplied general
  jurisdiction, appointment, standing and decision rules (S9, S12).
- **Effective date:** **1996**, when the Court adopted its Rules and operated under the
  new framework.
- **Operative evidence:** implementation support, the 5 July 1996 Rules and the
  25 February 1997 judgment show actual organization and exercise of constitutional
  review. The 1997 judgment corroborates the 1996 operative institution; no delayed
  promulgation pair is used (S13).

#### Dimension (b): independence of representation — operative party-access/exclusion regime

- **Legal anchor:** Law 337-I of 26 December 1996 replaced party registration and
  operation, requiring nationwide organizational support and regulating suspension and
  dissolution (S13).
- **Effective date:** **7 January 1997**, on official publication under its implementing
  act.
- **Operative evidence:** registration under the new general regime determined which
  permanent organizations could participate in national representative competition;
  the operative party field and the 20,000-signature/eight-region requirement are
  documented in the legal/institutional review. Exclusion and organizational dependence,
  not party seat arithmetic, supply the dimension (S13, S15).

The effective years satisfy `1997 - 1996 = 1`; **1997** is the second-dimension year.
The 1992 formal replacement alone does not establish this episode.

### PS-UZB-04 — process interval [2002,2005], effective pair 2005–2005, principal year 2005

**Confidence: high. Direction: mixed—new bicameral checking and rule-based integration
of multiple permanent parties into state finance.**

#### Dimension (a): separation/checking — operative bicameral legislature

- **Legal anchors:** Constitutional Law 350-II, Law 470-II and the two chamber statutes
  created separate Legislative Chamber and Senate selection, legislative, appointment,
  treaty, emergency and oversight authority (S16, S17).
- **Effective date:** **January 2005**, when the chambers began operating separately.
- **Operative evidence:** the Senate's first sitting on 27 January 2005 and its formal
  agenda show actual institution and operation under the new allocation (S19).

#### Dimension (c): party-state relationship — durable financing of permanent party organizations

- **Legal anchor:** Law 617-II of 30 April 2004 created annual state funding for
  parties' continuing statutory activity, with allocation, transfer, reporting and audit
  rules (S18).
- **Effective date:** **16 March 2005**, when Cabinet Resolution 86 put the annual
  financing procedure into operation.
- **Operative evidence:** the Resolution assigns recurring annual amounts, Ministry of
  Justice allocation and Ministry of Finance transfers to party bank accounts. This is
  ordinary permanent activity, not candidate reimbursement or a one-off campaign grant.
  Actual operation and control are documented (S19).

The effective years satisfy `2005 - 2005 = 0`. The earlier presidential-term change is
not needed for the pair, and later annual appropriations do not create rolling episodes.

### PS-UZB-05 — process interval [2007,2009], effective pair 2008–2009, principal year 2009

**Confidence: medium-high. Direction: mixed—expanded operative parliamentary-opposition
checks but reduced uniformity of direct national representation.**

#### Dimension (a): separation/checking — operative party/opposition checking

- **Legal anchor:** ZRU-88 of 11 April 2007 created guaranteed opposition committee,
  alternative-text, government-question and parliamentary-inquiry rights and new
  prime-ministerial consultation/confidence procedures (S20).
- **Effective date:** **1 January 2008**, the act's express commencement date.
- **Operative evidence:** the new permanent party-fraction/opposition machinery operated
  in the Legislative Chamber under the act and parliamentary rules. These are new
  institutional capacities, not a routine parliamentary vote (S20, S21).

#### Dimension (b): independence of representation — separate ecological/corporate channel

- **Legal anchor:** ZRU-194 of 25 December 2008 required 135 deputies elected in direct
  territorial districts and 15 selected from the Ecological Movement, with a separate
  organizational link and recall rule (S21).
- **Effective date:** **2009**, following the act's 1 July commencement and its operation
  in the new legislature.
- **Operative evidence:** the ecological channel actually supplied 15 national deputies;
  later parliamentary records confirm its operation. The dimension rests on a distinct
  selection and representative relationship, not the number 15 or resulting party
  shares (S21).

The effective years satisfy `2009 - 2008 = 1`; **2009** is the second-dimension year.
The formal 2007 event is not used as a substitute for 2008 implementation.

### PS-UZB-06 — process interval [2011,2011], effective pair 2011–2011, principal year 2011

**Confidence: medium-high. Direction: expanded legislative control of government and a
new limit on the duration of future presidential mandates.**

#### Dimension (a): separation/checking — government formation and no-confidence

- **Legal anchor:** ZRU-284 of 18 April 2011 gave the largest parliamentary party a
  nomination role, required both chambers' approval, instituted a two-thirds
  no-confidence mechanism with cabinet resignation, and revised dissolution and
  succession arrangements (S22).
- **Effective date:** **19 April 2011**, upon official publication.
- **Operative evidence:** ZRU-285 inserted the new procedures into the cabinet and
  parliamentary framework, making nomination, hearing and no-confidence powers
  operative. A later routine appointment is corroboration only (S22).

#### Dimension (d): control of rulers — changed presidential tenure rule

- **Legal anchor:** ZRU-305 of 12 December 2011 reduced the presidential term from seven
  to five years and expressly applied it to the President elected after entry into force;
  ZRU-306 supplied corresponding statutory changes (S22).
- **Effective date:** **28 December 2011**, when publication created the binding rule for
  future presidential eligibility and tenure.
- **Operative evidence:** the rule is self-executing as to the legal capacity of the next
  presidency. Its application to the 2015 election is corroboration and an alternative
  factual milestone, but does not move the effective threshold to 2015 (S22).

The effective years satisfy `2011 - 2011 = 0`. No inference is drawn from the incumbent's
personal continuity.

### PS-UZB-07 — process interval [2019,2019], effective pair 2019–2019, principal year 2019

**Confidence: high. Direction: expanded legislative checking, restored direct territorial
representation and broader national suffrage.**

#### Dimension (a): separation/checking — legislative approval of cabinet nominees

- **Legal anchor:** ZRU-527 of 5 March 2019 required Legislative Chamber consideration
  and approval of prime-ministerial nominees for cabinet membership before presidential
  appointment and required quarterly government reporting (S27).
- **Effective date:** **1 April 2019**, its express commencement date.
- **Operative evidence:** the new procedure governed ministerial selection; the actual
  January 2020 approval of nominees corroborates operation of the capacity created in
  April. That later operation is not used to create a 2020 row (S27, S28).

#### Dimension (b): independence of representation — direct territorial restoration and expanded suffrage

- **Legal anchors:** the Electoral Code adopted by ZRU-544 ended the special ecological
  selection channel and supplied 150 directly elected territorial deputies; ZRU-563
  removed the blanket exclusion of prisoners whose offenses were not grave or especially
  grave and changed related representative rules (S27).
- **Effective date:** **22 December 2019**, when the new representative and franchise
  rules operated nationally.
- **Operative evidence:** the election was conducted under the new Code without reserved
  ecological mandates; all 150 lower-chamber seats were filled through the direct
  territorial system. Prisoner voting under the revised franchise is also documented.
  Election outcomes and party shares do not supply the dimension (S28).

The effective years satisfy `2019 - 2019 = 0`. Cabinet approval and representative
selection are independent substantive effects, not two labels for one act.

## 6. Rejected StructuralChange windows

| Window/candidate | Reason |
|---|---|
| 1945–1958 recall/judicial baseline | National formal rules exist, but no two different effective dimensions within the rule were established; routine institutional operation does not create an episode. |
| 1978–1981 replacement and institutional statutes | Formal national change is established, but not a supported two-dimension effective transformation. Party-state and representative continuity cannot be inferred from the new text alone. |
| 1989–1991 | Separated into PS-UZB-01 and PS-UZB-02 using new operative changes; continuing institutions are not reused as rolling dimensions. |
| 1992–1995 Constitution and Court legislation | The Constitution supplies formal candidates, but the Court's delayed implementation must be used. The 1992 term-limit (d) and 1995 Court promulgation do not bridge the effective gap; no 1992 flag is inferred from adoption alone. |
| 1995 referendum and Court operation | Individual continuation of Karimov is excluded from (d). Court operation is (a); no independent second dimension is supplied by the referendum. |
| 1996–1999 party law, CEC and elections | PS-UZB-03 uses (a)+(b). CEC legislation and routine 1999 elections do not create another pair; access expansion alone is not automatically independent representation. |
| 2000 referendum | Incumbent/transitional continuation does not create (d); no separate effective pair is established. |
| 2002–2005 bicameralism and presidential term | The effective bicameral institution arrived in 2005. The 2002 term change is not used to evade the effective-window rule. PS-UZB-04 instead uses independently operative 2005 bicameral checking and party finance. |
| 2004–2007 party finance and party roles | Durable party finance became operative in PS-UZB-04; continuing payments are persistence. Later party/parliamentary changes require a different dimension and are assessed in PS-UZB-05. |
| 2007–2009 party checks and ecological seats | Accepted as PS-UZB-05 because the dimensions differ and operative years satisfy the window. Seat arithmetic alone would fail; the separate selection/recall relationship is essential. |
| 2011–2014 government checks and CEC reform | Government formation/no-confidence is (a); CEC selection/permanence and parliamentary control are also (a). The 2011 presidential-term change supplies (d) only for PS-UZB-06 and does not make every later checking reform a new episode. |
| 2014–2016 CEC, transparency, electoral and parliamentary-control statutes | Parliamentary control, transparency and CEC authority are repeated (a) evidence; campaign/party-finance changes do not establish a new independent (c) transformation comparable to the 2004 permanent mechanism. No supported second dimension. |
| 2016 presidential succession | Personal succession under existing rules is not a change in control of rulers and cannot supply (d). |
| 2017–2018 judicial reform and public control | Judicial-governance and constitutional-review changes remain (a); public control is another checking mechanism, not a separate dimension. No (b), (c) or (d) pair is established. |
| 2019 delayed provisions and 2020 operation | Persistence and delayed implementation do not create a new event. PS-UZB-07 uses only the independently effective 2019 cabinet-approval and representative/franchise changes. |

## 7. Annual-file construction and interpretation

The UZB rows in `data_clean/regime_structural.csv` have the exact schema
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.
It contains one UZB row for every ordered year 1945–2019. Formal positive years carry
sequential `RC-UZB-01` through `RC-UZB-30`, matching the ledger; zero formal rows have
empty formal IDs. Structural ones appear only in 1990, 1991, 1997, 2005, 2009, 2011 and
2019 and carry sequential `PS-UZB-01` through `PS-UZB-07`, linked to the accepted
episodes above. All other structural rows are zero with empty structural IDs.

Formal dates do not migrate to operative years: 2007 remains the formal year for ZRU-88
although its operative dimension begins in 2008; the 1996 party statute is a formal 1996
event although the structural pair uses its 1997 operation. A structural one identifies
the second dimension's principal year, not every process or persistence year.

## 8. Validation

A local `python3` assertion check on the deliverables passed: exact six-column schema;
75 ordered UZB rows for 1945–2019 with no duplicate country-year; binary flags; empty
IDs on corresponding zero rows; 30 formal events with sequential ledger-matching IDs;
seven structural principal years with sequential note-linked IDs; all nine CCP event
IDs disposed, including chronology-only 2018/2019; and all seven effective pairs satisfy
`end-start <= 2`. The note's formal/structural counts were checked against the annual
rows, and source-link syntax was checked. No canonical merge was performed.

Review-sensitive judgments are the 1990 and 1991 separation of overlapping transition
episodes, the use of the party law's 1997 operation in PS-UZB-03, the mixed direction of
permanent-party integration in 2005 and ecological selection in 2009, the prospective
presidential-term rule's 2011 effective date, and the independent 2019 cabinet-approval
and representative/franchise effects.

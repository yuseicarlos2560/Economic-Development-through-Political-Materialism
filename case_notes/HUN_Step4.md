# Hungary Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status:** calibration pending user review. The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel. `StructuralChange` is the episode-level label for the panel's `power_structure` variable. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **38 country-years**: 1945, 1946, 1947, 1949, 1950, 1953, 1958, 1966, 1970, 1972, 1975, 1976, 1983, 1984, 1985, 1987, 1989, 1990, 1993, 1994, 1995, 1997, 2000, 2001, 2002, 2003, 2004, 2006, 2009, 2010, 2011, 2012, 2013, 2014, 2016, 2017, 2018, and 2019.
- `StructuralChange = 1` in **1946, 1949, 1990, and 2011**, for **PS-HUN-01 [1945,1946]**, **PS-HUN-02 [1947,1949]**, **PS-HUN-03 [1989,1990]**, and **PS-HUN-04 [2010,2012]**. The last interval retains the 2012 robustness endpoint; its principal effective pair is 2010–2011 and its principal panel year is 2011.
- CCP records **32 event years** in scope. Twenty-six supply or coincide with an accepted annual event; six are excluded (1952, 1954, 1955, 1956, 1957, and 2007). Twelve additional non-CCP years qualify through national statutes.
- The most review-sensitive judgments are the effective postwar reconstruction in 1945–1946, the decision not to treat 1983–1985 managed electoral reform as effective independent representation, and the 2011 media/checking episode with a defensible 2012 alternative endpoint.

## Named source register

The local CCP files supply candidates only. NJT is Hungary's National Legislation Database; the National Assembly's Jogtár supplies official acts. Wikisource is used only as a page-faithful primary-text reproduction for older amendment acts, alongside the official consolidated constitutional record.

- **S1 — CCP Chronology v6:** `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`, Hungary rows, 1945–2019; project download portal: https://comparativeconstitutionsproject.org/download-data/
- **S2 — CCP Content v3:** `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with `pandas.read_stata(..., convert_categoricals=False)`. Most Hungarian event content before 2011 is imputed or carried forward, so it is not legal-content proof.
- **S3 — Jogtár, Acts VIII of 1945 and XXII of 1947:** official historical legal texts: https://net.jogtar.hu/ezer-ev-torveny?docid=94500008.TV and https://net.jogtar.hu/ezer-ev-torveny?docid=94700022.TV
- **S4 — Act I of 1946, republican settlement and official explanation:** https://net.jogtar.hu/ezer-ev-torveny?docid=94600001.TV and https://net.jogtar.hu/ezer-ev-torveny?docid=94600001.TVI ; Act XVI of 1946 on government decree authorisation, primary-text archive: http://www.1000ev.hu/index.php?a=3&param=8234
- **S5 — NJT, Act XX of 1949 and official amendment/consolidation record:** https://njt.hu/jogszabaly/1949-20-00-00 ; National Assembly, Act LXXXVIII of 2007 listing the amendment chain: https://mkogy.jogtar.hu/jogszabaly?docid=a0700088.TV ; English consolidated text: https://constitutionnet.org/sites/default/files/Hungary%20Constitution.pdf
- **S6 — Primary-text reproductions of the 1949 Constitution's amendment acts:** index and acts at https://hu.wikisource.org/wiki/Alkotm%C3%A1ny_%C3%A9s_annak_m%C3%B3dos%C3%ADt%C3%A1sai ; especially Act IV of 1950 (https://hu.wikisource.org/wiki/1950._%C3%A9vi_IV._t%C3%B6rv%C3%A9ny), Act II of 1957 (https://hu.wikisource.org/wiki/1957._%C3%A9vi_II._t%C3%B6rv%C3%A9ny), Act I of 1975 (https://hu.wikisource.org/wiki/1975._%C3%A9vi_I._t%C3%B6rv%C3%A9ny), Act II of 1983 (https://hu.wikisource.org/wiki/1983._%C3%A9vi_II._t%C3%B6rv%C3%A9ny), and Act X of 1987 (https://hu.wikisource.org/wiki/1987._%C3%A9vi_X._t%C3%B6rv%C3%A9ny).
- **S7 — Official national electoral statutes:** Act II of 1953, https://njt.jog.gov.hu/jogszabaly/1953-2-00-00 ; Act III of 1958, https://njt.jog.gov.hu/jogszabaly/1958-3-00-00 ; Act III of 1966, https://njt.jog.gov.hu/jogszabaly/1966-3-00-00 ; Act III of 1970, https://njt.jog.gov.hu/jogszabaly/1970-3-00-00 . Act IX of 1949 primary text: https://jogkodex.hu/jsz/1949_9_torveny_9852965
- **S8 — NJT communist-era constitutional acts:** Act I of 1972, https://njt.jog.gov.hu/jogszabaly/1972-1-00-00 ; Act I of 1975, https://njt.jog.gov.hu/jogszabaly/1975-1-00-00 ; Act II of 1983, https://njt.jog.gov.hu/jogszabaly/1983-2-00-00 ; Act X of 1987, https://njt.jog.gov.hu/jogszabaly/1987-10-00-00 ; Act XI of 1987 on legislation, https://njt.jog.gov.hu/eli/TV/1987/11
- **S9 — Official non-CCP institutional acts:** Act I of 1976 on national defence, https://njt.jog.gov.hu/jogszabaly/1976-1-00-00 ; Act I of 1984 on the Constitutional Law Council, https://njt.jog.gov.hu/jogszabaly/1984-1-00-00 ; Act VI of 1985 on the Constitution and electoral law, https://njt.jog.gov.hu/jogszabaly/1985-6-00-00
- **S10 — NJT transition acts:** Act XXXI of 1989, https://njt.hu/jogszabaly/1989-31-00-00 ; Act XXXII on the Constitutional Court, https://njt.jog.gov.hu/jogszabaly/1989-32-00-00 ; Act XXXIII on parties and their finances, https://njt.hu/jogszabaly/1989-33-00-00 ; Act XXXIV on parliamentary elections, https://njt.hu/jogszabaly/1989-34-00-00 ; Act XVII on referendums, official National Election Office English text: https://static.valasztas.hu/nep97/jo/to/nep89_en.htm
- **S11 — Official 1990–1994 constitutional acts:** National Assembly records for Act XL of 1990, https://mkogy.jogtar.hu/jogszabaly?docid=99000040.TV ; Act LIV of 1990, https://mkogy.jogtar.hu/jogszabaly?docid=99000054.TV ; Act CVII of 1993, https://mkogy.jogtar.hu/jogszabaly?docid=99300107.TV ; Acts LXXIII and LXXIV of 1994, https://mkogy.jogtar.hu/jogszabaly?docid=99400073.TV and https://mkogy.jogtar.hu/jogszabaly?docid=99400074.TV ; official amendment chain in S5.
- **S12 — Act CXXV of 1995 on national-security services and parliamentary oversight:** https://mkogy.jogtar.hu/jogszabaly?docid=99500125.TV ; Act XLIV of 1995 is constitution-preparation procedure, not a constitutional replacement.
- **S13 — Official 1997 acts:** Acts LIX and XCVIII, https://mkogy.jogtar.hu/jogszabaly?docid=99700059.TV and https://mkogy.jogtar.hu/jogszabaly?docid=99700098.TV ; Act C on electoral procedure, https://mkogy.jogtar.hu/jogszabaly?docid=99700100.TV
- **S14 — Official 2000–2003 constitutional acts:** Act XCI of 2000, https://mkogy.jogtar.hu/jogszabaly?docid=a0000091.TV ; Act XLII of 2001, https://mkogy.jogtar.hu/jogszabaly?docid=a0100042.TV ; Act LXI of 2002, https://mkogy.jogtar.hu/jogszabaly?docid=a0200061.tv ; Act CIX of 2003, https://mkogy.jogtar.hu/jogszabaly?docid=a0300109.TV
- **S15 — Official 2004–2009 constitutional acts:** Act CIV of 2004, https://mkogy.jogtar.hu/jogszabaly?docid=a0400104.TV ; Acts XIII and LIV of 2006, https://mkogy.jogtar.hu/jogszabaly?docid=a0600013.TV and https://mkogy.jogtar.hu/jogszabaly?docid=a0600054.TV ; Act XXX of 2009, https://mkogy.jogtar.hu/jogszabaly?docid=a0900030.TV ; remuneration-only Act LXIV of 2009, https://mkogy.jogtar.hu/jogszabaly?docid=a0900064.TV
- **S16 — Official 2010 checking reforms:** Act LXV on Constitutional Court nominations, https://mkogy.jogtar.hu/jogszabaly?docid=a1000065.TV ; Act CXIX restricting budget/tax review and changing nominations, https://mkogy.jogtar.hu/jogszabaly?docid=a1000119.TV ; Constitutional Court Decision 61/2011 on the amendment, https://njt.jog.gov.hu/jogszabaly/2011-61-30-75
- **S17 — Fundamental Law, official text and dating:** adopted 18 April and promulgated 25 April 2011, effective 1 January 2012: https://net.jogtar.hu/jogszabaly?docid=a1100425.atv ; official English consolidated translation: https://njt.jog.gov.hu/jogszabaly/en/2011-4301-02-00
- **S18 — Official cardinal legislation:** Act CLI of 2011 on the Constitutional Court, https://mkogy.jogtar.hu/jogszabaly?docid=a1100151.TV ; Act CLXI on court organisation/administration, https://mkogy.jogtar.hu/jogszabaly?docid=a1100161.TV ; Act CLXII on judges, https://mkogy.jogtar.hu/jogszabaly?docid=a1100162.TV ; Act CCIII on parliamentary elections, https://mkogy.jogtar.hu/jogszabaly?docid=a1100203.TV ; Act XXXVI of 2012 on the National Assembly, https://njt.jog.gov.hu/jogszabaly/2012-36-00-00
- **S19 — Venice Commission, operative institutional reviews:** Constitutional Court Act CLI, CDL-AD(2012)009, https://www.venice.coe.int/webforms/documents/?pdf=CDL-AD(2012)009-e ; judicial Acts CLXI–CLXII, CDL-AD(2012)001, https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2012)001-e
- **S20 — NJT Fundamental Law amendments, 2012–2013:** First, Second, and Third Amendments: https://njt.jog.gov.hu/jogszabaly/2012-1-04-00 , https://njt.jog.gov.hu/jogszabaly/2012-2-04-00 , https://njt.jog.gov.hu/jogszabaly/2012-3-04-00 ; Fourth and Fifth Amendments: https://njt.jog.gov.hu/jogszabaly/2013-4-04-00 and https://njt.jog.gov.hu/jogszabaly/2013-5-04-00
- **S21 — Official 2013 national political statutes:** Act XXXVI on electoral procedure, https://njt.jog.gov.hu/jogszabaly/2013-36-00-00 ; Act LXXXVII on campaign finance, https://net.jogtar.hu/jogszabaly?docid=a1300087.tv ; Act CCXXXVIII on referendums, https://njt.jog.gov.hu/jogszabaly/2013-238-00-00 ; Act CCXXXIX on parliamentary national-security inquiries, https://mkogy.jogtar.hu/jogszabaly?docid=a1300239.TV
- **S22 — Act CIX of 2014, parliamentary national-security checking powers:** https://mkogy.jogtar.hu/jogszabaly?docid=a1400109.TV
- **S23 — NJT later Fundamental Law amendments:** Sixth (2016), https://njt.jog.gov.hu/jogszabaly/2016-6-04-00 ; Seventh (2018), https://njt.jog.gov.hu/jogszabaly/2018-7-04-00 ; Eighth (2019), https://njt.jog.gov.hu/jogszabaly/2019-8-04-00
- **S24 — Official later electoral/party-finance statutes:** Act CLX of 2017, https://mkogy.jogtar.hu/jogszabaly?docid=a1700160.TV ; Act XXXVI of 2018, https://mkogy.jogtar.hu/jogszabaly?docid=a1800036.TV
- **S25 — OSCE media-law analysis and official media legal texts:** Act CIV of 2010 and Act CLXXXV of 2010, analysed with primary-text extracts at https://rfom.osce.org/sites/default/files/f/documents/b/3/75990.pdf ; NJT texts: https://njt.jog.gov.hu/jogszabaly/2010-104-00-00 and https://njt.jog.gov.hu/jogszabaly/2010-185-00-00
- **S26 — NMHH/Media Council, institutional operation and reporting:** https://english.nmhh.hu/media-council ; official description of the new regulatory structure: https://nmhh.hu/dokumentum/2791/1321457199hungary_new_media_regulation_eng_web.pdf
- **S27 — Fekete, Hungarian Academy repository, Acts I of 1946 and XX of 1949:** constitutional design, party takeover, one-list 1949 election, and institutional operation: http://real.mtak.hu/104916/1/Lorman_Horcher.pdf
- **S28 — International IDEA, Hungary constitution-building case study:** transition statutes, National Roundtable, party-state baseline, and 1989–1990 implementation: https://constitutionnet.org/sites/default/files/cbp_hungary.pdf
- **S29 — Constitutional Court official institutional history:** first judges elected 23 November 1989 and Court commenced operation 1 January 1990: https://media.alkotmanybirosag.hu/sites/3/2026/07/ab_tajekoztato_fuzet_2026_200x260_eng_04.pdf
- **S30 — National Election Office, official election operation and results:** historical election record: https://static.valasztas.hu/nepszav03/hu/06/vf2/vf9502.htm ; processable official results from 1990 onward: https://www.valasztas.hu/en/korabbi-valasztasok-feldolgozhato-adatai
- **S31 — State Audit Office, party/party-foundation audit operation:** https://www.asz.hu/files/Summary_parties_and_party_foundations_EN.pdf
- **S32 — European Commission, 2020 Rule of Law country chapter:** 2018 administrative-court legislation, postponement and repeal: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:52020SC0316 ; Act CXXX of 2018 official English text: https://njt.jog.gov.hu/jogszabaly/en/2018-130-00-00
- **S33 — Council of Europe Commissioner, media freedom memorandum:** KESMA and Government Decree 229/2018: https://search.coe.int/commissioner/Pages/result_details.aspx?ObjectId=0900001680a1e67e

## 1. Continuity, baseline, and national scope

**HUN is one continuous panel country throughout 1945–2019.** The starting order was the uncodified historical constitution in its late-monarchy/regency form, displaced in practice by the Provisional National Government and Provisional National Assembly. Act VIII of 1945 supplied a new national electoral rule. Act I of 1946 was the republican “little constitution”: it invalidated monarchical/regency provisions, created a president elected by the National Assembly, and allocated legislative, executive, veto, appointment, and dissolution authority. It was a new legal order within HUN, not a new panel country (S3, S4, S27).

Act XX of 1949 replaced that settlement with the first comprehensive codified constitution, creating the people's republic, the Presidential Council, the Council of Ministers, socialist courts/prosecution, and national electoral rules. Its amendments likewise remain events in the same HUN series. Act II of 1957 did not create a post-1956 state: its own explanation says the government-name clause was not substantive, while the other clauses concerned ministry-list technique and symbols (S5, S6).

The 1989 Act XXXI was an amendment in CCP and retained CCP system 421, although its content was constitution-making in substance. The 1989–1990 transition therefore did not require a new ISO3 series. The Fundamental Law was promulgated in 2011 and CCP opened system 998, but HUN remains the same country. Formal coding uses 2011; operative provisions effective on 1 January 2012 are assessed separately for StructuralChange (S1, S10, S17, S28).

Only direct national political access, selection/tenure, interbranch authority, emergency/decree authority, constitutional adjudication, national ombudsman/audit, or substantive parliamentary checking qualifies. Local-council devolution, ministry inventories, rights/policy declarations, ordinary judicial procedure, administrative organisation, remuneration, technical renaming, individual succession, and failed proposals are excluded unless a separable national component qualifies.

## 2. Accepted formal-event ledger

Each row is one annual event even where several acts qualify. “Non-event” is the CCP chronology status, not a claim that no statute existed.

| Event | Year | CCP status | Qualifying act and direct national content | Sources |
|---|---:|---|---|---|
| RC-HUN-01 | 1945 | non-event | Act VIII: four-year National Assembly, national/territorial party lists, party admission, broad national suffrage/candidacy, direct secret selection | S1, S3, S30 |
| RC-HUN-02 | 1946 | new | Act I: republic, parliamentary selection and powers of president, veto, appointment and dissolution; Act XVI: national government decree authorisation | S1, S4, S27 |
| RC-HUN-03 | 1947 | non-event | Act XXII: unicameral Assembly succession/tenure, territorial and national lists, party admission/alliances, national-list allocation, voting and candidacy exclusions | S1, S3 |
| RC-HUN-04 | 1949 | new | Act IX transferred electoral gatekeeping to the Popular Front and changed eligibility/list rules; Act XX replaced the national constitutional allocation of legislative, executive, judicial and electoral authority | S1, S5, S6, S7, S27 |
| RC-HUN-05 | 1950 | amendment | Act IV: Supreme Court structure, parliamentary election of its judges, judicial terms/recall/accountability and prosecution reorganisation; ministry-list components excluded | S1, S5, S6 |
| RC-HUN-06 | 1953 | amendment; accepted through separate statute | Act II: national franchise, territorial lists, apportionment and electoral commissions; constitutional Acts IV/VI were executive/ministry composition only | S1, S6, S7 |
| RC-HUN-07 | 1958 | non-event | Act III: national suffrage exclusions, territorial-list selection, National Election Board and its report to Parliament | S1, S7 |
| RC-HUN-08 | 1966 | non-event | Act III: direct single-member territorial parliamentary selection, national franchise/candidacy and constituency recall | S1, S7 |
| RC-HUN-09 | 1970 | non-event | Act III: multi-candidate nomination and ballot choice, nomination meetings, electoral-board and rerun rules | S1, S7 |
| RC-HUN-10 | 1972 | amendment | Act I: comprehensive recast of Parliament, Presidential Council, government, courts/prosecution, national elections and emergency authority | S1, S5, S6, S8 |
| RC-HUN-11 | 1975 | amendment | Act I: five-year parliamentary term and parliamentary tenure rules for Supreme Court president and Prosecutor General | S1, S6, S8 |
| RC-HUN-12 | 1976 | non-event | Act I on defence: national wartime/emergency institutions and allocation of defence/decree authority | S1, S9 |
| RC-HUN-13 | 1983 | amendment | Act II: Constitutional Law Council with review, implementation-suspension and information powers; national-list selection and recall | S1, S6, S8 |
| RC-HUN-14 | 1984 | non-event | Act I: Council composition, standing to initiate review, suspension, publication and escalation of unconstitutional measures | S1, S9 |
| RC-HUN-15 | 1985 | non-event | Act VI: national-list vacancy rules and mandatory multi-candidate parliamentary selection | S1, S9 |
| RC-HUN-16 | 1987 | amendment | Act X barred Presidential Council decree-laws in matters reserved to Parliament; Act XI recast national legislation and legal-source authority | S1, S6, S8 |
| RC-HUN-17 | 1989 | amendment | Acts I/VIII/XXXI: parliamentary convocation, no-confidence, presidency, parties and interbranch checks; Acts II/XVII/XXXII/XXXIII/XXXIV/XXXV/XXXVIII: association, referendum access, Constitutional Court, party operation/finance, national elections, presidential selection and State Audit Office | S1, S10, S28 |
| RC-HUN-18 | 1990 | amendment | Acts XVI/XXIX/XL/LIV: presidential selection/authority, constructive no-confidence, parliamentary checking and MPs' legal status; local-government and coat-of-arms components excluded | S1, S5, S11, S28 |
| RC-HUN-19 | 1993 | amendment | Act CVII: national defence/police authority and career personnel's party/political eligibility; Act LIX: parliamentary ombudsman checking machinery | S1, S11 |
| RC-HUN-20 | 1994 | amendment | Act LXXIII: ombudsman selection, deputies and reporting; Act LXXIV: Constitutional Court membership reduced to eleven; local-only Act LXI excluded | S1, S11 |
| RC-HUN-21 | 1995 | amendment label not supported as a constitutional amendment; separate statute accepted | Act CXXV: national-security service direction, National Security Committee oversight, information and inquiry powers | S1, S5, S12 |
| RC-HUN-22 | 1997 | amendment | Acts LIX/XCVIII: national referendum and judicial authority; Act C: national electoral administration/adjudication | S1, S13 |
| RC-HUN-23 | 2000 | amendment | Act XCI: parliamentary decisions on armed forces and revised emergency authority | S1, S14 |
| RC-HUN-24 | 2001 | amendment | Act XLII: Defence Council composition including Speaker and parliamentary faction leaders; national military command rules | S1, S14 |
| RC-HUN-25 | 2002 | amendment | Act LXI: EU joint exercise of constitutional powers, parliamentary EU scrutiny, presidential eligibility, EP franchise and national referendum | S1, S14 |
| RC-HUN-26 | 2003 | amendment | Act CIX: Government authorisation of specified NATO troop movements with immediate parliamentary reporting | S1, S14 |
| RC-HUN-27 | 2004 | non-event | Act CIV: preventive-defence emergency, delegated government departures from statutes, parliamentary authorisation and MP incompatibility | S1, S15 |
| RC-HUN-28 | 2006 | non-event | Act XIII: Government authority over EU/NATO troop use; Act LIV: national ministry-designation and government-member decree authority | S1, S15 |
| RC-HUN-29 | 2009 | amendment | Act XXX moved specified peacekeeping/humanitarian deployment authorisation toward Government decision/reporting; Act LXIV concerned MP remuneration only and is excluded | S1, S15 |
| RC-HUN-30 | 2010 | amendment | Act LXV changed Court nomination; Act CXIX narrowed budget/tax constitutional review and changed nomination rules; media acts are structural anchors but their content regulation is not the formal qualifying component | S1, S16, S25 |
| RC-HUN-31 | 2011 | new | Fundamental Law and Transitional Provisions; cardinal Acts CLI, CLXI, CLXII and CCIII recast constitutional adjudication, judicial governance/selection and parliamentary selection | S1, S17, S18, S19 |
| RC-HUN-32 | 2012 | amendment | Second Amendment created national voter-registration access rules; Act XXXVI recast National Assembly organisation/checking. First and Third Amendments were remuneration/transitional technique and land policy | S1, S18, S20 |
| RC-HUN-33 | 2013 | amendment | Fourth/Fifth Amendments: Court review/standing, judicial administration and national campaign advertising; Acts XXXVI, LXXXVII, CCXXXVIII and CCXXXIX: electoral/referendum procedure, campaign finance and enforceable parliamentary security inquiries | S1, S20, S21 |
| RC-HUN-34 | 2014 | non-event | Act CIX added parliamentary complaint/investigation powers, access to security files, hearings, annulment and orders for renewed security procedures | S1, S22 |
| RC-HUN-35 | 2016 | amendment | Sixth Amendment created terrorist-threat special legal order, parliamentary authorisation and Government decree/departure powers | S1, S23 |
| RC-HUN-36 | 2017 | non-event | Act CLX changed party-list public campaign-support eligibility, joint repayment liability, tax collection and mandatory State Audit Office review | S1, S24 |
| RC-HUN-37 | 2018 | amendment | Seventh Amendment created a separate administrative judicial branch and Supreme Administrative Court selection; Act XXXVI changed national electoral/public campaign-support eligibility. Migration, rights and identity clauses alone excluded | S1, S23, S24, S32 |
| RC-HUN-38 | 2019 | amendment | Eighth Amendment recast Curia/National Judicial Office/Prosecutor selection, Constitutional Court standing and judicial governance, while withdrawing the separate administrative-court model | S1, S23 |

## 3. Complete CCP event disposition

All 32 CCP event years are partitioned below. Event IDs are retained to make the chronology audit reproducible.

| CCP year / event ID | Type | Disposition and reason |
|---|---|---|
| 1946 / 1442 | new | **Accepted**, RC-HUN-02: republican national authority and officer selection (S1, S4) |
| 1949 / 519 | new | **Accepted**, RC-HUN-04: constitutional replacement and national electoral/authority rules (S1, S5, S7) |
| 1950 / 2415 | amendment | **Accepted**, RC-HUN-05, through national judicial selection/tenure; ministry components excluded (S1, S6) |
| 1952 / 2416 | amendment | **Excluded**: Act I rewrote the constitutional ministry inventory only (S1, S6) |
| 1953 / 2417 | amendment | **Accepted through separate Act II**, RC-HUN-06; Acts IV/VI themselves concerned ministry/Council composition (S1, S6, S7) |
| 1954 / 2418 | amendment | **Excluded**: Acts III/VII ministry creation and Act VIII local-council hierarchy/administration; no qualifying national component (S1, S6) |
| 1955 / 2419 | amendment | **Excluded**: Acts II/IV changed the ministry inventory only (S1, S6) |
| 1956 / 2420 | amendment | **Excluded**: Act III reorganised coal-mining and chemical/energy ministries only (S1, S6) |
| 1957 / 1443 | amendment | **Excluded**: Act II government naming, ministry-list drafting technique and symbols; its explanation expressly denies substantive government change (S1, S6) |
| 1972 / 520 | amendment | **Accepted**, RC-HUN-10 (S1, S8) |
| 1975 / 2421 | amendment | **Accepted**, RC-HUN-11: national legislative and senior judicial/prosecutorial tenure (S1, S6, S8) |
| 1983 / 2422 | amendment | **Accepted**, RC-HUN-13: operative review/suspension capacity and national-list rules (S1, S6, S8) |
| 1987 / 2423 | amendment | **Accepted**, RC-HUN-16: limits on Presidential Council decree legislation (S1, S6, S8) |
| 1989 / 521 | amendment | **Accepted**, RC-HUN-17 (S1, S10) |
| 1990 / 2424 | amendment | **Accepted**, RC-HUN-18; qualifying national acts separated from local/symbolic amendments (S1, S11) |
| 1993 / 2425 | amendment | **Accepted**, RC-HUN-19 (S1, S11) |
| 1994 / 2426 | amendment | **Accepted**, RC-HUN-20 through ombudsman and Court rules (S1, S11) |
| 1995 / 2427 | amendment | **Excluded as a constitutional event**: the official amendment chain contains no 1995 constitutional amendment; Act XLIV was preparatory procedure. **Annual positive through separate Act CXXV**, RC-HUN-21 (S1, S5, S12) |
| 1997 / 2428 | amendment | **Accepted**, RC-HUN-22 (S1, S13) |
| 2000 / 2429 | amendment | **Accepted**, RC-HUN-23 (S1, S14) |
| 2001 / 2430 | amendment | **Accepted**, RC-HUN-24 (S1, S14) |
| 2002 / 2431 | amendment | **Accepted**, RC-HUN-25 (S1, S14) |
| 2003 / 522 | amendment | **Accepted**, RC-HUN-26 (S1, S14) |
| 2007 / 3730 | amendment | **Excluded**: Act LXXXVIII police duties and Border Guard merger/renaming were apparatus organisation, not national political access/authority (S1, S5) |
| 2009 / 4328 | amendment | **Accepted through Act XXX**, RC-HUN-29; Act LXIV remuneration component excluded (S1, S15) |
| 2010 / 4329 | amendment | **Accepted**, RC-HUN-30 through Court nomination/review changes (S1, S16) |
| 2011 / 3806 | new | **Accepted**, RC-HUN-31; formal year 2011, general effective year 2012 (S1, S17) |
| 2012 / 4140 | amendment | **Accepted**, RC-HUN-32 through the Second Amendment; First/Third excluded on content (S1, S20) |
| 2013 / 4141 | amendment | **Accepted**, RC-HUN-33 (S1, S20, S21) |
| 2016 / 10033 | amendment | **Accepted**, RC-HUN-35: new national emergency/decree capacity (S1, S23) |
| 2018 / 10179 | amendment | **Accepted**, RC-HUN-37 through judicial-branch and Supreme Administrative Court selection; other components excluded (S1, S23) |
| 2019 / 10228 | amendment | **Accepted**, RC-HUN-38: national judicial selection, standing and governance (S1, S23) |

The other 43 CCP rows are non-events. They are zeros unless a qualifying national statute is separately identified in the ledger.

## 4. Additional national candidates and rejected formal acts

### Qualifying acts in CCP non-event years

The accepted non-CCP additions are **1945, 1947, 1958, 1966, 1970, 1976, 1984, 1985, 2004, 2006, 2014, and 2017**. Their acts, qualifying content and official/primary sources appear in the accepted ledger. In particular, the 1966 and 1970 acts are substantive selection rules rather than constituency maintenance; the 2014 act creates new parliamentary checking capacity; and the 2017 act changes public support eligibility and enforcement rather than merely changing an amount (S3, S7, S9, S15, S22, S24).

### Screened and rejected acts/proposals

| Year/window | Candidate | Determination |
|---|---|---|
| 1945 baseline | Provisional National Government/Assembly decrees | Baseline institutions; no attempt to redate pre-window historical constitutional rules. Act VIII is separately accepted (S3, S27) |
| 1946 | Act VII criminal protection of democracy/republic | Criminal policy, not a new general national access/authority rule; Acts I and XVI supply the qualifying event (S4, S27) |
| 1947–1948 | Individual coerced resignations, party merger and government alternation | Individual/organizational political history, not by itself a general national formal rule; relevant only to structural context (S27) |
| 1950 | Act I on councils | Local-council organisation; Act IV qualifies separately through national judicial rules (S6) |
| 1952–1957 | Ministry-list amendments, government renaming, flags/coats of arms | Routine administration/technical renaming/symbols, with the national-scope dispositions specified above (S6) |
| 1956–1957 | Revolutionary multiparty/government declarations and subsequent restoration | Suppressed before durable general implementation; no separate constitutional replacement. CCP Act III of 1956 and Act II of 1957 are excluded on their actual text (S6, S27) |
| 1962 | Electoral-register and administrative consolidation measures | Technical administration without a demonstrated new national selection/access rule (S7) |
| 1971 and 1976 | Act I on councils; Act VI on council elections | Local/subnational selection only (S6) |
| 1981 | Act I on administrative procedure/judicial review | Ordinary administrative/judicial procedure, not a new national political check (S8) |
| 1987 | Act XII cleaning up pre-1960 instruments | Technical repeal/consolidation; Acts X and XI qualify separately (S6, S8) |
| 1989 | Act III on assembly and general rights clauses | Rights alone excluded; association/party admission, referendum, Court, electoral and party-finance statutes qualify directly (S10) |
| 1990 | Acts LXIII–LXV on local government; Act XLIV on coat of arms | Subnational autonomy/local selection and symbols; national Acts XL and LIV qualify (S5, S11) |
| 1991–1992 | Central-bank entry into force, data-protection and routine Court-procedure amendments | Economic/rights/ordinary procedure without a separately demonstrated new national political rule |
| 1993 | Act LXXVII on minorities | General rights and local/minority self-government; no direct national representative mandate created. National ombudsman and defence acts qualify separately (S11) |
| 1994 | Act LXI local government; Act LXVI court organisation | Local-only and ordinary court organisation; Acts LXXIII/LXXIV qualify (S11) |
| 1995 | Act XLIV on preparing a new constitution | Constitution-making procedure, not a new constitution or direct national access/authority rule; no failed draft coded (S5, S12) |
| 1996 | Act I on radio/television and ORTT | Media regulation is not automatically RegimeChange; its balanced partisan appointment design is also insufficient by itself for structural party-state capture |
| 2001 | Act XXXVI on Constitutional Court procedure | Ordinary procedure; Act XLII supplies the qualifying national-authority event (S14) |
| 2007 | Act LXXXVIII police/Border Guard amendment | Apparatus reorganisation and technical terminology, not national political authority (S5) |
| 2008 | Electoral/referendum implementation measures | No additional substantive general national selection/access mechanism established |
| 2009 | Act LXIV MP remuneration | Compensation/independence wording does not change selection, tenure, access or interbranch authority; Act XXX qualifies (S15) |
| 2010 | Media content rules and local-government constitutional amendments | Content regulation/local government alone excluded from RegimeChange; Court acts qualify and media governance is assessed structurally (S16, S25) |
| 2011–2013 | Transitional implementation, land/church/social-policy provisions | Only separable national political components are accepted; delayed operative effects are not backdated structurally (S17–S21) |
| 2014–2015 | Routine electoral administration and annual party appropriations | Existing mechanisms implemented, not new general rules; Act CIX of 2014 qualifies through new checking powers (S22) |
| 2016 | Failed migration-related constitutional proposal | Failed proposals excluded; the enacted Sixth Amendment qualifies (S23) |
| 2017 | Act LXXVI on foreign-funded NGOs | Association transparency regulation without direct national party/candidate access; Act CLX qualifies through party-list public campaign finance (S24) |
| 2018 | Acts CXXX/CXXXI administrative courts | Subsumed in the Seventh Amendment's formal judicial event; not a second annual ID. No structural credit because operation was postponed and then repealed (S23, S32) |
| 2019 | Act LXI postponement and Act CXXVII single-tier administration/judicial procedure | Postponement and ordinary procedure/administration; Eighth Amendment supplies the qualifying national judicial rules (S23, S32) |

## 5. Accepted StructuralChange episodes

### PS-HUN-01 — process [1945,1946], principal panel year 1946

**Effective pair:** dimension **(b) in 1945** and dimension **(a) in 1946**; `1946 - 1945 = 1`. **Direction:** pluralisation and institutional separation. **Confidence:** medium-high.

- **(b) Independence/form of representation — national party-list election.** Legal anchor: Act VIII of 1945 replaced the prior national selection framework with direct, secret, equal voting and territorial/national party lists (S3). Effective date: the 4 November 1945 election. Operative evidence: multiple admitted parties actually competed through the new list mechanism and the elected National Assembly replaced the provisional body (S27, S30). The party-list representative relationship supplies (b); vote/seat outcomes do not.
- **(a) Separation/checking — republican presidency and parliamentary allocation.** Legal anchor: Act I of 1946 created presidential veto, appointment and conditional dissolution capacities and made legislative/executive authority interdependent (S4). Effective date: 1946. Operative evidence: the presidency was filled and the new institutions operated; Zoltán Tildy served as first president under the settlement (S27). This is a separate interbranch capacity, not another description of the 1945 electoral rule.
- **Dating:** the second distinct dimension became effective in **1946**. No alternative endpoint is needed: counting the elected legislature as both representation and checking would relabel one substantive effect.

### PS-HUN-02 — process [1947,1949], principal panel year 1949

**Effective pair:** dimension **(b) in 1949** and dimension **(a) in 1949**; difference zero. **Direction:** concentration and exclusion. **Confidence:** high.

- **(b) Opposition exclusion/representative dependence — single-list election.** Legal anchors: Act IX of 1949 transferred electoral admission/gatekeeping to the Popular Front and changed party/list and eligibility rules, followed by Act XX's electoral order (S5, S7). Effective date: May 1949. Operative evidence: voters had only the government-approved Popular Front list; previously competing organisations no longer supplied independent national competition (S27). This is opposition exclusion, not seat arithmetic.
- **(a) Concentration of authority — Presidential Council/executive order.** Legal anchor: Act XX replaced the republican presidency and prior interbranch order with the Presidential Council and Council of Ministers, including decree-law and extensive executive authority (S5, S27). Effective date: August–September 1949. Operative evidence: the Presidential Council was constituted under Árpád Szakasits and the new organs governed and issued legal instruments under the constitutional order (S5, S27).
- **Party-state finding:** the 1948 forced party merger and Communist control establish the consolidation context and additional dimension-(c) evidence, but are not needed to manufacture an earlier threshold (S27). The 1947 suffrage/candidacy restrictions are formal access restrictions, not automatically dimension (b).
- **Dating:** the single-list exclusion and new concentration machinery both operated in **1949**, which is the principal year. The 1947–1948 coercive consolidation remains process history rather than a rolling second episode.

### PS-HUN-03 — process [1989,1990], principal panel year 1990

**Effective pair:** dimension **(c) in 1989** and dimension **(a) in 1990**; `1990 - 1989 = 1`. Dimension **(b)** also became effective in 1990. **Direction:** separation, legalised competition and durable multiparty public integration; mixed on party finance. **Confidence:** high.

- **(c) End of ruling-party monopoly and party–state separation.** Legal anchors: Act XXXI's new Article 3 allowed free party activity, barred direct party exercise of public power and exclusive party control of state bodies; Act XXXIII prohibited workplace party organisations and regulated party assets/operation (S10). Effective date: 1989. Operative evidence: multiple independent parties organised, registered and participated in the Roundtable and ensuing national competition while the MSZMP's monopoly ended (S28).
- **Durable party-finance integration, same dimension (c):** Act XXXIII §5 created rule-based support for continuing parties, distributed under statutory rules and paid quarterly, with State Audit Office oversight. This concerned permanent party organisations and ordinary operation, not only candidate reimbursement (S10, S31). Its direction is mixed: discretionary party-state capture receded while qualifying permanent parties became durably integrated into public finance. It does not create a second dimension or a later rolling episode.
- **(a) Constitutional adjudication operating.** Legal anchors: Act XXXI and Act XXXII created the Constitutional Court and its review jurisdiction/standing (S10). Effective date: **1 January 1990**. Operative evidence: Parliament elected the first judges on 23 November 1989 and the Court commenced operation on 1 January 1990, then exercised review (S28, S29).
- **(b) Independent multiparty representation, additional effective change.** Legal anchor: Act XXXIV combined single-member territorial constituencies with territorial/national party lists and open party/candidate nomination (S10). Effective date: the March–April 1990 election. Operative evidence: the reformed rules were administered and competing parties won mandates in the first free election (S28, S30). This corroborates the episode but is not necessary to the (c)+(a) threshold.
- **Dating:** constitutional adjudication was the second qualifying dimension in **1990**. The 1987 decree-law restriction is not used to move the episode to 1988/1989 because effective parliamentary checking was not demonstrated under continuing party dominance. Elections and alternation corroborate operation; they do not move the threshold.

### PS-HUN-04 — process [2010,2012], effective pair 2010–2011, principal panel year 2011

**Direction:** concentration of checking and governing-party integration into durable public-media machinery. **Confidence:** medium. **Alternative principal endpoint: 2012**, if the narrower 2010 Court change is not accepted as the first effective dimension and the 2012 judicial-administration transfer is used instead.

- **(a) Material change in constitutional checking.** Legal anchors: Act LXV of 2010 changed the Court nomination committee; Act CXIX removed general constitutional review of budget, central tax, customs and related statutes except on specified rights grounds, while revising nomination rules (S16). Effective date: 2010 on promulgation. Operative evidence: the jurisdiction restriction was self-executing and immediately narrowed legal capacity; the Court and litigants thereafter operated under the amended order, and Decision 61/2011 addressed the amendment (S16). This is a change in review capacity, not a routine judgment.
- **(c) Governing-party capture of durable public-media governing machinery.** Legal anchors: Acts CIV and CLXXXV of 2010 created the integrated Media Council/NMHH framework, long-term appointments and public-media governance/funding powers (S25). Effective date: **2011**, when the new bodies operated. Operative evidence: the governing majority selected the Media Council membership and its chair for a durable term; the combined appointment structure concentrated regulatory and public-media governance, and the Council began regulatory activity/reporting in 2011 (S25, S26). The finding concerns durable appointment/control of public machinery, not media-policy direction alone.
- **Threshold:** distinct dimensions (a) 2010 and (c) 2011 satisfy `2011 - 2010 = 1`; principal year **2011**.
- **Alternative endpoint:** Act CLXI and the Fundamental Law transferred central judicial administration to the National Judicial Office president from 1 January 2012, with appointment/administrative powers operating in the new system (S17–S19). Pairing that broader dimension-(a) implementation with media (c) 2011 gives **2012** and still satisfies the three-year rule. It is an alternative reading of the same episode, not a second episode.
- **No electoral arithmetic or campaign-finance shortcut:** Act CCIII retained individual territorial constituencies and a national list. Seat reduction, boundary redesign, one-round allocation and resulting party shares do not independently establish (b). Acts LXXXVII of 2013, CLX of 2017 and XXXVI of 2018 changed campaign support/enforcement, not a new durable permanent-party ordinary-activity integration; they do not restart dimension (c) (S18, S21, S24).

## 6. Rejected StructuralChange windows

| Window | Candidate dimensions and evidence | Determination |
|---|---|---|
| 1947–1948 | Electoral exclusions plus coerced party merger/capture | Dimension (c) candidate and formal access restrictions; franchise/candidacy exclusion is not automatically independent representation. No second effective dimension established before the accepted 1949 pair (S3, S27) |
| 1950–1953 | Judicial selection/tenure (a), then broader suffrage/list rules | Judicial change remains (a); franchise/apportionment and one-list administration do not establish independent (b). No pair (S6, S7) |
| 1956–1957 | Revolutionary multiparty declarations, workers' councils, then restoration | Suppressed arrangements lacked durable operative consolidation; 1957 text was naming/ministry/symbol technique. Restoration/persistence of the prior party-state is not a new two-dimension episode (S6, S27) |
| 1966–1972 | Direct territorial selection/recall, multi-candidate rules, then 1972 institutional recast | 1966 and 1970 changes are both representation; 1972 did not produce operative independent checking under the ruling-party monopoly. Same-dimension reform and formal text without effective separation (S7, S8) |
| 1975–1976 | Longer parliamentary terms and national defence/emergency law | Term length is not a term limit or new control-of-rulers mechanism; emergency capacity was not activated to displace ordinary authority. At most one formal (a) complex (S8, S9) |
| 1983–1985 | Constitutional Law Council (a), mandatory multi-candidate election (b) | Council was a parliamentary body with limited suspension/referral, not independent annulment; candidates remained within Patriotic Popular Front gatekeeping. Operative evidence is insufficient for an effective independent-checking/representation pair (S8, S9) |
| 1987–1989 | Decree-law restriction followed by party/monopoly reform | 1987 formal restriction did not demonstrate effective parliamentary autonomy; using it with 1989 would backdate the accepted transition without operative proof. PS-HUN-03 begins with demonstrated 1989 (c) (S8, S10) |
| 1993–1997 | Ombudsmen/security oversight, Court size, referendums, judicial rules | Repeated checking changes remain (a). Referendum access is RegimeChange but not automatically independence of representation (b); no new (c) or (d) pair (S11–S13) |
| 1994–1996 | Ombudsman/checking changes plus ORTT media board | Balanced parliamentary-party appointments and media regulation did not demonstrate ruling-party capture or permanent-party organisational integration. No established (c) (S11) |
| 2000–2006 | NATO/EU troop authority, preventive defence, EU parliamentary scrutiny | Repeated national security/checking allocation remains (a), with no actual emergency displacement and no distinct second dimension (S14, S15) |
| 2007–2009 | Police/Border Guard reorganisation, troop decisions, MP pay | Apparatus organisation and compensation do not establish dimensions; troop authority is at most (a), with no pair (S5, S15) |
| 2011–2014 electoral/cardinal laws | Seat reduction, new districts, one-round mixed system, campaign finance | Seat arithmetic and boundary changes alone are not (b); campaign support is not new permanent-party integration. These changes strengthen or implement PS-HUN-04 dimensions rather than create another episode (S18, S21) |
| 2014–2016 | Security-committee powers and terrorist-threat emergency | Security oversight is same dimension (a); 2016 emergency authority was formal capacity without operative emergency displacement. No distinct second dimension (S22, S23) |
| 2017–2019 | Campaign repayment, KESMA, administrative courts, Curia/judicial changes | Campaign enforcement is not new durable (c). KESMA transferred private-foundation assets under a competition exemption; that alone does not prove capture of a state apparatus or permanent-party financing. Separate administrative courts never operated and were postponed/repealed; no effective (a)+(c) pair by 2019 (S23, S24, S32, S33) |
| Later elections/alternation | 1994, 1998, 2002, 2006, 2010, 2014, 2018 | Operation/alternation under existing rules; corroboration only, never a new dimension or rolling episode |

## 7. Annual-file construction and interpretation

The HUN rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows, 1945–2019, with schema `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.

- Formal positives carry sequential IDs **RC-HUN-01 … RC-HUN-38**; formal zeros have empty formal IDs.
- Structural IDs appear only in principal years: **PS-HUN-01 in 1946**, **PS-HUN-02 in 1949**, **PS-HUN-03 in 1990**, and **PS-HUN-04 in 2011**. All other structural cells and IDs are zero/empty, including the 2012 alternative endpoint.
- The 2011 RegimeChange reflects promulgation of the Fundamental Law and cardinal acts. The general 1 January 2012 entry into force is not used to redating the formal event, and no structural persistence is coded annually.
- A formal one identifies a direct national political-rule change; a structural one identifies the second effective dimension of the specified episode. Neither is a democracy score.

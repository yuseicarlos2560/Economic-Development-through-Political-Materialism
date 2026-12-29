# Kazakhstan Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The coding applies `docs/Coding_Protocol.md` §§3–4.1 and `docs/STEP4_CODING_WORKFLOW.md` §§1–15 and §17. The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used. Elections and succession are used as operative corroboration only, not as independent structural dimensions.

## Result

- `RegimeChange = 1` in **23 country-years**: 1959, 1978, 1979, 1981, 1989, 1990, 1991, 1992, 1993, 1995, 1996, 1998, 1999, 2000, 2002, 2004, 2005, 2007, 2008, 2009, 2011, 2015, and 2017.
- `StructuralChange = 1` in **1990, 1991, 1993, 1995, 1999, 2004, 2007, and 2012 only**, for **PS-KAZ-01 [1989,1990]**, **PS-KAZ-02 [1991,1991]**, **PS-KAZ-03 [1991,1993]**, **PS-KAZ-04 [1995,1995]**, **PS-KAZ-05 [1998,1999]**, **PS-KAZ-06 [2002,2004]**, **PS-KAZ-07 [2007,2007]**, and **PS-KAZ-08 [2007,2012]**. The effective pairs, which are shorter than some process intervals, are stated separately below.
- CCP has explicit chronology coverage in **1991–2019** and records seven events: 1993 interim/new-order, 1995 new, and amendments in 1998, 2007, 2011, 2017, and 2019. The content extract contains the same seven. Six enter the formal ledger on their official legal content. The 2019 amendment is excluded because it only renamed the capital and adjusted the financial-centre place-name; no separate qualifying national act was established for 2019. Pre-1991 blank rows are missing coverage, not CCP non-events.
- The structural findings do not infer transformation from Nazarbayev's continuity, Tokayev's succession, economic performance, or electoral winners. Review is particularly requested on the separation of the overlapping 1990 and 1991 episodes, the two independent effects of the 1995 replacement, the operative rather than promulgation dates used in 1999 and 2012, and the mixed direction of the 2004 and 2012 party/electoral reforms.

## Source register

S1 and S2 are candidate sources only. Their supplied KAZ extracts were used without reloading the full CCP files. The original raw paths, rather than temporary extracts, are cited here. Official legal texts decide content and formal dates; institutional records decide effectiveness. CCP's repeated baseline fields do not independently establish an amendment's content.

- **S1 — Comparative Constitutions Project, Chronology v6:** original raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/). The supplied chronology retains all 75 years and an explicit `ccp_coverage` flag. Event IDs are retained below.
- **S2 — Comparative Constitutions Project, Content v3:** original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with categorical conversion disabled for the supplied event extract; [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/). It has seven KAZ rows matching the seven chronology events.
- **S3 — 1937 and 1978 constitutional baselines:** Kazakhstan state-history portal, [constitutional history and texts summary](https://e-history.kz/en/projects/show/23358); Presidential Library, [official 1978 Kazakh SSR edition adopted 20 April 1978](https://www.prlib.ru/item/719083) and [primary 1978 text](https://www.worldstatesmen.org/Consitution_of_KazSSR-1978.pdf). The 1937 Supreme Soviet, Presidium, executive, franchise, candidacy, judicial and procuracy arrangements are pre-period baseline.
- **S4 — Early recall and judicial legislation:** official implementation record for the 1990 replacement recall law, [identifying the 19 November 1959 Supreme Soviet recall law and its 7 June 1979 revision](https://zakon.uchet.kz/rus/docs/B900005000_?word=Y); Adilet, [1990 judicial implementation act identifying the replacement judicial-organization law of 12 June 1981](https://old.adilet.zan.kz/rus/docs/B900001600_); National Electronic Library, [official-publication record of the earlier judicial law as amended on 5 July 1960](https://rusneb.ru/catalog/000200_000018_rc_4424198/).
- **S5 — 1989 republican constitutional and electoral reform:** Presidential Library, [1978 Constitution as amended on 22 September 1989](https://www.prlib.ru/item/719758); Central Election Commission, [formation of the republican CEC on 22 September and its composition on 18 October 1989](https://www.election.gov.kz/eng/about-the-cec-of-rk/the-cec-history.php); N.N. Turetsky, *Legislature of Kazakhstan*, [institutional history and the March 1990 election](https://online.zakon.kz/Document/?doc_id=39713815). The same monograph records more than 2,000 applicants, 360 seats, public-organization selection, and the standing committees of the XII Supreme Soviet.
- **S6 — 1990 sovereignty, presidency, government, recall and judicial rules:** state-history portal, [law establishing the presidency and Nazarbayev's election by the Supreme Soviet on 24 April 1990](https://e-history.kz/en/news/show/8562), [the presidency's institutional development](https://e-history.kz/en/news/show/6923), and [the 20 November 1990 government-structure reform](https://e-history.kz/en/projects/show/23358); state institutional record of [the 25 October 1990 Declaration's legal supremacy and separation of powers](https://history-state.kz/en/the-declaration-on-state-sovereignty-the-herald-of-kazakhstan-s-genuine-independence/); Adilet, [Law 347-XII on Judicial Organization of 23 November 1990](https://zakon.uchet.kz/rus/docs/Z900001400_) and [its commencement on 1 January 1991](https://old.adilet.zan.kz/rus/docs/B900001600_); S4's replacement general recall law. The [1990 publication-procedure act](https://old.adilet.zan.kz/rus/docs/Z900003000_) was separately screened as procedural.
- **S7 — 1991 party, institutional, independence and direct-election instruments:** Adilet, [Law on Public Associations of 27 June 1991](https://old.adilet.zan.kz/rus/docs/Z910001600_); [Constitutional Law 1007-XII on State Independence of 16 December 1991](https://online.zakon.kz/Document/?doc_id=31347287); [Presidential Decree 405 of 22 August 1991 terminating party/association structures in the procuracy, security, interior, justice, arbitration, courts and customs](https://old.adilet.zan.kz/rus/docs/U910000405_); state-history [August 1991 chronology recording the decree and the Communist Party central committee's termination](https://e-history.kz/ru/news/show/32916); [16 October 1991 presidential-election law identified in the later official review record](https://continent-online.com/Document/?doc_id=1022686); state-history [1 December 1991 nationwide election](https://e-history.kz/en/calendar/show/27423). Turetsky's monograph (S5) identifies the constitutional amendments of 15 February, 20 and 25 June, 25 August, and 24 December 1991.
- **S8 — 1992 constitutional adjudication and parliamentary reform:** official Constitutional Council history, [Court elected on 2 July 1992 and exercising constitutional control until October 1995](https://www.gov.kz/memleket/entities/ksrk/press/article/details/57767?lang=en); [Law 1378-XII on the Constitutional Court, 5 June 1992](https://online.zakon.kz/Document/?doc_id=1001172); [Law 1379-XII on Constitutional Proceedings, 5 June 1992](https://continent-online.com/Document/?doc_id=1001173). S5 identifies Law 1491-XII of 2 July 1992 on legislative initiative and the other 1992 constitutional revisions.
- **S9 — 1993 replacement order and delegated authority:** Adilet, [Constitution adopted and entering into force on 28 January 1993](https://adilet.zan.kz/rus/docs/K930001000_); its transitional Article 10 expressly applies the two-consecutive-term rule to the incumbent; Constitution implementation record, [the 10 December 1993 temporary delegation of additional presidential/local-administration powers](https://www.gov.kz/org/mod/press/article/details/1021?lang=en); [15 April 1993 amendments to the Constitutional Court law](https://zakon.uchet.kz/rus/docs/Z920001400_?word=Y).
- **S10 — 1994 election and institutional operation:** Inter-Parliamentary Union, [1994 Supreme Soviet election record](http://archive.ipu.org/parline-e/reports/arc/2165_94.htm). This is operative/background evidence; a specific new 1994 general national rule was not established from the screened electoral, party, judicial, emergency or parliamentary instruments.
- **S11 — 1995 Constitution and implementing institutional statutes:** primary English text, [1995 Constitution adopted 30 August and entering into force on publication of the referendum results on 5 September](https://online.zakon.kz/Document/?doc_id=1017178); Adilet, [Constitutional Law 2464 on Elections, 28 September](https://adilet.zan.kz/eng/docs/Z950002464_), [Constitutional Law 2529 on Parliament and Deputies, 16 October](https://prg.kz/document/?doc_id=31346506), [Constitutional Law 2592 on Republican Referendum, 2 November](https://adilet.zan.kz/eng/docs/Z950002592_), [Constitutional Law 2688 on Government, 18 December](https://old.adilet.zan.kz/eng/docs/Z950002688_/history), [Constitutional Law 2733 on the President, 26 December](https://adilet.zan.kz/eng/docs/Z950002733_), and [Constitutional Law 2737 on the Constitutional Council, 29 December](https://old.adilet.zan.kz/rus/docs/U950002737_); state-history portal, [1995 bicameral elections, Senate selection, and first sitting on 30 January 1996](https://e-history.kz/en/projects/show/23356). The Constitutional Council is a state body outside the judiciary, not the 1992–1995 Constitutional Court (S8).
- **S12 — 1996 party and public-association laws:** Adilet, [Law 3-I on Public Associations, 31 May 1996](https://adilet.zan.kz/eng/docs/Z960000003_) and [Law 16-I on Political Parties, 2 July 1996](https://old.adilet.zan.kz/rus/docs/Z960000016_). The latter expressly excluded state financing of parties; neither act established durable permanent-party public integration.
- **S13 — 1997 screened judicial/electoral amendments:** [Law 128-I of 17 June 1997](https://zakon.uchet.kz/eng/docs/Z970000128_) and the amendment history of the electoral statute (S11). The reviewed changes principally concerned judicial/criminal procedure and electoral implementation; no new national checking transfer was established.
- **S14 — 1998 constitutional and electoral package:** Adilet, [Law 284-I amending the Constitution, 7 October 1998](https://old.adilet.zan.kz/rus/docs/K980000284_) and the official consolidated Constitution identifying that act (S11); state-history account confirming [presidential and parliamentary tenure changes and the introduction of ten party-list seats](https://e-history.kz/en/projects/show/23358); Adilet, [election amendment 222-I of 8 May 1998](https://old.adilet.zan.kz/eng/docs/Z980000222_/info) and [election amendment 285-I of 6 November 1998](https://old.adilet.zan.kz/eng/docs/Z980000285_).
- **S15 — 1999 electoral amendments and party-list operation:** Adilet, [Constitutional Law 375-I of 6 May 1999](https://old.adilet.zan.kz/eng/docs/Z990000375_) and [Constitutional Law 407-I of 28 June 1999](https://zakon.uchet.kz/eng/docs/Z990000407_?word=Y); OSCE/ODIHR, [1999 legal review identifying the seven-percent national-list threshold](https://odihr.osce.org/sites/default/files/f/documents/8/e/14799.pdf); CSCE, [10 October 1999 parliamentary-election report](https://www.csce.gov/sites/evo-subsites/csce.house.gov/files/migrated/uploads/2016/06/Kazahk1999ParlElecs_0.pdf); S11 records 67 territorial and ten national-list deputies.
- **S16 — 2000 judicial and First President statutes:** Adilet, [Constitutional Law 132-II on Judicial System and Status of Judges, 25 December 2000](https://adilet.zan.kz/eng/docs/Z000000132_) and [primary-text record](https://online.zakon.kz/Document/?doc_id=31347293). Constitutional Law 83-II on the First President, 20 July 2000, was screened separately as individual status/authority rather than a new general national rule.
- **S17 — 2001 screened non-political instruments:** [Law 148-II on local public administration/self-government](https://cis-legislation.com/document.fwx?rgn=1170) and [Law 142-II on Non-Profit Organizations](https://legislationline.org/taxonomy/term/12913). The former is subnational and the latter expressly treats political parties under separate legislation.
- **S18 — 2002 Political Parties Law and its operation:** Adilet, [Law 344-II of 15 July 2002](https://adilet.zan.kz/eng/docs/Z020000344_); OSCE/ODIHR, [legal review documenting the 50,000-member/all-region requirements and re-registration deadline of 17 January 2003](https://odihr.osce.org/sites/default/files/f/documents/d/e/201966.pdf); Human Rights Watch, [operative account of registered parties falling from nineteen in 2002 to seven in 2003](https://www.refworld.org/docid/412eebaf4.html).
- **S19 — 2003 party-access implementation:** S18 supplies the actual re-registration result. No new 2003 general national rule was established from the screened electoral, party-finance, judicial, emergency and parliamentary-checking families.
- **S20 — 2004 electoral reform and operative commissions:** Adilet, [Constitutional Law 545-II of 14 April 2004](https://old.adilet.zan.kz/eng/docs/Z0400000545); official consolidated election text confirming [party-nominated territorial/district/precinct commissioners elected by maslikhats](https://adilet.zan.kz/eng/docs/Z950002464_); OSCE/ODIHR, [2004 assessment recording completed appointments and the actual, uneven party composition](https://aceproject.org/ero-en/regions/asia/KZ/kazakhstan-needs-assessment-mission-report/at_download/file).
- **S21 — 2005 electoral and party-related restrictions:** official consolidated election text identifies [Constitutional Law 44-III of 15 April 2005](https://www.te.gob.mx/vota_elections/page/download/16231); [Law 31-III on Countering Extremism, 18 February 2005](https://www.gov.kz/org/zhetysu-alakol/documents/details/26863?lang=en), which supplies general party/association prohibition and termination rules. Annual implementation and ordinary 2005 presidential selection are not separate events.
- **S22 — 2006 screened amendments:** the amendment histories in S11 and S21 identify the 2006 electoral and institutional changes. They did not establish a new general exclusion, representative relationship, independent electoral transfer, or new national check beyond the acts separately coded. Party mergers and the presidential inauguration were organizational/personal events, not legislation.
- **S23 — 2007 constitutional and electoral reform:** Adilet, [Law 254-III of 21 May 2007](https://old.adilet.zan.kz/rus/docs/Z070000254_) and [Constitutional Law 268-III implementing electoral changes, 19 June 2007](https://old.adilet.zan.kz/eng/docs/Z070000268_); Constitutional Council, [2008 institutional report explaining implementation and removal of the state-party-finance prohibition](https://old.adilet.zan.kz/rus/docs/S0800000009); CEC, [18 August national party-list and 20 August Assembly-of-the-People elections](https://www.election.gov.kz/eng/news/messages/index.php?ID=2693) and [registration of all 107 Majlis deputies on 27 August](https://www.election.gov.kz/eng/news/releases/index.php?ID=2474).
- **S24 — 2008 Constitutional Council reform:** Adilet, [Constitutional Law 41-IV of 17 June 2008](https://old.adilet.zan.kz/rus/docs/Z0800000041), changing appointment/tenure, implementation and decision rules; S11's Council text identifies the act. S23's Council report supplies contemporaneous institutional evidence. Routine January electoral adjustments were screened without inferring another substantive transfer.
- **S25 — Permanent-party finance and the second-party mandate rule:** Adilet, [Law 122-IV of 6 February 2009 inserting Article 18-1 on annual budget funding of represented parties](https://continent-online.com/Document/?doc_id=30381022); CEC, [Resolution 166/314 of 22 October 2009 adopting party-financing rules](https://www.election.gov.kz/rus/news/acts/index.php?ID=1970&v=mobile); [2010–2012 republican-budget law](https://old.adilet.zan.kz/rus/docs/Z090000219_) supplying the operative budget cycle; Adilet, [Constitutional Law 124-IV of 9 February 2009](https://adilet.zan.kz/rus/docs/Z090000124_) changing national-list admission and requiring participation of a second party where only one clears seven percent; state-history portal, [15 January 2012 election producing three represented parties](https://e-history.kz/en/projects/show/23356).
- **S26 — 2010 First President amendment and continuing finance:** Constitutional Law 289-IV of 14 June 2010 is identified in the official institutional record in S7's later presidential materials and in the constitutional literature, but concerns the individual First President's status. It is not used as a new general tenure rule. The 2010 budget operation in S25 is evidence for dimension (c), not an annual appropriations event.
- **S27 — 2011 early presidential elections:** Adilet, [Law 403-IV of 2 February 2011 adding Constitution Article 41(3-1)](https://old.adilet.zan.kz/rus/docs/Z1100000403); Constitutional Council/official commentary, [the rule's use in the 2011 and 2015 elections](https://online.zakon.kz/Document/?doc_id=36368312); state-history account of [the rejected incumbent-extension referendum and the April 2011 election](https://e-history.kz/en/projects/show/23356).
- **S28 — 2012 operative representation:** S25 supplies the legal rule and 2012 result; OSCE/ODIHR's [2016 institutional review](https://www.oscepa.org/en/documents/election-observation/election-observation-statements/kazakhstan/statements-13/3208-2016-parliamentary-eng-1) confirms the continuing second-party rule, its seven-percent setting, and party-list dependence. No separate 2012 general national act was needed for the annual formal series.
- **S29 — 2013–2014 screened procedure:** [Law 133-V of 3 October 2013](https://old.adilet.zan.kz/rus/docs/U950002737_) is identified in the Council's amendment history as a procedural time-limit change; [Law 232-V of 4 July 2014](https://old.adilet.zan.kz/rus/docs/U950002737_) concerns detention/criminal-liability procedure and later implementation. Neither supplies an additional national political rule. Routine court, local-government and emergency-administration amendments were not treated as new constitutional checks.
- **S30 — 2015 candidacy and electoral-adjudication changes:** Adilet, [Constitutional Law 413-V of 18 November 2015](https://old.adilet.zan.kz/rus/docs/Z1500000413), requiring candidate/spousal asset declarations, verification and cancellation consequences from 1 January 2017; OSCE/ODIHR, [2016 account of the electoral amendments and Supreme Court jurisdiction over CEC appeals](https://www.oscepa.org/en/documents/election-observation/election-observation-statements/kazakhstan/statements-13/3208-2016-parliamentary-eng-1). Delayed commencement does not create a separate 2017 statutory event.
- **S31 — 2016 elections and party dissolution:** S30 records the March 2016 election and the court's 2015 dissolution of the Communist Party under existing rules. These supply no new general rule and no structural dimension.
- **S32 — 2017 constitutional and implementing reforms:** Adilet, [Law 51-VI of 10 March 2017](https://old.adilet.zan.kz/rus/docs/Z1700000051), changing prime-ministerial/cabinet consultation, government responsibility, ministerial-removal requests, constitutional review and mandatory preliminary review; [Constitutional Law 75-VI of 15 June 2017 implementing the institutional changes](https://old.adilet.zan.kz/rus/docs/Z1700000075); official Council history describing the expanded review and removal of the presidential objection (S8).
- **S33 — 2018 screened local and administrative changes:** [Law 163-VI of 29 June 2018](https://adilet.zan.kz/eng/docs/Z1500000416) is identified in the official institutional record as public-administration/local-government harmonization. The electoral-law register was screened for national-list and commission changes; no new general national rule was established.
- **S34 — 2019 capital amendment, succession and proposals:** Adilet, [Law 238-VI of 23 March 2019](https://old.adilet.zan.kz/rus/docs/Z1900000238), confined to renaming the capital and corresponding financial-centre wording. The resignation/succession of March 2019 operated existing succession rules. Electoral/party proposals that were not enacted by year-end are excluded. No separate qualifying national electoral, party-finance, judicial, emergency or parliamentary-checking act was established for 2019.

## 1. Continuity, national scope and formal dating

KAZ is one continuous panel country covering the Kazakh SSR's operative order, the 1990 sovereignty transition, independence in 1991, the 1993 and 1995 Constitutions, and later amendments. The 1937 Constitution supplies the pre-period baseline and is not redated into 1945. The 1978 Constitution replaces that order within the same series (S3). The 1993 and 1995 replacements are national events within the same panel country.

USSR-to-Kazakhstan succession is distinct from RUS. All-Union acts were screened but were not copied. Measures reorganizing only central USSR organs are not KAZ events because Kazakh SSR delegates participated. The 1977 USSR Constitution and the 1988–1990 all-Union reforms supply superior-order context; the operative 1978, 1989, 1990 and 1991 republican instruments decide KAZ. The nationally relevant 1988–1989 redesign is assessed through the Kazakh SSR's own 22 September 1989 constitutional/electoral acts and the 1990 republican election, not substituted for them. The 1990 Declaration asserted republican legal supremacy and a power to suspend incompatible Union acts; the 1991 Constitutional Law established independent state authority while preserving compatible prior law (S6–S7).

A formal event requires a new general rule directly governing national political access or authority. Local offices and self-government, territorial rules, rights or policy without a national access/checking component, ordinary criminal/civil procedure, technical administration, individual succession and failed proposals are excluded. National party registration and competition, permanent-party finance, national selection and tenure, executive-legislative authority, emergency/decree powers, constitutional adjudication, audit and substantive parliamentary checking qualify. Formal promulgation or official entry into force controls the annual code; operative implementation separately controls StructuralChange.

The 1989 Constitutional Oversight Committee illustrates the formal/operative distinction: its creation is included in the 1989 formal event, but the official constitutional-control history records that it was never created and therefore supplies no structural dimension (S8). The 1992 Constitutional Court was a judicial organ; the 1995 Constitutional Council was a non-judicial state organ. Their names and operation are not conflated.

## 2. Accepted formal-event ledger

“Non-event” means CCP records no constitutional event in a covered year. “No CCP coverage” is used before 1991. Multiple qualifying acts collapse into one annual ID.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-KAZ-01 | 1959 | No CCP coverage | The 19 November law supplied a general procedure for recalling Kazakh SSR Supreme Soviet deputies; the general judicial-organization statute supplied court organization and judicial selection/authority rules | S4 |
| RC-KAZ-02 | 1978 | No CCP coverage | Replacement Kazakh SSR Constitution recast national/republican franchise, candidacy, Supreme Soviet selection/authority, executive composition, judicial selection, procuracy and amendment rules | S3 |
| RC-KAZ-03 | 1979 | No CCP coverage | The 7 June revision replaced the general national Supreme Soviet deputy-recall procedure | S4 |
| RC-KAZ-04 | 1981 | No CCP coverage | The 12 June judicial-organization statute replaced general court organization, judicial selection/tenure and related authority | S4 |
| RC-KAZ-05 | 1989 | No CCP coverage | The 22 September constitutional/electoral reform changed Supreme Soviet organization and authority, representative nomination/selection and recall, created the CEC, and supplied a formal Constitutional Oversight Committee rule | S5 |
| RC-KAZ-06 | 1990 | No CCP coverage | Law of 24 April created the presidency and removed the Communist Party's exclusive constitutional role; the sovereignty declaration allocated authority to the republic; the 20 November act recast presidential/cabinet/legislative authority; replacement recall and judicial statutes supplied general national rules | S4–S6 |
| RC-KAZ-07 | 1991 | CCP non-event | Public-association and constitutional amendments supplied party registration/competition and national institutional rules; Decree 405 directly changed party-state organization; independence allocated national authority; the 16 October statute supplied direct presidential selection | S1, S2, S5, S7 |
| RC-KAZ-08 | 1992 | CCP non-event | Laws 1378-XII/1379-XII created general constitutional jurisdiction, standing and decision rules; Law 1491-XII and related amendments changed legislative initiative and national institutional authority | S1, S2, S5, S8 |
| RC-KAZ-09 | 1993 | Interim/new-order, evntid 1462 | Replacement Constitution recast national selection, presidential tenure/succession, legislative authority, parties, emergency/decree powers and constitutional adjudication; the December delegation supplied general presidential legislative authority; Court amendments changed review | S1, S2, S9 |
| RC-KAZ-10 | 1995 | New, evntid 579 | Replacement Constitution established presidential government, bicameral selection and executive-legislative/judicial authority; implementing election, Parliament, referendum, government, presidential, judicial and Constitutional Council statutes supplied general national rules | S1, S2, S11 |
| RC-KAZ-11 | 1996 | CCP non-event | Laws 3-I and 16-I replaced national public-association and party formation, registration, nationwide organization, operation, financing restrictions, suspension and dissolution rules | S1, S2, S12 |
| RC-KAZ-12 | 1998 | Amendment, evntid 580 | Law 284-I extended presidential tenure, changed eligibility and legislative terms, and supplied party-list selection; Laws 222-I/285-I changed national candidacy, selection and electoral-administration rules | S1, S2, S14 |
| RC-KAZ-13 | 1999 | CCP non-event | Laws 375-I/407-I changed national presidential/parliamentary candidacy, party-list competition, commissions, campaign and review rules | S1, S2, S15 |
| RC-KAZ-14 | 2000 | CCP non-event | Law 132-II replaced general judicial organization, appointment, tenure, qualification, disciplinary and authority rules | S1, S2, S16 |
| RC-KAZ-15 | 2002 | CCP non-event | Law 344-II replaced national party creation, registration, permanent nationwide organization, electoral participation, finance restrictions, suspension and liquidation rules | S1, S2, S18 |
| RC-KAZ-16 | 2004 | CCP non-event | Law 545-II changed national candidacy, party-list competition and durable electoral administration, including party-nominated commissioners selected by maslikhats | S1, S2, S20 |
| RC-KAZ-17 | 2005 | CCP non-event | Law 44-III changed national electoral competition/administration; Law 31-III supplied general party/public-association prohibition, suspension and termination rules | S1, S2, S21 |
| RC-KAZ-18 | 2007 | Amendment, evntid 3731 | Law 254-III changed presidential term-limit application and tenure, parliamentary selection, government formation/confidence, institutional appointment and judicial/checking authority; Law 268-III supplied the corresponding general electoral rules | S1, S2, S23 |
| RC-KAZ-19 | 2008 | CCP non-event | Law 41-IV changed Constitutional Council appointment, tenure, decision implementation and institutional checking authority | S1, S2, S24 |
| RC-KAZ-20 | 2009 | CCP non-event | Law 122-IV created rule-based annual public financing of permanent parliamentary parties; Law 124-IV changed national-list admission and the second-party mandate rule | S1, S2, S25 |
| RC-KAZ-21 | 2011 | Amendment, evntid 4147 | Law 403-IV created general extraordinary presidential selection by presidential decision and the corresponding timing rule | S1, S2, S27 |
| RC-KAZ-22 | 2015 | CCP non-event | Law 413-V supplied candidate/spousal declaration, official verification and registration-cancellation rules and adjusted national electoral-adjudication arrangements | S1, S2, S30 |
| RC-KAZ-23 | 2017 | Amendment, evntid 10089 | Law 51-VI recast prime-ministerial/cabinet formation, government responsibility, parliamentary checking and constitutional adjudication; Law 75-VI supplied general implementing rules | S1, S2, S32 |

All other years have `regime_change = 0`.

## 3. Complete CCP disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1993 interim/new-order, evntid 1462 | **Accepted — RC-KAZ-09:** replacement national access, selection, tenure, authority and checking rules. The official text controls despite CCP's `interim` label. |
| 1995 new, evntid 579 | **Accepted — RC-KAZ-10:** replacement presidential, bicameral, electoral, emergency and checking order plus implementing national statutes. |
| 1998 amendment, evntid 580 | **Accepted — RC-KAZ-12:** presidential tenure/eligibility, parliamentary terms and party-list selection directly changed. |
| 2007 amendment, evntid 3731 | **Accepted — RC-KAZ-18:** term-limit application, representative selection, government formation and national checking authority changed. |
| 2011 amendment, evntid 4147 | **Accepted — RC-KAZ-21:** Article 41(3-1) supplies a new general extraordinary presidential-election rule. |
| 2017 amendment, evntid 10089 | **Accepted — RC-KAZ-23:** executive-legislative responsibility and constitutional-review rules directly changed. |
| 2019 amendment, evntid 10204 | **Excluded:** Law 238-VI changes the capital's name and corresponding financial-centre wording only. It does not change national access or authority, and no separate qualifying 2019 act was established. |

This accounts for all seven chronology events and all seven content rows. Every covered non-event year was screened for national electoral, party/party-finance, constitutional/judicial, emergency and parliamentary-checking instruments. The 1945–1990 blank rows were researched as missing coverage.

## 4. Additional non-CCP candidates and rejected formal acts

| Candidate/year(s) | Decision |
|---|---|
| 1937 Kazakh SSR Constitution | Pre-period baseline; not redated into 1945 (S3). |
| 1947–1948 consolidated constitutional publication | Consolidation/publication rather than a demonstrated new national rule; not a new event (S3). |
| 1945–1958 all-Union changes | Central USSR reorganizations were not copied. No separate qualifying Kazakh SSR act was established before the 1959 national recall/judicial rules. |
| 1960 judicial amendments | Amendments/consolidation of the existing judicial statute did not establish a separate replacement or new national check (S4). |
| 1977 USSR Constitution and 1988–1990 all-Union reforms | Superior-order context, not RUS events imported into KAZ. The separate 1978, 1989 and 1990 republican instruments are assessed on their own text and operation (S3–S7). |
| 1989 language law | Language/public-policy content does not directly change national political access or authority; the separate constitutional/electoral reform qualifies (S5). |
| 1990 publication-procedure act | Promulgation procedure without a demonstrated new national access/authority rule; excluded (S6). |
| 1990 indirect and 1991 direct personal elections | Personal succession under existing rules is not a separate event. The 1990 office-creation and 1991 general selection statute are the formal acts (S6–S7). |
| 1991 citizenship/language/economic acts | Citizenship status, language and economic policy alone do not supply the required national political rule. The party, independence and selection acts qualify independently (S7). |
| 1994 election and self-dissolution | Operation/transition under existing rules; no separate qualifying 1994 general national act established (S10). |
| 1995 referendum extending Nazarbayev's term | Individual continuation, not a new general succession or tenure rule; excluded. The Constitution and implementing statutes are separately accepted (S11). |
| 1996 party/public-association finance provisions | They are included in the 1996 formal event, but restrictions and the prohibition on state finance do not supply durable permanent-party integration (S12). |
| 1997 judicial/electoral amendments | Routine procedure/administration without a new general national check or selection rule established on the reviewed record (S13). |
| 2000 First President Law 83-II | Individual status/authority and immunity rather than a new general national rule; excluded. The judicial-system replacement qualifies separately (S16). |
| 2001 local-government and non-profit statutes | Subnational government and separate non-party non-profit regulation; excluded (S17). |
| 2003 party-registration outcomes | Operative evidence for the 2002 law, not a new general rule (S18–S19). |
| Annual budgets, including later party appropriations | Annual implementation is not a new general rule; the 2009 permanent mechanism is accepted instead (S25). |
| 2006 party mergers, presidential succession/inauguration and technical amendments | Organizational/personal events and technical administration, not new general national rules (S22). |
| 2010 First President amendment 289-IV | Individual First President status, not a new general tenure rule; excluded (S26). |
| 2011 proposed referendum extending Nazarbayev to 2020 | Rejected/unconstitutional proposal rather than an enacted general rule. Law 403-IV is separately accepted (S27). |
| 2012 election | Operative corroboration for PS-KAZ-08; not a new formal act (S28). |
| 2013 Constitutional Council amendment 133-V | Procedural time-limit change, not a new national checking rule (S29). |
| 2014 Constitutional Council amendment 232-V | Criminal/detention procedure and implementation detail, not a new national political rule (S29). |
| 2015 court-related amendments and 2017 operation of Law 413-V | Included through the 2015 annual formal event where substantive; delayed operation does not create another statutory event (S30). |
| 2016 election and party dissolution | Operation of existing electoral/party rules and a court judgment under existing authority, not new general rules (S31). |
| 2018 administrative/local/electoral adjustments | Public administration, local government and technical administration without a demonstrated new national political rule (S33). |
| 2019 Law 238-VI and presidential succession | Capital renaming is excluded from the CCP event; succession under existing rules is individual. No separate qualifying national act was established (S34). |

Party finance was specifically tested rather than inferred. The 1996 act prohibited state financing. The 2002 framework principally regulated dues, donations and campaign resources. Law 122-IV of 2009 subsequently created recurring annual support for continuing parliamentary parties' ordinary organization; CEC rules and the 2010 budget cycle demonstrate operation. That later dimension (c) is used only in PS-KAZ-08. Candidate-specific funds and campaign reimbursement do not independently qualify (S12, S18, S23, S25).

## 5. Accepted StructuralChange episodes

### PS-KAZ-01 — process interval [1989,1990], effective pair 1990–1990, principal year 1990

**Confidence: medium-high. Direction: expanded institutional and representative pluralism, with continuing party dominance and public-organization selection.** No democratic-completion inference is made.

#### Dimension (a): separation/checking — reconstituted Supreme Soviet and operating presidency

- **Legal anchors:** the 22 September 1989 constitutional/electoral reform changed the Supreme Soviet's organization and authority; Law of 24 April 1990 created the presidency and allocated national executive authority; the sovereignty and November government acts further separated republican authority (S5–S6).
- **Effective date:** **1990**, when the XII Supreme Soviet operated with standing committees and the President was elected on 24 April.
- **Operative evidence:** the Supreme Soviet actually constituted the presidency and the President began exercising the new authority. These are institutional acts, not a turnover inference (S5–S6).

#### Dimension (b): independence of representation — changed nomination and selection channels operating

- **Legal anchor:** the 1989 republican reform supplied new nomination and alternative-candidacy rules and direct territorial plus public-organization selection channels (S5).
- **Effective date:** **March 1990**, when the new Supreme Soviet was selected.
- **Operative evidence:** more than 2,000 applicants contested the 360 mandates and public-organization deputies actually sat in the new body. The changed representative rules supply the dimension; winners and seat shares do not (S5).

The effective years satisfy `1990 - 1990 = 0`. The process interval retains the 1989 legal anchor. Removal of the Communist Party monopoly in April 1990 supplies additional (c) evidence but does not create a duplicate episode.

### PS-KAZ-02 — process interval [1991,1991], effective pair 1991–1991, principal year 1991

**Confidence: high. Direction: direct electoral control and party-state separation, with no claim of lasting competitive pluralism.**

#### Dimension (c): party-state relationship — operative departization and party reorganization

- **Legal anchor:** Decree 405 of 22 August 1991 prohibited new and existing party/association/movement structures in the procuracy, security, interior, justice, arbitration, courts and customs, released officials from party directives, and assigned implementation control (S7).
- **Effective date:** **22 August 1991**, upon publication.
- **Operative evidence:** the decree directly required organizational separation; the Communist Party central committee's subsequent termination on 28 August documents actual party reorganization. These are organizational acts, not an election result (S7).

#### Dimension (d): control of rulers — direct national presidential selection

- **Legal anchor:** the 16 October 1991 presidential-election law replaced selection solely by the Supreme Soviet with direct nationwide selection (S7).
- **Effective date:** **1 December 1991**, when direct election became operative.
- **Operative evidence:** the election was actually held under that rule. Nazarbayev's personal victory is not a separate dimension (S7).

The effective years satisfy `1991 - 1991 = 0`. The 1990 presidency is not reused as a rolling dimension.

### PS-KAZ-03 — process interval [1991,1993], effective pair 1992–1993, principal year 1993

**Confidence: high. Direction: operative constitutional checking combined with a new constraint on presidential continuity.**

#### Dimension (a): separation/checking — Constitutional Court constituted and exercising review

- **Legal anchors:** the 1991 independence act named the Constitutional Court as the highest judicial protector of the Constitution; Laws 1378-XII and 1379-XII of 5 June 1992 supplied election, tenure, jurisdiction, standing and binding-decision rules (S7–S8).
- **Effective date:** **2 July 1992**, when the Supreme Soviet elected the Court and it began exercising constitutional control.
- **Operative evidence:** the official institutional history records the Court's election and exercise of review until October 1995. The never-created 1989 oversight committee is not used (S8).

#### Dimension (d): control of rulers — self-executing two-consecutive-term rule

- **Legal anchor:** the 28 January 1993 Constitution prohibited one person from serving more than two consecutive presidential terms; transitional Article 10 expressly applied that constraint to the incumbent (S9).
- **Effective date:** **28 January 1993**, upon signature under the Constitution's final article.
- **Operative evidence:** the self-executing prohibition immediately changed legal capacity for presidential continuity. No later defeat or alternation is needed (S9).

The effective pair satisfies `1993 - 1992 = 1`; **1993** is the second-dimension year. The long process interval starts with the 1991 legal recognition; only the effective pair determines the three-year test.

### PS-KAZ-04 — process interval [1995,1995], effective pair 1995–1995, principal year 1995

**Confidence: medium-high. Direction: presidential concentration combined with a changed, partly indirect/appointed form of national representation.**

#### Dimension (a): concentration/reallocation — presidential authority and bicameral checking operating

- **Legal anchors:** the 1995 Constitution recast presidential decree, appointment, dissolution, emergency and legislative authority and created the Senate/Majlis allocation; the implementing statutes supplied general parliamentary and executive rules (S11).
- **Effective date:** **5 September 1995**, on publication of the referendum results, with the new institutions selected in December.
- **Operative evidence:** presidential constitutional-law decrees implemented the new order and the bicameral Parliament was actually elected. Its first sitting on 30 January 1996 corroborates operation but is not used to move the formal date (S11).

#### Dimension (b): independence/form of representation — indirect and appointed Senate channel

- **Legal anchor:** the Constitution and election statute replaced the unicameral directly selected Supreme Soviet with a directly elected Majlis and a Senate selected indirectly through local electors plus presidential appointees (S11).
- **Effective date:** **December 1995**, when the new representative channels were used.
- **Operative evidence:** the Senate's indirectly elected and presidentially appointed members and the territorial Majlis were actually returned. The independent change is the representative relationship, not chamber seat totals (S11).

The effective years satisfy `1995 - 1995 = 0`. **Alternative endpoint:** if operative bicameralism is dated to its first sitting rather than the December constitution of the chambers, the alternative pair is 1995–1996 and the alternative principal year is **1996**; the effective-window rule remains satisfied. The annual file uses 1995 because both independent effects were already being implemented.

### PS-KAZ-05 — process interval [1998,1999], effective pair 1998–1999, principal year 1999

**Confidence: medium-high. Direction: weakened tenure control combined with a new party-list representative relationship and exclusion threshold.**

#### Dimension (d): control of rulers — presidential term extended

- **Legal anchor:** Law 284-I of 7 October 1998 extended the general presidential term from five to seven years and changed related eligibility/continuity rules (S14).
- **Effective date:** **7 October 1998**.
- **Operative evidence:** the term rule was self-executing and immediately changed legally available presidential continuity. It did not depend on a later incumbent victory (S14).

#### Dimension (b): independence/form of representation — nationwide party-list mandates operating

- **Legal anchors:** Law 284-I and the 1998/1999 electoral amendments introduced ten deputies selected through party lists in one nationwide district, with a seven-percent exclusion threshold (S14–S15).
- **Effective date:** **10 October 1999**, when the new representative rule operated nationally.
- **Operative evidence:** 67 territorial and ten national-list deputies were returned under the modified system. Party dependence and the exclusion rule supply (b); adding ten seats alone would be arithmetic and is not the basis (S15).

The effective pair satisfies `1999 - 1998 = 1`. No 1998 structural flag is placed merely because the electoral text was promulgated.

### PS-KAZ-06 — process interval [2002,2004], effective pair 2003–2004, principal year 2004

**Confidence: medium-high. Direction: mixed—restrictive party exclusion combined with a new operative, party-nominated electoral-administration mechanism. Actual inclusion remained unequal.**

#### Dimension (b): independence/access of representation — operative party exclusion

- **Legal anchor:** Law 344-II of 15 July 2002 increased the national membership requirement from 3,000 to 50,000, required regional organizations, and required all existing parties to re-register by 17 January 2003 (S18).
- **Effective date:** **2003**, when re-registration and exclusion under the new general regime took effect.
- **Operative evidence:** the number of registered parties fell from nineteen in 2002 to seven in 2003. The exclusion and organizational-dependence rule, rather than party seat shares, supplies (b) (S18).

#### Dimension (a): separation/checking — party-nominated electoral commissions operating

- **Legal anchor:** Law 545-II of 14 April 2004 required territorial, district and precinct commissioners to be elected by maslikhats on party nominations and prohibited official interference (S20).
- **Effective date:** **May–June 2004**, when the new appointment mechanism was actually implemented.
- **Operative evidence:** OSCE/ODIHR records completed appointments, published totals and the partisan distribution. Maslikhat dominance and uneven acceptance limit the direction but do not erase the new operating capacity (S20).

The effective pair satisfies `2004 - 2003 = 1`; **2004** is the second-dimension year. The finding does not claim that electoral administration became independent or impartial.

### PS-KAZ-07 — process interval [2007,2007], effective pair 2007–2007, principal year 2007

**Confidence: medium-high. Direction: mixed—First President tenure control was weakened while the successor term was shortened; nationwide party-list and Assembly selection changed representation and party dependence.**

#### Dimension (d): control of rulers — changed term-limit application and tenure

- **Legal anchor:** Law 254-III of 21 May 2007 exempted the First President from the two-consecutive-term restriction and reduced the term to five years for the successor elected after the incumbent elected in 2005 (S23).
- **Effective date:** **21 May 2007**, upon official publication.
- **Operative evidence:** the exemption was self-executing and immediately changed the First President's legal continuity; the transitional clause separately fixed the successor rule. No later election result is needed (S23).

#### Dimension (b): independence/form of representation — nationwide list and Assembly channels operating

- **Legal anchors:** Law 254-III and Law 268-III supplied 98 Majlis deputies elected through party lists in one nationwide district and nine elected by the Assembly of the People of Kazakhstan, with party-linked mandate termination (S23).
- **Effective date:** **18–20 August 2007**, when both channels operated.
- **Operative evidence:** the CEC registered 98 national-list deputies and nine Assembly-selected deputies on 27 August. The changed selection and party-dependence rules supply (b); the number 98 and Nur Otan's seat share do not (S23).

The effective years satisfy `2007 - 2007 = 0`. New parliamentary government-formation and checking powers supply additional (a) evidence, but are not relabelled as a second reason for the same threshold. Review is requested on the individualized First President exemption; the accepted claim is that it directly changed operative control over executive continuity.

### PS-KAZ-08 — process interval [2007,2012], effective pair 2010–2012, principal year 2012

**Confidence: medium-high. Direction: mixed—durable integration of permanent parliamentary parties into public finance combined with reduced single-party exclusion from national representation.** The long process interval preserves the 2007 constitutional enabling act; only the 2010–2012 effective pair determines the window.

#### Dimension (c): party-state relationship — permanent statutory-activity financing operating

- **Legal anchors:** the 2007 reform removed the constitutional state-financing prohibition; Law 122-IV of 6 February 2009 inserted Article 18-1, providing annual budget support to continuing parties represented in the Majlis, and CEC Resolution 166/314 supplied financing rules (S23, S25).
- **Effective date:** **2010**, when the rules entered their operative budget cycle.
- **Operative evidence:** the CEC resolution expressly commenced with the budget providing party finance, and the 2010–2012 budget supplied that cycle. Recipients were permanent organizations and support was not candidate-specific reimbursement or a one-off campaign grant (S25).

#### Dimension (b): independence/access of representation — second-party mandate rule operating

- **Legal anchor:** Law 124-IV of 9 February 2009 changed national-list admission so that, where only one party cleared seven percent, the party receiving the next-highest vote also participated in mandate allocation (S25).
- **Effective date:** **15 January 2012**, when the exclusion rule first operated under the nationwide-list system.
- **Operative evidence:** three parties entered the Majlis under the operative framework. The legal admission rule supplies (b); the resulting three-party seat arithmetic and winners are corroboration only (S25, S28).

The effective pair satisfies `2012 - 2010 = 2`; **2012** is the second-dimension year. **Alternative rejected endpoint:** 2009 would rely on enactment without either the financing budget cycle or electoral operation. Continuing appropriations after 2010 are persistence, not rolling episodes. The 2011 early-presidential-election rule supplies a separate possible (d) candidate but is not needed and does not move this threshold.

## 6. Rejected StructuralChange windows

| Window/candidate | Reason |
|---|---|
| 1945–1958 recall/judicial baseline | Continuing republican order and all-Union changes do not establish two new nationally operative dimensions. Routine institutional operation is insufficient. |
| 1959–1960 recall and judicial statutes | Formal national rules exist, but no different second effective dimension was established. Recall's text alone is insufficient. |
| 1978–1981 replacement, recall and judicial reforms | The replacement largely constitutionalized the existing party-state and representative order. Formal text and judicial changes do not supply a different effective pair. |
| 1989 Constitutional Oversight Committee | The formal committee was never created; official institutional history defeats operative (a) (S8). PS-KAZ-01 instead uses the actually reconstituted 1990 institutions and representative selection. |
| 1989–1991 overlapping transition | PS-KAZ-01 uses new 1990 institutional and representative changes. PS-KAZ-02 uses distinct 1991 departization and direct presidential selection. Continuing 1990 institutions are not reused to manufacture the second episode. |
| 1992–1995 Court and constitutions | PS-KAZ-03 uses the Court's actual 1992 constitution and the new 1993 term rule. PS-KAZ-04 uses independent 1995 concentration and representation effects. Constitutional promulgation alone does not generate additional 1992 or 1996 flags. |
| 1995 referendum and Court operation | Individual continuation of Nazarbayev is excluded from (d). Court operation is (a); no independent second dimension is supplied by the referendum. |
| 1996–1998 party laws, CEC and constitutional amendments | The 1996 general registration framework did not demonstrate a new operative exclusion comparable to 2002–2003. CEC/constitutional changes are at most repeated (a), and 1998 supplies only the self-executing (d) start of PS-KAZ-05 before the 1999 representative operation. |
| 1998–2000 party-list seats and judicial law | PS-KAZ-05 uses (d)+(b). The judicial replacement remains (a) without a demonstrated new independent transfer; adding PR seats alone would not be (b). |
| 2000 First President and 2001 local/non-profit laws | Individual status, local government and non-party regulation do not supply structural dimensions. |
| 2002–2004 party law and commissions | Accepted as PS-KAZ-06 because actual party exclusion and the different electoral-administration mechanism satisfy the effective-window rule. The later 2004 election corroborates only. |
| 2004–2007 party finance and party roles | No durable permanent-party financing mechanism yet existed. Electoral/campaign regulation does not substitute for one. PS-KAZ-07 instead uses new 2007 tenure and representative effects. |
| 2007–2009 parliamentary checks and party finance | Parliamentary changes are (a). The 2009 finance rule alone cannot complete an episode before its 2010 operation; continuing parliamentary authority is persistence. |
| 2009–2011 second-party rule and early presidential election | Formal 2009 electoral text without 2012 operation does not supply (b). Even if the 2011 early-election rule is treated as (d), PS-KAZ-08 instead uses independently demonstrated 2010 party finance and 2012 representation. No duplicate 2011 flag is created. |
| 2012–2014 elections, party operation and Council procedure | Continued party financing and party representation are persistence. Routine elections, court decisions and procedural changes do not create new dimensions. |
| 2015–2017 candidacy, judicial and constitutional reforms | Candidate disclosure and electoral adjudication are access/(a) candidates. The 2017 executive/parliamentary and Council changes are also (a). No independently effective (b), (c) or (d) pair is established. Law 413-V's 2017 commencement does not create a retrospective structural event. |
| 2017–2019 constitutional reform, elections and succession | The 2017 reallocation is one dimension. The 2018–2019 record supplies no newly operative different dimension. The 2019 capital amendment is non-qualifying, and Tokayev's succession under existing rules is not (d). |
| 2019 party-finance and electoral proposals | Proposals are not enacted rules. Existing permanent-party finance is persistence of PS-KAZ-08 rather than a new transformation. |

## 7. Annual-file construction and interpretation

The KAZ rows in `data_clean/regime_structural.csv` have the exact schema `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`. It contains one KAZ row for every ordered year 1945–2019. Formal positive years carry sequential `RC-KAZ-01` through `RC-KAZ-23`, matching the ledger; zero formal rows have empty formal IDs. Structural ones appear only in 1990, 1991, 1993, 1995, 1999, 2004, 2007 and 2012 and carry sequential `PS-KAZ-01` through `PS-KAZ-08`, linked to the accepted episodes above. All other structural rows are zero with empty structural IDs.

Formal dates do not migrate to operative years: 1998 remains the formal year for Law 284-I although its representative dimension became operative in 1999; 2009 remains the formal year for Laws 122-IV/124-IV although their relevant structural operation occurred in 2010 and 2012. A structural one identifies the second dimension's principal year, not every process or persistence year.

## 8. Validation

A local assertion check on the deliverables passed: exact six-column schema; 75 ordered KAZ rows for 1945–2019 with no duplicate country-year; binary flags; empty IDs on corresponding zero rows; 23 formal events with sequential ledger-matching IDs; eight structural principal years with sequential note-linked IDs; all seven CCP event IDs disposed; and all eight effective pairs satisfy `end-start <= 2`. The note's formal/structural counts were checked against the annual rows. No canonical merge was performed.

Review-sensitive judgments are the separate 1990/1991 transitions, the independent 1995 concentration and representation effects, the use of actual electoral operation in 1999 and 2012, the unequal but operative 2004 electoral-administration reform, the First President-specific 2007 tenure exemption, and the mixed direction of durable permanent-party integration in PS-KAZ-08.

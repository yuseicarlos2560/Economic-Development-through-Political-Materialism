# Georgia Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. The coding applies
`docs/Coding_Protocol.md` §§3–4.1 and `docs/STEP4_CODING_WORKFLOW.md` §§1–15 and
§17. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **25 country-years**: 1978, 1989–1992, 1995–1997,
  1999–2001, 2003–2013, 2015, 2017, and 2018.
- `StructuralChange = 1` in **1990, 1991, 1992, 1995, 2004, 2006, and 2008
  only**, for **PS-GEO-01 [1989,1990]**, **PS-GEO-02 [1990,1991]**,
  **PS-GEO-03 [1992,1992]**, **PS-GEO-04 [1995,1995]**,
  **PS-GEO-05 [2003,2004]**, **PS-GEO-06 [2005,2006]**, and
  **PS-GEO-07 [2008,2008]**.
- The CCP chronology input has 75 Georgian rows and records **19 events**: 1978
  new; 1992 reinstated; 1995 new; and amendments in 1999–2006, 2008–2013,
  2017, and 2018. The content input omits 1978 and contains all 18 post-1991
  events. Uncovered years are missing coverage, not CCP non-events.
- The accepted episodes respectively concern republican authority plus
  competitive representation, a new directly controlled presidency, coercive
  interruption plus restored representative selection, the 1995 constitutional
  allocation plus a five-percent exclusion rule, the 2004 executive allocation
  plus government-continuity controls, new 2005 executive/judicial rules plus
  permanent-party financing operating in 2006, and 2008 executive/checking
  changes plus the five-percent rule used in that year's election.

## Source register

S1 and S2 are candidate sources only. Official legal texts decide formal content;
official institutional, administrative, electoral, and independent legal records
decide effectiveness. A consolidated act is used for its original-act history
and identified amendments, with the dated amendment text controlling where
available.

- **S1 — Comparative Constitutions Project, Chronology v6:** original local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; 75 Georgian input rows, with
  explicit missing-coverage treatment; [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — Comparative Constitutions Project, Content v3:** original local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; all 18 post-1991 event rows were
  screened. The 1992 and 2001–2004 rows are available/non-imputed; 1995, 1999,
  and 2000 are imputed from 2001; 2005 onward are imputed from 2004. The legal
  texts below therefore control content; [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — Georgian SSR Constitution of 1937:** [full primary-text reproduction](https://rrc.ge/law/Gkon_1937_02_13_e.htm).
  It supplies the pre-period republican legislative, executive, judicial,
  electoral, and checking baseline.
- **S4 — Georgian SSR Constitution of 15 April 1978:** [primary text](https://rrc.ge/law/Gkon_1978_04_15_e.htm)
  and Presidential Library [official-edition record](https://www.prlib.ru/item/1417905).
- **S5 — Georgian SSR constitutional amendments of 18 November 1989:**
  [primary text](https://rrc.ge/law/kan_1989_11_18_e.htm), covering republican
  control over Union laws, secession, Supreme Council authority, constitutional
  observance, public control, and judicial election.
- **S6 — 1990 sovereignty and transition instruments:** [9 March declaration](https://rrc.ge/law/dadg_1990_03_09_e.htm),
  [20 June declaration](https://rrc.ge/law/dadg_1990_06_20_e.htm), and
  [14 November transition law](https://matsne.gov.ge/ka/document/view/32056).
  The last establishes the transitional basic law, republican legal supremacy,
  independent authority outside listed Union competences, and deletion of the
  Communist Party wording from Article 6.
- **S7 — 1990 Supreme Council election law and operation:** [Law 228-XI of
  18 August](https://www.matsne.gov.ge/ka/document/view/5542532), supplying
  universal, equal, direct, secret selection, 250 deputies divided equally
  between single-member and party-list selection, and multiparty candidate
  rights; Central Election Commission, [historical record](https://cesko.ge/res/old/other/9/9078.pdf)
  (HTTP 403 on direct retrieval); Transparency International Georgia,
  [Representation of Political Forces, 1990–2016](https://transparency.ge/sites/default/files/post_attachments/representation_of_political_forces_in_the_legislative_body_of_georgia_in_the_period_between_1990_and_2016_0.pdf).
  The latter records the 28 October/11 November operation and multiparty
  competition.
- **S8 — 1991 independence, presidency, and presidential selection:**
  [Act on Restoration of State Independence, 9 April](https://matsne.gov.ge/en/document/view/32362);
  [Law on the President, 14 April](https://rrc.ge/law/KanonSaq_14_04_1991_E.htm);
  [presidential-election law, 18 April with May amendments](https://matsne.gov.ge/ka/document/view/5495945).
  The election law supplies universal, equal, direct, secret selection, a
  five-year term, nomination, and administration; the first election was held
  on 26 May 1991.
- **S9 — 1992 coercive interruption and interim restoration:** [Military Council
  act of 2 January](https://rrc.ge/law/mimart_1992_02_01_E.htm), suspending the
  Constitution, dissolving Parliament, and subordinating governmental bodies;
  [21 February declaration](http://rrc.ge/law/dekl_1992_02_21_e.htm), recognizing
  the 1921 Constitution and promising elections; [24 February legislation decree](https://rrc.ge/law/dekr_1992_02_24_e.htm).
- **S10 — 1992 State Power and parliamentary selection:** [Law on State Power,
  6 November](https://matsne.gov.ge/ka/document/view/5002871), expressly making
  the Parliamentary Elections Regulation part of the interim legal basis and
  supplying Parliament's composition, selection, authority, appointment,
  checking, confidence, succession, and early-election rules;
  [Inter-Parliamentary Union 1992 election record](http://archive.ipu.org/parline-e/reports/arc/2119_92.htm);
  S7 for Transparency International's identification of the election regulation,
  its two-percent exclusion rule, and the 24 parties crossing it. The Central
  Election Commission's [Electoral History of Georgia](https://history.cec.gov.ge/PDF/ElectoralHistoryOfGeorgia.pdf)
  is an official corroborating record but returned HTTP 403 on direct retrieval;
  no unverified clause is attributed to that PDF.
- **S11 — 1995 Constitution and parliamentary-election law:** official
  [versioned Constitution](https://matsne.gov.ge/en/document/view/30346), adopted
  24 August and entering into force 17 October 1995;
  [publication history](https://matsne.gov.ge/en/document/view/30346?publication=10);
  [parliamentary-election law](https://www.refworld.org/legal/legislation/natlegbod/1995/en/20735),
  supplying direct mixed selection, 150 list and 85 majoritarian seats,
  candidacy, and a five-percent exclusion rule; [official act-entry resolution](https://matsne.gov.ge/ka/document/view/37618).
- **S12 — 1995 operation:** [Inter-Parliamentary Union record](http://archive.ipu.org/parline-e/reports/arc/2119_95.htm)
  for the 5 November election, three parties crossing five percent, the first
  session on 25 November, and presidential oath on 26 November;
  [OSCE parliamentary and presidential election statement](https://www.oscepa.org/en/documents/election-observation/election-observation-statements/georgia/statements-11/2073-1995-parliamentary-and-presidential).
- **S13 — 1996 national institutional statutes:** [Constitutional Court Law](https://www.refworld.org/legal/legislation/natlegbod/1996/103663)
  and [official consolidated act](https://matsne.gov.ge/en/document/view/32944);
  [Constitutional Proceedings Law, original 1996 record](https://matsne.gov.ge/en/document/view/32986);
  [Public Defender Law](https://www.refworld.org/legal/legislation/natlegbod/1996/en/92833)
  and [official consolidated act](https://matsne.gov.ge/en/document/view/33034);
  Constitutional Court, [official establishment and competence record](https://www.constcourt.ge/en/court/about-the-court).
- **S14 — 1997 national statutes:** [Political Associations Law 1028](https://matsne.gov.ge/en/document/view/28324)
  and [primary-text excerpts](https://legislationline.org/taxonomy/term/13222);
  [General Courts Law](https://matsne.gov.ge/en/document/view/90676);
  [State of Emergency Law 972](https://matsne.gov.ge/en/document/view/33472);
  [presidential-election act and its 17 October 1997 organic revision](https://matsne.gov.ge/ka/document/view/1229530).
  The party law supplies permanent organization, registration, activity,
  finance, reporting, suspension, and liquidation rules.
- **S15 — 1999 constitutional amendments:** [Law 2221](https://matsne.gov.ge/ka/document/view/16294),
  raising the proportional exclusion threshold to seven percent, and
  [Law 2224](https://matsne.gov.ge/en/document/view/11950) ([Georgian text](https://matsne.gov.ge/ka/document/view/11950)),
  adding a presidential candidate-ineligibility rule.
- **S16 — 2000 screened acts:** [constitutional Law 260](https://matsne.gov.ge/ka/document/view/16954),
  concerning Ajara status and consequential terminology; [national
  parliamentary-election amendment Law 197 of 10 March](https://matsne.gov.ge/ka/document/view/16858),
  supplying candidate access, registration, electoral-administration, and
  related general rules; Transparency International Georgia,
  [Political Parties in Georgia: Issues of Party Financing](https://www.transparency.ge/sites/default/files/Political%20Parties%20in%20Georgia%2C%20Issue%20of%20Party%20Financing.pdf),
  recording Parliament's 19 May resolution allocating 150 GEL monthly per
  proportionally elected MP.
- **S17 — 2001 constitutional and electoral acts:** [constitutional Law 826](https://matsne.gov.ge/ka/document/view/15226),
  establishing the constitutional agreement, three-fifths parliamentary
  approval, presidential signature, and review; [replacement Election Code and
  repeal history identifying the 2001 act](https://matsne.gov.ge/en/document/view/1557168).
- **S18 — 2002 screened acts:** [constitutional Law 1689](https://matsne.gov.ge/ka/document/view/14080),
  concerning Abkhaz status, language, and terminology; S13 for the 2002
  Constitutional Proceedings amendments, which are routine procedure.
- **S19 — 2003 screened acts and electoral amendment:** [constitutional Law 2597](https://matsne.gov.ge/ka/document/view/12778),
  concerning education only; OSCE/ODIHR–Venice Commission [assessment of the
  November 2003 Election Code amendments](https://www.osce.org/files/f/documents/8/7/25420.pdf),
  including CEC chair selection; European Court of Human Rights,
  [Georgian National Communications Commission v. Georgia](https://hudoc.echr.coe.int/eng?i=001-77033),
  for the institutional account; S14 for the emergency-law amendment history.
- **S20 — 2004 constitutional amendments and operation:** [Law 3272](https://matsne.gov.ge/ka/document/view/13294),
  replacing the Government chapter and changing confidence, no-confidence,
  dissolution, presidential succession, parliamentary budget/checking,
  Constitutional Court standing, Chamber of Control, and military-consent
  rules; [Law 6](https://matsne.gov.ge/ka/document/view/13534) on MP arrest
  consent; [Law 306](https://matsne.gov.ge/ka/document/view/30448) on Ajara-status
  review; Parliamentary Assembly of the Council of Europe,
  [2004 implementation and government record](https://pace.coe.int/files/10747/html).
- **S21 — 2005 constitutional and party-finance changes:** [Law 1010](https://matsne.gov.ge/ka/document/view/30862)
  on parliamentary size/selection and faction threshold; [Law 2494](https://matsne.gov.ge/ka/document/view/25318)
  on ministerial dismissal and party membership of state officials, judges, and
  prosecutors; [Law 2496](https://matsne.gov.ge/ka/document/view/25324) on judicial
  eligibility/tenure, Constitutional Court appointment, election and rights
  review, and Supreme Court cassation; S14 for the official party-law history;
  S16 for the December 2005 replacement financing formula, its 1 January 2006
  effective date, and the table of actual 2006 receipts.
- **S22 — 2006 constitutional acts:** [Law 4133](https://matsne.gov.ge/ka/document/view/25852),
  changing election timing, presidential and parliamentary terms, presidential
  appointment powers, the judicial system, and establishing a judge-majority
  High Council of Justice; [Law 4135](https://matsne.gov.ge/ka/document/view/25864)
  on education; [Law 4136](https://matsne.gov.ge/ka/document/view/25870) on military
  terminology; [Law 4137](https://matsne.gov.ge/ka/document/view/25876) on rights.
- **S23 — 2007 judicial governance:** S14 for the official General Courts act
  history and June 2007 amendments transferring/reorganizing judicial
  governance; European Commission [institutional review](https://www.parliament.bg/pub/ECD/76142SEC_2008_393_EN_DOCUMENTDETRAVAIL_p.pdf);
  [Georgian Court Watch institutional account](https://courtwatch.ge/en/articles/96c6bd03-c5d9-4fab-a519-90ba7c668444).
- **S24 — 2008 constitutional amendments and operation:** [Law 5833](https://matsne.gov.ge/ka/document/view/20542)
  on presidential succession, Government, territorial representatives, and
  election timing; [Law 5853](https://matsne.gov.ge/ka/document/view/20692) on
  75/75 selection, five-percent exclusion, and nomination; [Law 343](https://matsne.gov.ge/ka/document/view/19060)
  on faction threshold; [Law 344](https://matsne.gov.ge/ka/document/view/19066) on
  impeachment, presidential dismissal, and prosecution under the Justice
  Ministry; [Inter-Parliamentary Union 2008 election record](http://archive.ipu.org/parline-e/reports/arc/2119_08.htm),
  confirming the seven-to-five-percent change, 21 May election, and 7 June first
  session; [Prosecutor's Office Law history](https://matsne.gov.ge/en/document/view/19090).
- **S25 — 2009 screened acts:** [constitutional Law 1674](https://matsne.gov.ge/ka/document/view/89632)
  fixing Parliament's location; [constitutional Law 1675](https://matsne.gov.ge/ka/document/view/89638)
  restoring a specified cohort's mandates; OSCE/ODIHR–Venice Commission
  [joint review of the 28 December electoral amendments](https://cdn.osce.org/sites/default/files/f/documents/8/8/68715.pdf),
  including CEC chair election; OHCHR [Public Defender reform record](https://www.ohchr.org/sites/default/files/Documents/HRBodies/OPCAT/NPM/PM_Georgia_NV_28102009.pdf);
  [replacement National Bank Law](https://matsne.gov.ge/en/document/view/101044).
- **S26 — 2010 constitutional acts:** [Law 3710](https://matsne.gov.ge/ka/document/view/1080890),
  a broad executive–legislative, judicial, and local reform with staggered
  operation through 2013; [Law 4033](https://matsne.gov.ge/ka/document/view/1168565),
  requiring a referendum for specified national tax increases and allocating
  initiative to Government; [Law 2565](https://matsne.gov.ge/ka/document/view/91378),
  concerning local elections only.
- **S27 — 2011 constitutional and electoral acts:** [Law 5630](https://matsne.gov.ge/ka/document/view/1556256),
  changing prisoner voting, 77/73 composition, mandate supplementation, veto
  override, and constitutional-amendment majority; [Law 4985](https://matsne.gov.ge/ka/document/view/1405338),
  correcting the Parliament-location act; [replacement Election Code of
  27 December 2011, document 5636, official record](https://matsne.gov.ge/en/document/view/1557168).
- **S28 — 2012 constitutional acts:** [Law 6238](https://matsne.gov.ge/ka/document/view/1661721),
  lowering MP candidacy age to 21 and creating temporary EU-citizen electoral
  access; [Law 6239](https://matsne.gov.ge/ka/document/view/1661745), establishing
  State Audit Service authority, parliamentary appointment, and reporting;
  [Law 6240](https://matsne.gov.ge/ka/document/view/1661774) on parliamentary audit
  control; [Law 6602](https://matsne.gov.ge/ka/document/view/1696093), concerning
  Lazika only.
- **S29 — 2013 constitutional acts:** [Law 496](https://matsne.gov.ge/ka/document/view/1877698)
  on dissolution restrictions, Government resignation, and appointment;
  [Law 1456](https://matsne.gov.ge/ka/document/view/2045059) on no-confidence and
  budget-dissolution machinery in the 2010 act.
- **S30 — 2015 prosecutorial reform and operation:** [Prosecutor's Office Law and
  amendment history](https://matsne.gov.ge/en/document/view/19090), creating the
  Prosecutorial Council and Conference of Prosecutors and changing parliamentary
  appointment/removal and the Chief Prosecutor's non-renewable six-year term;
  Venice Commission [adopted-law opinion](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2015)039-e);
  [actual Chief Prosecutor appointment record](https://civil.ge/archives/125130).
- **S31 — 2017 constitutional recast:** [Law 1324](https://matsne.gov.ge/ka/document/view/3811818),
  changing presidential, Government, parliamentary, judicial, and party rules,
  with a three-percent threshold and future fully proportional and indirect
  presidential selection. Its transition clauses make the principal recast
  operative upon the next elected President's oath, retain 77/73 and three
  percent for the next Parliament, and give the next President a six-year term.
- **S32 — 2018 constitutional correction and parliamentary Rules:**
  [constitutional Law 2071](https://matsne.gov.ge/ka/document/view/4110673), mainly
  correcting the 2017 act and changing a constitutional-review period from one
  year to 15 months; [Rules of Procedure of Parliament, adopted 6 December 2018](https://matsne.gov.ge/en/document/view/4401423),
  a legislative act with force of law governing national parliamentary powers,
  investigative commissions, reports, interpellation, confidence,
  no-confidence, appointment, and impeachment, with staggered implementation
  through 2019.
- **S33 — Permanent-party finance operation:** GRECO, [Third Evaluation Round
  report on Georgia](https://rm.coe.int/16806c62d3), especially paragraphs
  19–23, distinguishing regular party support from campaign finance and
  recording recurring support and named-party payments in 2010; IFES,
  [Political Party Funding in Georgia](https://www.ifes.org/sites/default/files/migrate/political_party_funding_in_georgia_2011_0.pdf),
  independently distinguishing permanent organizational support from campaign
  accounts. These sources are used for institutional operation only.

## 1. Continuity and national-scope convention

GEO is one continuous panel country covering the Georgian SSR's operative legal
order, sovereignty and independence, the 1992 interim orders, the 1995
Constitution, and later constitutional orders. The 1937 Constitution supplies
the pre-period baseline; it is not redated into 1945. The 1978 replacement
belongs to the same panel (S3, S4).

USSR-to-Georgia succession is separate from USSR/RUS coding. All-Union acts were
screened but were not copied mechanically. Central USSR institutional changes
are not GEO events merely because Georgian SSR deputies participated.
Republican constitutional, electoral, judicial, sovereignty, party, and
parliamentary acts enter when they directly alter Georgia's own national access
to or organization of political power. The 1989–1991 republican instruments
established legal supremacy and independent state authority; thereafter the
panel follows Georgia rather than USSR or Russian events (S5–S8).

A formal event requires a new general rule directly governing national political
access or authority. Local-only rules, policy or rights content alone, routine
procedure or administration, individual succession, turnover, and failed
proposals are excluded. Formal promulgation or entry into force controls the
annual formal code. Structural coding separately requires two different
effective dimensions, each with a legal anchor and operative evidence, within
`end_year - start_year <= 2`.

## 2. Accepted formal-event ledger

“CCP non-event” below means no CCP constitutional event was recorded in a year
with usable coverage; it does not describe years of missing coverage. Multiple
qualifying acts in a year collapse to one annual ID.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-GEO-01 | 1978 | Chronology-only new | Replacement Georgian SSR Constitution supplied general republican franchise, Supreme Soviet selection and authority, executive and judicial organization, and amendment rules | S1, S4 |
| RC-GEO-02 | 1989 | No CCP event | Republican amendments directly changed control over Union laws, secession, Supreme Council authority, constitutional checking, public control, and judicial selection | S5 |
| RC-GEO-03 | 1990 | No CCP event | Sovereignty and transition instruments allocated supreme legal and governmental authority to the republic; the Supreme Council election law supplied general competitive national selection and candidacy rules | S6, S7 |
| RC-GEO-04 | 1991 | No CCP event | Independence act vested supreme state authority in Georgia; presidency and election acts created an operative national presidency, direct selection, executive/veto/checking powers, nomination, and administration | S8 |
| RC-GEO-05 | 1992 | Reinstated | Military Council and restoration instruments suspended and replaced the prior order; the Law on State Power supplied a complete interim allocation, appointment, checking, confidence, succession, emergency, and early-election rules | S1, S2, S9, S10 |
| RC-GEO-06 | 1995 | New | The Constitution directly supplied national executive, legislative, judicial, electoral, party, emergency, and checking rules; the implementing election act supplied general mixed selection and a five-percent exclusion rule | S1, S2, S11, S12 |
| RC-GEO-07 | 1996 | CCP non-event | Constitutional Court and Constitutional Proceedings acts supplied general appointment, jurisdiction, standing, and binding-review rules; the Public Defender act supplied a national institutional check | S13 |
| RC-GEO-08 | 1997 | CCP non-event | Party, General Courts, emergency, and presidential-election acts supplied general national organization, judicial authority, emergency allocation, and selection rules | S14 |
| RC-GEO-09 | 1999 | Amendment | Law 2221 changed national-list access through a seven-percent exclusion rule; Law 2224 changed presidential candidacy | S1, S2, S15 |
| RC-GEO-10 | 2000 | Amendment screened separately | Law 197 supplied general national parliamentary candidate-access, registration, and electoral-administration rules. The annual code does not depend on the excluded Ajara amendment or on party-payment timing | S16 |
| RC-GEO-11 | 2001 | Amendment | Law 826 established a constitutional agreement and national adoption/review machinery; the replacement Election Code supplied general national selection, candidacy, administration, voting, and dispute rules | S1, S2, S17 |
| RC-GEO-12 | 2003 | Amendment screened separately | November Election Code amendments changed CEC chair selection and national electoral authority; the emergency amendment also qualifies. The education-only constitutional amendment does not drive the annual code | S19 |
| RC-GEO-13 | 2004 | Amendment | Law 3272 recast Government and executive–legislative confidence, no-confidence, dissolution, succession, budget, checking, Court-standing, audit, and military-consent rules; Laws 6 and 306 added arrest-consent and status-review changes | S1, S2, S20 |
| RC-GEO-14 | 2005 | Amendment | Laws 1010, 2494, and 2496 changed parliamentary selection/factions, ministerial dismissal and official party membership, judicial tenure, constitutional appointment/review, and cassation; the December party-finance amendment changed recurring state support | S1, S2, S21 |
| RC-GEO-15 | 2006 | Amendment | Law 4133 changed national election timing and terms, presidential appointment, judicial organization, and High Council of Justice composition | S1, S2, S22 |
| RC-GEO-16 | 2007 | CCP non-event | June General Courts amendments transferred and reorganized national judicial governance and appointment-related authority | S23 |
| RC-GEO-17 | 2008 | Amendment | Laws 5833, 5853, 343, and 344 changed presidential succession/Government, mixed selection and five-percent access, faction formation, impeachment, presidential dismissal, and prosecutorial placement | S1, S2, S24 |
| RC-GEO-18 | 2009 | Amendment screened separately | December Election Code amendments changed CEC chair election; the Public Defender reform and replacement National Bank act supplied additional general national authority. The two constitutional acts do not drive the annual code | S25 |
| RC-GEO-19 | 2010 | Amendment | Law 3710 recast executive–legislative, judicial, and related authority with staggered operation; Law 4033 created referendum control over specified national tax increases and Government initiative | S1, S2, S26 |
| RC-GEO-20 | 2011 | Amendment | Law 5630 changed prisoner voting, parliamentary composition/mandates, veto override, and constitutional-amendment majority; the replacement Election Code supplied general national selection and administration | S1, S2, S27 |
| RC-GEO-21 | 2012 | Amendment | Laws 6238–6240 changed national candidacy and electoral access and created State Audit Service appointment, reporting, and parliamentary-control rules | S1, S2, S28 |
| RC-GEO-22 | 2013 | Amendment | Laws 496 and 1456 changed Government appointment/resignation, dissolution restrictions, no-confidence, and budget-dissolution controls | S1, S2, S29 |
| RC-GEO-23 | 2015 | CCP non-event | Prosecutor's Office amendments created national prosecutorial self-governance and changed parliamentary appointment/removal and the Chief Prosecutor's fixed term | S30 |
| RC-GEO-24 | 2017 | Amendment | Law 1324 recast presidential, Government, parliamentary, judicial, electoral, and party rules, with dated transition to the new order | S1, S2, S31 |
| RC-GEO-25 | 2018 | Amendment screened separately | The replacement parliamentary Rules, a legislative act with force of law, supplied general national investigative, reporting, confidence, no-confidence, appointment, and impeachment rules. The technical constitutional correction is not the basis for acceptance | S32 |

All other years have `regime_change = 0`.

## 3. Complete CCP-event disposition

The chronology records the following 19 events. The content file supplies no
independent 1978 row and supplies no independent content proof where its later
rows are imputed.

| CCP year/event | Disposition and legal reason |
|---|---|
| 1978 chronology-only new | **Accepted — RC-GEO-01:** operative replacement republican constitution; the actual 1978 primary text controls despite omission from the content file (S1, S4) |
| 1992 reinstated | **Accepted — RC-GEO-05:** actual restoration instruments and complete interim Law on State Power, following the coercive suspension (S9, S10) |
| 1995 new, content imputed from 2001 | **Accepted — RC-GEO-06:** actual replacement Constitution and implementing national election act (S11) |
| 1999 amendment, content imputed from 2001 | **Accepted — RC-GEO-09:** actual seven-percent exclusion and presidential-candidacy changes (S15) |
| 2000 amendment, content imputed from 2001 | **Constitutional event rejected:** Law 260 concerns Ajara status and consequential terminology. **RC-GEO-10 independently accepted** through national electoral Law 197 (S16) |
| 2001 amendment | **Accepted — RC-GEO-11:** constitutional-agreement/adoption rules and replacement Election Code (S17) |
| 2002 amendment | **Rejected:** Law 1689 concerns Abkhaz status, language, and terminology; the year's Court-procedure amendments are routine. No separate qualifying annual event was established (S18) |
| 2003 amendment | **Constitutional event rejected:** Law 2597 concerns education only. **RC-GEO-12 independently accepted** through separate electoral and emergency amendments (S19) |
| 2004 amendment | **Accepted — RC-GEO-13:** actual Government, confidence, dissolution, succession, checking, review, and audit changes (S20) |
| 2005 amendment, content imputed from 2004 | **Accepted — RC-GEO-14:** actual parliamentary, executive/judicial, constitutional-review, and party-finance changes (S21) |
| 2006 amendment, content imputed from 2004 | **Accepted — RC-GEO-15:** actual election-timing, term, appointment, and judicial-governance changes; education, military-terminology, and rights-only acts are not the basis (S22) |
| 2008 amendment, content imputed from 2004 | **Accepted — RC-GEO-17:** actual succession/Government, electoral-access, faction, impeachment, dismissal, and prosecutorial changes (S24) |
| 2009 amendment, content imputed from 2004 | **Constitutional event rejected:** Law 1674 fixes Parliament's location and Law 1675 restores a specific cohort's mandates. **RC-GEO-18 independently accepted** through separate national statutes (S25) |
| 2010 amendment, content imputed from 2004 | **Accepted — RC-GEO-19:** actual broad constitutional recast and referendum/Government-initiative changes (S26) |
| 2011 amendment, content imputed from 2004 | **Accepted — RC-GEO-20:** actual franchise, parliamentary, veto, amendment-majority, and replacement Election Code changes (S27) |
| 2012 amendment, content imputed from 2004 | **Accepted — RC-GEO-21:** actual national candidacy/electoral-access and state-audit changes; Lazika-only Law 6602 is excluded (S28) |
| 2013 amendment, content imputed from 2004 | **Accepted — RC-GEO-22:** actual Government appointment, resignation, confidence, and dissolution changes (S29) |
| 2017 amendment, content imputed from 2004 | **Accepted — RC-GEO-24:** actual full constitutional recast and transition rules (S31) |
| 2018 amendment, content imputed from 2004 | **Constitutional event rejected as technical/substantively non-qualifying:** Law 2071 mainly corrects the 2017 act, including a review-period change. **RC-GEO-25 independently accepted** through the replacement parliamentary Rules (S32) |

This accounts for every chronology event and every post-1991 content event.
Each CCP non-event year was separately screened for national electoral, party
and party-finance, constitutional/judicial, emergency, referendum, ombuds,
audit, prosecution, and parliamentary-checking statutes.

## 4. Pre-1991 and other screened candidates rejected

| Act/window | Determination |
|---|---|
| 1937 Georgian SSR Constitution | Pre-period baseline, not redated into 1945 (S3) |
| 1945–1977 all-Union amendments and central reorganizations | Central USSR institutional changes are not imported into GEO. Republican acts require their own national content |
| 1977 USSR Constitution and 1988–1990 all-Union reforms | Union-level context; GEO independently codes operative 1978, 1989, 1990, and 1991 republican instruments (S4–S8) |
| Soviet local-council, territorial, economic-administration, and routine judicial-procedure measures | Local/subnational administration or routine procedure, excluded from national formal change |
| 1993–1994 constitutional commissions and drafting | Drafting activity and ordinary administration did not establish an enacted replacement national rule |
| 1996 Constitutional Court launch | Institutional operation corroborates the 1996 statutes; it is not an additional annual legal event (S13) |
| 1998 capital-status, local, policy, and routine administrative legislation | No qualifying new general national political-access or authority rule established |
| 2000 constitutional Law 260 | Ajara status and consequential terminology, excluded; national Law 197 independently qualifies (S16) |
| 19 May 2000 party-finance resolution | TI establishes a general recurring allocation rule, but actual payment timing is not established. It is screened as party-finance content, while RC-GEO-10 rests on Law 197 (S16) |
| 2002 constitutional Law 1689 and Constitutional Proceedings amendments | Abkhaz status/language/terminology and routine procedure, respectively; no formal positive (S18) |
| 2003 constitutional Law 2597 and Rose Revolution | Education-only amendment excluded. Protests, resignation, annulment, succession, and government turnover are not legal rules; separate electoral/emergency amendments qualify (S19) |
| 2006 Laws 4135–4137 | Education-only, military terminology, and rights-only content do not supply the annual acceptance; Law 4133 does (S22) |
| 2009 constitutional Laws 1674–1675 | Parliament location and restoration of an identified cohort's mandates are institutional siting and individual/cohort authority, not a new general national allocation; separate statutes qualify (S25) |
| 2010 Law 2565 | Local-election-only content excluded; Laws 3710 and 4033 independently qualify (S26) |
| 2011 Law 4985 | Technical correction of the Parliament-location act; Law 5630 and the Election Code independently qualify (S27) |
| 2012 Law 6602 | Lazika-only content excluded; Laws 6238–6240 independently qualify (S28) |
| 2014 Local Self-Government Code and independent-candidate/local-election changes | Local-only rules; national redistricting and routine national electoral amendments screened did not establish an additional qualifying general rule |
| 2016 electoral redistricting and Constitutional Court procedure | Territorial administration and routine procedure; no additional qualifying general national act established |
| 2018 constitutional Law 2071 | Primarily technical correction of the 2017 recast, including review timing; excluded. The separately enacted parliamentary Rules qualify (S32) |
| 2019 failed proportional-representation proposal and routine amendments | Failed proposals and routine administration are excluded; no qualifying enacted national act established |
| Later elections, officeholder succession, court decisions, budgets, and continued party payments | Operation and persistence only; they do not create annual formal events without a new qualifying act |

## 5. Accepted StructuralChange episodes

### PS-GEO-01 — process interval [1989,1990], effective pair 1989–1990, principal year 1990

**Confidence: medium-high. Direction: republican separation of authority and
more independent competitive representation during an incomplete
Soviet-to-independence transition.** Election outcomes are corroboration only.

#### Dimension (a): separation/allocation — republican authority operating

- **Legal anchors:** the 18 November 1989 amendments supplied republican control
  over Union laws, secession, Supreme Council authority, constitutional
  observance, public control, and judicial election. The 1990 sovereignty and
  transition acts then supplied republican legal supremacy and independent
  authority outside enumerated Union competences (S5, S6).
- **Effective date:** **1989** for the new republican constitutional authority;
  the 1990 instruments confirm its operative continuation and expansion.
- **Operative evidence:** the sitting republican institutions governed under
  these amendments and issued the 1990 sovereignty and transition instruments.
  This is an observed change in the locus and checking of republican authority,
  rather than a date inferred from the USSR Constitution or later independence.

#### Dimension (b): independence of representation — competitive mixed selection operating

- **Legal anchor:** Law 228-XI of 18 August 1990 supplied universal, equal,
  direct, secret selection; 250 deputies, with 125 single-member and 125
  party-list seats; and candidate rights for multiple parties (S7).
- **Effective date:** **1990**, when the new rules governed the Supreme Council
  election.
- **Operative evidence:** voting occurred on 28 October and 11 November with
  multiple parties and produced the legislature exercising republican authority
  (S7). The competitive-selection rule supplies `(b)`; winners and seat shares
  do not.

The effective pair satisfies `1990 - 1989 = 1`. **Alternative:** deletion of the
Communist Party wording from Article 6 in the 1990 transition law supplies `(c)`
party–state evidence. An `(a)+(c)` reading reaches the same principal year and
does not create another episode.

### PS-GEO-02 — process interval [1990,1991], effective pair 1991–1991, principal year 1991

**Confidence: high. Direction: a new executive allocation combined with direct
electoral control over presidential continuity.** Both mechanisms were new and
operative in 1991.

#### Dimension (a): separation/allocation — operative national presidency

- **Legal anchors:** the 14 April Law on the President created the presidency and
  supplied executive, veto, appointment, and checking authority; the 18 April
  election act made national selection operable (S8).
- **Effective date:** **1991**, when the presidency was filled and began
  operating.
- **Operative evidence:** the 26 May direct election filled the new office. This
  records operation of the new institution, not individual succession under the
  former Supreme Council chairmanship (S8).

#### Dimension (d): control of rulers — direct presidential selection

- **Legal anchors:** the presidency and election acts required universal, equal,
  direct, secret election for a five-year term and supplied nomination and
  administration rules (S8).
- **Effective date:** **1991**, when the direct-selection rule first governed
  access to the presidency and became binding on the officeholder.
- **Operative evidence:** the May election implemented the new selection
  mechanism. The electoral event corroborates operation; the distinct `(d)`
  dimension is voters' new legal control over presidential continuity, without
  inventing a term-limit claim.

The effective pair satisfies `1991 - 1991 = 0`. **Alternative:** 1990 republican
sovereignty plus 1991 independence would reuse the preceding transformation.
The accepted pair instead uses the two new 1991 presidential mechanisms.

### PS-GEO-03 — process interval [1992,1992], effective pair 1992–1992, principal year 1992

**Confidence: medium. Direction: coercive interruption and a new interim
allocation, followed by restored representative access under a lower exclusion
rule.** The code records institutional transformation without treating the coup
or later election alone as sufficient.

#### Dimension (a): separation/allocation — suspension and replacement interim order

- **Legal anchors:** the Military Council suspended the Constitution, dissolved
  Parliament, and subordinated government bodies; the February restoration acts
  recognized the 1921 constitutional inheritance; the 6 November Law on State
  Power supplied Parliament's legislative/checking authority, selection and
  removal of the head of state, executive and judicial appointments, confidence,
  emergency, succession, and early-election rules (S9, S10).
- **Effective date:** **1992**, during the Military Council/State Council
  interval and then under the November interim law.
- **Operative evidence:** the prior Constitution and Parliament were actually
  displaced; the newly elected Parliament convened and operated under the
  November allocation and selected the head of state (S9, S10).

#### Dimension (b): independence of representation — new parliamentary-selection regulation operating

- **Legal anchor:** the Parliamentary Elections Regulation supplied the new
  mixed selection and two-percent exclusion rule. The primary Law on State Power
  expressly identifies that Regulation as part of the interim legal basis and
  itself requires universal, equal, direct, secret, proportional, and
  majoritarian selection. Transparency International supplies the Regulation's
  composition and two-percent rule (S10).
- **Effective date:** **1992**, when the Regulation governed the 11 October
  parliamentary election.
- **Operative evidence:** IPU records the election, multiparty competition, and
  the new Parliament's November convocation; Transparency International records
  24 parties crossing two percent (S7, S10). Seat arithmetic is corroboration,
  while the changed exclusion and selection rules supply `(b)`.

The effective pair satisfies `1992 - 1992 = 0`. **Source limitation:** the
official CEC historical PDF was access-blocked. The primary State Power law
supplies the institutional link and selection principles; the exact two-percent
rule comes from Transparency International, with IPU independently confirming
operation. This limitation is why confidence is medium. **Alternative:** the
1991 direct presidential-election rule cannot supply `(b)` here because the
presidency had been displaced and the 1992 representative-selection mechanism
was newly enacted and used.

### PS-GEO-04 — process interval [1995,1995], effective pair 1995–1995, principal year 1995

**Confidence: high. Direction: a new constitutional allocation plus changed
party-list access.** The five-percent exclusion rule supplies the second
dimension.

#### Dimension (a): separation/checking — new constitutional allocation operating

- **Legal anchors:** the Constitution adopted 24 August supplied national
  executive, legislative, judicial, electoral, emergency, and checking rules;
  the election act supplied implementing selection rules (S11).
- **Effective date:** **17 October 1995** for the Constitution, with the new
  Parliament selected and convened that November.
- **Operative evidence:** the 5 November parliamentary and presidential
  elections, the 25 November first session, and the 26 November presidential
  oath demonstrate operation under the new order (S12).

#### Dimension (b): independence of representation — five-percent national-list exclusion

- **Legal anchor:** the 1995 parliamentary-election law supplied 150 list seats,
  85 majoritarian seats, and a five-percent rule for access to list mandates
  (S11).
- **Effective date:** **November 1995**, when the rule governed the first
  election under the Constitution.
- **Operative evidence:** IPU records allocation only to the three parties
  crossing five percent and the new Parliament's first session (S12). The
  operating exclusion rule supplies `(b)`, rather than PR-seat arithmetic or
  winners' seat totals.

The effective pair satisfies `1995 - 1995 = 0`. The direct presidential-election
mechanism already existed in 1991, so 1995 cannot claim a new `(d)` dimension.
**Alternative:** new constitutional review reinforces `(a)` but cannot substitute
for the independently operating `(b)` rule or create another episode.

### PS-GEO-05 — process interval [2003,2004], effective pair 2004–2004, principal year 2004

**Confidence: high. Direction: a new executive–legislative allocation combined
with parliamentary controls over governmental continuity.** The Rose Revolution
and officeholder changes supply context and corroboration only.

#### Dimension (a): separation/allocation — recast Government and executive–legislative authority

- **Legal anchor:** Law 3272 replaced the Government chapter and changed prime
  ministerial and ministerial office, presidential/Government authority,
  parliamentary budget and checking, dissolution, succession, Court standing,
  audit, and military-consent rules (S20).
- **Effective date:** **February 2004**, when the amendments entered into force
  and the new governmental allocation was installed.
- **Operative evidence:** PACE records adoption on 6 February and operation of
  the new system, including formation of the Government under the amended
  Constitution (S20). Government formation corroborates institutional operation;
  it is not an alternation dimension.

#### Dimension (d): control of rulers — confidence, no-confidence, and dissolution controls

- **Legal anchor:** the same act created a general parliamentary
  confidence/no-confidence mechanism and linked governmental continuity,
  budgetary decisions, and dissolution under constitutional rules (S20).
- **Effective date:** **2004**, when these controls governed the new Government
  and Parliament.
- **Operative evidence:** formation and parliamentary confidence for the 2004
  Government used the new machinery. The new rules control continuation in
  office independently of the allocation of day-to-day executive authority.

The effective pair satisfies `2004 - 2004 = 0`. **Alternative:** the 2004 repeat
proportional election and turnover cannot supply `(b)` or `(d)` by themselves.
The accepted `(d)` dimension is the enacted continuity-control machinery.

### PS-GEO-06 — process interval [2005,2006], effective pair 2005–2006, principal year 2006

**Confidence: medium. Direction: new executive/judicial allocation followed by
durable state integration of permanent party organizations.** The party-finance
code depends on the new recurring mechanism and actual payments, not on funding
levels or election outcomes.

#### Dimension (a): separation/allocation — 2005 executive and judicial authority changes

- **Legal anchors:** Law 2494 changed ministerial dismissal and party-membership
  constraints for state officials, judges, and prosecutors. Law 2496 changed
  judicial eligibility/tenure, Constitutional Court appointment and review, and
  Supreme Court cassation authority (S21).
- **Effective date:** **2005**, when these general rules entered the operative
  constitutional order.
- **Operative evidence:** the enacted national rules governed ministerial,
  judicial, and constitutional-review offices from 2005; the Court's official
  institutional record confirms the operating appointment and review framework
  (S13, S21). These are new allocation/checking rules, not continued operation
  of the 2004 confidence mechanism.

#### Dimension (c): party–state relationship — recurring permanent-party finance operating

- **Legal anchor:** December 2005 amendments to Article 30 of the Political
  Associations Law replaced the prior arrangement with a vote- and seat-based
  recurring support formula for qualifying permanent parties, effective
  1 January 2006 (S14, S21).
- **Effective date:** **1 January 2006**, the statutory effective date of the new
  financing mechanism.
- **Operative evidence:** Transparency International's table records actual
  party receipts under the system in 2006. GRECO later independently documents
  recurring regular-activity support and named-party payments, distinguishing
  them from campaign accounts (S16, S33). This establishes durable organizational
  integration and actual operation.

The effective pair satisfies `2006 - 2005 = 1`. **Alternative:** pairing the new
financing with the 2004 executive allocation would reuse PS-GEO-05's first
dimension. The 2005 acts supply a distinct new `(a)` dimension, so no rolling
persistence claim is needed. Repeating payments after 2006 cannot move or
replicate this episode.

### PS-GEO-07 — process interval [2008,2008], effective pair 2008–2008, principal year 2008

**Confidence: medium. Direction: modified executive continuity/checking combined
with lower party-list exclusion.** The threshold's actual use, not parliamentary
seat shares, supplies the second dimension.

#### Dimension (a): separation/allocation — executive succession, Government, and checking changes

- **Legal anchors:** Law 5833 changed presidential succession, Government
  composition and vice-premiership, territorial executive representation, and
  election timing. Law 344 changed impeachment and presidential-dismissal rules
  and placed prosecution under the Justice Ministry; Law 343 changed faction
  formation (S24).
- **Effective date:** **2008**, when the constitutional amendments entered into
  force and governed the sitting national institutions.
- **Operative evidence:** the amended Government and electoral order operated in
  2008, including the May Parliament and Government identified by IPU. Law 5833
  took immediate effect, and the year's institutional operation corroborates the
  new allocation; no presidential-succession event is required to prove every
  contingency was exercised (S24).

#### Dimension (b): independence of representation — five-percent exclusion operating

- **Legal anchor:** Law 5853 changed the mixed composition to 75/75 and reduced
  the national proportional exclusion threshold from seven to five percent,
  together with nomination changes (S24).
- **Effective date:** **May 2008**, when the amended rules governed the national
  parliamentary election.
- **Operative evidence:** IPU expressly records the seven-to-five-percent
  reduction, its use on 21 May, and the new Parliament's 7 June session (S24).
  Party results and seat totals are corroboration only.

The effective pair satisfies `2008 - 2008 = 0`. **Alternative:** prosecutorial
placement under the Justice Ministry reinforces `(a)` but is not treated as an
independent second dimension. The accepted pair rests on the separate electoral
access rule. Continued five-percent selection after 2008 is persistence.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1977 | Continuing Soviet party-state and central reorganization | No demonstrated new second effective republican dimension; all-Union events are not imported mechanically |
| 1978–1988 | Replacement Constitution and later Soviet administration | General formal rules exist, but no different second operative dimension is established under the continuing party-state order |
| 1989 before 1990 operation | Republican constitutional amendments | `(a)` was enacted in 1989, but the competitive-selection dimension operated in 1990; no 1989 structural flag |
| 1990–1992 overlapping alternatives | Sovereignty, competition, party–state change, presidency, coercive suspension, and restored Parliament | PS-GEO-01 through PS-GEO-03 use distinct new pairs. Persistence of sovereignty or multiparty competition cannot generate rolling annual episodes |
| 1993–1994 | Constitutional drafting and interim institutional continuity | No enacted replacement constitution or different effective pair; routine administration and drafting excluded |
| 1996–2003 | Court, party, judicial, emergency, electoral, and threshold reforms | Court/checking and judicial organization remain `(a)`. Continuing mixed selection and changes in administration do not establish a separate new effective pair; the 1999 threshold change alone remains `(b)` |
| 1997–2000 party-finance and judicial alternatives | 1997 annual-support authorization, 2000 per-MP resolution, and judicial/court rules | The 1997 Council was presidential/advisory, and actual 2000 payment timing is unverified. Durable permanent-party integration with operation is not established within a datable two-year pair; no 1999/2000 episode is inferred (S14, S16) |
| 2003 Rose Revolution | Protests, Shevardnadze's resignation, annulment, succession, and government formation | Turnover, annulment, and officeholding alone do not qualify. Only independently changed legal dimensions count; PS-GEO-05 rests on the 2004 act |
| 2004–2005 | 2004 constitutional allocation and 2005 judicial/parliamentary changes | PS-GEO-05 is complete in 2004. The 2005 acts alone do not show a different second effective dimension before the new financing mechanism operated in 2006 |
| 2005–2007 judicial changes | 2005 Court/judicial changes, 2006 High Council reform, and 2007 judicial-governance transfer | These changes remain `(a)`. PS-GEO-06 pairs new 2005 `(a)` content with actual 2006 `(c)` financing; 2007 operation cannot create another episode by persistence (S21–S23) |
| 2006–2007 party finance | Enactment in December 2005, effective operation and receipts in 2006, recurring payments later | PS-GEO-06 uses the new mechanism and first demonstrated 2006 operation. Later recurring payments are persistence, not new annual dimensions |
| 2008–2009 | 2008 constitutional/electoral pair, CEC chair changes, ombuds and National Bank reform | PS-GEO-07 uses the operating five-percent rule plus new `(a)`. The 2009 institutional changes remain allocation/checking and continuing selection does not create another pair |
| 2010–2013 | Major 2010 allocation, referendum tax control, 2011 franchise/veto changes, 2012 audit/candidacy changes, 2013 Government controls, and 2012–2013 alternation | The major allocation became substantially operative in 2013, but no distinct second effective dimension of a joint power transformation is established. Elections and alternation corroborate only; incremental candidacy/franchise and audit changes do not establish the required different pair |
| 2014–2016 | Local-self-government changes, redistricting, franchise/seat adjustments, and prosecution/judicial reforms | Local changes are outside national scope; repeated institutional reforms remain `(a)`. PS-GEO-07's continued threshold and PS-GEO-06's party payments cannot supply new dimensions |
| 2015 prosecutorial reform considered separately | Prosecutorial Council, parliamentary appointment/removal, and fixed Chief Prosecutor term | A general formal change and institutional reallocation, but no independently effective second dimension was established within the calendar rule (S30) |
| 2017–2018 deferred electoral transformation | Full PR, indirect presidential selection, three-percent threshold, six-year next-presidential term, reduced presidency, and parliamentary Rules | Full PR and indirect presidential selection were deferred to 2024; three percent first operated in 2020. Those rules are not backdated to 2018. The next President's term and reduced role do not establish a second operative dimension, and the 2018 Rules remain `(a)` (S31, S32) |
| 2019 | Failed electoral amendment, continued parliamentary operation, court decisions, and recurring party finance | Failed proposals and persistence do not create a structural episode |

## 7. Annual-file construction and interpretation

The GEO rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows
from 1945 through 2019 and exactly the columns
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`:

- `regime_change = 1` for the 25 ledger years, otherwise 0;
- `structural_change = 1` only in 1990, 1991, 1992, 1995, 2004, 2006, and 2008;
- `regime_event_id` carries sequential `RC-GEO-01` through `RC-GEO-25` in formal
  event years and is empty in formal zero years;
- `structural_episode_id` appears only in each episode's principal threshold
  year and is empty elsewhere.

A formal one records a new general national rule, not democratic completion. A
structural one records the second effective dimension of a specific episode.
Later persistence, elections, court decisions, and officeholder succession do
not create new flags without new qualifying content.

## 8. Validation and review-sensitive choices

Local validation checks the exact schema and 75-year ordering, GEO-only keys, no
duplicates, binary flags, 25/7 counts, sequential IDs, empty IDs on zeros,
structural IDs linked to their principal years, all 19 CCP dispositions, and all
accepted effective pairs satisfying `end - start <= 2`.

The review-sensitive judgments are: acceptance of chronology-only 1978 from its
primary text; independent statutory acceptance in 2000, 2003, 2009, and 2018
despite excluded constitutional amendments; use of Law 197 rather than unproven
2000 payment operation for RC-GEO-10; acceptance of the 2018 Rules despite
staggered implementation; the medium-confidence 1992 `(b)` reconstruction where
the official CEC PDF is blocked; use of new 2005 `(a)` rules plus actual 2006
permanent-party finance for PS-GEO-06; and the medium-confidence 2008 pairing of
new executive/checking rules with the operating five-percent threshold. The
2010–2013 and 2017–2018 deferred-operation alternatives are rejected on the
present evidence. These choices remain **calibration pending user review**.

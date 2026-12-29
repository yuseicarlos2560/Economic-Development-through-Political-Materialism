# Turkmenistan Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. The coding applies
`docs/Coding_Protocol.md` §§3–4.1 and `docs/STEP4_CODING_WORKFLOW.md` §§1–15 and
§17. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **22 country-years**: **1978, 1989, 1990, 1991, 1992,
  1994, 1995, 1996, 1998, 1999, 2003, 2005, 2006, 2007, 2008, 2009, 2011,
  2012, 2013, 2015, 2016, 2017**.
- `StructuralChange = 1` in **1992, 2003, 2008, 2013, and 2017 only**, for
  **PS-TKM-01 [1990,1992]**, **PS-TKM-02 [2003,2003]**,
  **PS-TKM-03 [2008,2008]**, **PS-TKM-04 [2012,2013]**, and
  **PS-TKM-05 [2016,2017]**, respectively.
- CCP explicitly covers 1991–2019 and records eight events: 1992 new; 1995,
  1999, 2003, 2006, 2008, 2016, and 2017 amendments. Seven are accepted on legal
  content. The 1995 neutrality amendment is excluded, although a separate 1995
  parliamentary statute qualifies. The chronology-only 2017 event is preserved
  and accepted on Constitutional Law 617-V. Pre-1991 blank rows are missing CCP
  coverage, not CCP non-events.
- The most review-sensitive structural judgments are the independent party–state
  effect of the 2003 People's Council composition, the controlled rather than
  oppositional multiparty opening in 2012–2013, and the use of actual Ombudsman
  operation in 2017 as the second dimension after the 2016 tenure extension.

## Source register

S1–S2 are candidate sources only. Official legal texts and primary-text
reproductions determine formal content; institutional records determine operation.
Secondary institutional reports corroborate dates and implementation.

- **S1 — Comparative Constitutions Project, Chronology v6:** original raw file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; explicit coverage begins in 1991;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — Comparative Constitutions Project, Content v3:** original raw file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with categorical conversion
  disabled. It has event rows for 1992, 1995, 1999, 2003, 2006, 2008, and 2016,
  but no 2017 row. Early content is sparse and several entries are imputed;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — 1937 and 1978 Turkmen SSR constitutional baselines:** the 2 March 1937
  Constitution is identified by the [Great Soviet Encyclopedia reproduction](https://booksite.ru/fulltext/1/001/008/112/966.htm);
  the 13 April 1978 replacement is identified by the [Presidential Library's
  official-edition record](https://www.prlib.ru/item/719084), with a
  [primary-text excerpt repository](https://www.axl.cefan.ulaval.ca/asie/turkmenistan-const-RSS-1978.htm).
- **S4 — Turkmen SSR Law on Elections of People's Deputies, 20 October 1989:**
  [Presidential Library, official 1989 Ashgabat edition](https://www.prlib.ru/item/1416171);
  the January 1990 election is described in Michael Ochs, institutional chapter,
  [Cambridge University Press reproduction](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/74624C9D79E77A4335F5B188BFA62479/9780511559204c9_p312-359_CBO.pdf/turkmenistan_the_quest_for_stability_and_control.pdf).
- **S5 — Mejlis, sovereignty, presidency, and independence instruments:**
  [Declaration on State Sovereignty 249-XII, 22 August 1990](https://mejlis.gov.tm/single-law/341?lang=ru);
  [Law 300-XII establishing the presidency, 11 October 1990](https://mejlis.gov.tm/single-law/342?lang=ru);
  [Constitutional Law 573-XII on independence and state organization,
  27 October 1991](https://mejlis.gov.tm/single-law/338?lang=ru). The 23 August
  1990 emergency statute is identified in the repeal clause of the 2013 statute
  in S19.
- **S6 — 1992 Constitution and implementation:** [primary-text English
  reproduction, University of Minnesota Human Rights Library](https://humanrts.umn.edu/research/turkmenistan-constitution.html);
  [ICRC adoption record](https://ihl-databases.icrc.org/en/national-practice/constitution-1992-2008);
  [Law 692-XII on entry into force, 18 May 1992](https://mejlis.gov.tm/single-law/328?lang=ru).
  The implementation law immediately vested presidential powers, transformed the
  Supreme Council into the Mejlis, scheduled the first election for 21 June, and
  expressly applied the two-consecutive-term rule to persons elected after the
  Constitution took effect.
- **S7 — 1994 Mejlis election statute and operation:** [IPU PARLINE, 1994
  election record identifying the new Electoral Law of 13 May 1994](http://archive.ipu.org/parline-e/reports/arc/2325_94.htm);
  [Lexadin legal register](https://www.lexadin.nl/wlg/legis/nofr/oeur/lxwetmi.htm).
- **S8 — Parliamentary statutes of 1995, 2003, and 2005:** Turkmenistan's official
  treaty-report account identifies the Law on the Mejlis of 16 March 1995 and its
  later replacements, [OHCHR document](https://docstore.ohchr.org/SelfServices/FilesHandler.ashx?enc=mtGFxleBGxezEzqs59bV81gIX0ApH4lCsBRs1pjvn41FAXl2UV0mSDTY2Uz9ZemCMxZtjbPqerc0esbPOKDjuw%3D%3D).
  The [2009 replacement's repeal clause](https://parahat.info/law/2009-01-13-zakon-turkmenistana-o-medjlise-turkmenistana)
  identifies the 25 October 2005 act and supplies the general parliamentary,
  checking, inquiry, dissolution, and deputy-status rules.
- **S9 — Law on Normative Legal Acts, 18 June 1996, and replacements:** the
  [2017 Law on Legal Acts, repeal clause](https://mejlis.gov.tm/single-law/74?lang=ru)
  identifies the 1996 act, the 15 June 2000 amendment, the 7 December 2005
  replacement, and the 2007, 2012, and 2015 amendments. The legal hierarchy is
  described by the [GlobaLex legal-system guide](https://www.nyulawglobal.org/globalex/turkmenistan1.html).
- **S10 — Mejlis Election Law replacement, 10 December 1998:**
  [primary-text reproduction](http://www.untuk.org/publications/legislation/tm_gov/001.htm).
  It supplies direct, single-member territorial selection, eligibility,
  nomination, commission, and electoral-review rules.
- **S11 — 1999 constitutional and electoral instruments:** Constitutional Law
  TKK-2, *On the Exceptional Powers of the First President of Turkmenistan
  Saparmurat Turkmenbashi*, 28 December 1999, [legal-act record and text
  repository](https://kanuntm.com/ru/docs/constitutional-law-630/?lang=ru);
  [RIA Novosti's dated account of the unlimited tenure rule](https://ria.ru/20081105/154441913.html);
  Law 349-I on Guarantees of Citizens' Electoral Rights, 22 April 1999, and Law
  353-I on the Central Commission, 30 April 1999, identified in the
  [2011 Central Commission replacement and repeal clauses](https://parahat.info/law/2011-06-01-zakon-turkmenistana-o-centralnoy-komissii-po-vyboram-i-provedeniyu-referendumov-v-turkmenistane).
- **S12 — 2003 constitutional order:** [Constitution as amended 15 August 2003,
  primary-text reproduction](https://www.refworld.org/sites/default/files/2025-05/constitution_of_turkmenistan_version_1992.pdf);
  [Constitutional Law on the Halk Maslahaty, adopted 15 August and effective
  21 August 2003](https://www.refworld.org/legal/legislation/natlegbod/2003/19406);
  [Russian primary-text reproduction](https://www.turkmenistan.ru/ru/node/15143).
- **S13 — 2006 amendments and presidential-election statute:** [official-state
  news account reproduced by Turkmenistan.ru](https://www.turkmenistan.ru/ru/node/18105)
  records the 26 December amendments to Articles 46, 50, 51, and 60, including
  Security Council convening and acting-president selection. The 2006 election
  statute is identified in the [2011 repeal clause](https://parahat.info/law/2011-06-01-zakon-turkmenistana-o-vyborah-prezidenta-turkmenistana).
- **S14 — Law 127-III on the President, 28 June 2007:**
  [CIS legislation record](https://base.spinform.ru/show_doc.fwx?rgn=20724);
  its replacement is documented in the [2011 Law on the President](https://mejlis.gov.tm/single-law/231?lang=ru).
  Both supply general presidential powers, decree, succession, incapacity,
  immunity, and termination rules.
- **S15 — 2008 Constitution:** [26 September 2008 official Russian text with
  English translation, ICC Legal Tools](https://www.legal-tools.org/doc/4f25bf/pdf/);
  [Constitute's searchable reproduction](https://www.constituteproject.org/constitution/Turkmenistan_2008);
  [IPU's December 2008 election record](https://data.ipu.org/election-summary/HTML/2325_08.htm);
  [CRS institutional account](https://www.everycrsreport.com/files/20090910_97-1055_5340cf58401995bf234a30648330ffc988f2312b.html).
- **S16 — 2008 Mejlis election replacement:** [Law of 10 October 2008,
  primary-text reproduction](https://parahat.info/law/2008-10-15-zakon-turkmenistana-o-vyborah-deputatov-medjlisa-turkmenistana-novaya-redakciya).
- **S17 — 2009 national institutional statutes:** [Law 15-IV on the Mejlis,
  9 January 2009](https://parahat.info/law/2009-01-13-zakon-turkmenistana-o-medjlise-turkmenistana);
  [Law on the Court, 15 August 2009](https://parahat.info/law/zakon-turkmenistana-o-sude-1340),
  including judicial appointment, tenure, powers, and repeal of the 29 May 1991
  judicial-organization statute; [Law on the Procuracy, 15 August 2009, with its
  2015 replacement](https://mejlis.gov.tm/single-law/144?lang=ru).
- **S18 — 2011 presidency, election, and electoral-commission statutes:**
  [Law 192-IV on the President, 21 May 2011](https://mejlis.gov.tm/single-law/231?lang=ru);
  [Law 193-IV on Presidential Elections, 21 May 2011](https://parahat.info/law/2011-06-01-zakon-turkmenistana-o-vyborah-prezidenta-turkmenistana);
  [Law 194-IV on the Central Commission, 21 May 2011](https://parahat.info/law/2011-06-01-zakon-turkmenistana-o-centralnoy-komissii-po-vyboram-i-provedeniyu-referendumov-v-turkmenistane).
- **S19 — 2012 party and direct-democracy legislation:** [Law 254-IV on Political
  Parties, 10 January 2012](https://mejlis.gov.tm/single-law/208?lang=ru);
  [Law 312-IV on Referendum, 4 August 2012](https://base.spinform.ru/show_doc.fwx?rgn=53696);
  [Law 344-IV on Guarantees of Electoral Rights, 19 October 2012](https://turkmenistan.gov.tm/ru/post/18317/zakon-turkmenistana-o-garantiyakh-izbiratelnykh-prav-grazhdan-turkmenistana);
  [4 August 2012 Mejlis-election amendment](https://parahat.info/law/2012-08-14-zakon-turkmenistana-o-vnesenii-izmeneniy-i-dopolneniy-v-zakon-turkmenistana-o-vyborah-deputatov-medjlisa-turkmenistana).
- **S20 — 2013 electoral and emergency statutes:** [Electoral Code 395-IV,
  4 May 2013, effective 1 July](https://mejlis.gov.tm/single-code/19?lang=ru);
  [Law 412-IV on the Emergency Regime, 22 June 2013](https://mejlis.gov.tm/single-law/194?lang=ru);
  [Law 456-IV on Martial Law, 18 December 2013](https://mejlis.gov.tm/single-law/204?lang=ru).
- **S21 — Party formation and electoral operation:** [official account of the
  Party of Industrialists and Entrepreneurs' 21 August 2012 constituent
  congress](https://turkmenistan.gov.tm/en/post/1176/industrialists-and-entrepreneurs-of-turkmenistan-create-their-party);
  [Central Election Commission, party register/institutional account](https://saylav.gov.tm/en/articles/113);
  [OSCE/ODIHR, 2013 parliamentary-election final report](https://aceproject.org/ero-en/regions/asia/TM/turkmenistan-final-report-parliamentary-elections/view);
  [IFES election record](https://www.electionguide.org/elections/id/2428/).
  The June 2013 by-election is corroborated by [this institutional account](https://www.refworld.org/reference/annualreport/freehou/2014/en/101534).
- **S22 — 2014 public-association statute:** [Law 70-V, 3 May 2014](https://mejlis.gov.tm/single-law/155?lang=ru).
  Article 3 expressly excludes political parties from its scope; the statute is
  therefore screened but does not change national party registration.
- **S23 — 2015 procuracy replacement:** [Law 305-V, 21 November 2015, effective
  1 January 2016](https://mejlis.gov.tm/single-law/144?lang=ru), supplying general
  legal-supervision, appointment, organization, and investigative authority.
- **S24 — 2016 Constitution:** [Constitutional Law 448-V, 14 September 2016,
  official Ministry of Adalat text](https://minjust.gov.tm/assets/files/law_documents/hukuknama_1_ru.pdf);
  [Mejlis text](https://mejlis.gov.tm/single-law/107?lang=ru);
  [July 2016 draft reproduced by OSCE/ODIHR](https://odihr.osce.org/sites/default/files/f/documents/f/3/262336.pdf).
  Articles 69–70 remove the former upper age of 70 and extend the presidential
  term from five to seven years.
- **S25 — 2016 Ombudsman Act and implementation:** [Law 476-V, 23 November 2016,
  effective 1 January 2017](https://mejlis.gov.tm/single-law/111?lang=ru);
  [Institute of State, Law and Democracy account](https://instsld.gov.tm/en/nesirler/milli-kanuncylygyn-we-halkara-hukugynyn-kadalarynyn-sazlasygy/);
  [MFA record of the first Ombudsman and first report](https://www.mfa.gov.tm/en/news/834);
  [UNECE implementation record](https://aarhusclearinghouse.unece.org/sites/default/files/2025-05/TKM_NIR_clean_Eng.pdf),
  documenting election on 20 March and establishment of the Office on 8 April
  2017.
- **S26 — Chronology-only 2017 amendment:** Constitutional Law 617-V,
  9 October 2017, [primary-text reproduction](https://base.spinform.ru/show_doc.fwx?rgn=109205),
  inserting Article 6-1 on the Halk Maslahaty and entering into force upon
  signature; the Mejlis's consolidated text also identifies the act (S24).
- **S27 — 2017 Law 589-V on Legal Acts, 26 August 2017, effective 1 January
  2018:** [Mejlis text](https://mejlis.gov.tm/single-law/74?lang=ru), supplying
  the hierarchy, legal force, adoption, interpretation, entry into force, and
  suspension of national executive and legislative acts.
- **S28 — 1995 neutrality act:** Constitutional Law 99-I, 27 December 1995,
  [Mejlis record](https://mejlis.gov.tm/single-law/319?lang=ru) and
  [primary-text reproduction](https://cis-legislation.com/document.fwx?rgn=2375).
- **S29 — 2016 ODIHR constitutional review:** [Comments on the Draft
  Constitution, CONST-TKM/288/2016](https://odihr.osce.org/sites/default/files/f/documents/f/3/262336.pdf),
  used to compare the prior and revised tenure rules, not as coding evidence of
  democratic quality.
- **S30 — 2003 public-association act and its replacement:** the 21 October 2003
  act is identified in S22; its scope and registration rules were screened without
  treating general associations as a separate political-party legalization event.

## 1. Continuity and national-scope convention

TKM is one continuous panel country covering the Turkmen SSR's operative order,
the 1990 sovereignty transition, independence in 1991, the 1992 Constitution, and
the later 2008 and 2016 constitutional orders. The 1937 Turkmen SSR Constitution
is the pre-period baseline and is not redated into 1945. The 1978 replacement is a
formal event within the same series (S3).

The USSR-to-Turkmenistan succession is not a mechanical import of USSR or RUS
events. The 1977 USSR Constitution and the 1988–1990 all-Union reforms were
screened as superior-order context. Central USSR institutional changes do not
become TKM events merely because Turkmen deputies participated. The republic's
own 1978 Constitution, 1989 electoral statute, 1990 sovereignty/presidency acts,
and 1991 independence act supply the nationally operative rules. In particular,
the all-Union Article 6 reform is not treated as proof of an operative end to the
Turkmen party monopoly; the republican record and later party organization are
assessed separately. The 1990 Declaration asserted the supremacy of republican
law and the power to suspend incompatible USSR acts; the 1991 Constitutional Law
established independent Turkmenistan while retaining compatible prior republican
law temporarily (S5).

RegimeChange requires a new general rule directly governing national access to or
organization of political power. It excludes local government alone, foreign or
economic policy, rights without a national access/checking change, routine
procedure and administration, individual succession, and failed proposals. Formal
promulgation/entry into force controls the annual code. StructuralChange requires
two different dimensions, each with an authoritative anchor and operative
evidence, within `effective_end_year - effective_start_year <= 2`. Persistence,
seat totals, elections, and alternation do not independently create episodes.

## 2. Accepted formal-event ledger

“Non-event” means CCP records no constitutional event in a covered year. Multiple
qualifying acts in one year collapse to one sequential annual ID.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-TKM-01 | 1978 | No CCP coverage | Replacement Turkmen SSR Constitution: national/republican franchise, Supreme Soviet selection and authority, executive and judicial organization, procuracy, and amendment rules | S3 |
| RC-TKM-02 | 1989 | No CCP coverage | 20 October republican election statute supplied general selection, eligibility, nomination, constituency, commission, and electoral-review rules for the Supreme Soviet | S4 |
| RC-TKM-03 | 1990 | No CCP coverage | Sovereignty Declaration allocated supreme legal and institutional authority to the republic and separated national powers; Law 300-XII created the presidency and supplied selection rules; the 23 August emergency statute supplied general emergency authority | S5, S20 |
| RC-TKM-04 | 1991 | No CCP coverage; CCP non-event | Constitutional Law 573-XII established independent state authority, republican legal supremacy, the presidency, legislature, judiciary, and residual legal continuity; the 29 May judicial-organization/statute-of-judges act supplied general judicial selection and authority | S5, S17 |
| RC-TKM-05 | 1992 | New, evntid 1012 | Replacement Constitution and implementing Law 692-XII supplied the presidency, term and removal rules, Halk Maslahaty, standing Mejlis, direct national elections, candidacy and party-formation access, decree/emergency authority, and institutional checks | S1, S2, S6 |
| RC-TKM-06 | 1994 | CCP non-event | New 13 May Electoral Law supplied general direct single-member selection, eligibility, nomination, commission, and review rules for the national Mejlis | S7 |
| RC-TKM-07 | 1995 | CCP amendment, evntid 3103, excluded; separate statute accepted | Law on the Mejlis of 16 March supplied general parliamentary organization, competence, oversight, inquiry, dissolution, and deputy-status rules | S8 |
| RC-TKM-08 | 1996 | CCP non-event | Law on Normative Legal Acts of 18 June established the hierarchy and legal effect of constitutional laws, statutes, presidential decrees, and other national acts | S9 |
| RC-TKM-09 | 1998 | CCP non-event | Replacement Mejlis Election Law of 10 December supplied new general national selection, nomination, eligibility, commission, and adjudication rules | S10 |
| RC-TKM-10 | 1999 | Amendment, evntid 1013 | Constitutional Law TKK-2 gave the first President unlimited tenure, displacing the 1992 two-consecutive-term/electoral-continuity rule; Laws 349-I and 353-I supplied general electoral-rights and Central Commission authority | S1, S2, S11 |
| RC-TKM-11 | 2003 | Amendment, evntid 1014 | Revised Constitution made the Halk Maslahaty a standing supreme state organ, expanded its composition and authority, altered presidential eligibility/removal and Mejlis checking; the implementing Halk Maslahaty Act supplied composition, session, appointment, and binding-decision rules | S1, S2, S12 |
| RC-TKM-12 | 2005 | CCP non-event | Replacement Mejlis, Mejlis-election, and normative-legal-act statutes supplied parliamentary authority/checking, national selection, and the hierarchy of presidential and legislative acts | S8, S9, S20 |
| RC-TKM-13 | 2006 | Amendment, evntid 3728 | 26 December amendments altered Halk Maslahaty composition/convening, chair eligibility, Security Council convocation, acting-presidential selection and election timing; the replacement presidential-election statute supplied general selection rules | S1, S2, S13 |
| RC-TKM-14 | 2007 | CCP non-event | Law 127-III supplied general presidential legal status, authority, decrees, incapacity, succession, removal, immunity, and termination rules | S14 |
| RC-TKM-15 | 2008 | New, evntid 3749 | 26 September Constitution abolished the national Halk Maslahaty, allocated authority between the President and 125-member Mejlis, restored fixed-term electoral control, revised judicial, emergency, referendum, and checking rules; the 10 October Mejlis-election replacement supplied implementing selection rules | S1, S2, S15, S16 |
| RC-TKM-16 | 2009 | CCP non-event | Law 15-IV supplied general Mejlis authority, review, inquiry, and deputy rules; the Court Act supplied judicial organization, appointment, tenure, and powers; the Procuracy Act supplied national legal-supervision authority | S17 |
| RC-TKM-17 | 2011 | CCP non-event | Laws 192-IV, 193-IV, and 194-IV supplied general presidential authority/succession, presidential selection, and Central Commission composition, tenure, review, and electoral authority | S18 |
| RC-TKM-18 | 2012 | CCP non-event | Law 254-IV supplied national party formation, registration, operation, electoral participation, financing restrictions, suspension, and dissolution; Laws 312-IV and 344-IV supplied referendum access and general electoral-rights rules | S19 |
| RC-TKM-19 | 2013 | CCP non-event | Electoral Code 395-IV unified national selection, candidacy, electoral administration and adjudication; Laws 412-IV and 456-IV supplied general emergency/martial-law declaration, suspension of public authority and parties, and election-suspension rules | S20 |
| RC-TKM-20 | 2015 | CCP non-event | Law 305-V replaced the procuracy statute with general national supervision, appointment, organizational, investigative, and legal-checking authority | S23 |
| RC-TKM-21 | 2016 | Amendment, evntid 10053 | Revised Constitution removed the upper presidential-age limit, extended the term to seven years, and supplied the Ombudsman's nomination/election and institutional-checking rules; Law 476-V supplied Ombudsman selection, tenure, independence, inquiry, reporting, and remedial authority | S1, S2, S24, S25 |
| RC-TKM-22 | 2017 | Amendment, evntid 10360; chronology only | Law 617-V inserted Article 6-1 making the Halk Maslahaty a national highest representative body whose formation and powers require a constitutional law; Law 589-V re-established the hierarchy and effect of national executive and legislative acts | S1, S26, S27 |

All other years have `regime_change = 0`.

## 3. Complete CCP-event disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1992 new, evntid 1012 | **Accepted — RC-TKM-05.** Replacement executive, representative, electoral, emergency, and checking rules; Law 692-XII confirms entry into force and immediate institutional operation (S6) |
| 1995 amendment, evntid 3103 | **Excluded as a constitutional event; RC-TKM-07 accepted through a separate statute.** Law 99-I concerns permanent neutrality and foreign policy, not national access or institutional authority (S28). The 16 March Mejlis Act independently qualifies (S8) |
| 1999 amendment, evntid 1013 | **Accepted — RC-TKM-10.** The exceptional-powers act removed electoral/time control over the first President's continuity; general electoral statutes collapse into the same annual ID (S11) |
| 2003 amendment, evntid 1014 | **Accepted — RC-TKM-11.** Supreme authority, composition, presidential selection/removal, and Mejlis checking changed (S12) |
| 2006 amendment, evntid 3728 | **Accepted — RC-TKM-13.** Succession, acting-presidential appointment, Security Council and Halk Maslahaty selection/convening rules changed (S13) |
| 2008 new, evntid 3749 | **Accepted — RC-TKM-15.** New national allocation of legislative/executive/checking authority and selection rules (S15) |
| 2016 amendment, evntid 10053 | **Accepted — RC-TKM-21.** Age eligibility, seven-year tenure, and Ombudsman selection/checking changed; the separate Ombudsman Act collapses into this year (S24–S25) |
| 2017 amendment, evntid 10360 | **Accepted — RC-TKM-22.** Preserved despite omission from content. Law 617-V creates the constitutional representative institution; Law 589-V separately qualifies on national legal authority (S26–S27) |

This accounts for all eight chronology events and all seven content rows. Every
covered non-event year was separately screened for national electoral,
party/party-finance, constitutional/judicial, emergency, and parliamentary-
checking acts. The 1945–1990 blank rows were researched as missing coverage.

## 4. Additional non-CCP candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1937 Turkmen SSR Constitution | Pre-period baseline, not redated to 1945 (S3) |
| 1945–1977 all-Union constitutional changes | Screened for direct republican relevance; central USSR reorganization was not copied. No separate qualifying Turkmen SSR replacement was established before the 1978 act |
| 1977 USSR Constitution and 1988–1990 all-Union reforms | Superior-order context. TKM codes the separately operative 1978, 1989, 1990, and 1991 republican instruments. All-Union party reform is not treated as an operative Turkmen party-state transformation (S3–S5) |
| 1990 language act | Language/public policy without direct national access or authority content; excluded (the act is listed in the Mejlis historical register) |
| 1991 publication/entry-into-force act | Routine promulgation procedure without a demonstrated new allocation of political authority; the judicial statute in the same year qualifies independently (S17) |
| 1992 citizenship act | Citizenship status by itself does not supply the required national political rule; the Constitution supplies the qualifying event |
| 1994 presidential referendum | Individual extension of an incumbent's tenure, not a new general rule; excluded. It is not used as a structural dimension |
| 1995 permanent-neutrality act | Foreign-policy/economic/humanitarian principles; excluded from RegimeChange (S28) |
| 2000 normative-act and related omnibus amendments | The sources establish amendments but no sufficiently demonstrated new general national access/authority rule beyond the 1996 act; excluded as technical/consolidating change (S9) |
| 2003 public-association act | General associations were screened separately from political parties; no additional party-legalization inference. It does not alter the 2003 annual collapse (S22, S30) |
| 2004 electoral/CEC amendments | Amendments to existing statutes were screened; no new general exclusion, representative relationship, or independently autonomous electoral authority was established on the reviewed record (S10–S11) |
| 2007 CEC amendments | Appointment/administration adjustments under existing executive formation; no new general institutional transfer established (S18) |
| 2010 defence and local-executive legislation | Apparatus, defence administration, and local authority by themselves are outside the two variables; no national checking transfer demonstrated |
| 2012 Mejlis-election amendment | Early voting, ballot production, absentee-document removal, and related technical administration; excluded. Party, referendum, and franchise statutes qualify independently (S19) |
| 2012 local-election act | Local offices alone, excluded; the 2013 Code supplies the national rule (S20) |
| 2014 public-association act | Article 3 excludes political parties; general civil association rules do not satisfy the national-content test (S22) |
| 2014–2016 court amendments | Routine court organization/procedure and incremental administration, without a new demonstrated national check; excluded as separate formal events (S17) |
| 2015 normative-act amendment | Technical amendment to an existing legal-act rule; the replacement procuracy statute qualifies independently (S9, S23) |
| 2017 public-association amendment | General association administration, with parties separately governed; no new national political-access rule (S22) |
| 2018 party, procuracy, legal-act, emergency, and electoral amendments | Consolidated statutes were screened. No durable permanent-party public-finance mechanism, new national exclusion, independent electoral-authority transfer, or new checking institution was established; no separate annual event |
| 2019 unified voter register and martial-law/electoral amendments | Register maintenance and technical administration; martial-law changes did not establish a substantively new allocation of national political authority. Excluded (S20) |
| Individual presidential/parliamentary elections, 1990–2019; Niyazov's death and the 2007 succession | Operation of existing rules or individual succession, not new general formal rules. They are used only as operative corroboration where specified |

Party finance was specifically tested. Article 29 of the 2012 Party Act provides
access to state media, state premises/communications, equal electoral conditions,
and reimbursement of election participation costs. It does not establish rule-
based financing of permanent ordinary party activity. No payments or durable
permanent-party integration were established on that basis; it supplies no
independent structural dimension (S19).

## 5. Accepted StructuralChange episodes

### PS-TKM-01 — process interval [1990,1992], effective pair 1990–1992, principal year 1992

**Confidence: medium-high. Direction: mixed—a powerful presidency was created,
while a new self-executing electoral term constraint followed in 1992.** Personal
continuity does not supply either dimension.

#### Dimension (a): allocation/concentration of authority — presidency operating

- **Legal anchor:** Law 300-XII of 11 October 1990 created the presidency and
  supplied direct selection; the 1992 Constitution then vested the office with
  national executive, decree, appointment, emergency, and succession authority
  (S5–S6).
- **Effective date:** **27 October 1990**, when the first presidential election
  was held and the office began operating.
- **Operative evidence:** the 1990 election and subsequent exercise of the office
  are recorded in S4 and the institutional account in S15. The 1992 implementing
  act expressly vested the incumbent with the new constitutional powers (S6).

#### Dimension (d): control of rulers — self-executing two-consecutive-term rule

- **Legal anchor:** original Article 55 of the 18 May 1992 Constitution prohibited
  one person from serving more than two consecutive terms; Law 692-XII expressly
  applied that prohibition to persons elected after entry into force and set the
  first election for 21 June 1992 (S6).
- **Effective date:** **18 May 1992**, the second qualifying dimension.
- **Operative evidence:** the prohibition was self-executing and changed legal
  capacity immediately; the implementing act and first election confirm operation.
  No later defeat or alternation is required.

The effective pair satisfies `1992 - 1990 = 2`. An alternative reading treats the
1992 conversion of the Supreme Soviet into the Mejlis as a fresh (a) change in
1992; this leaves the principal year and the window unchanged. The formal party-
formation right did not produce an operative multiparty order and is not counted
as (b) or (c).

### PS-TKM-02 — process interval [2003,2003], effective pair 2003–2003, principal year 2003

**Confidence: medium-high. Direction: concentration of supreme authority and
organizational party–state fusion.** The two effects concern different things:
institutional authority on one hand and ex officio organizational incorporation
on the other.

#### Dimension (a): concentration/reallocation — standing supreme People's Council

- **Legal anchors:** revised Articles 45–48 made the Halk Maslahaty a standing
  supreme representative body with supreme state authority, including
  constitutional, electoral, appointment, treaty, and review powers and the power
  to terminate the Mejlis; the implementing Act supplied binding decisions and
  sessions (S12).
- **Effective date:** **15–21 August 2003**, constitutional adoption followed by
  the Act's effectiveness.
- **Operative evidence:** the body adopted and operated under the revised
  Constitution and Act; subsequent documented sessions exercised its assigned
  powers. This was an actual reallocation away from the Mejlis, not a change in
  seat totals.

#### Dimension (c): party–state relationship — ex officio incorporation into the supreme organ

- **Legal anchors:** revised Article 46 and Article 2 of the Act incorporated
  party leaders and leaders of the Youth Organization, trade unions, Women's
  Union, and other public organizations associated with the National Galkynysh
  Movement into the 2,507-member supreme state organ (S12).
- **Effective date:** **2003**, when this composition and authority took effect.
- **Operative evidence:** these organizations participated through their leaders
  in an operating body exercising public authority. This is direct organizational
  integration, not a claim based on party finance, electoral seat shares, or the
  mere persistence of DPT rule.

The effective pair satisfies `2003 - 2003 = 0`. The composition also raises a
representation concern, but no additional dimension is needed or used to move the
threshold. Review is requested on (c) because the text names organizational
leadership positions rather than assigning the party a separate formal veto; the
ex officio membership in the operative supreme organ is the decisive evidence.

### PS-TKM-03 — process interval [2008,2008], effective pair 2008–2008, principal year 2008

**Confidence: high. Direction: institutional reallocation away from the People's
Council and restoration of fixed-term electoral control over the presidency;
continued presidential dominance prevents any democratic-completion inference.**

#### Dimension (a): reallocation/checking — People's Council abolished and Mejlis reconstituted

- **Legal anchor:** the 26 September 2008 Constitution abolished the national
  Halk Maslahaty, divided its former powers between the President and Mejlis,
  made the 125-member directly elected Mejlis the legislative representative
  body, and supplied budget, treaty, appointment, inquiry, and constitutional-
  conformity authority (S15).
- **Effective date:** **26 September 2008**, with the new Mejlis elected on
  **14 December 2008**.
- **Operative evidence:** the early election was actually held under the new
  allocation and the 10 October electoral statute (S15–S16). The first sessions
  and subsequent legislation corroborate operation; election results do not
  supply the dimension.

#### Dimension (d): control of rulers — fixed-term direct electoral control restored

- **Legal anchor:** Article 52 supplied direct election for a fixed five-year
  term, replacing the 1999 exceptional rule allowing the first President to serve
  without a time limit (S11, S15).
- **Effective date:** **26 September 2008**.
- **Operative evidence:** the rule was self-executing and restored a general legal
  endpoint and electoral check on presidential continuity. It did not depend on a
  later incumbent defeat.

The effective pair satisfies `2008 - 2008 = 0`. The enlarged seat total is not
used as dimension (b); the abolition of the mixed appointed/corporatist supreme
body and the Mejlis's operative reconstitution supply (a).

### PS-TKM-04 — process interval [2012,2013], effective pair 2012–2013, principal year 2013

**Confidence: medium. Direction: limited and government-controlled organizational
pluralization and broader formal party access to representation.** This episode
does not assert independent opposition, alternation, or democratic completion.

#### Dimension (c): party–state relationship — end of the DPT's operative sole-party organization

- **Legal/institutional anchor:** Law 254-IV of 10 January 2012 supplied general
  party formation, registration, permanent organization, electoral participation,
  and termination rules; actual formation/registration of the Party of
  Industrialists and Entrepreneurs on 21 August 2012 ended the DPT's operative
  position as the only legal party (S19, S21).
- **Effective date:** **21 August 2012**.
- **Operative evidence:** the constituent congress, charter/program, permanent
  organs, and inclusion in the official party record demonstrate an operating
  continuing organization (S21). State sponsorship limits the direction but does
  not erase the organizational change.

#### Dimension (b): independence/access of representation — second party actually admitted to national competition

- **Legal anchors:** Articles 23 and 31 of the Party Act permitted registered
  parties to nominate and contest national elections; the pre-existing direct
  single-member electoral rules supplied the representative mandates (S19, S16).
- **Effective date:** **2013**, when the new party actually contested and entered
  the Mejlis; the June by-election is the earliest operative instance and the
  15 December general election confirms it.
- **Operative evidence:** a party candidate was returned in June, and OSCE/IFES
  records show party-nominated candidates and deputies in the December process
  (S21). The legal access and participation, not seat arithmetic or the winner,
  supply (b).

The effective pair satisfies `2013 - 2012 = 1`. The same year's general election
is an alternative within-2013 corroborating endpoint, not a different annual
code. Review is requested because the new party was government-aligned and exiled
opposition remained excluded. The accepted claim is narrower: a durable second
party actually organized and gained access to national representation. Party
finance does not support either dimension.

### PS-TKM-05 — process interval [2016,2017], effective pair 2016–2017, principal year 2017

**Confidence: medium-high. Direction: weakened tenure control combined with a new
operative national inquiry/rights check; the net direction is mixed.** The 2017
Halk Maslahaty shell is not used as evidence of checking.

#### Dimension (d): control of rulers — longer term and removal of the age ceiling

- **Legal anchor:** Constitutional Law 448-V of 14 September 2016 removed the
  former maximum age of 70 and extended the presidential term from five to seven
  years (S24, S29).
- **Effective date:** **14 September 2016**.
- **Operative evidence:** the constitutional rule took effect on adoption and
  immediately lengthened legally available continuity and expanded future
  eligibility. No later electoral result is needed to establish the changed
  capacity.

#### Dimension (a): checking/inquiry — Ombudsman actually constituted and operating

- **Legal anchors:** the 2016 Constitution provided for Mejlis election of the
  Ombudsman on the President's proposal; Law 476-V of 23 November 2016 supplied
  five-year tenure, complaint review, access to state institutions and detention
  sites, document demands, reports, recommendations, and applications to courts
  and disciplinary bodies (S24–S25).
- **Effective date:** **2017**: the Act entered into force on 1 January; the first
  Ombudsman was elected on **20 March**, and the Office was established on
  **8 April 2017**.
- **Operative evidence:** actual election, office establishment, subsequent annual
  reports, and institutional activity demonstrate that the new inquiry capacity
  operated (S25). Presidential nomination and reporting to both President and
  Mejlis limit independence but do not negate the new capacity.

The effective pair satisfies `2017 - 2016 = 1`. **Alternative rejected endpoint:**
2016 would incorrectly rely on the constitutional/textual Ombudsman alone before
the Act and institution operated. A later first report is corroboration and does
not move the principal year beyond actual constitution in 2017. Review is
requested on the degree of operative independence, not on the existence of the
new institution.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1977 | Continuing 1937 republican order and all-Union changes | Baseline and superior-order context; no two new nationally operative dimensions established |
| 1978–1980 | Replacement republican Constitution | Formal replacement largely restated the existing party-state/representative order; formal text alone supplies no effective dimension |
| 1989–1991 | Electoral reform, sovereignty, presidency, independence, judicial statute | The election law did not eliminate operative Communist Party control; sovereignty and presidency/checking changes remain (a), with no independently demonstrated (b), (c), or new (d) pair. Independence is not relabelled as party-state separation |
| 1992–1996 | Constitution, party-formation right, 1994 election law/referendum, Mejlis and legal-act statutes | PS-TKM-01 rests on (a)+(d). Formal party rights lacked operative multiparty implementation. The 1994 referendum was individual tenure. Parliamentary/legal-act changes remain (a), with no second new dimension |
| 1998–2000 | Electoral replacement, CEC/franchise statutes, unlimited first-presidential tenure | Electoral administration did not leave executive control; multi-candidate rules alone do not establish independent representation. The 1999 act is a self-executing (d) change only |
| 2001–2002 | Continuing presidency and constitutional order | Persistence and individual rule supply no new dimension or episode |
| 2003–2005 | People's Council reform, public associations, Mejlis/electoral/legal-act replacements | PS-TKM-02 rests on independently demonstrated (a)+(c). Later parliamentary changes repeat (a); there is no rolling episode and no qualifying permanent-party finance |
| 2006–2007 | Succession amendments, Security Council role, presidential and CEC statutes | Formal succession rules are not relabelled as a new capacity to control rulers. Institutional changes remain (a), and Niyazov's death/2007 succession is an individual event. No different effective pair |
| 2008–2011 | 2008 Constitution, court/parliament/procuracy statutes, presidential/electoral/CEC replacements | PS-TKM-03 is complete in 2008. The CEC remained formed by the President; formal autonomy did not establish a transfer out of executive control. Repeated judicial/checking changes remain (a), with no new (b), (c), or (d) pair |
| 2012 before electoral operation | Party Act and party registration | One organizational party-state change only. The episode begins only when actual national electoral access adds (b) in 2013; no permanent-party finance dimension |
| 2013–2015 | Electoral Code, emergency/martial-law statutes, new Agrarian Party, public-association and procuracy legislation | Electoral consolidation and emergency texts do not show a new operative allocation beyond their formal anchors; a third party is persistence of the 2012 opening. Procuracy changes remain (a). No new different pair |
| 2016–2017 Halk Maslahaty alternative | Seven-year term/removal of age cap and Article 6-1 | Article 6-1 left formation and powers to later constitutional legislation and did not demonstrate a substantive operative checking transfer. The accepted episode instead uses actual Ombudsman operation in 2017 |
| 2016 Ombudsman-only dating | Constitutional creation of the office | Formal text without actual appointment/operation cannot supply (a); principal year remains 2017 |
| 2018–2019 | Party operation, elections, legal-act/emergency/electoral amendments, voter register | Continued multiparty operation and routine administration are persistence or technical change. No new durable party-finance integration, independent electoral transfer, or second effective dimension |

## 7. Annual-file construction and interpretation

The TKM rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows
from 1945 through 2019 with schema
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`:

- `regime_change = 1` for the 22 ledger years, otherwise 0;
- `regime_event_id` carries the sequential annual RC-TKM ID only in formal positive
  years;
- `structural_change = 1` only in 1992, 2003, 2008, 2013, and 2017;
- `structural_episode_id` appears only in the corresponding principal year and is
  empty elsewhere;
- corresponding IDs are empty in zero rows.

A formal one records a new general national political rule, not democratic
completion. A structural one records the year in which the second different
effective dimension became operative. Formal and effective dates remain separate;
later elections, court decisions, succession, and persistence do not create new
annual events.

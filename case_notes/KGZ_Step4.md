# Kyrgyzstan Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. The coding applies
`docs/Coding_Protocol.md` §§3–4.1 and `docs/STEP4_CODING_WORKFLOW.md` §§1–15 and
§17. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used. Elections and
alternation corroborate operation only.

## Result

- `RegimeChange = 1` in **28 country-years**: **1978, 1979, 1981, 1989, 1990,
  1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2001, 2003, 2004,
  2006, 2007, 2008, 2009, 2010, 2011, 2012, 2015, 2016, 2017, and 2019**.
- `StructuralChange = 1` in **1990, 1991, 1993, 1995, 2005, 2007, 2010, and
  2017 only**, for **PS-KGZ-01 [1989,1990]**, **PS-KGZ-02 [1991,1991]**,
  **PS-KGZ-03 [1993,1993]**, **PS-KGZ-04 [1994,1995]**,
  **PS-KGZ-05 [2003,2005]**, **PS-KGZ-06 [2006,2007]**,
  **PS-KGZ-07 [2010,2010]**, and **PS-KGZ-08 [2015,2017]**, respectively.
- CCP explicitly covers 1991–2019 and records nine events: 1993 new; amendments in
  1996, 1998, 2001, 2003, and 2016; and new-system events in 2006, 2007, and 2010.
  Eight are accepted on their own constitutional content. The 2001 language-only
  amendment is excluded, but that annual row is accepted through separate Election
  Code amendments. Pre-1991 blank rows are missing coverage, not CCP non-events.
- Review-sensitive judgments are the separation of the overlapping 1990 and 1991
  episodes; the 1995 mixed-legislature threshold, with 1996 as the principal
  alternative; the 2005 distinction between electoral implementation and revolution;
  and the 2017 pairing of operative 2015 electoral restrictions with the 2016
  amendments that became effective in January 2017.

## Source register

S1–S2 are candidate sources only. Their supplied compact extracts were used without
reloading the full files. Original raw paths are cited here, rather than the temporary
extracts. Official legal texts and primary-text reproductions decide content and formal
dates; institutional records and actual operation decide effectiveness. CCP content
for 2006 is unavailable and its 2016 row is imputed from 2010; neither supplies legal
proof.

- **S1 — Comparative Constitutions Project, Chronology v6:** original raw file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; explicit KGZ coverage begins in 1991;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — Comparative Constitutions Project, Content v3:** original raw file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with categorical conversion
  disabled. It has the same nine event rows as the chronology;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — Kirghiz SSR constitutional baselines:** Presidential Library,
  [official 1937 edition record](https://www.prlib.ru/item/1414100) and
  [1978 edition record](https://www.prlib.ru/item/1416790); Ministry of Justice,
  [Constitution of 20 April 1978](https://cbd.minjust.gov.kg/1-4/edition/794728/ru).
  The 1937 text is the pre-period baseline and the 1978 text its replacement.
- **S4 — Early government, recall, and judicial statutes:** the historical inventory
  identifies the January 1979 Council of Ministers Act, June 1979 Supreme Soviet
  deputy-recall Act, and parliamentary rules, [Kyrgyz SSR institutional encyclopedia](https://foto.kg/istoricheskaya-spravka/3564-enciklopediya-kirgizskaya-ssrvysshie-organy-gosudarstvennoy-vlasti-i-upravleniya.html).
  The 1992 repeal act supplies a primary legal record of the 10 January 1979 Council
  of Ministers Act, [primary-text reproduction](https://continent-online.com/Document/?doc_id=30211634).
  The 28 November 1981 judicial-organization act and official citation are identified
  in this [judicial-institution study](https://www.dissercat.com/content/organizatsiya-sudebnoi-vlasti-v-kyrgyzskoi-respublike).
- **S5 — 1989 electoral and constitutional supervision reform:** primary-text
  reproduction of Law 2215-XI of 23 September 1989 on Elections of People's Deputies,
  [Continent legal database](https://continent-online.com/Document/?doc_id=30542582);
  Constitutional Court, [official institutional history](https://constsot.kg/en/about/istoriya/),
  identifying the same-day constitutional amendments and the new Constitutional
  Supervision Committee. The 1990 election of the 350-member Supreme Soviet is
  corroborated by [IPU's institutional election record](http://archive.ipu.org/parline-e/reports/arc/2173_95.htm)
  and the electoral study in S19.
- **S6 — 1990 institutional instruments:** Ministry of Justice,
  [Law 25-XII of 11 April on Judicial Organization](https://cbd.minjust.gov.kg/4-862/edition/475392/kg),
  [Law 29-XII of 12 April amending the Constitution](https://cbd.minjust.gov.kg/4-863/edition/503463/ru),
  [Law 222-XII of 24 October establishing the presidency](https://cbd.minjust.gov.kg/4-866/edition/283825/ru), and
  [Law 260-XII of 14 December reorganizing state authority](https://cbd.minjust.gov.kg/4-867/edition/283826/kg).
  The sovereignty declaration of 15 December is identified by the
  [official Republic Day act](https://cbd.minjust.gov.kg/4-4961/edition/506229/ru).
  The Court's history in S5 records the April constitutional-supervision procedure
  and the December replacement of the Committee by a Constitutional Court.
- **S7 — 1991 political access, direct selection, and independence:** Ministry of
  Justice, [Law 359-XII of 1 February on Public Associations](https://cbd.minjust.gov.kg/4-819/edition/600951/ru),
  [Law 533-XII of 28 June on Referendum](https://cbd.minjust.gov.kg/884),
  [Law 566-XII of 31 August on Presidential Elections](https://cbd.minjust.gov.kg/4-845/edition/283736/ru), and
  [Declaration 578-XII of 31 August on State Independence](https://cbd.minjust.gov.kg/913/edition/283835/ru/).
  The October direct election and presidency are corroborated by the institutional
  account in [NYU GlobaLex](https://www.nyulawglobal.org/globalex/kyrgyz1.html).
- **S8 — 1992 national-deputy recall:** Ministry of Justice,
  [Law 792-XII of 3 March 1992](https://cbd.minjust.gov.kg/4-4977/edition/483491/ru),
  supplying general initiative, procedure, voting, and guarantees for recalling a
  national deputy. Its 1996 repeal is identified in S12.
- **S9 — 1993 Constitution and constitutional adjudication:** Ministry of Justice,
  [Constitution adopted 5 May 1993](https://cbd.minjust.gov.kg/1/edition/989117/ru?editionCode=exact),
  [Adoption Law 1185-XII](https://cbd.minjust.gov.kg/622),
  [Constitutional Court Law 1335-XII of 18 December](https://cbd.minjust.gov.kg/4-739/edition/504342/ru), and
  [Constitutional Proceedings Law 1337-XII](https://cbd.minjust.gov.kg/4-740/edition/504349/ru).
  The Constitution supplies national selection, executive/legislative/judicial
  authority, emergency powers, parties, checks, and a new two-consecutive-term rule.
- **S10 — 1994–1995 parliamentary redesign and operation:** Ministry of Justice,
  [Parliamentary Election Law 1380-XII of 12 January 1994](https://cbd.minjust.gov.kg/4-681/edition/504617/ru);
  [27 October 1994 presidential implementation decree, primary-text reproduction](https://continent-online.com/Document/?doc_id=30217445);
  Constitutional Court, [official record of the 22 October referendum amendments](https://cbd.minjust.gov.kg/60-38/edition/320100/ru);
  [IPU's 1995 election record](http://archive.ipu.org/parline-e/reports/arc/2173_95.htm);
  IFES, [1995 technical election assessment](https://www.ifes.org/publications/kyrgyzstan-technical-election-assessment-march-1995).
  These establish the referendum, presidential decrees, the new bicameral legislature,
  and its actual 1995 election and operation.
- **S11 — 1995 presidential-election amendment:** the general revision of the 1991
  Act is identified in the [official consolidated act](https://cbd.minjust.gov.kg/4-845/edition/283736/ru)
  and this [dated primary-text record](https://www.gpt.kg/kodeks/4-657). The January
  1994 referendum on Akayev's personal mandate is separately excluded below.
- **S12 — 1996 constitutional and related rules:** University of Minnesota,
  [primary-text reproduction of the 1993 Constitution as amended by referendum in
  February 1996](https://hrlibrary.umn.edu/research/kyrgyzrepublic-constitution.html);
  Ministry of Justice, [Presidential Decree UP-19 of 16 February putting the amendments
  into force](https://cbd.minjust.gov.kg/5-2729/edition/315176/kg). The revised text
  reallocates government, parliamentary, decree, dissolution, judicial, and referendum
  authority. The 31 October repeal of the 1992 recall act is identified in S8.
- **S13 — 1997 Government Act:** Ministry of Justice,
  [Law 17 of 25 March 1997 on the Government](https://cbd.minjust.gov.kg/4-486/edition/507258/ru),
  supplying general executive formation, authority, accountability, and termination
  rules. The pre-existing normative-legal-act framework was screened without treating
  its routine publication provisions as another annual event.
- **S14 — 1998 constitutional and emergency instruments:** the 21 October Law 134 is
  identified in the amendment history of the [2003 primary-text reproduction](https://constitutionnet.org/sites/default/files/Kyrgyzstan%20Constitution.pdf);
  [US State Department's institutional account](https://1997-2001.state.gov/global/human_rights/1998_hrp_report/kyrgyzre.html)
  records the parliamentary-structure and budget changes. Ministry of Justice,
  [Constitutional Law 135 of 24 October on State of Emergency](https://cbd.minjust.gov.kg/4-130/edition/1197567/ru)
  and [Law 126 of 30 September on Martial Law](https://cbd.minjust.gov.kg/4-121/edition/281990/kg).
  Private land ownership in the same referendum is not the qualifying component.
- **S15 — 1999 electoral, party, and association legislation:** Ministry of Justice,
  [Election Code 39 of 29 May](https://cbd.minjust.gov.kg/3-4/edition/401732/ru),
  [Political Parties Law 50 of 12 June](https://cbd.minjust.gov.kg/215/edition/898936/ru), and
  [Non-commercial Organizations Law 111 of 15 October](https://cbd.minjust.gov.kg/4-260/edition/1236974/ru).
  They supply national selection, party establishment/registration/competition,
  finance restrictions, suspension, and dissolution. Party resources are private and
  electoral rules do not establish permanent public financing.
- **S16 — 2001 language amendment and separate electoral act:** Law 112 of
  24 December 2001 is identified in S14's constitutional amendment history and concerns
  Article 5's official-language rule. The separate [Law 87 of 14 October amending the
  Election Code, primary-text reproduction](https://continent-online.com/Document/?doc_id=30269105)
  was adopted by the Legislative Assembly on 11 October and changed national electoral
  definitions, candidacy, campaigning, administration, and electoral-finance rules;
  see [OSCE/ODIHR's review](https://odihr.osce.org/odihr/elections/kyrgyzstan/15801).
- **S17 — 2003 constitutional and judicial order:** ConstitutionNet,
  [Law 40 of 18 February 2003 on the New Wording of the Constitution](https://constitutionnet.org/sites/default/files/Kyrgyzstan%20Constitution.pdf);
  Ministry of Justice, [Law 153 of 18 July on the Supreme Court and Local Courts](https://cbd.minjust.gov.kg/4-1225/edition/1111206/ru)
  and [Law 152 of 18 July on Guarantees for the President and Former President](https://cbd.minjust.gov.kg/1278/edition/1243695/ru).
  The Constitution supplies presidential, decree, emergency, parliamentary, judicial,
  and checking rules and requires 75 single-member territorial deputies after the next
  election.
- **S18 — 2004 parliamentary checking and electoral implementation:** Ministry of
  Justice, [Law 121 of 13 August on the Jogorku Kenesh's Control Functions](https://cbd.minjust.gov.kg/4-1454/edition/1252664/ru)
  and [Law 117 of 13 August on the Accounts Chamber](https://cbd.minjust.gov.kg/4-1450/edition/1256844/ru).
  The January electoral-code amendments and the 75 single-member rule are documented
  by the [European Parliament's 2005 election report](https://www.europarl.europa.eu/telastatic/cmsdata/212717/Election_report_Kyrgyzstan_27_February_2005.pdf).
- **S19 — Electoral design and operation across the 1990s and 2005:** ACE,
  [Kyrgyzstan: Electoral Manipulation in Central Asia](https://aceproject.org/ace-en/topics/es/annex/esy/esy_kg/mobile_browsing/onePag),
  used to corroborate the sequence of territorial, mixed-list, and single-member
  rules and their actual use. The 2005 election is independently documented in S18.
- **S20 — 2006 constitutional versions:** Ministry of Justice,
  [Law 180 of 9 November on the New Wording](https://cbd.minjust.gov.kg/4-469/edition/282593/ru).
  The 30 December replacement is identified together with the November act in the
  [official 2007 replacement Law 157](https://cbd.minjust.gov.kg/4-3629/edition/341665/ru).
  The November compromise reduced presidential power; the December version restored
  substantial presidential authority. Both collapse into one annual formal event.
- **S21 — 2007 Constitution and electoral operation:** Ministry of Justice,
  [Law 157 of 23 October on the New Wording, following the 21 October referendum](https://cbd.minjust.gov.kg/4-3629/edition/341665/ru);
  Council of Europe/Venice Commission, [official document record for the English text](https://www.coe.int/en/web/venice-commission/-/cdl-2007-127-e);
  [Election Code as amended in 2007](https://aceproject.org/ero-en/regions/asia/KG/kyrgyzstan-election-code-1999-2007/view);
  OSCE/ODIHR, [16 December 2007 pre-term parliamentary-election final-report record](https://odihr.osce.org/odihr/elections/kyrgyzstan/31607).
  The new text strengthened the presidency and supplied 90 nationwide party-list
  deputies; the December election implemented that rule.
- **S22 — 2008 judicial and parliamentary rules:** Ministry of Justice,
  [Constitutional Law 141 of 9 July on the Status of Judges](https://cbd.minjust.gov.kg/4-3783/edition/1102901/ru),
  [Law 35 of 20 March on Judicial Self-Government](https://cbd.minjust.gov.kg/4-3682/edition/1106703/ru), and
  [Law 1 of 25 January amending the Jogorku Kenesh Rules](https://cbd.minjust.gov.kg/4-3650/edition/340530/ru).
  They supply general judicial appointment, tenure, discipline, self-governance, and
  substantive parliamentary procedure/checking.
- **S23 — 2009 national legal authority, procuracy, and emergency legislation:**
  Ministry of Justice, [Law 241 of 20 July on Normative Legal Acts](https://cbd.minjust.gov.kg/4-3987/edition/1086594/ru),
  [Law 224 of 17 July on the Procuracy](https://cbd.minjust.gov.kg/4-3993/edition/1022206/ru), and
  [Constitutional Law 149 of 30 April on Martial Law](https://cbd.minjust.gov.kg/202647/edition/782906/ru).
- **S24 — 2010 interim and constitutional order:** Ministry of Justice,
  [Interim Government Decree 1 of 7 April](https://cbd.minjust.gov.kg/15-5/edition/456948/ru),
  [Constitution of 27 June with its revision history](https://cbd.minjust.gov.kg/202913/edition/1137334/ru), and
  [Law of 27 June on Entry into Force](https://cbd.minjust.gov.kg/202914/edition/1062209/ru);
  Constitute, [searchable 2010 constitutional text](https://www.constituteproject.org/constitution/Kyrgyz_Republic_2010).
  The order allocates government formation and confidence to parliamentary majorities,
  replaces the Constitutional Court with a Constitutional Chamber, and introduces a
  single six-year presidential term.
- **S25 — 2011 institutional statutes:** Ministry of Justice,
  [Constitutional Law 68 of 2 July on Presidential and Parliamentary Elections](https://cbd.minjust.gov.kg/203244/edition/31416/ru),
  [Constitutional Law 37 of 13 June on the Constitutional Chamber](https://cbd.minjust.gov.kg/4-4322/edition/1137344/ru),
  [Law 223 of 25 November on Jogorku Kenesh Rules](https://cbd.minjust.gov.kg/4-4210/edition/1263795/ru), and
  [Law 212 of 16 November on Popular Legislative Initiative](https://cbd.minjust.gov.kg/203452/edition/1222654/ru).
  The 30 June Election Commissions Act is reproduced by the
  [Venice Commission](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-REF(2011)023-e),
  including presidential, majority, and opposition nomination of CEC members.
- **S26 — 2012 Government Act:** Ministry of Justice,
  [Constitutional Law 85 of 18 June on the Government](https://cbd.minjust.gov.kg/4-4617/edition/1283702/ru),
  replacing general executive formation, authority, responsibility, reporting, and
  termination rules.
- **S27 — 2014–2015 biometric and electoral rules:** the 2014 Biometric Registration
  Act is reproduced by [CIS Legislation](https://cis-legislation.com/document.fwx?rgn=68798);
  Ministry of Justice, [Constitutional Law 88 of 23 April 2015 amending the Election
  Law](https://cbd.minjust.gov.kg/111131/edition/643183/ru);
  OSCE/ODIHR, [2015 parliamentary-election final report](https://aceproject.org/ero-en/misc/kyrgyz-republic-final-report-parliamentary).
  The amendments made biometric registration a voter-list condition, raised the
  national threshold to 7 percent and the regional threshold to 0.7 percent in each
  region and Bishkek/Osh, and changed deposits and campaign finance. The report records
  their actual 2015 operation and compares the 2010 5/0.5-percent rules.
- **S28 — 2016 referendum and constitutional amendments:** Ministry of Justice,
  [Constitutional Law 173 of 31 October on Referendum](https://cbd.minjust.gov.kg/4-2270/edition/1255329/ru) and
  [Law 218 of 28 December amending the Constitution](https://cbd.minjust.gov.kg/4-2302/edition/1062223/ru);
  Constitute, [2010 Constitution as revised in 2016](https://www.constituteproject.org/constitution/Kyrgyz_Republic_2016);
  Venice Commission/OSCE, [Joint Opinion CDL-AD(2016)025](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2016)025);
  Freedom House, [institutional implementation analysis](https://freedomhouse.org/report/analytical-brief/2017/kyrgyzstans-2016-constitutional-referendum).
  The amendments recast executive confidence, cabinet and local-administration
  appointment, judicial selection/discipline, constitutional adjudication, and treaty
  authority. The principal government provisions became effective on 15 January 2017.
- **S29 — 2017 electoral and judicial implementing acts:** Law 96 of 5 June amending
  the electoral rules is reproduced by the [Electoral Tribunal of Mexico's documentation
  repository](https://www.te.gob.mx/vota_elections/page/download/16482);
  the 20 July Constitutional Chamber amendment 136 and 28 July judicial-status
  amendment 148 are identified by CIS Legislation, [Law 136](https://cis-legislation.com/document.fwx?rgn=99021)
  and [Law 148](https://cis-legislation.com/document.fwx?rgn=99202).
  S28 supplies the effective executive/judicial changes and their operation in 2017.
- **S30 — 2019 former-president accountability:** Ministry of Justice,
  [Law 61 of 15 May amending the Act on Guarantees of Presidential Activity](https://cbd.minjust.gov.kg/111909/edition/980958/ru)
  and the underlying [Law 152 of 18 July 2003](https://cbd.minjust.gov.kg/1278/edition/1243695/ru);
  Constitutional Chamber, [24 October 2019 judgment](https://cbd.minjust.gov.kg/9767/edition/980964/ru).
  Law 61 supplies a general parliamentary mechanism for removing a former president's
  immunity; the judgment and application to Atambayev are not separate formal events.
- **S31 — Legal and institutional research guide:** NYU GlobaLex,
  [Legal System and Legal Research in the Kyrgyz Republic](https://www.nyulawglobal.org/globalex/kyrgyz1.html),
  used for sovereignty/independence, presidency, court, election, and statute chronology,
  not as a substitute for legal anchors.
- **S32 — Presidential tenure adjudication:** Constitutional Court,
  [13 July 1998 decision](https://cbd.minjust.gov.kg/60-84/edition/320146/ru),
  confirming that the two-term rule was introduced by the 1993 Constitution and
  distinguishing Akayev's pre-1993 mandate. The decision operates existing review
  authority and is not a new formal event.
- **S33 — Failed or abandoned reforms:** Venice Commission,
  [2002 opinion on draft constitutional amendments](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2002)033-e)
  and S28's discussion of abandoned 2015 amendments. Drafts are not formal events.
- **S34 — Party-finance cross-check:** International IDEA,
  [Kyrgyzstan direct-public-funding record](https://www.idea.int/answer/ans92121280830950),
  and S15's financing provisions. Candidate/election funds and campaign reimbursement
  do not demonstrate durable permanent-party integration into state finance.

## 1. Continuity, national scope, and formal dating

KGZ is one continuous panel country covering the Kirghiz SSR's operative order, the
1990 sovereignty transition, 1991 independence, the 1993 Constitution, its revisions,
and the 2010 Constitution. The 23 March 1937 Kirghiz SSR Constitution is the
pre-period baseline and is not redated into 1945. The 20 April 1978 Constitution is a
replacement within the same series. The 1993 and 2010 replacements likewise do not
create new panel countries (S3, S9, S24).

USSR-to-Kyrgyzstan succession does not mechanically import USSR or RUS events. The
1936 and 1977 all-Union constitutions are superior-order context for the republican
1937 and 1978 texts. Central USSR ministry, Supreme Soviet, presidency, and party
changes are not KGZ events merely because Kirghiz deputies participated. The 1988
all-Union redesign was screened together with the nationally operative 23 September
1989 Kirghiz electoral and constitutional acts, not substituted for them. The March
1990 all-Union Article 6 reform is not treated as proof of party-state separation in
Kyrgyzstan. The republican 1990 presidency, sovereignty, and institutional acts and
the 1991 public-association, direct-election, and independence instruments supply the
national sequence. After 1991 the panel follows Kyrgyzstan, not USSR/RUS.

RegimeChange requires a new general rule directly governing national political access
or authority. Local offices, devolution, rights or policy without a national access or
checking component, routine judicial/criminal/civil procedure, technical electoral
administration, individual succession, and failed proposals are excluded. National
party registration and competition, selection and tenure, executive-legislative
authority, emergency/decree powers, constitutional adjudication, audit, and substantive
parliamentary checking qualify. Formal promulgation or the act's formal entry-into-force
rule controls the annual code. StructuralChange separately requires two different
effective dimensions with legal anchors and operative evidence within
`effective_end_year - effective_start_year <= 2`. Persistence, seat arithmetic,
elections, and alternation do not independently create episodes.

## 2. Accepted formal-event ledger

“Non-event” means CCP records no constitutional event in a covered year. “No CCP
coverage” is used before 1991. Multiple qualifying acts in one year collapse into one
sequential annual ID.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-KGZ-01 | 1978 | No CCP coverage | Replacement Kirghiz SSR Constitution supplied republican franchise/candidacy, Supreme Soviet selection and authority, Presidium, Council of Ministers, judicial/procuracy, recall, and amendment rules | S3 |
| RC-KGZ-02 | 1979 | No CCP coverage | The 10 January Council of Ministers Act supplied general executive composition and authority; the June national-deputy recall Act supplied a general removal mechanism and procedure | S4 |
| RC-KGZ-03 | 1981 | No CCP coverage | The 28 November judicial-organization replacement supplied general court organization, judicial eligibility, selection, tenure, and authority | S4 |
| RC-KGZ-04 | 1989 | No CCP coverage | Law 2215-XI supplied general national franchise, single-member selection, nomination, candidacy, electoral administration, and review; same-day constitutional amendments created Constitutional Supervision | S5 |
| RC-KGZ-05 | 1990 | No CCP coverage | April constitutional/judicial and supervision acts supplied constitutional review and judicial selection/authority; Law 222-XII created the presidency; Law 260-XII and the sovereignty declaration reallocated republican executive, legislative, judicial, and constitutional authority | S5, S6 |
| RC-KGZ-06 | 1991 | CCP non-event | Public Associations and Referendum Acts supplied political-organizational and direct-lawmaking access; Law 566-XII supplied direct presidential selection; Declaration 578-XII established independent national authority | S1, S2, S7 |
| RC-KGZ-07 | 1992 | CCP non-event | Law 792-XII supplied general initiative, voting, removal, and procedural guarantees for recalling a national deputy | S1, S8 |
| RC-KGZ-08 | 1993 | New, evntid 588 | Replacement Constitution recast national selection, party access, presidential tenure/succession/removal, legislative and judicial authority, decree/emergency powers, and checks; the Constitutional Court and constitutional-proceedings statutes supplied general jurisdiction and standing | S1, S2, S9 |
| RC-KGZ-09 | 1994 | CCP non-event | The 12 January election replacement supplied national parliamentary selection and access; the 22 October referendum and implementing decree reconstituted the legislature into two chambers and changed constitutional-lawmaking/referendum authority | S1, S10 |
| RC-KGZ-10 | 1995 | CCP non-event | The general amendment of the presidential-election statute changed national nomination, registration, selection, administration, and dispute rules | S1, S11 |
| RC-KGZ-11 | 1996 | Amendment, evntid 2479 | The February constitutional package substantially recast presidential/parliamentary authority, decree and dissolution powers, government formation, judicial/checking rules, and referendums; the recall repeal changed national-deputy removal | S1, S2, S12 |
| RC-KGZ-12 | 1997 | CCP non-event | Law 17 supplied general Government formation, competence, accountability, and termination rules | S1, S13 |
| RC-KGZ-13 | 1998 | Amendment, evntid 589 | Law 134 changed parliamentary composition and national budget authority; Laws 126 and 135 supplied general martial-law/emergency declaration, confirmation, administration, and public-authority rules | S1, S2, S14 |
| RC-KGZ-14 | 1999 | CCP non-event | Election Code 39 replaced national electoral selection/access/administration; Law 50 supplied party establishment, registration, operation, finance, suspension, and dissolution; Law 111 changed association/party-adjacent organizational rules | S1, S15 |
| RC-KGZ-15 | 2001 | CCP amendment excluded; separate statute accepted | Law 112 concerns official language and is excluded. Law 87 independently changed general national electoral access, candidacy, campaigning, administration, and finance rules | S1, S2, S16 |
| RC-KGZ-16 | 2003 | New, evntid 590 | Law 40 supplied a new presidential, governmental, parliamentary, decree/emergency, judicial, and checking order and required 75 territorial single-member deputies; Laws 152 and 153 supplied presidential accountability/immunity and judicial organization/authority | S1, S2, S17 |
| RC-KGZ-17 | 2004 | CCP non-event | Law 121 supplied general parliamentary inquiry, investigation, reporting, request, and response powers; Law 117 supplied national audit authority; January electoral amendments supplied implementing selection/access rules | S1, S18 |
| RC-KGZ-18 | 2006 | New, evntid 3401 | Laws 180 and the 30 December replacement successively recast presidential/parliamentary government formation, appointment, confidence, decree, and checking authority | S1, S2, S20 |
| RC-KGZ-19 | 2007 | New, evntid 3470 | Law 157 recast presidential, government, parliamentary, judicial, emergency, and checking authority and introduced 90 nationwide party-list mandates; the replacement Election Code supplied implementing national selection/access/administration | S1, S2, S21 |
| RC-KGZ-20 | 2008 | CCP non-event | Laws 141 and 35 supplied general judicial appointment, tenure, discipline, and self-governance; Law 1 changed substantive parliamentary organization and checking procedures | S1, S22 |
| RC-KGZ-21 | 2009 | CCP non-event | Law 241 supplied the hierarchy and effect of national constitutional, legislative, presidential, governmental, and other acts; Law 224 supplied national procuratorial organization/supervision; Law 149 replaced general martial-law authority | S1, S23 |
| RC-KGZ-22 | 2010 | New, evntid 3773 | Interim Decree 1 and the 27 June Constitution replaced national executive-legislative formation and confidence, presidential tenure, judicial/constitutional adjudication, decree/emergency, referendum, and checking rules | S1, S2, S24 |
| RC-KGZ-23 | 2011 | CCP non-event | Laws 68 and the Election Commissions Act supplied national selection and a president/majority/opposition CEC formation rule; Law 37 supplied constitutional adjudication; Law 223 supplied parliamentary checking; Law 212 supplied popular legislative initiative | S1, S25 |
| RC-KGZ-24 | 2012 | CCP non-event | Constitutional Law 85 replaced general Government formation, competence, parliamentary responsibility, reporting, and termination rules | S1, S26 |
| RC-KGZ-25 | 2015 | CCP non-event | Constitutional Law 88 changed national voter-list inclusion, party/list exclusion thresholds, deposits, campaign finance, and electoral administration/adjudication | S1, S27 |
| RC-KGZ-26 | 2016 | Amendment, evntid 10046; content imputed | Law 173 replaced referendum initiation, validity, administration, and decision rules; Law 218 changed executive confidence, government appointment, judicial selection/discipline, constitutional adjudication, and national legal authority | S1, S2, S28 |
| RC-KGZ-27 | 2017 | CCP non-event | Law 96 changed national electoral access and exclusion rules; Laws 136 and 148 changed constitutional adjudication and judicial selection, tenure, discipline, and governance | S1, S29 |
| RC-KGZ-28 | 2019 | CCP non-event | Law 61 created a general statutory parliamentary mechanism for removing a former president's immunity and altered the associated accountability/status rules | S1, S30 |

All other years have `regime_change = 0`.

## 3. Complete CCP-event disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1993 new, evntid 588 | **Accepted — RC-KGZ-08.** Replacement national access, selection, tenure, authority, emergency, and checking rules; the December constitutional-adjudication statutes collapse into the same year (S9) |
| 1996 amendment, evntid 2479 | **Accepted — RC-KGZ-11.** The referendum text directly recast presidential, parliamentary, governmental, judicial, decree, dissolution, and referendum authority (S12) |
| 1998 amendment, evntid 589 | **Accepted — RC-KGZ-13.** Parliamentary composition and national budget authority qualify; private land ownership is not the qualifying component. Emergency statutes collapse into the year (S14) |
| 2001 amendment, evntid 4081 | **CCP amendment excluded; annual positive through separate statute — RC-KGZ-15.** Law 112 changes Article 5's official-language rule, not national political access or authority. Law 87 independently supplies qualifying electoral content (S16) |
| 2003 new, evntid 590 | **Accepted — RC-KGZ-16.** Law 40 directly replaces national executive, legislative, judicial, emergency, and checking rules (S17) |
| 2006 new, evntid 3401; content unavailable | **Accepted — RC-KGZ-18.** Official Laws 180 and the December replacement establish the qualifying content independently of the absent content coding (S20) |
| 2007 new, evntid 3470 | **Accepted — RC-KGZ-19.** Law 157 directly changes national institutional authority and representative selection; the electoral replacement collapses into the year (S21) |
| 2010 new, evntid 3773 | **Accepted — RC-KGZ-22.** The interim act and replacement Constitution directly change national institutional authority and presidential tenure (S24) |
| 2016 amendment, evntid 10046; content imputed from 2010 | **Accepted — RC-KGZ-26.** Official Laws 173 and 218 supply the actual referendum, executive, judicial, and adjudication changes; imputation was not relied on (S28) |

This accounts for all nine chronology events and all nine content rows. Every covered
non-event year was separately screened for national electoral, party/party-finance,
constitutional/judicial, emergency, and parliamentary-checking instruments. The
1945–1990 blank rows were researched as missing coverage.

## 4. Pre-1991, non-CCP, and rejected formal candidates

| Act/window | Determination |
|---|---|
| 1937 Kirghiz SSR Constitution | Pre-period baseline, not redated to 1945 (S3) |
| 1945–1977 all-Union constitutional and central institutional changes | Screened for direct republican relevance. Central USSR reorganizations were not copied. No additional qualifying Kirghiz SSR replacement was established before 1978 (S3–S5) |
| 1977 USSR Constitution and 1988–1990 all-Union reforms | Superior-order context. KGZ codes the separately operative 1978, 1989, 1990, and 1991 republican instruments. All-Union party reform is not treated as proof of operative Kyrgyz party-state transformation (S3–S7) |
| 1979–1989 local-council, economic-administrative, and ministry instruments | Subnational administration, economic management, or routine apparatus rules do not qualify; the general 1979 national recall/executive and 1981 judicial acts are accepted separately (S4) |
| 1989 state-language act | Language/public policy without a direct national access or authority component; the separate election and constitutional-supervision acts qualify (S5) |
| 1990–1992 local self-government, citizenship, symbols, property, and economic acts | Local-only, status, symbolic, or policy content excluded. The sovereignty, presidency, independence, public-association, referendum, election, and recall instruments qualify independently (S6–S8) |
| January 1994 referendum on Akayev's mandate | Individual continuation of an incumbent, not a new general succession or tenure rule; excluded. The October parliamentary/referendum amendments are separately accepted (S10–S11) |
| 1996–1998 civil, criminal, labor, land, and administrative codes | Policy and ordinary procedure excluded. General constitutional, governmental, judicial, and emergency acts are assessed separately (S12–S14) |
| 1998 Constitutional Court decision on Akayev's tenure | Application of the 1993 term rule and existing review authority; operative/contextual evidence, not a new general rule (S32) |
| 1999–2000 individual elections, appointments, and election preparations | Operation of existing rules or individual officeholding, not new formal rules. The 2000 local-deputy status statute is local-only |
| 2001 Article 5 official-language amendment | Excluded as language/public-policy content; Law 87 supplies the independent annual positive (S16) |
| 2002 constitutional drafts and Aksy-related proposals | Drafts and failed/incomplete reforms excluded; no enacted replacement was established (S33) |
| 2002 courts of elders, arbitration courts, and local-government acts | Complementary/local dispute or subnational institutions, not a demonstrated new national constitutional check |
| 2005 Tulip Revolution, Akayev's removal, Bakiyev's succession, and special elections | Turnover and operation of existing rules, not a new general formal rule. Late/technical electoral amendments were screened without establishing a separate substantive annual rule; the operative 2005 structural finding does not depend on these exclusions creating a formal one |
| 2006–2007 constitutional-drafting and invalidation disputes | Drafts and routine adjudication are not additional formal events; the enacted November/December 2006 and October 2007 instruments control (S20–S21) |
| 2010 revolution and Bakiyev's removal | Turnover alone excluded. Interim Decree 1 and the 27 June Constitution supply the formal acts (S24) |
| 2013 Constitutional Chamber quorum/procedure amendment | Routine court procedure, not a new general national check or jurisdiction; excluded |
| 2014 Biometric Registration Act | The initial data framework did not itself supply the voter-list condition; the April 2015 Election Law amendment supplies the direct national voting rule (S27) |
| 2014 Public Councils Act | Advisory/consultative councils without a demonstrated substantive national checking transfer; excluded |
| 2015 abandoned constitutional amendments | Abandoned drafts, not enacted law; excluded (S28, S33) |
| 2017 presidential succession and ordinary government changes | Individual succession and operation of existing rules; the general electoral and judicial statutes qualify separately (S29) |
| 2018 local-government, routine administrative, and judicial appointments | Local-only and individual/routine administration excluded; no new national access/authority rule was established on the reviewed record |
| 2019 electoral-threshold/deposit proposals and the Atambayev immunity vote | Failed or pending proposals and individual application are excluded. Law 61 supplies the enacted general mechanism; the Constitutional Chamber judgment is operative review, not another event (S30) |
| Annual budgets and election-cost funding | Annual implementation is not a new general rule. No durable rule-based public financing of permanent parties' ordinary activity was established (S15, S27, S34) |

## 5. Accepted StructuralChange episodes

### PS-KGZ-01 — process interval [1989,1990], effective pair 1990–1990, principal year 1990

**Confidence: medium-high. Direction: expanded representative competition and new
republican institutional/checking capacity, with continuing Communist dominance.**

#### Dimension (b): independence of representation — competitive national nomination and selection

- **Legal anchor:** Law 2215-XI of 23 September 1989 supplied national direct
  single-member selection, expanded nomination/candidacy, electoral administration,
  and review rules (S5).
- **Effective date:** **1990**, when the new Supreme Soviet was selected.
- **Operative evidence:** the February/April 1990 election actually applied the new
  nomination and selection regime to the 350-member body. The legislature then operated
  and constituted the new presidency. The rule, not the Communist seat share, supplies
  (b) (S5, S19).

#### Dimension (a): separation/checking — presidency and constitutional review operating

- **Legal anchors:** the April constitutional-supervision instruments, Law 222-XII of
  24 October creating the presidency, and Law 260-XII of 14 December replacing the
  Supervision Committee with a Constitutional Court and reorganizing state authority
  (S5–S6).
- **Effective date:** **1990**.
- **Operative evidence:** the Supreme Soviet elected Akayev on 27 October and the new
  presidency began exercising national authority; the December institutional act
  established the Court in the operating republican order. These are institutional
  changes, not an inference from later alternation (S5–S7, S31).

The effective pair satisfies `1990 - 1990 = 0`. The 1989 legal act remains in the
process interval. Ending any all-Union constitutional party monopoly is not substituted
for national operative evidence or used as another dimension.

### PS-KGZ-02 — process interval [1991,1991], effective pair 1991–1991, principal year 1991

**Confidence: medium-high. Direction: independent national institutional authority and
new direct electoral control over the presidency. The uncontested election limits the
claim but does not negate the changed selection rule.**

#### Dimension (a): allocation of authority — independent national order operating

- **Legal anchor:** Declaration 578-XII of 31 August 1991 established independent
  state authority, following the 1990 sovereignty act (S6–S7).
- **Effective date:** **31 August 1991**.
- **Operative evidence:** the Supreme Soviet adopted and implemented the declaration as
  the controlling national act. This is a successor-state institutional change, not a
  copied USSR dissolution event or persistence of the 1990 presidency (S7).

#### Dimension (d): control of rulers — direct national presidential selection

- **Legal anchor:** Law 566-XII of 31 August 1991 replaced parliamentary selection
  with universal, equal, direct, secret presidential election (S7).
- **Effective date:** **October 1991**, when direct election became operative.
- **Operative evidence:** the October election was actually held under that rule.
  Akayev's unopposed victory is not the dimension; the changed electoral control is
  (S7, S31).

The effective pair satisfies `1991 - 1991 = 0`. This uses new 1991 acts rather than
reusing the 1990 institutional transformation. The 1991 Public Associations Act supplies
party-access context but is not needed for a second episode.

### PS-KGZ-03 — process interval [1993,1993], effective pair 1993–1993, principal year 1993

**Confidence: high. Direction: a new separated constitutional order with a new
self-executing constraint on presidential continuity.**

#### Dimension (a): separation/checking — new constitutional allocation operating

- **Legal anchors:** the 5 May Constitution allocated legislative, executive, and
  judicial authority, supplied decree/emergency and impeachment rules, and provided
  constitutional adjudication; Laws 1335-XII and 1337-XII supplied the Court's general
  jurisdiction and procedure (S9).
- **Effective date:** **5 May 1993** for the constitutional allocation, with the
  implementing adjudication framework following in December.
- **Operative evidence:** national institutions governed under the replacement order;
  the Court received and decided constitutional matters under the new framework. Court
  operation corroborates the allocation but is not relabelled as another dimension
  (S9, S32).

#### Dimension (d): control of rulers — new two-consecutive-term limit

- **Legal anchor:** original Article 43(2) prohibited election of the same person as
  President for more than two consecutive terms (S9).
- **Effective date:** **5 May 1993**.
- **Operative evidence:** the self-executing prohibition immediately changed legal
  capacity. The 1998 Constitutional Court decision confirms that this rule was
  introduced in 1993 and distinguishes the prior mandate; no later incumbent defeat is
  required (S32).

The effective pair satisfies `1993 - 1993 = 0`. The 1991 direct-election mechanism was
already operating and is not falsely treated as a new 1993 dimension.

### PS-KGZ-04 — process interval [1994,1995], effective pair 1994–1995, principal year 1995

**Confidence: medium. Direction: mixed—operative presidential concentration and
legislative displacement, together with a new mixed territorial/party-list form of
national representation. Review is requested on the alternative 1996 endpoint.**

#### Dimension (a): concentration/reallocation — legislature displaced and reconstituted

- **Legal anchors:** the October 1994 referendum and the 27 October implementing decree
  supplied the new bicameral order and its authority; associated presidential decrees
  governed the transition (S10).
- **Effective date:** **1994**, when the previous legislature ceased operating and the
  presidentally directed transition displaced its authority.
- **Operative evidence:** the September/October dissolution/boycott, decree-based
  transition, and actual reconstitution are documented by IFES and IPU. This was an
  operative executive-legislative displacement, not simply a reduction in seat totals
  (S10).

#### Dimension (b): independence/form of representation — mixed national legislature operating

- **Legal anchors:** the 1994 constitutional/electoral package supplied a smaller
  bicameral legislature and a representative channel including 15 national party-list
  mandates alongside territorial mandates (S10, S19).
- **Effective date:** **February 1995**, when the new representative rules governed
  the national election and the chambers began operating.
- **Operative evidence:** IPU records the 5 and 19 February elections and the new
  chambers; the electoral record documents party-list and territorial selection. The
  changed representative relationships, not resulting party shares, supply (b)
  (S10, S19).

The effective pair satisfies `1995 - 1994 = 1`. **Alternative:** if the contested 1994
 dissolution/transition is treated as a one-off confrontation rather than an operative
 new allocation, the next new (a) change is the February 1996 expansion of presidential
 and governmental authority (S12). On that interpretation the effective pair is
 1995–1996 and the principal year becomes **1996**, still satisfying the rule. The
 annual file uses 1995 because actual displacement is documented; it does not add a
 second episode in 1996.

### PS-KGZ-05 — process interval [2003,2005], effective pair 2003–2005, principal year 2005

**Confidence: medium-high. Direction: mixed—continued presidential concentration and
a return to exclusively direct territorial representation, removing the national-list
channel. The 2005 revolution is not the basis.**

#### Dimension (a): allocation/checking — 2003 institutional redesign operating

- **Legal anchor:** Law 40 of 18 February 2003 recast presidential, government,
  parliamentary, decree, emergency, judicial, and checking authority, including the
  reduced/changed role of constitutional adjudication (S17).
- **Effective date:** **2003**.
- **Operative evidence:** national institutions and the President exercised the revised
  appointment, decree, and legislative/checking authority under the new order. The July
  judicial and presidential-accountability statutes implemented the framework. This is
  operative institutional change, not a political label (S17).

#### Dimension (b): independence/form of representation — nationwide list removed

- **Legal anchors:** Article 54 of the 2003 text required 75 deputies elected from
  single-member territorial districts; the January 2004 electoral amendments supplied
  the implementing two-round selection rules (S17–S18).
- **Effective date:** **February–March 2005**, when the new rule governed the election
  and the unicameral legislature replaced the mixed bicameral body.
- **Operative evidence:** the 2005 election actually filled all 75 seats through
  territorial single-member districts. Elimination of the nationwide party-list channel
  and restoration of an exclusively territorial relationship supply (b), not seat
  arithmetic or winners (S18–S19).

The effective pair satisfies `2005 - 2003 = 2`. The principal year is the operative
second-dimension year, not the 2003 promulgation year. Akayev's March 2005 removal and
Bakiyev's July election are corroborating context only and create no separate dimension.

### PS-KGZ-06 — process interval [2006,2007], effective pair 2007–2007, principal year 2007

**Confidence: high. Direction: renewed presidential concentration and replacement of
territorial constituencies by nationwide party-list representation.**

#### Dimension (a): concentration/reallocation — 2007 presidential order operating

- **Legal anchors:** the November and December 2006 versions are process context; Law
  157 of 23 October 2007 supplied the operative new presidential, governmental,
  parliamentary, decree, judicial, and emergency allocation (S20–S21).
- **Effective date:** **October 2007**.
- **Operative evidence:** the referendum-approved order governed presidential and
  governmental authority and the early parliamentary election. Actual institutional
  operation, rather than the political characterization of Bakiyev, supplies (a)
  (S21).

#### Dimension (b): independence/form of representation — wholly nationwide party list

- **Legal anchors:** Article 54 supplied 90 deputies elected by proportional party lists;
  the 2007 Election Code supplied nationwide-list nomination, exclusion, administration,
  and allocation rules (S21).
- **Effective date:** **16 December 2007**, when the new system governed the pre-term
  national election.
- **Operative evidence:** all 90 mandates were selected in one nationwide constituency
  under the party-list rules. Removal of the 75 territorial constituencies changed the
  representative relationship; party seat shares are not the dimension (S21).

The effective pair satisfies `2007 - 2007 = 0`. **Alternative:** the November 2006
 reduction of presidential power can supply an earlier (a) process anchor, but it does
 not change the 2007 second-dimension year or create another episode. Later operation of
 the same system is persistence.

### PS-KGZ-07 — process interval [2010,2010], effective pair 2010–2010, principal year 2010

**Confidence: high. Direction: parliamentary reallocation and stronger fixed electoral
control over presidential continuity. The revolution and later alternation do not
supply either dimension.**

#### Dimension (a): separation/checking — coalition-based government and new adjudication

- **Legal anchors:** Interim Decree 1 and the 27 June Constitution transferred
  government formation toward parliamentary factions/coalitions, supplied government
  confidence and opposition checking, and replaced the Constitutional Court with the
  Constitutional Chamber (S24).
- **Effective date:** **27 June 2010**, with institutions constituted during 2010.
- **Operative evidence:** the October parliamentary election and subsequent coalition
  government formation exercised the new capacity. The election result does not supply
  the dimension; actual government formation and the new allocation do (S24–S25, S31).

#### Dimension (d): control of rulers — single six-year presidential term

- **Legal anchor:** Article 61 supplied a six-year term and prohibited election of the
  same person twice, replacing the previous two-consecutive-term/five-year arrangement
  (S24).
- **Effective date:** **27 June 2010**.
- **Operative evidence:** the self-executing prohibition immediately changed legal
  capacity for presidential continuity. The 2011 election corroborates operation but
  does not move the threshold date (S24, S31).

The effective pair satisfies `2010 - 2010 = 0`. Continued nationwide proportional
 selection is not relabelled as a new 2010 (b) change, and the 2011 alternation is not
 a new (d).

### PS-KGZ-08 — process interval [2015,2017], effective pair 2015–2017, principal year 2017

**Confidence: medium. Direction: increased party/list exclusion and voter-list
conditionality, combined with a mixed reallocation that strengthened executive and
political control over government and the judiciary. This is the most provisional
 accepted episode and requires user review.**

#### Dimension (b): independence/access of representation — revised exclusion and access rules operating

- **Legal anchor:** Constitutional Law 88 of 23 April 2015 made biometric registration
  a voter-list condition, raised the national party threshold from 5 to 7 percent and
  the regional threshold from 0.5 to 0.7 percent in every region and Bishkek/Osh, and
  changed deposit and campaign rules (S27).
- **Effective date:** **4 October 2015**, when the revised rules governed the national
  parliamentary election.
- **Operative evidence:** OSCE/ODIHR records actual biometric voter-list inclusion,
  application of the double threshold to seat access, and the changed deposits/finance.
  Exclusion from national representative mandates and the voter-list condition supply
  (b); the resulting six parties and their shares do not (S27).

#### Dimension (a): separation/concentration/checking — amended executive/judicial allocation operating

- **Legal anchor:** Law 218 of 28 December 2016 changed confidence and government
  continuity, prime-ministerial appointment/dismissal authority, presidential influence,
  judicial selection/discipline, and Constitutional Chamber authority. Its principal
  government provisions entered into force on **15 January 2017**; Laws 136 and 148
  supplied implementing adjudication and judicial-governance changes (S28–S29).
- **Effective date:** **2017**.
- **Operative evidence:** the amended confidence and coalition rules, continued
  government during specified parliamentary crises, new appointment arrangements, and
  the new disciplinary machinery governed institutional conduct during 2017. S28
  identifies the operative January commencement and actual institutional effects; the
  implementing judicial acts confirm operation. This evidence concerns authority, not
  policy or electoral outcomes (S28–S29).

The effective pair satisfies `2017 - 2015 = 2`; **2017** is the second-dimension year.
 **Alternative/rejection condition:** if the amended executive/judicial provisions are
 judged to be formal text without a sufficiently demonstrated operative reallocation,
 this episode fails rather than moving to 2016. The 2016 promulgation date is not used
 to evade the effective-window rule. The 2017 presidential succession is not a
 structural dimension.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1977 | Continuing 1937 order and all-Union changes | Baseline and superior-order context; no two new nationally operative dimensions established |
| 1978–1981 | Replacement Constitution, recall/executive, and judicial statutes | Formal national changes largely restate the party-state/representative order; no supported second effective dimension |
| 1989–1991 overlapping alternatives | Electoral reform, supervision, presidency, sovereignty, independence, associations, and direct election | PS-KGZ-01 uses new 1990 `(a)+(b)`; PS-KGZ-02 uses new 1991 `(a)+(d)`. Party pluralization is not relabelled as another episode, and persistence is not reused |
| 1992–1993 | National-deputy recall and replacement Constitution | No actual use of the new recall mechanism was established. PS-KGZ-03 instead rests on the 1993 allocation and self-executing term limit |
| 1994–1996 alternative | Dissolution/referendum, mixed legislature, and expanded presidency | PS-KGZ-04 uses the operative 1994 concentration and 1995 representation. The 1996 alternative is recorded without creating a duplicate episode. The January 1994 personal mandate referendum supplies no (d) |
| 1997–2000 | Government Act, parliamentary seat/budget changes, emergency laws, party/election legislation | Government/checking/emergency changes remain (a); 1998 seat arithmetic alone is not (b); party registration and campaign finance do not establish (c); no different new pair |
| 2001–2002 | Language amendment, Election Code amendments, drafts, local/elder courts | Language and local courts are outside scope; electoral amendments are at most (b)/(a) without a different effective pair; failed drafts create nothing |
| 2003–2005 before operation | 2003 Constitution and 2004 electoral/control statutes | PS-KGZ-05 begins only when the representative change operates in 2005. The 2005 revolution/turnover is not a dimension |
| 2006–2007 | November/December 2006 versions and 2007 Constitution/election | PS-KGZ-06 uses the operative 2007 institutional and representative changes. The 2006 alternative anchor does not create a rolling or duplicate episode |
| 2008–2009 | Judicial self-governance/status, parliamentary rules, normative acts, procuracy, and martial law | Repeated judicial/checking/legal-authority changes remain (a); continued nationwide-list elections are persistence of 2007; no different second dimension |
| 2010–2011 | 2010 Constitution, Constitutional Chamber, CEC, elections, parliamentary rules, popular initiative | PS-KGZ-07 uses `(a)+(d)`. CEC/parliamentary changes remain (a), continued PR is not new (b), and the 2011 election/alternation is routine operation |
| 2012–2014 | Government Act, Constitutional Chamber amendments, public councils, and biometric data framework | Government/checking changes remain (a); advisory public councils do not show a transfer; the direct voter-list condition belongs to the 2015 amendment. No different effective pair |
| 2015–2017 before constitutional implementation | Electoral thresholds/biometric condition and 2016 amendments | PS-KGZ-08 uses the new 2015 `(b)` and operative 2017 `(a)`. Formal 2016 promulgation alone would leave one dimension; failed 2015 drafts are excluded |
| 2017–2019 | Electoral/judicial amendments, presidential succession, government changes, and former-president immunity | Later electoral changes repeat (b), judicial/checking changes repeat (a), and immunity is another checking rule. Succession and individual prosecution are not new dimensions; no new effective pair |

Party finance was specifically tested throughout. The 1999 Party Act relies on member
 dues, donations, credit, property, and activity income; electoral statutes regulate
 candidate/party campaign funds. Neither establishes durable public financing of
 permanent ordinary party organization. No operative permanent-party public-finance
 mechanism was established through 2019, so no dimension (c) rests on finance
 (S15, S27, S34).

## 7. Annual-file construction and interpretation

The KGZ rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows
from 1945 through 2019 with schema
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`:

- `regime_change = 1` for the 28 ledger years, otherwise 0;
- `regime_event_id` carries sequential annual `RC-KGZ-01` through `RC-KGZ-28` only in
  formal positive years;
- `structural_change = 1` only in 1990, 1991, 1993, 1995, 2005, 2007, 2010, and 2017;
- `structural_episode_id` carries `PS-KGZ-01` through `PS-KGZ-08` only in those
  principal years and is empty elsewhere;
- corresponding IDs are empty in zero rows.

A formal one records a new general national political rule, not democratic completion.
A structural one records the year in which the second different effective dimension
became operative. Formal and effective dates remain separate: Law 218 is a 2016 formal
event, while PS-KGZ-08 uses its 2017 operation. Later elections, court decisions,
succession, and persistence do not create new annual events.

## 8. Validation

A local `python3` assertion check on the deliverables passed: exact six-column schema;
75 ordered KGZ rows for 1945–2019 with no duplicate country-year; binary flags; empty
IDs on corresponding zero rows; 28 formal events with sequential ledger-matching IDs;
eight structural principal years with sequential note-linked IDs; all nine CCP event
IDs disposed; and all eight effective pairs satisfy `end-start <= 2`. The note's
formal/structural counts were checked against the annual rows. No canonical merge was
performed.

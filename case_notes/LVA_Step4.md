# Latvia Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. No economic outcome,
V-Dem, Polity, or CHISOLS evidence was used. Elections and alternation are used only
as operative corroboration, never as independent structural dimensions.

## 1. Result and continuity

- `RegimeChange = 1` in **31 country-years**: **1978, every year 1989–2014, and
  2016–2019**. CCP covers only 1991–2019. Its 15 event years comprise 11 accepted
  constitutional events and four excluded amendments (2002, 2005, 2013, 2014).
  The other 20 positive years are outside CCP coverage or are CCP non-event years
  with independently qualifying national statutes. Every CCP event year also has a
  qualifying separate act, so all 15 remain positive in the annual series.
- `StructuralChange = 1` in **1990, 1993, 1999, and 2010**, for **PS-LVA-01
  [1989,1991]**, **PS-LVA-02 [1992,1993]**, **PS-LVA-03 [1996,1999]**, and
  **PS-LVA-04 [2009,2012]**. The last two intervals include implementation after
  the initial legal anchors; the effective pairs themselves satisfy the
  `end-start <= 2` rule.
- **Continuity.** LVA is one continuous country, not three successive panel units.
  The 1922 Satversme supplies the interwar baseline. Latvia's official 1990
  declaration states that the 1940 occupation and annexation were unlawful and that
  the Republic continued de jure (S6). The operative occupation-era order was the
  Latvian SSR order, including the 1940 constitution and its 1978 replacement (S4).
  Those acts are coded as occupation-era national rules without treating them as a
  break in state continuity. The restored/revised 1922 order was partially restored
  in 1990, made fully effective de facto in 1991, and fully restored with the Fifth
  Saeima in 1993 (S6, S8, S14).
- **Union/republic boundary.** All-Union acts are not mechanically copied from the
  USSR/RUS series. The 1978 Latvian SSR constitution directly replaced the republic's
  operative rules on party leadership, Supreme Soviet selection, legislative and
  executive authority, courts, and citizenship, and is therefore nationally relevant
  (S4). All-Union 1977, 1988–1990 institutional reforms are not separately coded as
  LVA events: the 1989 Latvian sovereignty/election instruments and the 1990–1991
  restoration instruments supply the nationally operative content (S5, S6, S7, S8).
  CCP absence before 1991 is a coverage limit, not evidence of continuity. The
  pre-1991 assessment rests on the official Latvian SSR and restoration texts.

## 2. Named source register

S1 and S2 supply candidates only. The official legal texts determine inclusion;
institutional records determine operation. Current consolidated texts are used for
their amendment histories, while contemporary or official-version texts determine
the content and date of each act.

- **S1 — CCP Chronology v6, Latvia:** local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; coverage begins in 1991, so 1945–1990
  is outside coverage rather than a CCP non-event series;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — CCP Content v3, Latvia's 15 event rows:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with
  `pandas.read_stata(..., convert_categoricals=False)`;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  Several fields are imputed or carried forward and are not legal-content proof.
- **S3 — Likumi.lv, consolidated 1922 Satversme and amendment notes:**
  [official text](https://likumi.lv/ta/id/57980-latvijas-republikas-satversme).
- **S4 — Ministry of Justice, 1978 Latvian SSR Constitution:** adopted 18 April 1978,
  [official scanned text](https://www.tm.gov.lv/lv/media/27128/download?attachment).
- **S5 — 1989 sovereignty declaration and constitutional/electoral reform:**
  [Latvian SSR Supreme Soviet declaration, primary-text translation](https://soviethistory.msu.edu/1991/baltic-independence/baltic-independence-text/latvia-declares-sovereignty/);
  [29 July 1989 constitutional amendments, primary-text reproduction](https://www.barikadopedija.lv/raksti/482787);
  [official 1991 amendment identifying the 11 November 1989 election law](https://likumi.lv/ta/id/70451-par-grozijumiem-latvijas-psr-likuma-par-latvijas-psr-tautas-deputatu-velesanam).
- **S6 — Supreme Council, 4 May 1990 Declaration on Restoration of Independence:**
  [official text](https://likumi.lv/ta/id/75539-par-latvijas-republikas-neatkaribas-atjaunosanu).
- **S7 — 11 January 1990 amendments to Latvian SSR Articles 6, 7 and 49:**
  [official text](https://likumi.lv/ta/id/279365-par-latvijas-psr-konstitucijas-pamatlikuma-6-7-un-49-panta-grozisanu).
- **S8 — Constitutional Law of 21 August 1991 on Statehood:**
  [official text](https://likumi.lv/ta/id/69512-par-latvijas-republikas-valstisko-statusu).
- **S9 — 15 October 1991 restoration of citizens' rights and naturalization:**
  [official decision](https://likumi.lv/ta/id/69914-par-latvijas-republikas-pilsonu-tiesibu-atjaunosanu-un-naturalizacijas-pamatnoteikumiem).
- **S10 — 20 October 1992 Law on the Fifth Saeima Elections:**
  [official text](https://likumi.lv/ta/id/66524-par-5-saeimas-velesanam), especially
  suffrage, party/list nomination, candidate preference, and the four-percent rule.
- **S11 — 2 December 1992 Law on the State of Exception:**
  [official text](https://likumi.lv/ta/id/66589-par-iznemuma-stavokli).
- **S12 — 15 December 1992 Law on Public Organizations and their Associations:**
  [official text](https://likumi.lv/ta/id/62836-par-sabiedriskajam-organizacijam-un-to-apvienibam).
- **S13 — Judicial Power Act of 15 December 1992 and commencement:**
  [official consolidated text](https://likumi.lv/ta/id/62847-par-tiesu-varu);
  [official commencement act](https://likumi.lv/ta/id/62848-par-latvijas-republikas-likuma-par-tiesu-varu-speka-stasanas-kartibu).
- **S14 — Fifth Saeima, declaration of 6 July 1993:** full Satversme restored and
  Supreme Council powers ended, [official announcement](https://likumi.lv/ta/id/286979-saeimas-pazinojums).
- **S15 — Cabinet Structure Act of 15 July 1993:** confidence, composition, and
  executive authority, [official text](https://likumi.lv/ta/id/59281-ministru-kabineta-iekartas-likums).
- **S16 — 27 January 1994 Satversme amendment lowering voting age to 18:**
  [official text](https://likumi.lv/ta/id/57946-grozijums-latvijas-republikas-satversme).
- **S17 — 22 July 1994 Citizenship Law:** [official version](https://likumi.lv/ta/id/57512-pilsonibas-likums?version_date=25.08.1994).
- **S18 — 13 January 1994 Central Election Commission Act:**
  [official text](https://likumi.lv/ta/id/57703-par-centralo-velesanu-komisiju).
- **S19 — 31 March 1994 Referendum and Legislative Initiative Act:**
  [official consolidated text](https://likumi.lv/ta/id/58065-par-tautas-nobalsosanu-likumu-ierosinasanu-un-eiropas-pilsonu-iniciativu).
- **S20 — 28 July 1994 Saeima Rules of Procedure:**
  [official text](https://likumi.lv/ta/id/57517-saeimas-kartibas-rullis).
- **S21 — 25 May 1995 Saeima Election Law:**
  [official consolidated text](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums).
- **S22 — 19 July 1995 Political Organizations (Parties) Financing Law:**
  [official consolidated text](https://likumi.lv/ta/id/36189-politisko-organizaciju-partiju-finansesanas-likums).
- **S23 — 5 June 1996 Satversme Article 85 and Constitutional Court Law:**
  [constitutional amendment](https://likumi.lv/ta/id/63346-grozijums-latvijas-republikas-satversme);
  [Constitutional Court Law](https://likumi.lv/ta/id/63354-satversmes-tiesas-likums).
- **S24 — 5 December 1996 State Human Rights Office Act:**
  [official text](https://likumi.lv/ta/id/41595-likums-par-valsts-cilvektiesibu-biroju).
- **S25 — 4 December 1997 Satversme amendments:** terms and consecutive limit for the
  presidency, legislative tenure, decree and judicial rules,
  [official text](https://likumi.lv/ta/id/46270-grozijumi-latvijas-republikas-satversme).
- **S26 — 15 October 1998 Satversme amendments:** constitutional referendum,
  political participation and association, judicial rules,
  [official text](https://likumi.lv/ta/id/50292-grozijumi-latvijas-republikas-satversme);
  [9 May 2002 election-law amendment](https://likumi.lv/ta/id/62321-grozijumi-saeimas-velesanu-likuma).
- **S27 — 25 November 1999 Public Organizations amendment:** registration and party
  membership/governance rules, [official text](https://likumi.lv/ta/id/14598-grozijumi-likuma-par-sabiedriskajam-organizacijam-un-to-apvienibam-).
- **S28 — 14 December 2000 National Security Act and Central Election Commission
  amendment:** [National Security Act](https://likumi.lv/ta/id/14011-nacionalas-drosibas-likums);
  [2 November 2000 CEC amendment](https://likumi.lv/ta/id/176247-grozijumi-likuma-par-centralo-velesanu-komisiju-).
- **S29 — Constitutional complaint:** 30 November 2000 amendment to the
  Constitutional Court Law, [consolidated text](https://likumi.lv/ta/id/63354-satversmes-tiesas-likums);
  [official judgment describing the new individual complaint and 1 July 2001 operation](https://likumi.lv/ta/id/68800-par-satversmes-tiesas-likuma-192-panta-ceturtas-dalas-atbilstibu-latvijas-republikas-satversmes-91-un-92pantam).
- **S30 — 2002 State Audit Office, electoral and party-finance instruments:**
  [State Audit Office Law](https://likumi.lv/ta/id/62538-valsts-kontroles-likums);
  [6 June 2002 party-finance amendment](https://likumi.lv/ta/id/63633-grozijumi-politisko-organizaciju-partiju-finansesanas-likuma);
  [30 May 2002 Saeima election amendment](https://likumi.lv/ta/id/63177-grozijumi-saeimas-velesanu-likuma).
- **S31 — 8 May 2003 Satversme EU/treaty referendum amendment:**
  [official text](https://likumi.lv/ta/id/75141-grozijumi-latvijas-republikas-satversme);
  [2003 emergency-procedure amendment](https://likumi.lv/ta/id/66589-par-iznemuma-stavokli).
- **S32 — 23 September 2004 Satversme presidential review/suspension and local/rights
  amendments:** [official text](https://likumi.lv/ta/id/94651-grozijumi-latvijas-republikas-satversme);
  [12 February 2004 party-finance amendment](https://likumi.lv/ta/id/84877-grozijumi-politisko-organizaciju-partiju-finansesanas-likuma).
- **S33 — 22 December 2004 party-finance amendment, promulgated January 2005:**
  [official text](https://likumi.lv/ta/id/99229-grozijumi-politisko-organizaciju-partiju-finansesanas-likuma);
  [excluded 2005 marriage amendment](https://likumi.lv/ta/id/124957-grozijums-latvijas-republikas-satversme).
- **S34 — 2006 Political Parties, Ombudsman, electoral and finance acts:**
  [Political Parties Law](https://likumi.lv/ta/id/139367-politisko-partiju-likums);
  [Ombudsman Law](https://likumi.lv/ta/id/133535-tiesibsarga-likums);
  [9 March 2006 Saeima election amendment](https://likumi.lv/ta/id/131058-grozijumi-saeimas-velesanu-likuma);
  [18 May 2006 finance amendment](https://likumi.lv/ta/id/135854-grozijumi-politisko-organizaciju-partiju-finansesanas-likuma).
- **S35 — 3 May 2007 Satversme amendment abolishing Cabinet decree regulations:**
  [official text](https://likumi.lv/ta/id/157308-grozijumi-latvijas-republikas-satversme);
  [technical 2007 electoral amendment](https://likumi.lv/ta/id/158774-grozijumi-saeimas-velesanu-likuma).
- **S36 — 2008 party finance, permanent electoral administration and judicial ethics:**
  [17 July 2008 finance amendment](https://likumi.lv/ta/id/179007-grozijumi-politisko-organizaciju-partiju-finansesanas-likuma);
  [CEC amendment making the commission permanent](https://likumi.lv/ta/id/57703-par-centralo-velesanu-komisiju);
  [3 April 2008 judicial-governance amendment](https://likumi.lv/ta/id/174122-grozijumi-likuma-par-tiesu-varu-).
- **S37 — 2009 Saeima recall and electoral amendment:** adopted 8 April 2009,
  [official act](https://likumi.lv/ta/id/191210-grozijumi-latvijas-republikas-satversme);
  [26 February 2009 election amendment](https://likumi.lv/ta/id/189303-grozijumi-saeimas-velesanu-likuma);
  [State Audit Office amendment](https://likumi.lv/ta/id/62538-valsts-kontroles-likums).
- **S38 — 2010 Judicial Council and party financing:** 3 June 2010 Judicial Power
  amendment, [official text](https://likumi.lv/ta/id/212199-grozijumi-likuma-par-tiesu-varu-);
  [Judicial Council institutional record](https://www.tieslietupadome.lv/lv/par-tieslietu-padomi);
  [first decision of 4 October 2010](https://www.tieslietupadome.lv/lv/media/1176/download?attachment);
  [10 June 2010 party-finance amendment](https://likumi.lv/ta/id/212498-grozijumi-politisko-organizaciju-partiju-finansesanas-likuma).
- **S39 — 16 June 2011 early-election campaign-finance amendment:**
  [official text](https://likumi.lv/ta/id/232647-grozijumi-politisko-organizaciju-partiju-finansesanas-likuma).
- **S40 — 2012 referendum and party-finance amendments:** 8 November 2012
  [official amendment](https://likumi.lv/ta/id/260398-grozijumi-likuma-par-tautas-nobalsosanu-likumu-ierosinasanu-un-eiropas-pilsonu-iniciativu-);
  [29 November 2012 party-finance amendment](https://likumi.lv/ta/id/253546-grozijumi-politisko-organizaciju-partiju-finansesanas-likuma).
- **S41 — 2013 emergency and party-law amendments:** 7 March 2013
  [Emergency Situation and State of Exception Law](https://likumi.lv/ta/id/255713-par-arkartejo-situaciju-un-iznemuma-stavokli);
  [31 October 2013 party-law amendment](https://likumi.lv/ta/id/262150-grozijumi-politisko-partiju-likuma);
  [excluded 2013 constitutional-judge ballot amendment](https://likumi.lv/ta/id/260656-grozijums-latvijas-republikas-satversme).
- **S42 — 2014 Saeima election, party-law and emergency amendments:**
  [6 February 2014 election amendment](https://likumi.lv/ta/id/264561-grozijumi-saeimas-velesanu-likuma);
  [Political Parties Law and 2014 amendment history](https://likumi.lv/ta/id/139367-politisko-partiju-likums);
  [2014 emergency amendment](https://likumi.lv/ta/id/270025-grozijumi-likuma-par-arkartejo-situaciju-un-iznemuma-stavokli-);
  [excluded 2014 preamble in the consolidated Satversme](https://likumi.lv/ta/id/57980-latvijas-republikas-satversme).
- **S43 — 2016 parliamentary-immunity and party/list-access amendments:**
  [constitutional Article 30 amendment](https://likumi.lv/ta/id/282440-grozijums-latvijas-republikas-satversme);
  [3 March 2016 party and candidate-list amendment](https://likumi.lv/ta/id/280937-grozijumi-saeimas-velesanu-likuma).
- **S44 — 2017 party-registration and finance amendments:**
  [Political Parties Law and 2017 amendment history](https://likumi.lv/ta/id/139367-politisko-partiju-likums);
  [26 October 2017 party-finance amendment](https://likumi.lv/ta/id/294878-grozijumi-politisko-organizaciju-partiju-finansesanas-likuma).
- **S45 — 2018 presidential-ballot and judicial-governance amendments:**
  [constitutional Article 36 amendment](https://likumi.lv/ta/id/302302-grozijums-latvijas-republikas-satversme);
  [18 January 2018 Judicial Power amendment](https://likumi.lv/ta/id/296706-grozijumi-likuma-par-tiesu-varu-);
  [25 October 2018 Judicial Power amendment](https://likumi.lv/ta/id/302980-grozijumi-likuma-par-tiesu-varu-).
- **S46 — 2019 party financing and State Audit Office:** 14 November 2019
  [party-finance amendment](https://www.vestnesis.lv/ta/id/310993-grozijumi-politisko-organizaciju-partiju-finansesanas-likuma);
  [State Audit Office Law and 2019 reporting/damage-recovery changes](https://likumi.lv/ta/id/62538-valsts-kontroles-likums).
- **S47 — Electoral operation:** Central Election Commission,
  [official Fifth Saeima results](https://arhivs.cvk.lv/lv/5-saeimas-velesanas/);
  [IPU 1993 parliamentary record](http://archive.ipu.org/parline-e/reports/arc/2177_93.htm),
  used for operation and the operation of the four-percent exclusion, not seat arithmetic.
- **S48 — Constitutional Court institutional history:** judges sworn in 1996 and first
  case heard on **28 April 1997**, [official history](https://www.satv.tiesa.gov.lv/satversmes-tiesa/vesture-un-parskati/tiesas-vesture/).
- **S49 — Constitutional Court, 2007 judgment on restoration and the 1990 election:**
  [Case 2007-10-0102](https://likumi.lv/ta/id/167214-par-likuma-par-pilnvarojumu-ministru-kabinetam-parakstit-1997gada-7augusta-parafeto-latvijas-republikas-un-krievijas-federacijas-liguma-projektu-par-latvijas-un-krievijas-valsts-robezu-un-likuma-par-latvijas-republikas-un-krievijas-federacijas-ligumu-par-latvijas-republikas-valsts-robezu-1panta-vardu-ieverojot-eiropas-drosibas-un-sadarbibas-organizacijas-pienemto-robezu-nemainibas-principu-atbilstibu-latvijas-psr-augstakas-padomes-1990gada-4maija-deklaracijas-par-latvijas-republikas-neatkaribas-atjaunosanu-preambulai-un-2007gada-27marta-parakstita-latvijas-republikas-un-krievijas-federacijas-ligumu-par-latvijas-republikas-valsts-robezu-atbilstibu-latvijas-republikas-satversmes-3pantam),
  recording the partially free 18 March 1990 election and its pro-independence majority.
- **S50 — Party-financing operation:** KNAB, 16 January 2012,
  [first state-budget payments to permanent party organizations](https://www.knab.gov.lv/lv/jaunums/piecas-politiskas-partijas-sanem-valsts-budzeta-finansejumu);
  [continuing appropriation/payment record](https://www.knab.gov.lv/lv/valsts-budzeta-finansejums).

## 3. Accepted formal-event ledger

“CCP non-event” describes chronology only; it does not mean no qualifying national
statute. CCP-covered rows retain S1+S2 plus the official legal source. For non-CCP
acts, S1 records non-coverage or a non-event and the cited official act supplies the
qualifying rule.

| Event | Year | CCP status | Qualifying national act and content | Sources |
|---|---:|---|---|---|
| RC-LVA-01 | 1978 | Outside CCP coverage | Latvian SSR Constitution replaced republic rules on party leadership, Supreme Soviet selection and authority, executive organs, courts, elections and citizenship | S1, S4 |
| RC-LVA-02 | 1989 | Outside CCP coverage | Sovereignty declaration and 29 July constitutional amendments recast republic legislative/executive/judicial authority, direct elections and candidacy; November election law supplied national selection rules | S1, S5 |
| RC-LVA-03 | 1990 | Outside CCP coverage | January Articles 6/7/49 ended the exclusive Communist Party constitutional position and legalized other parties; May declaration restored Satversme Articles 1, 2, 3 and 6, voided accession, and assigned lawmaking to the Supreme Council | S1, S6, S7 |
| RC-LVA-04 | 1991 | Reinstated; separate statutes accepted | Constitutional Law ended the transition, confirmed the independent democratic republic and Supreme Council authority, and identified the 1922 Satversme as the status rule; October decision restored the citizen body relevant to national suffrage | S1, S2, S8, S9 |
| RC-LVA-05 | 1992 | Non-event | Fifth Saeima electoral rules: citizen suffrage, list nomination, candidate preference, four-percent exclusion, and electoral administration; December emergency law allocated exceptional executive and parliamentary powers | S1, S10, S11 |
| RC-LVA-06 | 1993 | Non-event | Full Satversme restored; Cabinet confidence/authority and public-organization/party registration rules; Judicial Power Act established independent judicial organization and selection | S1, S12, S13, S14, S15 |
| RC-LVA-07 | 1994 | Amendment plus statutes | Article 8 lowered voting age to 18; Citizenship Law defined the national citizen body; permanent Central Election Commission; referendum/initiative and Saeima checking rules | S1, S2, S16, S17, S18, S19, S20 |
| RC-LVA-08 | 1995 | Non-event | Replacement Saeima Election Law supplied general national selection, party-list and candidacy rules; new party-finance and reporting regime | S1, S21, S22 |
| RC-LVA-09 | 1996 | Amendment plus statutes | Article 85 created constitutional review and annulment power; Constitutional Court Law supplied composition and jurisdiction; independent Human Rights Office created | S1, S2, S23, S24 |
| RC-LVA-10 | 1997 | Amendment | Four-year presidential and Saeima terms, two-consecutive-term presidential limit, candidacy, amnesty, Cabinet decree regulations, and judicial tenure/removal | S1, S2, S25 |
| RC-LVA-11 | 1998 | Amendment plus statute | Articles 4 and 77 changed entrenched constitutional-amendment/referendum rules; Articles 101–102 guaranteed political participation and party association; judicial provisions; separate candidacy disclosure amendment | S1, S2, S26 |
| RC-LVA-12 | 1999 | Non-event | Public-organization amendment changed political-party membership, registration, internal governance and public activity | S1, S27 |
| RC-LVA-13 | 2000 | Non-event | National Security Act allocated crisis and national-security authority; CEC amendment revised national electoral administration | S1, S28 |
| RC-LVA-14 | 2001 | Non-event | Individual constitutional complaint created a new direct route to constitutional review, effective 1 July 2001 | S1, S29 |
| RC-LVA-15 | 2002 | CCP amendment excluded; statutes accepted | State Audit Office replacement created independent supreme audit and reporting; election-law and party-finance amendments changed candidacy, donations, declarations and enforcement | S1, S2, S30 |
| RC-LVA-16 | 2003 | Amendment plus statute | Article 68 required referendum on EU membership and changed qualified treaty ratification; Article 79 set referendum thresholds; emergency-procedure amendment | S1, S2, S31 |
| RC-LVA-17 | 2004 | Amendment plus statutes | Articles 69–72 changed presidential promulgation, reasoned reconsideration and referendum-suspension procedure; separate party-finance and electoral-administration rules | S1, S2, S32 |
| RC-LVA-18 | 2005 | CCP marriage amendment excluded; statute accepted | Party-finance amendment created general recovery/enforcement rules for excess campaign spending and declarations; marriage-only Article 110 is not the basis | S1, S2, S33 |
| RC-LVA-19 | 2006 | Non-event | Political Parties Law replaced party registration, membership, internal democracy, suspension and dissolution; Ombudsman Law created an independent national check; election/candidate-review and finance-enforcement amendments | S1, S34 |
| RC-LVA-20 | 2007 | Amendment | Repealed Article 81 Cabinet regulations with force of law and changed presidential oath; the small electoral text correction is not the basis | S1, S2, S35 |
| RC-LVA-21 | 2008 | Non-event | Party-finance amendments changed donation, declaration, spending and recovery rules; CEC became a permanent national institution; judicial-ethics self-governance rules | S1, S36 |
| RC-LVA-22 | 2009 | Amendment plus statutes | Articles 14 and 49 introduced voter-initiated recall of the Saeima and successor elections, effective with the Tenth Saeima in 2010; separate voting/candidacy and audit amendments | S1, S2, S37 |
| RC-LVA-23 | 2010 | Non-event | Judicial Council created durable judicial self-governance and appointment/administration powers; party-finance amendment created recurring subsidies for permanent party organizations, payable from 2012 | S1, S38 |
| RC-LVA-24 | 2011 | Non-event | New general early-election campaign-finance spending formula and reporting rules | S1, S39 |
| RC-LVA-25 | 2012 | Non-event | Referendum amendment recast initiative/signature procedure and administration; party-finance amendment changed donor verification, permanent-party support and reorganization continuity | S1, S40 |
| RC-LVA-26 | 2013 | CCP judge-ballot amendment excluded; statutes accepted | Emergency law allocated Cabinet exceptional powers, Saeima review, exceptional administration and rights restrictions; party-law amendment changed registration/internal governance and termination | S1, S2, S41 |
| RC-LVA-27 | 2014 | CCP preamble excluded; statutes accepted | Saeima election amendment revised candidacy and introduced general early voting and overseas/military access; party-law amendment changed termination/registration; emergency-compensation provisions | S1, S2, S42 |
| RC-LVA-28 | 2016 | Amendment plus statute | Article 30 removed administrative-penalty immunity from MPs; separate party/list amendment required parties and alliances to satisfy a 500-member/one-year rule for list submission | S1, S2, S43 |
| RC-LVA-29 | 2017 | Non-event | Party-registration, termination and reorganization rules changed national competition; finance amendment changed donor limits, suspension and reporting | S1, S44 |
| RC-LVA-30 | 2018 | Amendment plus statutes | Article 36 replaced secret with open presidential voting in the Saeima; Judicial Power amendments transferred court-chair and judicial-administration appointment powers to the Judicial Council | S1, S2, S45 |
| RC-LVA-31 | 2019 | Non-event | Party-finance amendment recast recurring support eligibility, amounts, uses and audit; State Audit Office amendment added damage-recovery and new reporting/checking authority | S1, S46 |

All other years are `regime_change = 0`, including **2015**, whose screened activity did
not establish a new qualifying general national political rule.

## 4. Complete CCP-event disposition

| CCP year/event ID | Disposition and official legal reason |
|---|---|
| 1991 / 2483, reinstated | **Accepted — RC-LVA-04:** 21 August Constitutional Law established independent statehood, identified the 1922 Satversme as the status rule, ended the transition and assigned authority to the Supreme Council (S8, S9) |
| 1994 / 1140, amendment | **Accepted — RC-LVA-07:** Article 8 reduced voting age to 18 (S16) |
| 1996 / 1141, amendment | **Accepted — RC-LVA-09:** Article 85 created the Constitutional Court with binding review/annulment and Saeima appointment (S23) |
| 1997 / 1143, amendment | **Accepted — RC-LVA-10:** national executive/legislative terms, consecutive presidential limit, decree and judicial rules (S25) |
| 1998 / 597, amendment | **Accepted — RC-LVA-11:** referendum entrenchment, direct political participation/association and judicial changes (S26) |
| 2002 / 598, amendment | **Excluded as constitutional content:** Articles 18, 21 and 104 concern oath/working/response language; Article 101 concerns local suffrage. No substantive new national access or check. Annual positive independently through State Audit, electoral and party-finance statutes (S30; official excluded act: https://likumi.lv/ta/id/62020-grozijumi-latvijas-republikas-satversme) |
| 2003 / 1144, amendment | **Accepted — RC-LVA-16:** EU referendum, treaty supermajority and referendum-threshold rules (S31) |
| 2004 / 2484, amendment | **Accepted — RC-LVA-17:** presidential reconsideration, promulgation and referendum-suspension rules. EU-citizen local suffrage and extradition provisions are not the qualifying national component (S32) |
| 2005 / 2485, amendment | **Excluded:** Article 110 defines marriage only; it is social/family policy. Annual positive independently through the party-finance recovery/enforcement amendment (S33) |
| 2007 / 3471, amendment | **Accepted — RC-LVA-20:** Article 81 Cabinet decree regulations abolished; oath change is incidental (S35) |
| 2009 / 4150, amendment | **Accepted — RC-LVA-22:** voter-initiated Saeima recall and election succession; formal year 2009, operative with Tenth Saeima in 2010 (S37) |
| 2013 / 4151, amendment | **Excluded:** only removed secret ballot for constitutional-judge confirmation, leaving jurisdiction, standing, composition and tenure unchanged. Annual positive independently through the emergency statute and party-law amendments (S41) |
| 2014 / 4298, amendment | **Excluded:** preamble declares history, identity and values but creates no new national political access, officer selection, emergency or checking rule (S42) |
| 2016 / 10077, amendment | **Accepted — RC-LVA-28:** Article 30 narrowed parliamentary immunity to criminal-prosecution consent, removing the separate administrative-penalty shield (S43) |
| 2018 / 10231, amendment | **Accepted — RC-LVA-30:** Article 36 changed national presidential selection from secret to open ballot (S45) |

Thus **11 CCP events are accepted and four are excluded**, with all 15 dispositions
explicitly accounted for. The 1991 restoration is not date-corrected to 1993: the 1991
Constitutional Law and the 1993 full restoration are separate qualifying acts in RC-LVA-04
and RC-LVA-06.

## 5. Pre-1991 and non-CCP candidates/rejections

| Candidate/window | Determination |
|---|---|
| 1922 Satversme and 1930s authoritarian displacement | Baseline, not redated into 1945. The 1922 order also supplies the restored/revised framework after 1990 (S3) |
| 1940 Latvian SSR Constitution and Soviet annexation | Operative occupation-era baseline, not an in-window event. The 1990 declaration documents its unlawfulness and Republic continuity (S4, S6) |
| 1945–1977 periodic Latvian SSR elections and administrative adjustments | No verified new general national political rule beyond the 1940 order. They are implementation under existing Soviet institutions, not annual RegimeChange events |
| All-Union 1977 constitution and 1988–1990 all-Union institutional reforms | Not mechanically assigned to LVA. National relevance is established through the separate 1978 republic constitution and the 1989–1991 republic acts (S4–S8) |
| 1988 Latvian language/status legislation | Language and cultural policy without direct national voting, candidacy, officer or checking change; no qualifying event |
| 1990 Law on the Status of a People's Deputy | General mandate/immunity rules support RC-LVA-03 but are not used as an additional ID (official act: https://likumi.lv/ta/id/75713-par-latvijas-republikas-tautas-deputata-statusu) |
| 1991 Communist Party/associated organizational bans | Corroborate the party-state transformation; annual ID rests on the Constitutional Law and citizenship restoration (S8, S9, S49) |
| 1992–1993 full-restoration implementation and Fifth Saeima convocation | Not split into additional IDs: 1992 electoral/emergency acts are RC-LVA-05, and full restoration/Cabinet/public-organization/judicial acts are RC-LVA-06 (S10–S15) |
| 1994–1996 routine judicial/prosecutorial administration | Ordinary organization/procedure, not automatically a national political check. Article 85 and the Human Rights Office supply the qualifying content (S23, S24) |
| 1995–2019 campaign-finance regulation without permanent ordinary-party subsidies | Formal RegimeChange where it changes general competition/enforcement, but not structural dimension (c). The 2010 ordinary-activity subsidy is the first demonstrated permanent integration (S22, S38, S50) |
| 2001–2003 administrative-procedure and routine court reforms | Ordinary judicial procedure, not a new constitutional check. Individual complaint is accepted separately (S29) |
| 2002 constitutional oath/language amendment | Excluded for lack of substantive national political content, as explained above (S30) |
| 2004 European Parliament and local-election provisions | Supranational/local offices, not national political access. The constitutional and party-finance acts qualify separately (S32) |
| 2005 marriage amendment | Family/social policy only (S33) |
| 2006 party membership/registration restrictions | Formal event, but no demonstrated effective exclusion of an opposition organization sufficient for structural dimension (b) (S34) |
| 2007 small electoral corrections | Technical changes, excluded as an independent basis; CCP decree repeal qualifies (S35) |
| 2008 September finance wording correction | Technical wording only; July finance and CEC acts supply the qualifying content (S36) |
| 2010 Saeima electronic-submission amendment | Administrative filing technique, not a substantive selection rule (official act: https://likumi.lv/ta/id/208270-grozijumi-saeimas-velesanu-likuma) |
| 2011 special polling-time and early-election administration | Election-specific administration, not a new general access rule. The early-election finance formula is accepted separately (S39) |
| 2013 Saeima deposit-currency amendment | Amount/currency revision, not a new selection or access mechanism (official act: https://likumi.lv/ta/id/260402-grozijumi-saeimas-velesanu-likuma) |
| 2013 constitutional-judge secret-to-open ballot | Excluded as ballot form only, with jurisdiction and tenure unchanged (S41) |
| 2014 constitutional preamble | General principles and identity, not a direct national rule (S42) |
| 2015 routine amendments | No qualifying new general national political rule established; zero year |
| Annual budgets, elections, government formation, presidential succession and alternation | Implementation under existing rules, not new formal events. Used only as operative corroboration where expressly identified |

## 6. Accepted StructuralChange episodes

Each accepted episode uses two **different** dimensions with independent legal anchors
and operative evidence. Later elections and payment/institutional records corroborate
implementation; they do not substitute for a legal dimension or move an earlier threshold.

### PS-LVA-01 — process [1989,1991], effective pair 1990–1990, principal year 1990

**Direction:** party-state separation and independent, competitive representation.
**Confidence:** high.

- **(c) End of ruling-party monopoly — legal anchor:** January 1990 Articles 6, 7 and
  49 replaced the Communist Party's exclusive leading role with a rule for the Communist
  Party **and other parties**, recognized participation in political decision-making and
  guaranteed free party activity (S7).
- **Effective date and operative evidence:** **January 1990**, when independent parties
  could organize and participate under the new rule. The subsequent pro-independence
  electoral coalition and the May declaration document the operative political change
  (S6, S49). This is an organizational/party-state change, not a later election-result
  inference.
- **(b) Opposition participation and independent representation — legal anchors:** the
  1989 constitutional/electoral reforms permitted unrestricted nomination, multi-candidate
  ballots and direct secret selection (S5). January 1990 party rules supplied the
  associational basis for competing organizations (S7).
- **Effective date and operative evidence:** **18 March 1990**, when those rules were
  administered in the Supreme Council election. The Constitutional Court records that it
  was partially free and returned a pro-independence majority; the May declaration itself
  records that voters selected deputies committed to restoration (S6, S49). The dimension
  rests on actual opposition admission and candidate choice, not seat shares.
- **Threshold:** distinct party-state and representation changes were effective in 1990,
  so `1990 - 1990 = 0`. The 1991 full restoration is consolidation of the same transition,
  not a later persistence-based threshold or second episode.

### PS-LVA-02 — process [1992,1993], effective pair 1993–1993, principal year 1993

**Direction:** mixed—new list exclusion alongside restored institutional checks and
competitive party representation. **Confidence:** medium-high.

- **(b) List exclusion and candidate independence — legal anchor:** the 1992 Fifth Saeima
  law required four percent nationwide for list participation in mandate allocation and
  allowed voters to support or strike out candidates (S10, Article 51 and candidate-preference rules).
- **Effective date and operative evidence:** **5–6 June 1993**, when the four-percent rule
  and preference mechanism operated. Eight groups crossed the threshold; fifteen did not,
  including the Latvian Popular Front. CVK and IPU document administration of the rule and
  actual list exclusion (S47). This is a direct access rule, not proportional-seat arithmetic.
- **(a) Restored separation/checking — legal anchors:** full Satversme restored the Saeima,
  President, Cabinet, legislative reconsideration/referendum, judicial and State Audit
  allocation (S3, S14). The Cabinet Act implemented confidence and executive responsibility
  (S15), and the Judicial Power Act established independent judicial organization (S13).
- **Effective date and operative evidence:** **6 July 1993**, when the Fifth Saeima convened,
  declared the full Satversme operative and ended the Supreme Council's powers (S14). The
  President and Cabinet then operated under the restored order; the independent court
  framework operated from 1 January 1993 (S13, S15, S47).
- **Threshold:** the two new dimensions were effective in 1993, `1993 - 1993 = 0`. The 1991
  independence and the 1992 electoral act are retained as process history, not reused as
  persistence to manufacture a second threshold. The later five-percent reform is same-(b)
  strengthening, not a new episode.

### PS-LVA-03 — process [1996,1999], effective pair 1997–1999, principal year 1999

**Direction:** stronger constitutional adjudication and control of executive continuity.
**Confidence:** high.

- **(a) Constitutional adjudication operating — legal anchors:** Article 85 created the
  Constitutional Court with power to invalidate laws and other acts; the Constitutional
  Court Law supplied seven judges, nomination, independence, standing and procedure (S23).
- **Effective date and operative evidence:** **1997**, when the Court heard its first case
  on **28 April 1997** and exercised the new review authority (S48). Judges had been
  confirmed and sworn in 1996, but operative credit begins with the Court's actual work.
- **(d) Consecutive presidential term limit — legal anchor:** amended Articles 35 and 39
  set a four-year presidential term and a maximum of eight consecutive years (S25).
- **Effective date and operative evidence:** **1999**, because transitional provision 2
  expressly applies the presidential selection and term-limit clauses **from the next
  presidential election**, not immediately in 1997 (S25). The rule then constrained the
  selection process and incumbent legal capacity. This is a new self-executing limit, not
  an ordinary presidential succession.
- **Threshold:** `1999 - 1997 = 2`, satisfying the three-year rule. Principal panel year is
  **1999**, not 1997. No alternative endpoint is needed because the transitional text fixes
  the operative date.

### PS-LVA-04 — process [2009,2012], effective pair 2010–2010, principal year 2010

**Direction:** judicial self-governance and popular control of the legislature, with mixed
permanent multiparty public-finance integration. **Confidence:** high.

- **(a) Judicial self-governance — legal anchor:** 3 June 2010 Judicial Power amendment
  created the Judicial Council with elected judicial representation, policy/strategy,
  budget, court-location and appointment/administration functions (S38).
- **Effective date and operative evidence:** **1 August 2010**, when the Council was
  established. Its first meeting on **4 October 2010** adopted the Council's rules and
  addressed court business, and Decision No. 1 records the election of its deputy chair
  (S38). This was new durable self-governance, not routine court organization.
- **(d) Voter-initiated Saeima recall — legal anchor:** 2009 Articles 14 and 49 gave at
  least one-tenth of voters the right to initiate a recall referendum and supplied the
  successor-election rule (S37).
- **Effective date and operative evidence:** **2 November 2010**, when the Tenth Saeima
  convened and the amendment became effective (S37). As with a self-executing term limit,
  the new legal capacity did not require an actual recall petition. The mechanism changed
  voters' control over legislative continuity.
- **Additional (c) permanent party financing:** the 2010 amendment created four-year,
  rule-based subsidies for continuing parties, covering rent, communications, salaries,
  audit, research and public activity (S38). Payments began in **January 2012**, with KNAB
  recording actual transfers into separate party accounts (S50). Beneficiaries were
  permanent organizations engaged in ordinary activity, not merely candidates. Direction
  is mixed: reduced private-donor dependence alongside durable multiparty integration.
- **Threshold:** (a) and (d) were both effective in 2010, `2010 - 2010 = 0`; therefore the
  principal year is **2010**. The 2012 financing change is an additional dimension within
  the process, not a second rolling episode. Pairing 2010 (a) with 2012 (c) cannot move the
  threshold later because the (d) threshold had already been reached.

## 7. Rejected structural windows

| Window | Determination |
|---|---|
| 1945–1977 | The 1940 order is a baseline. Periodic Soviet institutional operation and administrative changes do not demonstrate two new effective dimensions |
| 1978–1989 before pluralization | The 1978 replacement constitutionalized existing party-state arrangements. The Supreme Soviet, courts and executive changed formally, but no independent representation or second effective dimension was demonstrated (S4) |
| 1990–1992 restoration | Accepted only as PS-LVA-01. Full independence in 1991 and full Satversme restoration in 1993 consolidate the transition; they do not create repeated annual structural events. PS-LVA-02 rests on a distinct new electoral exclusion and restored operative checks |
| 1994–1997 | Voting-age expansion is formal access, not automatically independent representation. Constitutional adjudication supplies (a); the next-election presidential limit supplies (d) in 1999 and is accepted in PS-LVA-03 |
| 1995 threshold reform | Raising the list threshold to five percent is same-dimension (b) strengthening. Seat shares alone supply nothing further (S21) |
| 1998–2000 | Political participation and referendum changes are formal access/checking. No new effective party-state or control-of-rulers dimension was established |
| 2001–2003 | Individual constitutional complaint and supreme audit are both dimension (a); EU/treaty referendum is not dimension (b) or (d). No different second dimension (S29–S32) |
| 2004–2005 | Presidential reconsideration is same-(a); campaign declarations/recovery are not permanent-party organizational integration and cannot supply (c) |
| 2006–2007 | Ombudsman supplies (a). Higher party membership/registration requirements did not demonstrate actual opposition exclusion sufficient for (b). Ombudsman operation and routine party continuation cannot create the second dimension (S34) |
| 2007–2009 | Repeal of Cabinet decree authority is same-(a). Its 2007 effective date is more than two years from the 2010 recall and cannot be paired with it (S35, S37) |
| 2010–2012 party-finance alternative | Permanent financing satisfies (c) in 2012, but the (a)+(d) threshold had already occurred in 2010. The Council cannot be reused as a new 2012 threshold, and continuing finance cannot create rolling episodes (S38, S50) |
| 2013–2014 | Emergency authority and ballot/procedure changes remain (a) or formal access. No new independent representation or control-of-rulers dimension was demonstrated (S41, S42) |
| 2015 | No new effective pair established |
| 2016–2019 | Immunity and open-ballot changes alter accountability/selection but not term limits or a new dimension (d). Judicial governance remains (a), while continuing subsidies are persistence of the 2012 (c) change, not a new episode (S43–S46) |
| All party-finance years before 2010 | Candidate/campaign declarations, reimbursement, spending caps and enforcement do not satisfy durable permanent-party organizational integration and actual operation |
| All later elections and alternation | Corroboration only; they do not create a new dimension or move a threshold |

## 8. Annual-file construction and interpretation

The LVA rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows, 1945–2019, with schema
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.

- Formal positives carry sequential IDs **RC-LVA-01 … RC-LVA-31**; formal zeros have empty
  `regime_event_id`.
- Structural IDs appear only in principal years: **PS-LVA-01 in 1990**, **PS-LVA-02 in
  1993**, **PS-LVA-03 in 1999**, and **PS-LVA-04 in 2010**. All other structural cells
  and IDs are zero/empty.
- Formal dating follows promulgation or formal entry into force. The 1992 acts published
  and effective in 1993 are assigned to 1993, while the 2009 recall amendment is assigned
  to 2009 and separately implemented in 2010. The 1997 presidential term-limit rule is
  formally coded in 1997 but structurally effective in 1999 under its transition clause.
- A formal one records a new national political rule; a structural one records the second
  effective dimension of the specified episode. Neither is a democracy score, and
  persistence is not coded annually.

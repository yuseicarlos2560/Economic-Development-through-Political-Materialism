# Azerbaijan Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. The coding applies
`docs/Coding_Protocol.md` §§3–4.1 and `docs/STEP4_CODING_WORKFLOW.md` §§1–15 and
§17. CCP supplied candidates only. Official legal text determined formal content,
and institutional operation determined effectiveness. No economic outcome, V-Dem,
Polity, or CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **30 country-years**: 1959–1960, 1978, 1989–1995,
  1997–2009, 2011–2012, and 2014–2018.
- `StructuralChange = 1` in **1990, 1991, 2004, and 2016 only**, for
  **PS-AZE-01 [1990,1990]**, **PS-AZE-02 [1991,1991]**,
  **PS-AZE-03 [2002,2004]**, and **PS-AZE-04 [2016,2016]**.
- CCP explicitly covers 1991–2019 and records five events: 1991 and 1995 new
  constitutions and the 2002, 2009 and 2016 amendments. All five qualify on the
  official legal text. Pre-1991 blank rows are missing CCP coverage, not non-events.
- Review-sensitive judgments are the separation of the 1990 and 1991 transitions,
  the 2004 structural endpoint based on actual constitutional complaints, the
  rejection of 2009 as a one-dimension episode, and the 2016 effective-date choice.

## Source register

S1 and S2 are candidate sources. Their original raw paths, rather than the temporary
country extracts, are recorded here.

- **S1 — Comparative Constitutions Project, Chronology v6:** raw file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  Coverage begins in 1991. The five chronology events are evntid 65, 66, 67, 3752
  and 10043.
- **S2 — Comparative Constitutions Project, Content v3:** raw file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with
  `pandas.read_stata(..., convert_categoricals=False)`; [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  The content extract has all five events. The 1991, 1995, 2002 and 2009 rows have
  `coding_available=1`, `coding_imputed=0`; the 2016 row has
  `coding_available=0`, `coding_imputed=1`, imputed from 2009. That imputation is
  not used as legal evidence.
- **S3 — 1937 and 1978 Azerbaijan SSR constitutional baselines:** Presidential
  Library, [1937 Constitution record](https://www.prlib.ru/item/1416674) and
  [1978 Constitution record](https://www.prlib.ru/item/1416101); President of
  Azerbaijan, [official constitutional chronology](https://president.az/az/pages/view/azerbaijan/holidays);
  e-qanun, [1937 text](https://e-qanun.az/framework/57042) and
  [1978 text with historical amendments](https://e-qanun.az/framework/56959).
  The 1937 Constitution was adopted on 14 March 1937 and the replacement on
  21 April 1978.
- **S4 — Soviet-era national removal and judicial statutes:** National Electronic
  Library, [26 November 1959 law on recall of an Azerbaijan SSR Supreme Soviet
  deputy](https://rusneb.ru/catalog/000202_000006_1709803%7C069BB89F-F67E-488E-888A-77E95A6D4E40_240082/);
  Nakhchivan Supreme Court, [historical bulletin identifying the 8 December 1960
  judicial-organization law](https://nsupremecourt.gov.az/storage/publications/June2022/C43zibfsZkSudLhGDQMZ.pdf);
  Judicial-Legal Council, [official judicial history](https://jlc.gov.az/az/mehkeme-sistemi/tarixi).
- **S5 — Sovereignty and late-Soviet institutional transition:** Presidential
  Library, [Constitutional Law 1628-XI of 23 September 1989 on sovereignty](https://www.prlib.ru/item/1416930);
  President's Library, [independence chronology](https://republic.preslib.az/en_f1.html);
  Milli Majlis, [Supreme Council institutional history](https://www.meclis.gov.az/cat-az.php?cat=92&lang=en).
  The 1990 legal content is in S3's historical constitutional text.
- **S6 — 1990 judicial and electoral operation:** Judicial-Legal Council history in
  S4 identifies the 26 June 1990 judicial-organization law; the President's Library
  chronology in S5 records the September–October 1990 elections. The official
  parliamentary journal's historical review is
  [Parlament 90](https://jurnal.meclis.gov.az/pdf/2008-parlament90-en.pdf).
- **S7 — 1991 constitutional, presidential, parliamentary and party instruments:**
  e-qanun, [Law 85-XII of 5 March on state governance](https://e-qanun.az/framework/6437),
  [Law 143-XII of 26 June on presidential elections](https://e-qanun.az/framework/6608),
  [Constitutional Act 222-XII of 18 October on state independence](https://e-qanun.az/framework/6693),
  and [Decree 322 of 27 August on Communist Party property](https://e-qanun.az/framework/6624);
  President's Library, [National Council resolution 231-XII of 30 October, as amended
  in 1992](https://republic.preslib.az/az_d4-20.html). The independence declaration
  of 30 August and referendum of 29 December are recorded in S5.
- **S8 — 1991 Communist Party dissolution:** Heydar Aliyev Heritage Research Center,
  [institutional account recording dissolution at the party's extraordinary congress
  on 14 September 1991](https://lib.aliyevheritage.org/en/4211308.html); the actual
  transfer of party buildings is independently documented by Decree 322 in S7.
- **S9 — 1992 party, parliamentary and emergency rules:** e-qanun,
  [Law 147 of 3 June on Political Parties, consolidated historical text](https://e-qanun.az/framework/7090),
  [Law 361-XII of 19 May transferring Supreme Council authority to the Milli
  Majlis](https://e-qanun.az/framework/7138), and
  [Law 70 of 4 February on State of Emergency](https://e-qanun.az/framework/7003).
  The same S3 text records the 1992 presidential and executive amendments.
- **S10 — 1993 constitutional revisions:** S3's historical text identifies Laws
  447, 520, 674, 723 and 742, including national presidential eligibility,
  executive, procuracy, appointment and party-related revisions. Individual 1993
  successions and confidence votes are not used as events.
- **S11 — 1994 martial law:** e-qanun, [Law 779 of 6 January 1994 on Martial Law,
  historical text](https://e-qanun.az/framework/8984). It supplies declaration,
  parliamentary confirmation, tenure, elections and emergency-authority rules.
- **S12 — 1995 Constitution and elections:** President of Azerbaijan,
  [official Constitution with adoption on 12 November and entry into force on
  27 November 1995](https://president.az/en/pages/view/azerbaijan/constitution);
  e-qanun, [same official text and transitional provisions](https://e-qanun.az/framework/897).
  The August 1995 parliamentary-election statute is identified in the transitional
  provisions and in the [official legal record](https://e-qanun.az/framework/9391).
- **S13 — 1997 judicial and constitutional adjudication:** e-qanun,
  [Law 310-IQ of 10 June on Courts and Judges](https://e-qanun.az/framework/3933) and
  [Law 384-IQ of 21 October on the Constitutional Court](https://e-qanun.az/framework/4928);
  Constitutional Court, [institutional history and jurisdiction](https://constcourt.gov.az/az/about).
  The Court began work on 14 July 1998.
- **S14 — 1998 electoral administration and access:** e-qanun,
  [Law 496-IQ of 15 May on the Central Election Commission](https://e-qanun.az/framework/3677),
  [Law 509-IQD of 23 June implementing referendum and presidential-election rules](https://e-qanun.az/framework/3095),
  and [Law 520-IQD of 10 July amending presidential elections](https://e-qanun.az/framework/3098);
  Central Election Commission, [institutional legal history](https://www.msk.gov.az/en/post/view/428).
- **S15 — 1999 Procuracy:** e-qanun, [Law 767-IQ of 7 December 1999](https://e-qanun.az/framework/5229).
  It supplies the unified procuracy's organization, appointment, supervision,
  parliamentary information and checking authority.
- **S16 — 2000 national electoral rules:** e-qanun, [Law 900-IQ of 5 July on Milli
  Majlis elections](https://e-qanun.az/framework/9474) and
  [2000 Central Election Commission amendments](https://e-qanun.az/framework/755).
  The mixed 100 single-member/25 national-list system is a legal rule, while the
  resulting seat shares are not coding evidence.
- **S17 — 2001 Ombudsman:** e-qanun, [Constitutional Law 246-IIKQ of 28 December
  2001](https://e-qanun.az/framework/1407); Ombudsman,
  [official institutional history](https://ombudsman.az/az/pages/1). The 2011
  amendment adding the national preventive mechanism is identified in the
  consolidated act.
- **S18 — 2002 constitutional amendment:** e-qanun, [Referendum Act of 24 August
  2002](https://e-qanun.az/framework/47432); Constitutional Court,
  [21 June 2002 decision containing the complete proposed legal changes](https://constcourt.gov.az/az/decision/525).
  Article 83 removed proportional selection; Article 130(V)–(VII) added individual,
  judicial and Ombudsman access to constitutional adjudication; other provisions
  changed presidential selection, succession, legislative and judicial authority.
- **S19 — 2003 unified elections and constitutional adjudication:** e-qanun,
  [Election Code adopted by Law 461-IIQ of 27 May 2003](https://e-qanun.az/framework/46953),
  [entry-into-force act](https://e-qanun.az/framework/1736), and
  [Constitutional Court Law 561-IIQ of 23 December 2003](https://e-qanun.az/framework/5404);
  OSCE/ODIHR, [2003 presidential-election report recording the new Code and
  institutions in operation](https://cdn.osce.org/sites/default/files/f/documents/8/d/13467.pdf).
- **S20 — 2004 judicial self-government and operative constitutional complaints:**
  e-qanun, [Judicial-Legal Council Law 818-IIQ of 28 December 2004](https://e-qanun.az/framework/7303);
  Judicial-Legal Council history in S4 records operation from February 2005;
  ECtHR, [*Ramazanova and Others v. Azerbaijan*, recording Constitutional Court
  admission on 23 February and decision on 11 May 2004](https://hudoc.echr.coe.int/fre?i=001-79301);
  Constitutional Court, [2004 decision record](https://constcourt.gov.az/en/decision/94).
- **S21 — 2005–2008 electoral and party changes:** S9's consolidated party statute
  and S19's consolidated Election Code preserve the amendment history; e-qanun,
  [2005 electoral amendments, Law 957-IIQD](https://e-qanun.az/framework/10426) and
  [2008 electoral amendments, Law 611-IIIQD](https://e-qanun.az/framework/14930);
  OSCE/ODIHR, [2008 final report](https://www.osce.org/odihr/elections/azerbaijan/35625),
  records the removal of candidate state financing and implementation of the 2008
  rules. Candidate/campaign finance is used only for formal coding, not structural
  party–state integration.
- **S22 — 2009 constitutional amendment:** e-qanun, [Referendum Act of 18 March
  2009](https://e-qanun.az/framework/47433) and
  [CEC final-results record](https://e-qanun.az/framework/16448); Venice Commission,
  [Opinion CDL-AD(2009)010](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2009)010-e).
  The replacement of Article 101(V) removed the two-consecutive-term limit. The act
  also changed wartime tenure, citizen legislative initiative, treaty consent and
  parliamentary-publicity rules.
- **S23 — 2012 permanent-party state finance:** e-qanun, [Law 346-IVQD of 20 April
  2012 in S9's historical text](https://e-qanun.az/framework/7090); President of
  Azerbaijan, [implementation record](https://president.az/az/articles/view/13324);
  Central Election Commission, [party financial-reporting record showing budget
  receipts](https://msk.gov.az/uploads/partiyalar/2016/Partiya_pdf/4/2.pdf);
  Trend, [contemporaneous report that financing began in 2012 and continued in
  2013](https://az.trend.az/azerbaijan/politics/2117486.html). The new Article 17-1
  provides annual budget allocations and quarterly transfers to continuing parties,
  including eligible non-parliamentary parties.
- **S24 — 2013–2015 electoral and party amendments:** S19 and S9's consolidated
  histories identify Laws 632-IVQD, 1050-IVQD, 1229-IVQD and 1243-IVQD. Milli
  Majlis, [2012 party-finance legislative account](https://meclis.gov.az/news.php?id=266&lang=az),
  supplies institutional context. The 2014 changes moved recurring party financial
  reporting and documentation to the CEC and added audit/liability rules; the 2015
  party amendment changed suspension/termination rules. The 2013 and 2015 electoral
  changes concern timing, terminology and procedure.
- **S25 — 2016 constitutional amendment and operation:** e-qanun, [Referendum Act
  of 26 September 2016](https://e-qanun.az/framework/47434) and
  [CEC Decision 20/83 of 11 October 2016](https://e-qanun.az/framework/33891);
  Venice Commission, [Opinion CDL-AD(2016)029](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2016)029-e);
  President of Azerbaijan, [21 February 2017 First Vice-President appointment](https://president.az/az/articles/view/22850).
  New Articles 98-1, 101, 103-1 and 105 supply the institutional and tenure changes.
- **S26 — 2017–2018 emergency and party rules:** e-qanun, [replacement Martial Law
  Law 530-VQ of 14 February 2017](https://e-qanun.az/framework/35170) and S9's
  consolidated party history, including Laws 553-VQD, 1099-VQD, 1184-VQD and
  1213-VQD. The 2018 amendments changed party prohibition and suspension rules;
  agency-name changes alone are not relied on.
- **S27 — Non-qualifying late electoral and judicial changes:** S19's amendment
  history and S4's institutional history were used to screen 2010, 2013, 2015,
  2017–2019 electoral, judicial-organization and procedural acts. They distinguish
  substantive access/authority changes from renaming, dates, precinct maintenance,
  pensions, routine court organization and implementation of earlier statutes.

## 1. Continuity and national-scope convention

AZE is one continuous panel country covering the Azerbaijan SSR's operative legal
order, sovereignty from 1989, independence in 1991, the 1995 Constitution and later
constitutional orders. The 1937 Constitution supplies the pre-period baseline: the
Supreme Soviet, Presidium, Council of Ministers, courts, franchise and candidacy.
It is not redated into 1945. The 1978 Constitution replaces that baseline within the
same series. The 1991 independence instruments and 1995 replacement likewise do not
create new panel countries (S3–S7, S12).

USSR-to-Azerbaijan succession is separate from USSR/RUS coding. All-Union acts were
screened for nationally operative republican content, but central USSR institutional
reorganizations are not imported merely because Azerbaijani deputies participated.
The 1936 and 1977 all-Union constitutions are context for the 1937 and 1978
republican replacements. The 1988–1990 all-Union reforms do not substitute for the
Azerbaijan SSR's own 1989 sovereignty act, 1990 constitutional/presidential/party
amendments and judicial statute, or the 1991 national instruments. In particular,
the all-Union Article 6 reform is not treated as proof of Azerbaijan's party-state
change: the separate 18 May 1990 republican amendment supplies that evidence.
The 1991 declaration and Constitutional Act make Azerbaijan's own legal order
controlling; thereafter the panel follows Azerbaijan, not USSR/RUS.

National-scope application follows the substantive test, not the form or label of an
act. National party registration, membership, competition and finance, national
selection and tenure, executive-legislative authority, emergency powers,
constitutional adjudication, procuracy, Ombudsman and judicial self-government can
qualify. Local autonomy, territorial changes, rights or policy without a national
access/checking component, routine procedure, technical electoral administration,
individual succession, failed proposals and ordinary court organization are excluded.
Formal promulgation or entry into force controls RegimeChange; effective operation
controls StructuralChange.

## 2. Accepted formal-event ledger

“Non-event” below means CCP records no constitutional event in a covered year.
“No CCP coverage” is used before 1991. Multiple qualifying acts collapse into one
annual ID.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-AZE-01 | 1959 | No CCP coverage | Law of 26 November supplied a general constituency-based procedure for recalling a national Supreme Soviet deputy | S4 |
| RC-AZE-02 | 1960 | No CCP coverage | Law of 8 December supplied general republican judicial organization, selection and authority | S4 |
| RC-AZE-03 | 1978 | No CCP coverage | Replacement Azerbaijan SSR Constitution recast national franchise, candidacy, Supreme Soviet selection/authority, executive composition, judicial selection, procuracy and amendment rules | S3 |
| RC-AZE-04 | 1989 | No CCP coverage | Constitutional Law 1628-XI of 23 September allocated sovereign legislative and institutional authority to the republic and supplied nationally controlling legal-supremacy rules | S5 |
| RC-AZE-05 | 1990 | No CCP coverage | Law 1811-XI of 18 May created the presidency, supplied five-year direct selection and a two-consecutive-term cap, recast executive/legislative authority, and replaced the Communist Party's exclusive leading role with participation by multiple parties and movements; Law 1835-XI of 26 June recast general judicial organization | S3, S5, S6 |
| RC-AZE-06 | 1991 | New, evntid 65 | Law 85-XII recast presidential, cabinet, legislative appointment, decree and emergency authority; Law 143-XII implemented direct presidential selection and tenure; the 30 August declaration and Constitutional Act 222-XII established sovereign national authority and party/pluralism rules; Resolution 231-XII created a standing National Council and allocated transitional parliamentary authority | S1, S2, S7 |
| RC-AZE-07 | 1992 | CCP non-event | Law 70 supplied general emergency declaration, confirmation, administration, party-suspension and checking powers; Law 361-XII transferred Supreme Council authority to the Milli Majlis; Law 147 supplied national party establishment, registration, membership, activity, finance, suspension and dissolution rules; constitutional amendments changed presidential/executive authority | S3, S9 |
| RC-AZE-08 | 1993 | CCP non-event | Constitutional revisions changed presidential eligibility and authority, parliamentary appointment/checking, procuracy and national party/association rules | S3, S10 |
| RC-AZE-09 | 1994 | CCP non-event | Law 779 supplied general martial-law declaration, parliamentary confirmation, emergency administration, election/tenure and party-suspension rules | S11 |
| RC-AZE-10 | 1995 | New, evntid 66 | Replacement Constitution recast national executive and legislative selection, tenure, succession and removal, party competition, emergency/decree powers, judicial authority and constitutional adjudication; the August parliamentary-election law supplied the mixed selection and competition rules | S1, S2, S12 |
| RC-AZE-11 | 1997 | CCP non-event | Law 310-IQ supplied general court organization, judicial selection, tenure, independence and discipline; Law 384-IQ supplied Constitutional Court appointment, tenure, jurisdiction, standing and decision rules | S13 |
| RC-AZE-12 | 1998 | CCP non-event | Law 496-IQ supplied the permanent CEC's composition, appointment and electoral authority; referendum and presidential-election statutes/amendments, including Law 520-IQD, changed national initiative, candidacy, campaign and administration rules | S14 |
| RC-AZE-13 | 1999 | CCP non-event | Law 767-IQ supplied the unified national procuracy's organization, appointment, legal supervision and parliamentary/executive information and checking rules | S15 |
| RC-AZE-14 | 2000 | CCP non-event | Law 900-IQ supplied national parliamentary selection, nomination, mixed territorial/list representation and competition rules; CEC amendments changed general national electoral administration | S16 |
| RC-AZE-15 | 2001 | CCP non-event | Constitutional Law 246-IIKQ created the national Ombudsman with parliamentary election, independence, investigation, reporting and referral powers | S17 |
| RC-AZE-16 | 2002 | Amendment, evntid 67 | The 24 August Referendum Act removed proportional parliamentary selection, changed presidential electoral thresholds and succession, altered legislative and judicial authority, and created individual, judicial and Ombudsman constitutional-complaint/access rules | S1, S2, S18 |
| RC-AZE-17 | 2003 | CCP non-event | The Election Code supplied unified presidential, parliamentary and referendum selection, candidacy, party competition, finance, administration and adjudication; Law 561-IIQ replaced the general Constitutional Court jurisdiction, standing, appointment, tenure and procedure rules | S19 |
| RC-AZE-18 | 2004 | CCP non-event | Law 818-IIQ created the Judicial-Legal Council with general judicial selection, evaluation, promotion, transfer and disciplinary authority; related national electoral and party amendments also changed electoral adjudication and public-official party-membership rules | S20, S21 |
| RC-AZE-19 | 2005 | CCP non-event | Electoral amendments changed candidacy, registration, campaign finance, electoral-commission and adjudication rules; party amendments changed membership and suspension/termination rules | S9, S19, S21 |
| RC-AZE-20 | 2006 | CCP non-event | Party-law amendment added Central Bank board members to the national officeholders prohibited from party membership and required suspension of membership | S9 |
| RC-AZE-21 | 2007 | CCP non-event | Party-law amendment supplied equal conditions and opportunities for men and women in national party membership; related institutional changes were screened separately | S9, S21 |
| RC-AZE-22 | 2008 | CCP non-event | Electoral amendments changed candidate registration, electoral administration/adjudication, campaign access and eliminated the existing candidate state-financing mechanism | S19, S21 |
| RC-AZE-23 | 2009 | Amendment, evntid 3752 | The 18 March Referendum Act removed the presidential two-term limit, supplied wartime extension rules for both national offices, added citizen legislative initiative, altered parliamentary treaty/consent and checking rules, and changed judicial-publication requirements | S1, S2, S22 |
| RC-AZE-24 | 2011 | CCP non-event | Constitutional Law 163-IVKQD added the Ombudsman's national preventive mechanism, including recurring access to places of detention; electoral amendments changed candidate-fund and administration rules | S17, S19 |
| RC-AZE-25 | 2012 | CCP non-event | Law 346-IVQD created annual rule-based state financing of continuing political parties, with eligibility, allocation, quarterly transfer, reporting and audit rules; related organizational and termination provisions changed party operation | S9, S23 |
| RC-AZE-26 | 2014 | CCP non-event | Law 1050-IVQD moved permanent parties' recurring financial reports and supporting documents to the CEC and added financial-control, reporting and liability mechanisms | S9, S24 |
| RC-AZE-27 | 2015 | CCP non-event | Law 1229-IVQD revised national party suspension/termination rules; the separate electoral amendment is technical and is not the basis for this event | S9, S24 |
| RC-AZE-28 | 2016 | Amendment, evntid 10043; content imputed | The 26 September Referendum Act created presidentially appointed vice-presidents and a new succession order, extended the presidential term from five to seven years, authorized early presidential elections and parliamentary dissolution, and changed parliamentary tenure/removal and national candidacy rules | S1, S2, S25 |
| RC-AZE-29 | 2017 | CCP non-event | Law 530-VQ replaced the general martial-law regime, including declaration, parliamentary confirmation, emergency authority, elections and tenure, and restrictions on party activity | S26 |
| RC-AZE-30 | 2018 | CCP non-event | Laws 1099-VQD and 1184-VQD changed national party prohibition, suspension and termination rules; agency-name and routine electoral amendments are not the basis for the event | S9, S26 |

All other years have `regime_change = 0`.

## 3. Complete CCP-event disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1991 new, evntid 65 | **Accepted — RC-AZE-06:** the 1978 order remained partly in force, but the independence Constitutional Act, national presidential/parliamentary statutes and executive/checking revisions directly changed national access and authority. CCP's new-constitution label does not replace analysis of those instruments |
| 1995 new, evntid 66 | **Accepted — RC-AZE-10:** replacement Constitution and implementing national electoral statute |
| 2002 amendment, evntid 67 | **Accepted — RC-AZE-16:** parliamentary selection, presidential selection/succession, institutional authority and constitutional adjudication changed |
| 2009 amendment, evntid 3752 | **Accepted — RC-AZE-23:** abolition of the two-term limit and national tenure, initiative and institutional changes |
| 2016 amendment, evntid 10043, imputed content | **Accepted — RC-AZE-28:** the official Referendum Act establishes vice-presidency, succession, seven-year tenure, early presidential elections, dissolution, candidacy and parliamentary-removal changes independently of CCP's imputed row |

This accounts for all five CCP events. Every covered non-event year was separately
screened for national electoral, party/party-finance, constitutional/judicial,
emergency and parliamentary-checking statutes. The legal text, not CCP's non-event
label, determines the annual result.

## 4. Pre-1991 and other screened candidates rejected

| Act/window | Determination |
|---|---|
| 1937 Azerbaijan SSR Constitution | Pre-period baseline, recorded rather than redated into 1945 (S3) |
| 1945–1958 all-Union and republican administration | Central USSR institutional changes are not copied into AZE. No additional nationally qualifying republican act was established in the legal/institutional sources reviewed; the 1959 national recall statute is coded separately |
| 1971 district-soviet statute and other local-government instruments | Subnational/local organization alone, excluded. The Presidential Library record identifies the 1971 act as concerning district soviets |
| 1977 USSR Constitution and 1988–1990 all-Union reforms | Union-level context, not substitutes for Azerbaijan's own 1978, 1989, 1990 and 1991 instruments. The all-Union Article 6 reform is not treated as republican party-state evidence |
| 1979–1988 territorial, ministry and routine legal changes | Territorial boundaries, ministry organization and routine administration do not directly change national political access or authority. No additional qualifying national act was established |
| 1989 Law 1624-XI and subsequent territorial/name amendments | Territorial and local-government content excluded. The separate 1989 sovereignty act qualifies |
| 1990 Law 1814-XI and 1991 renaming/territorial provisions | Renaming and territorial content do not qualify independently. Other national components of the same annual legal package are assessed separately |
| 1991 Communist Party self-dissolution and property transfer by themselves | An organizational party-state event, used as operative evidence for PS-AZE-02. It is not relabelled a new general statute; RC-AZE-06 rests on the constitutional and statutory instruments |
| 1992 arbitral-court legislation | Conversion of economic arbitration into courts concerns ordinary adjudication and organization without a demonstrated new national political check |
| 1992–1993 individual resignations, confidence votes, transfers of presidential power and elections | Individual succession and operation under existing rules, not additional general rules. The 1993 constitutional amendments are coded on their own content |
| 1995 addition of 25 national-list seats | Formal electoral change collapses into RC-AZE-10, but seat arithmetic alone is not structural dimension (b). The two-term limit already existed in 1990 and is not newly introduced in 1995 |
| 1996 Law 188-IQD and parliamentary rules | The party-law edit principally renamed the registration heading; routine parliamentary administration and technical changes are excluded |
| 1997 Constitutional Court's later commencement | Formal statute remains 1997. The Court's 14 July 1998 commencement is operative evidence, not a second formal act |
| 1999–2000 individual elections and party seat shares | Operation under existing rules and arithmetic outcomes, not separate events |
| 2000 Nakhchivan constitutional instruments | Subnational constitutional change alone is excluded from the national variables |
| 2002 annual Ombudsman implementation and budgets | Implementation of the 2001 institution, not a new general annual rule |
| 2003–2005 individual court decisions and appointments | Operate existing authority; used, where relevant, as operative evidence only |
| 2006 regional appellate-court implementation and routine judicial changes | Routine court organization and delayed implementation do not establish a new national checking rule. The separate party-membership amendment qualifies |
| 2007 electoral renaming and procedural edits | Changes such as naming the appellate instance do not create a new national rule. The separate equal-party-membership rule qualifies |
| 2008 individual presidential election | Operation under the amended rules is not an additional formal event. Candidate state finance is not permanent-party integration |
| 2010 Laws 972-IIIQD/1035-IIIQD and related amendments | Referendum harmonization, agency renaming, campaign-period and procedural changes; no new national access or authority rule established |
| 2013 Law 632-IVQD | Electoral timing, repeat-election and municipal-procedure changes are routine/technical and partly subnational; no qualifying national component established |
| 2015 Law 1243-IVQD | Citizenship terminology and electoral-commission procedure are technical; the separate party-law amendment supplies RC-AZE-27 |
| 2016–2017 operation of the vice-presidency | The 2017 appointment is operative corroboration for PS-AZE-04, not another formal rule or rolling structural episode |
| 2017 electoral agency/bank terminology and administrative changes | Technical administration; RC-AZE-29 rests on the replacement martial-law statute |
| 2018 electoral administration and pensions | Routine administration and pension rules do not change national access or authority. Separate party prohibition/suspension amendments qualify |
| 2019 Law 1460-VQD and judicial reorganization | Precinct/agency terminology, administrative implementation and routine court reorganization do not establish a new national political-access or checking rule |

## 5. Accepted StructuralChange episodes

### PS-AZE-01 — process interval [1990,1990], effective pair 1990–1990, principal year 1990

**Confidence: high. Direction: institutional separation combined with a new electoral
control on presidential continuity.** The new executive and the limit on its
continuity are independently substantive; one is not merely another description of
the other.

#### Dimension (a): separation/allocation — presidency operating under a new order

- **Legal anchor:** Law 1811-XI of 18 May 1990 added the constitutional presidency,
  allocated head-of-state and executive authority, and reorganized relations with the
  Supreme Soviet and government (S3).
- **Effective date:** **18–19 May 1990**, when the office was established and filled
  (S5).
- **Operative evidence:** the Supreme Council established the office and Ayaz
  Mutallibov began exercising presidential authority. The President's Library
  chronology records the office's establishment; the legal instrument supplies the
  new allocation rather than inferring it from the officeholder's identity (S3, S5).

#### Dimension (d): control of rulers — direct five-year election and two-term cap

- **Legal anchor:** new Articles 121-1–121-2 supplied direct election for five years
  and prohibited the same person from serving more than two consecutive terms (S3).
- **Effective date:** **18 May 1990**. The eligibility and continuity prohibition was
  self-executing and immediately changed legal capacity.
- **Operative evidence:** the new constitutional office operated subject to these
  rules; Law 143-XII and the 8 September 1991 election later implemented the direct
  selection rule (S5, S7). That election corroborates implementation but does not
  supply or move the dimension.

The pair satisfies `1990 - 1990 = 0`. The simultaneous end of the Communist Party's
exclusive constitutional role supplies additional dimension (c) evidence, but is not
used to duplicate or move this episode.

### PS-AZE-02 — process interval [1991,1991], effective pair 1991–1991, principal year 1991

**Confidence: medium-high. Direction: sovereign institutional separation and
party-state separation.** This episode rests on new 1991 acts, not the persistence of
the 1990 presidency or multiparty amendment.

#### Dimension (a): allocation of authority — operative sovereign and transitional order

- **Legal anchors:** Law 85-XII of 5 March recast executive, legislative, judicial and
  checking authority; the 30 August declaration and Constitutional Act 222-XII of
  18 October established national legal supremacy and allocated legislative,
  executive and judicial power; Resolution 231-XII of 30 October established the
  standing National Council with transitional parliamentary authority (S7).
- **Effective date:** **1991**, with national succession consummated by the 18 October
  Constitutional Act and the National Council constituted later that year (S5, S7).
- **Operative evidence:** national organs adopted and applied these instruments,
  conducted the 29 December independence referendum, and operated the transitional
  council. These are national institutional acts rather than imported USSR/RUS events
  (S5, S7).

#### Dimension (c): party-state relationship — Communist Party dissolved and assets transferred

- **Legal/institutional anchors:** the Azerbaijan Communist Party's extraordinary
  congress resolved on 14 September 1991 to dissolve the organization; Decree 322 of
  27 August had already transferred named party buildings to state cultural,
  publishing and municipal institutions (S7, S8).
- **Effective date:** **14 September 1991** for organizational dissolution; the asset
  transfers demonstrate actual dismantling of the former party-state apparatus.
- **Operative evidence:** the party congress decision terminated the incumbent ruling
  organization and the property transfers were implemented by public institutions.
  This is an organizational change, not an inference from political labels or election
  results (S7, S8).

The pair satisfies `1991 - 1991 = 0`. The finding does not assert complete or
permanent pluralism.

### PS-AZE-03 — process interval [2002,2004], effective pair 2003–2004, principal year 2004

**Confidence: high. Direction: mixed—direct territorial representation replaced the
mixed list/territorial system, while access to constitutional checking expanded.**
The electoral and adjudicative effects are independently demonstrated.

#### Dimension (b): form of representation — all 125 deputies selected in territorial districts

- **Legal anchors:** the 24 August 2002 amendment to Article 83 removed proportional
  selection; the 27 May 2003 Election Code supplied 125 single-member territorial
  constituencies and one-round selection (S18, S19).
- **Effective date:** **2 November 2003**, when the new parliamentary-selection rule
  was first used (S19).
- **Operative evidence:** the 2003 electoral process was administered under the new
  Code and territorial-selection rule. The legal representative relationship supplies
  (b); winners and party seat shares are not coding evidence.

#### Dimension (a): constitutional checking — individual complaints actually adjudicated

- **Legal anchors:** amended Article 130(V)–(VII) created individual complaints,
  court referrals and Ombudsman applications; Law 561-IIQ of 23 December 2003 supplied
  the implementing jurisdiction and procedure (S18, S19).
- **Effective date:** **2004**, when the new complaint mechanism was admitted and
  adjudicated. The Court's procedural rules of 8 January 2004 and the 23 February
  admission/11 May decision in the *Ramazanova* record demonstrate actual operation
  (S20).
- **Operative evidence:** individuals invoked the new capacity and the Constitutional
  Court examined and decided their complaints. This was a new operative check, not a
  routine decision under the pre-2002 standing rules (S20).

The effective pair satisfies `2004 - 2003 = 1`. The 1995 creation of the Court and its
1998 commencement are earlier institutional facts and are not reused as persistence.

### PS-AZE-04 — process interval [2016,2017], effective pair 2016–2016, principal year 2016

**Confidence: medium-high. Direction: concentration of executive authority and weaker
electoral control over presidential continuity.** The formal event is coded in 2016;
the first vice-presidential appointment in 2017 corroborates operation but is not a
new annual event.

#### Dimension (a): concentration/checking — dissolution, early-election and vice-presidential authority

- **Legal anchors:** new Article 98-1 authorized presidential dissolution of the Milli
  Majlis on specified confidence, appointment and legislative-obstruction grounds;
  amended Article 101 allowed the incumbent to call early presidential elections;
  Articles 103-1 and 105 created appointed vice-presidents and a new succession order
  (S25).
- **Effective date:** **11 October 2016**, when the CEC's final decision made the
  approved self-executing institutional powers operative (S25).
- **Operative evidence:** these rules immediately changed the legal allocation and
  capacity among national institutions. The President actually appointed the First
  Vice-President under Article 103-1 on 21 February 2017, confirming that the new
  executive machinery operated (S25). No later dissolution is used as evidence.

#### Dimension (d): control of rulers — seven-year presidential term

- **Legal anchor:** amended Article 101(I) replaced five years with seven years (S25).
- **Effective date:** **11 October 2016**.
- **Operative evidence:** the self-executing term rule immediately reduced the
  frequency of electoral control and governed the existing presidential order. It did
  not require a subsequent electoral outcome to establish the changed capacity (S25).

The effective pair satisfies `2016 - 2016 = 0`. **Alternative endpoint:** if dimension
(a) were dated only from actual appointment of the vice-president, the alternative
principal year would be **2017**, with pair 2016–2017 and `2017 - 2016 = 1`. The annual
file uses 2016 because the dissolution, early-election, succession and tenure rules
were self-executing in 2016.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1959–1960 | National deputy recall and general judicial organization | Two institutional labels do not establish two different effective dimensions under the continuing party-state order. Recall is potentially (d), judicial organization at most (a); operative transformation of national control was not demonstrated |
| 1977–1979 | USSR/Azerbaijan SSR constitutional replacements | The republican text largely constitutionalized the existing party-state and representative arrangements. Formal replacement alone supplies no effective pair |
| 1989–1990 alternative `(a)+(b)/(c)` | Sovereignty, presidency, multiparty amendment and 1990 elections | PS-AZE-01 is independently established by `(a)+(d)`. Party pluralization is corroborative (c); opposition seat totals are not used as a separate dimension or to move the threshold |
| 1990–1991 before party dissolution | Presidency, party reform, sovereignty and competitive election | PS-AZE-01 was complete in 1990. PS-AZE-02 uses new 1991 sovereign/parliamentary changes and actual party dissolution, not rolling persistence of 1990 changes |
| 1992–1994 | National Council transfer, party law, emergency and martial-law statutes | Formal national changes and actual party registration do not by themselves establish a new independent representation dimension. Emergency texts supply at most (a), without a demonstrated new second dimension |
| 1995–1998 | New Constitution, mixed electoral system, judicial statutes and Constitutional Court commencement | The two-term limit already dated to 1990; adding 25 list seats is arithmetic rather than (b). The Court supplies (a), but no different effective dimension within the permitted window is established |
| 1999–2001 | Procuracy, mixed electoral law and Ombudsman | These are repeated checking/allocation changes within (a). Elections and seat shares cannot supply another dimension |
| 2002–2005 after PS-AZE-03 | Constitutional complaints, Judicial-Legal Council and party/electoral changes | PS-AZE-03 reaches its threshold in 2004. The Judicial-Legal Council's February 2005 operation is another (a) change; candidate finance and public-official membership restrictions do not establish durable party-state integration or a second effective dimension |
| 2006–2008 | Party-membership restrictions, electoral administration and removal of candidate state finance | Party restrictions do not by themselves prove operative opposition exclusion under (b). Candidate-specific finance is excluded from (c). Electoral-administration/checking changes remain (a) |
| 2008–2009 | 2008 electoral changes and 2009 abolition of presidential term limits | The 2009 amendment is a self-executing `(d)` change. Wartime tenure is also `(d)`. Citizen legislative initiative, treaty consent and publication changes provide no sufficiently demonstrated new operative dimension in the record reviewed. No structural flag |
| 2010–2014 | Technical electoral amendments, Ombudsman preventive mechanism and 2012 permanent-party state finance | The 2012 rule and actual budget transfers establish `(c)`, mixed in direction because durable multiparty integration need not imply ruling-party capture. No new different effective dimension within `end-start <= 2` is established; the 2014 reporting/audit change is continuation and strengthening of `(c)` |
| 2014–2016 before the referendum | Party reporting, suspension rules and 2016 institutional changes | Earlier party changes do not pair with the later 2016 transformation within the permitted effective window. PS-AZE-04 is complete in 2016 |
| 2017–2019 | Vice-presidential appointment, replacement martial law, party suspension/prohibition and routine electoral/judicial administration | The appointment corroborates PS-AZE-04. The emergency statute and party rules lack a demonstrated new different effective dimension, and persistence cannot create another episode |

## 7. Annual-file construction and interpretation

The AZE rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows from 1945 through 2019:

- `regime_change = 1` for the 30 ledger years, otherwise 0;
- `structural_change = 1` only in 1990, 1991, 2004 and 2016;
- `regime_event_id` carries the sequential RC-AZE annual ID and is empty in formal
  zero years;
- `structural_episode_id` appears only in each episode's principal threshold year and
  is empty elsewhere.

A formal one records a new general national rule, not democratic completion. A
structural one records the second effective dimension of a specific episode. Later
persistence, elections, court decisions and officeholder succession do not create
additional annual events.

**Validation:** programmatic checks confirmed the exact six-column schema, 75 ordered
and unique AZE rows for 1945–2019, binary flags, empty corresponding IDs on zero
rows, 30 sequential formal IDs matching the ledger, and four structural IDs only in
the principal years. All five CCP events have dispositions. Every structural pair
satisfies `end-start <= 2`, and the note supplies named legal and operative sources.

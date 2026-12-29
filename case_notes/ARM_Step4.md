# Armenia Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. The coding applies
`docs/Coding_Protocol.md` §§3–4.1 and `docs/STEP4_CODING_WORKFLOW.md` §§1–15 and
§17. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **23 country-years**: 1978, 1981, 1989–1992,
  1995–1999, 2001–2007, 2011–2012, 2015–2016, and 2018.
- `StructuralChange = 1` in **1990, 1991, 1995, and 2018 only**, for
  **PS-ARM-01 [1989,1990]**, **PS-ARM-02 [1990,1991]**,
  **PS-ARM-03 [1995,1995]**, and **PS-ARM-04 [2015,2018]**.
- CCP has explicit chronology coverage only in 1991–2019 and records four events:
  1991, 1995, 2005, and 2015. The content file adds 1978 and 1990. All six are
  adjudicated below. Empty pre-1991 chronology rows are missing coverage, not CCP
  non-events.
- The structural episodes respectively concern republican sovereignty plus
  competitive representation, an operative directly elected presidency plus a new
  electoral/term control on the ruler, the 1995 constitutional allocation plus an
  operating national-list exclusion rule, and parliamentary government plus the
  removal of direct electoral control over presidential continuity.

## Source register

S1 and S2 are candidate sources only. Official legal texts decide formal content;
official institutional, administrative, and electoral records decide effectiveness.

- **S1 — Comparative Constitutions Project, Chronology v6:** original local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; coverage begins in 1991;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — Comparative Constitutions Project, Content v3:** original local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; all six Armenian event rows were
  screened. The 2015 row is marked imputed from the 2005 event and supplies no
  independent proof of 2015 content;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — Armenian SSR Constitution of 23 March 1937:** Presidential Library,
  [archival record](https://www.prlib.ru/item/2237772). This is the pre-period
  baseline.
- **S4 — Armenian SSR Constitution of 13–14 April 1978:** Presidential Library,
  [official-edition record](https://www.prlib.ru/item/1416960) and
  [Supreme Council session record](https://www.prlib.ru/item/720720).
- **S5 — 1989 Armenian SSR Supreme Council election law 1581-XI and 1990 electoral
  operation:** National Library OCR records,
  [1989 issue 16](https://tert.nla.am/archive/NLA%20AMSAGIR/HXSHGerxortex19891990/1989/16_ocr.pdf)
  and [issues 13–14](https://tert.nla.am/archive/NLA%20AMSAGIR/HXSHGerxortex19891990/1989/13-14_ocr.pdf);
  [Inter-Parliamentary Union 1995 retrospective](http://archive.ipu.org/parline-e/reports/arc/2013_95.htm);
  [US State Department historical report via Refworld](https://www.refworld.org/reference/annualreport/usdos/1994/en/24983).
  Direct retrieval of the National Library OCR was blocked (HTTP 403); the act's
  identity is established by the catalogue/search record, and no unverified detailed
  clause is attributed to it.
- **S6 — 1990 sovereignty declaration:** ARLIS,
  [Declaration on Independence, 23 August 1990, act 1895](https://www.arlis.am/hy/acts/1895);
  History Museum of Armenia,
  [Third Republic and independence record](https://historymuseum.am/en/map_content_type/the-third-republic-of-armenia-1991/).
- **S7 — Other operative 1990 republican instruments:** ARLIS,
  [Supreme Council standing and special committees, 14 November, act 69](https://www.arlis.am/hy/acts/69)
  and [suspension of contrary constitutional provisions, 10 December, act 71](https://www.arlis.am/en/acts/71);
  National Library,
  [5 November depoliticization record](https://tert.nla.am/archive/NLA%20TERT/AraqsM/1990/134_ocr.pdf);
  [parliamentary chronology](https://regionalpost.org/en/articles/parliamentary-hour.html).
- **S8 — Non-operative 1990 presidency proposal:** ARLIS,
  [3 May resolution 1828-XI, act 3160](https://www.arlis.am/hy/acts/3160).
  It ordered drafting and a later direct election; it did not itself establish the
  operative presidency.
- **S9 — Operative 1991 presidency and election:** ARLIS,
  [Law on the President, 1 August, act 85](https://www.arlis.am/hy/acts/85) and
  [presidential-election law, 2 August, act 86](https://www.arlis.am/hy/acts/86);
  President of Armenia,
  [Levon Ter-Petrosyan record](https://www.president.am/en/levon-ter-petrosyan/);
  Armenpress, [inauguration record](https://armenpress.am/en/article/1152860).
- **S10 — Other 1991 national acts:** ARLIS,
  [public-political organizations, 26 February, act 78](https://www.arlis.am/hy/acts/78);
  [referendum law, 2 April, act 79](https://www.arlis.am/hy/acts/79);
  [independence resolution, 23 September, act 3212](https://www.arlis.am/hy/acts/3212);
  [Foundations of Independent Statehood, 25 September, act 2](https://www.arlis.am/hy/acts/2);
  [Supreme Council law, 18/19 November, act 89](https://www.arlis.am/hy/acts/89);
  [Communist Party inquiry, 23 August, act 3496](https://www.arlis.am/hy/acts/3496).
  Act 3496 ordered an inquiry into registration and CPSU links; it is not coded as
  a party ban.
- **S11 — 1995 Constitution, electoral law, and Constitutional Court:** ARLIS,
  [Constitution, act 1](https://www.arlis.am/hy/acts/1) and
  [Constitutional Court Law HO-19, act 242](https://www.arlis.am/hy/acts/242);
  [parliamentary-election law, 4 April 1995](https://www.iatp.am/hayknet/laws/deplaw16.htm);
  S5 for IPU's election record; Constitutional Court,
  [official institutional history](https://www.concourt.am/en/constitutional-court/about).
- **S12 — 1996 national statutes:** [replacement presidential-election law](http://www.iatp.am/hayknet/laws/loclaw17.htm);
  ARLIS, [National Assembly Rules, act 234](https://www.arlis.am/hy/acts/234) and
  [National Assembly Control Chamber HO-65, act 36116](https://www.arlis.am/hy/acts/36116);
  S11 for the Court's February launch.
- **S13 — Constitutional Court revision adopted 9 December 1997:** Constitutional
  Court, [official act register and text](https://www.concourt.am/en/normative-legal-bases/constitutional-law/endownvel-e-azgayin-zhoghovi-koghmits-1997t-dektemberi-9-i-khmbagrowt-yamb);
  [English full-text reproduction](https://www.servat.unibe.ch/icl/am01000_.html).
  The text supplies composition and appointment, jurisdiction, standing, member
  tenure/removal, and binding-decision rules.
- **S14 — Law on the Judicial System of 1998 and the replaced 1981 Armenian SSR
  statute:** [full 1998 text and repeal record](https://legislationline.org/taxonomy/term/13969).
  The 1998 act organized first-instance, appellate, and cassation courts,
  presidential appointment, and the Council of Court Chairmen. It identifies the
  Armenian SSR Judicial System law of 4 December 1981 that it replaced.
- **S15 — Electoral Code HO-284, adopted 5 February 1999:** ARLIS,
  [official act record](https://www.arlis.am/hy/acts/90888);
  [primary-text reproduction](https://natlex.ilo.org/dyn/natlex2/natlex2/files/download/83650/ARM83650.pdf).
- **S16 — Referendum Law HO-225 of 12 September 2001:** ARLIS,
  [act 121413](https://www.arlis.am/hy/acts/121413).
- **S17 — 2002 party, parliamentary, and legal-act statutes:** ARLIS,
  [Political Parties HO-410-N, official metadata](https://www.arlis.am/en/acts/117003),
  [consolidated Armenian text](https://www.arlis.am/hy/acts/99051),
  [National Assembly Rules HO-308, act 1067](https://www.arlis.am/hy/acts/1067), and
  [Legal Acts HO-320](https://arlis.am/en/acts/117040).
- **S18 — Human Rights Defender Law HO-23 of 21 October 2003:** ARLIS,
  [act 110853](https://www.arlis.am/hy/acts/110853).
- **S19 — Political Parties amendment HO-51 of 8 December 2004:** IRTEK,
  [amendment register](https://www.irtek.am/views/result.aspx?rt_id=124112&ri_id=p624/);
  S17 consolidated act, whose amendment annotations and text identify the changes
  to nationwide membership/territorial organization, registration, liquidation,
  and transition rules.
- **S20 — Constitutional amendments adopted 27 November 2005:** President of
  Armenia, [official text](https://www.president.am/en/constitution-2005/); S11 for
  the Court's account of expanded applicants, jurisdiction, and individual
  complaints.
- **S21 — 2006 implementing statutes:** Constitutional Court,
  [Court law adopted 1 June 2006](https://www.concourt.am/en/normative-legal-bases/constitutional-law/endownvel-e-azgayin-zhoghovi-koghmits-1-hownisi-2006t);
  ARLIS, [Control Chamber HO-4, 25 December, act 75449](https://www.arlis.am/hy/acts/75449);
  S11 for the Court law's 1 July 2006 effective date. Multiple acts collapse into
  one annual event.
- **S22 — 2007 Judicial Code and party amendment:** ARLIS,
  [Judicial Code HO-135, 21 February, act 90820](https://www.arlis.am/hy/acts/90820);
  S17 for party amendment HO-169 of 9 April. The Control Chamber act was signed
  in January 2007 and is included in the same annual adjudication as the 2006 act.
- **S23 — Rejected 2008 Judicial Service amendment HO-20:** ARLIS,
  [act 43719](https://www.arlis.am/hy/acts/43719). Its operative clauses concern
  judicial-service support positions, vacancy appointments, eligibility, and
  administration rather than a new general rule for national political authority.
- **S24 — Electoral Code adopted 26 May 2011:** ARLIS,
  [act 106020](https://www.arlis.am/hy/acts/106020); Council of Europe,
  [adoption record](https://www.coe.int/en/web/venice-commission/-/electoral-code-of-armenia-adopted-on-26-may-2011-2-1).
- **S25 — Emergency Legal Regime HO-106 of 2012:** ARLIS,
  [act 142153](https://www.arlis.am/hy/acts/142153).
- **S26 — Actual permanent-party financing:** GRECO,
  [Third Evaluation Round report on Armenia, paragraphs 22–24](http://rm.coe.int/CoERMPublicCommonSearchServices/DisplayDCTMContent?documentId=09000016806c2b33).
  It records quarterly Ministry of Finance support for parties' operational
  activities and named-party payments in 2007, 2008, and 2009. It does not establish
  the first-payment year.
- **S27 — Constitutional amendments adopted 6 December 2015:** ARLIS,
  [official text, act 108723](https://www.arlis.am/en/acts/108723/print/act).
  The act entered into force on 22 December and contains staggered implementation
  through 2018. This official text, not S2's imputation, supplies the content.
- **S28 — 2016 electoral, party, and parliamentary statutes:** ARLIS,
  [Electoral Code HO-54-N, act 145779](https://www.arlis.am/en/acts/145779),
  [full electoral text](https://www.arlis.am/en/acts/225033), and
  [National Assembly Rules, act 185339](https://www.arlis.am/hy/acts/185339);
  [official English translation of Political Parties HO-224-N](https://www.translation-centre.am/pdf/Translat/HH_orenk/Political_Parties/CL_Politicial_Parties_en.pdf).
- **S29 — 2017 electoral and CEC operation:** Inter-Parliamentary Union,
  [2 April election and 18 May first-session record](https://data.ipu.org/parliament/AM/AM-LC01/election/AM-LC01-E20170402);
  PACE, [election-observation report and CEC composition record](https://assembly.coe.int/nw/xml/XRef/Xref-XML2HTML-en.asp?fileid=25251&lang=en).
- **S30 — 2018 judicial statutes:** Constitutional Court,
  [normative-act register](https://www.concourt.am/en/normative-legal-bases/constitutional-law)
  and [replacement Court law text](https://www.translation-centre.am/pdf/Trans_ru/HH_Orenq/2018_HO-42-N_29032019_en.pdf);
  [Judicial Code HO-95, 7 February](https://translation-centre.am/pdf/Trans_ru/HH_Codes/HO-95-N_2018_100218_en.pdf);
  ARLIS, [Supreme Judicial Council act 175527](https://www.arlis.am/hy/acts/175527).
- **S31 — Operative 2018 parliamentary order:** President of Armenia,
  [presidential powers and 9 April transition record](https://www.president.am/en/Powers-of-the-President/),
  [Armen Sarkissian's National Assembly election and inauguration](https://www.president.am/en/armensargsyan/);
  Prime Minister of Armenia, [Nikol Pashinyan's 8 May National Assembly election](https://www.primeminister.am/en/pm-pashinyan);
  President of Armenia, [8 May appointment record](https://www.president.am/en/press-release/item/2018/05/08/President-Armen-Sarkissian-met-with-Nikol-Pashinyan/).

## 1. Continuity and national-scope convention

ARM is one continuous panel country covering the Armenian SSR's operative legal
order, the 1990 sovereignty declaration, 1991 independence, the 1995 Constitution,
and later constitutional orders. The 1937 Constitution supplies the pre-period
baseline; it is not redated into 1945. The 1978 replacement belongs to the same
panel (S3, S4).

USSR-to-Armenia succession is separate from USSR/RUS coding. All-Union acts were
screened but were not copied mechanically. Central USSR institutional changes are
not ARM events merely because Armenian SSR deputies participated. Republican
constitutional, electoral, judicial, sovereignty, party, and parliamentary acts
enter when they directly alter the republic's own national access to or
organization of political power. The 1990 declaration made republican
constitutional and legal authority controlling, and the 1991 acts established
independent statehood; thereafter the panel follows Armenia rather than USSR or
Russian events (S6, S9, S10).

A formal event requires a new general rule directly governing national political
access or authority. Local-only rules, policy or rights content alone, routine
procedure or administration, individual succession, and failed proposals are
excluded. Formal promulgation or entry into force controls the annual formal code.
Structural coding separately requires two different effective dimensions, each
with a legal anchor and operative evidence, within `end_year - start_year <= 2`.

## 2. Accepted formal-event ledger

“Non-event” below means CCP records no constitutional event. Multiple qualifying
acts in a year collapse to one annual ID.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-ARM-01 | 1978 | Content-only new, evntid 3295 | Replacement Armenian SSR Constitution supplied general republican franchise, Supreme Council selection and authority, governmental organization, judicial rules, and amendment rules | S2, S4 |
| RC-ARM-02 | 1981 | No CCP coverage | Replacement Armenian SSR Judicial System law supplied general court organization and judicial authority for the republic | S14 |
| RC-ARM-03 | 1989 | No chronology coverage | Armenian SSR Supreme Council Election Law 1581-XI supplied general national selection and candidacy rules | S5 |
| RC-ARM-04 | 1990 | Content-only amendment, evntid 3296 | Sovereignty declaration allocated constitutional and governmental authority to the republic; committee, depoliticization, and constitutional-supremacy instruments changed parliamentary checking and party–state rules | S2, S6, S7 |
| RC-ARM-05 | 1991 | Amendment, evntid 1952 | Operative presidency supplied direct election, five-year and two-consecutive-term rules, executive leadership, veto, appointment, emergency/decree, succession, and removal; party, referendum, independence, statehood, and Supreme Council acts also qualify | S1, S2, S9, S10 |
| RC-ARM-06 | 1992 | CCP non-event | Amendments to the presidency changed veto override, government appointment/removal, parliamentary checking, and succession rules | S9 |
| RC-ARM-07 | 1995 | New, evntid 43 | Constitution directly supplied national executive, legislative, electoral, party, emergency, and checking rules; election law supplied territorial/list selection and a five-percent exclusion rule; Court law supplied appointment, jurisdiction, standing, and binding decisions | S1, S2, S11 |
| RC-ARM-08 | 1996 | CCP non-event | Replacement presidential-election law, National Assembly Rules, and Control Chamber law supplied general national selection, parliamentary procedure/checking, and audit authority | S12 |
| RC-ARM-09 | 1997 | CCP non-event | Revised Constitutional Court law supplied general appointment, jurisdiction, standing, tenure/removal, and binding-decision rules | S13 |
| RC-ARM-10 | 1998 | CCP non-event | Judicial System Law supplied general first-instance/appellate/cassation organization, judicial appointment, and Council of Court Chairmen rules | S14 |
| RC-ARM-11 | 1999 | CCP non-event | Replacement Electoral Code supplied general national presidential and parliamentary selection, candidacy, administration, voting, and dispute rules | S15 |
| RC-ARM-12 | 2001 | CCP non-event | Replacement Referendum Law supplied general national initiative, calling, voting, and decision rules | S16 |
| RC-ARM-13 | 2002 | CCP non-event | Political Parties Law supplied formation, national organization, registration, competition, finance, suspension, and liquidation rules; National Assembly Rules and Legal Acts supplied general lawmaking and checking rules | S17 |
| RC-ARM-14 | 2003 | CCP non-event | Human Rights Defender Law supplied a national institutional check with appointment, mandate, and investigative authority | S18 |
| RC-ARM-15 | 2004 | CCP non-event | HO-51 changed parties' nationwide membership and territorial-organization requirements, registration, liquidation, and compliance rules | S19 |
| RC-ARM-16 | 2005 | Amendment, evntid 1953 | Constitutional amendments changed executive–legislative appointment, confidence, dissolution, and checking rules and expanded constitutional-review access and jurisdiction | S1, S2, S20 |
| RC-ARM-17 | 2006 | CCP non-event | Replacement Constitutional Court law implemented expanded review and individual complaints; Control Chamber law supplied independent external state-audit organization and authority | S20, S21 |
| RC-ARM-18 | 2007 | CCP non-event | Judicial Code supplied general court organization, judicial selection, tenure, governance, and discipline; party amendment changed national formation/registration rules | S22 |
| RC-ARM-19 | 2011 | CCP non-event | Replacement Electoral Code supplied general national selection, candidacy, administration, voting, finance, and dispute rules | S24 |
| RC-ARM-20 | 2012 | CCP non-event | Emergency Legal Regime Law supplied declaration, government/parliament, administration, and institutional-continuity authority | S25 |
| RC-ARM-21 | 2015 | Amendment, evntid 10023; content imputed | Actual constitutional text changed presidential selection, executive allocation, government formation, parliamentary checking, and institutional implementation | S1, S2, S27 |
| RC-ARM-22 | 2016 | CCP non-event | Replacement Electoral Code supplied proportional national selection and administration; Political Parties Law supplied registration, competition, finance, reporting, suspension, and liquidation; Assembly Rules supplied parliamentary checking | S28 |
| RC-ARM-23 | 2018 | CCP non-event | Replacement Constitutional Court and Judicial Code acts and Supreme Judicial Council instruments changed national judicial appointment, tenure, governance, review, and discipline | S30 |

All other years have `regime_change = 0`.

## 3. Complete CCP-event disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1978 content-only new, evntid 3295 | **Accepted — RC-ARM-01:** operative replacement republican constitution. Missing chronology coverage is preserved rather than converted to a non-event |
| 1990 content-only amendment, evntid 3296 | **Accepted — RC-ARM-04:** actual sovereignty, parliamentary-checking, depoliticization, and constitutional-supremacy instruments. The year's acceptance does not rest on the non-operative May presidency proposal |
| 1991 amendment, evntid 1952 | **Accepted — RC-ARM-05:** operative presidency and election rules plus party, referendum, independence, statehood, and Supreme Council acts |
| 1995 new, evntid 43 | **Accepted — RC-ARM-07:** replacement national constitution and implementing electoral/Court statutes |
| 2005 amendment, evntid 1953 | **Accepted — RC-ARM-16:** actual executive–legislative and constitutional-review changes in the official text |
| 2015 amendment, evntid 10023, imputed from 2005 | **Accepted — RC-ARM-21:** the actual 2015 act supplies presidential selection and parliamentary-government changes independently of the imputed content row |

This accounts for all four chronology events and the two content-only events. Every
CCP non-event year was separately screened for national electoral, party and party-
finance, constitutional/judicial, emergency, referendum, ombuds, audit, and
parliamentary-checking statutes.

## 4. Pre-1991 and other screened candidates rejected

| Act/window | Determination |
|---|---|
| 1937 Armenian SSR Constitution | Pre-period baseline, not redated into 1945 (S3) |
| 1947 possible constitutional consolidation/amendment | No qualifying new Armenian SSR national rule was established on the sources reviewed; no event inferred from a date alone |
| 1945–1977 all-Union constitutional amendments and central reorganizations | Central USSR institutional changes are not imported into ARM. Republican acts require their own national content |
| 1959 and 1979 possible deputy-recall or judicial measures | Screened, but no primary Armenian SSR act and qualifying national content were established; no formal event accepted |
| Soviet economic-district, local-council, and local-government reforms | Territorial or subnational administration, excluded from national formal change |
| Routine Soviet judicial-procedure amendments | Routine organization/procedure, excluded; the general 1981 Judicial System replacement is assessed separately |
| 1977 USSR Constitution and 1988–1990 all-Union reforms | Union-level context, not copied from RUS. ARM codes operative 1978, 1989, 1990, and 1991 republican instruments independently |
| 3 May 1990 presidency resolution 1828-XI | Drafting mandate and planned future direct election, not an operative presidency; excluded. The actual 1991 presidency qualifies (S8, S9) |
| 23 August 1991 Communist Party act 3496 | Inquiry into registration and CPSU links, not a general party prohibition; the enacted party/public-political organization law qualifies independently (S10) |
| 1993–1994 constitutional drafting and ordinary administration | No enacted qualifying national rule established; drafts and routine administration excluded |
| 1995–1996 Constitutional Court launch | Institutional operation corroborates the new Court but is not a second annual legal event in February 1996; 1996 instead rests on separately enacted national statutes (S11, S12) |
| 1996–1999 routine court judgments and local-government laws | Application of existing authority and subnational rules, excluded |
| 2000 administrative and policy legislation | No qualifying general national political-access or authority rule established |
| 2002 recurring party finance as a structural rule by itself | Formal party financing qualifies within RC-ARM-13, but enactment alone does not prove actual durable integration for StructuralChange |
| 2005–2007 Court and audit judgments/decisions | Routine decisions applying existing authority are not new formal events; the replacement statutes qualify on their own dates |
| 2008 Judicial Service HO-20 and Legal Acts amendments | HO-20 concerns judicial-service support positions and vacancy administration; the legal-act changes screened were procedural. Neither establishes a qualifying new national political rule (S23) |
| 2009–2010 annual budgets, technical electoral amendments, and policy legislation | Annual appropriations, technical administration, and policy content do not establish new general national authority; continued party payments are persistence (S26) |
| 2011–2014 local-government, rights/policy, and routine parliamentary amendments | Local-only, policy/rights-only, or routine procedure; no additional qualifying year beyond the 2011 electoral and 2012 emergency statutes |
| 2016 party-finance Article 26 | Recast recurring finance continues the existing permanent-party relationship; it is a formal party-rule change but not a new structural dimension by persistence (S28) |
| 2017 implementation of 2015–2016 rules | Operative election/CEC evidence is used for screening, but no separate new 2017 general national act was established (S29) |
| 2018 political transition and officeholder succession | Turnover and alternation corroborate operation only; the formal year rests on judicial statutes, and the structural year rests on the constitutional allocation and presidential-selection rules |
| 2019 routine judicial decisions, annual budgets, local/policy legislation, and technical amendments | No new qualifying national rule established; persistence and individual officeholding are excluded |

## 5. Accepted StructuralChange episodes

### PS-ARM-01 — process interval [1989,1990], effective pair 1990–1990, principal year 1990

**Confidence: medium-high. Direction: republican separation of authority and more
independent representation, within an incomplete Soviet-to-independence
transition.** The dimensions are legal/institutional allocation and the operating
representative-selection rule; election outcomes are corroboration only.

#### Dimension (a): separation/allocation — republican sovereignty operating

- **Legal anchors:** the 23 August declaration renamed the republic, asserted the
  supremacy of republican constitutional/legal authority, allocated authority to
  the Supreme Council, required separation of powers and multiparty equality, and
  called for depoliticization of law enforcement and armed forces. The November
  committee act supplied oversight, information-demand, appointment-review, and
  questioning powers; the December act suspended contrary constitutional provisions
  pending a new constitution (S6, S7).
- **Effective date:** **1990**, when the republican Supreme Council and its
  committees operated under these instruments.
- **Operative evidence:** the enacted declaration, committee powers, and December
  supremacy measure governed the sitting republican legislature in 1990. This is an
  actual change in the locus and checking of authority, not a claim based on the
  later independence date alone (S6, S7).

#### Dimension (b): independence of representation — competitive selection operating

- **Legal anchor:** Armenian SSR Supreme Council Election Law 1581-XI supplied the
  general national candidate-selection rules (S5).
- **Effective date:** **1990**, when those rules governed the Supreme Council
  election.
- **Operative evidence:** the 1990 election involved broad alternative and
  multiparty competition and produced the legislature that exercised the republican
  powers above (S5). The competitive selection rule supplies (b); the identity of
  winners and seat shares do not.

Both dimensions were operative in 1990, hence `1990 - 1990 = 0`. The 1990
depoliticization instrument supplies additional `(c)` party–state evidence but does
not create a duplicate episode. **Alternative:** an `(a)+(c)` reading reaches the
same principal year; no persistence from 1989 is needed.

### PS-ARM-02 — process interval [1990,1991], effective pair 1991–1991, principal year 1991

**Confidence: high. Direction: a new executive allocation combined with direct
electoral control and a binding consecutive-term constraint.** These are distinct
from the 1990 legislature and sovereignty changes.

#### Dimension (a): separation/allocation — operative presidency

- **Legal anchors:** the 1 August Law on the President made the President head of
  the executive and supplied veto, appointment, emergency/decree, succession, and
  removal authority; the 2 August election act supplied selection and candidacy
  rules (S9).
- **Effective date:** **1991**, when the office was filled and began operating.
- **Operative evidence:** Levon Ter-Petrosyan was directly elected on 16 October
  and inaugurated on 11 November. This records exercise of the new office, not
  individual succession under the old Supreme Council chairmanship (S9).

#### Dimension (d): control of rulers — direct election and consecutive-term limit

- **Legal anchors:** Articles 2–4 of the presidency law required universal, equal,
  direct election for five years and prohibited more than two consecutive elections;
  the companion election law made those controls operable (S9).
- **Effective date:** **1991**, when the direct-selection rule was first used and
  the term rule became binding on the incumbent officeholder.
- **Operative evidence:** the October direct election implemented the new selection
  mechanism. The two-consecutive-term constraint supplies the distinct continuity
  control; the electoral event itself corroborates operation rather than serving as
  alternation evidence (S9).

The effective pair satisfies `1991 - 1991 = 0`. **Alternative:** 1990 sovereignty
plus the 1991 party–state measures would meet the calendar rule but would reuse the
preceding transformation. The accepted pair instead uses two new 1991 mechanisms.

### PS-ARM-03 — process interval [1995,1995], effective pair 1995–1995, principal year 1995

**Confidence: high. Direction: a new constitutional allocation plus changed
party-list access.** The threshold rule, not PR-seat arithmetic or resulting party
shares, supplies the second dimension.

#### Dimension (a): separation/checking — new constitutional allocation operating

- **Legal anchors:** the Constitution adopted by referendum on 5 July supplied the
  national executive, National Assembly, electoral, emergency, and checking rules;
  the implementing Court and election statutes supplied general authority and
  selection rules (S11).
- **Effective date:** **1995**, when the Constitution entered into force and the new
  National Assembly was selected and convened under it.
- **Operative evidence:** the 5 and 29 July elections and the Assembly's 27 July
  sitting demonstrate operation of the new institutions (S5, S11). The subsequent
  February 1996 Court launch corroborates constitutional checking but is not needed
  to complete this pair.

#### Dimension (b): independence of representation — five-percent national-list exclusion

- **Legal anchor:** the 4 April parliamentary-election law supplied 150 territorial
  seats, 40 national-list seats, and a five-percent exclusion rule for access to
  national-list mandates (S11).
- **Effective date:** **July 1995**, when the rule governed the first National
  Assembly election.
- **Operative evidence:** IPU records the national-list vote and allocation only to
  lists crossing the exclusion threshold; lists below it received no proportional
  mandates (S5). The operating exclusion rule supplies (b), not the number of PR
  seats or the winners' seat totals.

The effective pair satisfies `1995 - 1995 = 0`. The presidency's two-term rule
already existed in 1991, so 1995 cannot claim a new `(d)` dimension. **Alternative:**
new constitutional review could reinforce `(a)`, but cannot substitute for the
independently operating `(b)` rule or create another episode.

### PS-ARM-04 — process interval [2015,2018], effective pair 2018–2018, principal year 2018

**Confidence: medium-high. Direction: parliamentary government and indirect
presidential selection.** Formal adoption occurred in 2015, but the principal year
is the year both dimensions became operative.

#### Dimension (a): separation/allocation — parliamentary government operating

- **Legal anchor:** the 2015 amendments moved effective executive authority to the
  Prime Minister and Government, changed government formation and parliamentary
  checking, and staggered implementation through the end of the incumbent
  President's term (S27).
- **Effective date:** **9 April 2018**, when the parliamentary allocation became
  fully operative.
- **Operative evidence:** the President's official institutional record identifies
  9 April as the transition from semi-presidential to parliamentary government.
  The National Assembly elected Nikol Pashinyan Prime Minister on 8 May and the
  President appointed him under that parliamentary decision; this corroborates the
  new allocation rather than supplying a turnover dimension (S31).

#### Dimension (d): control of rulers — direct presidential continuity control removed

- **Legal anchor:** the amended Constitution replaced nationwide direct presidential
  election with National Assembly selection and changed the presidency's tenure and
  role (S27).
- **Effective date:** **2018**, when the new selection and tenure rules governed the
  presidency and took office with the parliamentary order.
- **Operative evidence:** the National Assembly elected Armen Sarkissian on 2 March
  and he was inaugurated on 9 April (S31). The operative change removes voters'
  direct control over presidential continuity; it does not claim weaker or stronger
  democratic accountability in the abstract.

The effective pair satisfies `2018 - 2018 = 0`. **Alternative:** treating the 2015
entry into force as sufficient for both dimensions would ignore the act's staggered
implementation. The episode is therefore coded in 2018, not backdated to 2015 or
moved to the 2017 election.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1977 | USSR/SSR constitutional continuity and central reorganization | No demonstrated new second effective dimension under the continuing party-state order; all-Union events are not imported mechanically |
| 1978–1981 | Replacement Constitution and Judicial System law | General national formal rules, but the record does not establish a different second operative dimension; judicial organization alone remains `(a)` and formal presence is insufficient |
| 1989 before 1990 operation | Republican electoral statute | A formal selection rule exists, but its operative competitive implementation belongs to 1990; no 1989 structural flag |
| 1990–1991 overlapping alternatives | Sovereignty, competition, depoliticization, presidency, party law, and independence | PS-ARM-01 and PS-ARM-02 use distinct new pairs. Persistence of sovereignty or multiparty competition cannot generate rolling annual episodes |
| 1992–1994 | Presidential checking amendments and constitutional drafting | Repeated executive/checking content remains `(a)`; no independently effective second dimension or enacted replacement constitution |
| 1996–1999 | Court launch/revision, judicial organization, presidential-election law, and Electoral Code | PS-ARM-03 is already complete in 1995. These later changes do not establish a different effective pair; Court/checking changes remain `(a)`, and continuing territorial/list selection is not a new `(b)` transformation |
| 2001–2004 | Referendum, party, ombuds, and party-organization statutes | Referendum access and party registration/finance rules do not by themselves prove a second structural dimension. Ombuds and checking are `(a)`; actual permanent-party integration requires operation |
| 2002–2007 party finance | Article 27 annual budget support and actual payments to named parties in 2007–2009 | GRECO proves recurring operational support by 2007, but the first-payment year remains unverified. An `(a)+(c)` episode cannot be dated reliably within the required two-year effective span; continued payments cannot move it to 2007 or create persistence-based episodes (S17, S26) |
| 2005–2007 constitutional, Court, audit, judicial, and party reforms | Expanded review and executive/checking changes plus judicial governance | The demonstrated institutional changes are dominated by repeated `(a)` separation/checking content. No different second effective dimension is established independently of the unresolved party-finance timing |
| 2008–2010 | Judicial-service administration and continued party payments | Support-staff administration is not a national political transformation; repeated public financing is persistence, not a new `(c)` dimension |
| 2011–2012 | Replacement Electoral Code and Emergency Legal Regime | General formal rules, but electoral administration/selection continuity and emergency executive/checking authority do not establish a different effective pair |
| 2013–2014 | Policy, local, and routine parliamentary proposals/amendments | No qualifying two-dimensional operative transformation; failed or routine proposals are excluded |
| 2015–2017 before consummation | Parliamentary Constitution, 2016 Electoral Code, party law, and CEC reappointment | The new executive allocation and presidential-selection rule were not fully operative until 2018. Formal adoption and the 2017 election do not backdate PS-ARM-04 |
| 2016–2017 `(a)+(b)` alternative | Fully proportional 2017 election plus seven-member CEC, six-year terms, three-fifths election, and October 2016 reappointment | Fully proportional selection supplies `(b)`. CEC appointment diversity alone does not demonstrate an operative transfer away from executive control or an independent `(a)` transformation; this alternative is rejected on the present evidence (S28, S29) |
| 2018 political transition | Pashinyan's election, government turnover, and subsequent alternation | Turnover/alternation corroborates operation only and is not itself a structural episode. PS-ARM-04 rests on parliamentary allocation and presidential selection |
| 2019 | Continued parliamentary government, party finance, judicial operation, and elections | Persistence of existing dimensions cannot generate a rolling episode; no new different effective pair |

## 7. Annual-file construction and interpretation

The ARM rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows
from 1945 through 2019 and exactly the columns
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`:

- `regime_change = 1` for the 23 ledger years, otherwise 0;
- `structural_change = 1` only in 1990, 1991, 1995, and 2018;
- `regime_event_id` carries sequential `RC-ARM-01` through `RC-ARM-23` in formal
  event years and is empty in formal zero years;
- `structural_episode_id` appears only in each episode's principal threshold year
  and is empty elsewhere.

A formal one records a new general national rule, not democratic completion. A
structural one records the second effective dimension of a specific episode. Later
persistence, elections, court decisions, and officeholder succession do not create
new flags without new qualifying content.

## 8. Validation and review-sensitive choices

Local validation checks the exact schema and 75-year ordering, ARM-only keys, no
duplicates, binary flags, 23/4 counts, sequential IDs, empty IDs on zeros,
structural IDs linked to their principal years, all six CCP dispositions, and all
accepted effective pairs satisfying `end - start <= 2`.

The review-sensitive judgments are: acceptance of the 1981 republican judicial
replacement from the later official repeal record; rejection of unestablished 1959
and 1979 measures; use of actual 1990 sovereignty instruments rather than the May
presidency drafting resolution; acceptance of the 2004 nationwide party amendment;
rejection of 2008 support-staff administration; rejection of a party-finance
structural episode because first-payment timing is unresolved; rejection of the
2016–2017 CEC alternative; and placement of the parliamentary transformation in
2018 rather than 2015. These choices remain **calibration pending user review**.

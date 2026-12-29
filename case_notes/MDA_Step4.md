# Moldova Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. The coding applies
`docs/Coding_Protocol.md` §§3–4.1 and `docs/STEP4_CODING_WORKFLOW.md` §§1–15 and
§17. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **31 country-years**: 1978, 1981, 1989–2008,
  2010–2017, and 2019.
- `StructuralChange = 1` in **1990, 1991, 1994, 2000, and 2016 only**, for
  **PS-MDA-01 [1989,1990]**, **PS-MDA-02 [1990,1991]**,
  **PS-MDA-03 [1994,1994]**, **PS-MDA-04 [2000,2000]**, and
  **PS-MDA-05 [2015,2016]**.
- CCP has explicit chronology coverage only in 1991–2019 and records 13 events:
  amendments in 1991, 1993, 1996, 2000–2003, 2006, 2013, 2016–2018, and the
  1994 new constitution. The content file additionally has a new-system event in
  1978 but omits the chronology's 2013 and 2018 events. All are adjudicated
  below; pre-1991 blank rows are missing coverage, not non-events.
- The five structural episodes cover pluralization and a new republican
  presidency, sovereignty/independence plus direct electoral control, the 1994
  institutional order and presidential term limit, parliamentary selection and
  expanded executive authority in 2000, and first-time annual public financing
  of permanent parties plus restoration of direct presidential election in 2016.

## Source register

S1 and S2 are candidate sources only. Official legal texts decide formal content;
official institutional records and documented operation decide effectiveness.

- **S1 — Comparative Constitutions Project, Chronology v6:** local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; coverage begins in 1991, so earlier
  years are outside coverage rather than CCP non-events;
  [CCP downloads](https://comparativeconstitutionsproject.org/).
- **S2 — Comparative Constitutions Project, Content v3:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with
  `pandas.read_stata(..., convert_categoricals=False)`; all 12 content event rows
  were screened, including the content-only 1978 event;
  [CCP downloads](https://comparativeconstitutionsproject.org/).
  The 1978, 1994–2003, and 2006 rows have content coding; 1991 and 1993 are
  imputed from 1978, and 2016 and 2017 are imputed from 2006.
- **S3 — Constitutional history of Moldova (continuity and replacements):**
  [ConstitutionNet](http://constitutionnet.org/country/moldova); the 1948
  amended union-republic text is catalogued by
  [Stanford SearchWorks](https://searchworks.stanford.edu/view/2917674); the 1978
  official publication is catalogued by the
  [B.N. Yeltsin Presidential Library](https://www.prlib.ru/item/1416961).
- **S4 — National Museum of History of Moldova, legal institutions in the
  Moldavian SSR:** [1981 judicial-organization and district-court election
  statutes](https://www.nationalmuseum.md/en/press_releases/journal_tyragetia/from_the_history_of_legal_institutions_in_mssr_1978_1991/).
- **S5 — CEC/institutional electoral history:** Central Election Commission,
  [*Alegerile pluripartite în Republica Moldova*](https://cicde.md/wp-content/uploads/2023/03/brosura_alegerile_pluripartite_cec__4__9342616.pdf);
  Parliament's official
  [history and evolution](https://old.parlament.md/Parlamentarismul%C3%AEnRepublicaMoldova/Istorie%C8%99ievolu%C8%9Bie/tabid/96/language/ro-RO/Default.aspx).
  The CEC history identifies the 25 August 1989 provisional association
  registration decree and first alternative organizations; Parliament records
  the 1990 elections and subsequent legislatures. Registration decisions applying
  that decree are also in the State Register, e.g.
  [HG211/1992](https://www.legis.md/cautare/getResults?lang=ro&doc_id=83543).
- **S6 — Sovereignty, presidency, and independence:** Constitutional Court,
  [Declaration of Sovereignty No. 148-XII of 23 June 1990](https://constcourt.md/pageview.php?l=ro&idc=11&id=275&t=/obsie/ictoriea-kc/Declaratia-suveranitatii);
  State Register, [Law 691-XII of 27 August 1991 on the Declaration of
  Independence](https://www.legis.md/cautare/getResults?doc_id=64806&lang=ro);
  State Register, [Law 64-XII of 31 May 1990 on Government](https://www.legis.md/cautare/getResults?doc_id=89394).
- **S7 — Presidential selection:** official primary reproduction,
  [Law 720-XII of 18 September 1991 on presidential election](https://www.te.gob.mx/vota_elections/page/download/12376);
  State Register, [Law 1609-XIII of 1993 on parliamentary election](https://www.legis.md/cautare/getResults?lang=ro&doc_id=64889).
- **S8 — 1994 Constitution and Constitutional Court:** Constitutional Court,
  [Constitution of 29 July 1994, adopted and effective 27 August 1994](https://constcourt.md/public/files/file/Baza%20legala/Constitutia_RM_EN.pdf);
  State Register, [Law 317-XIII of 13 December 1994 on the Constitutional
  Court](https://www.legis.md/cautare/getResults?doc_id=87443&lang=ro),
  [Law 39-XIII on the Status of Deputies](https://www.legis.md/cautare/getResults?lang=ro&doc_id=87279), and
  [Court of Accounts Act 312-XIII and successor Act 261-XVI](https://www.legis.md/cautare/getResults?doc_id=107921);
  Constitutional Court, [establishment on 23 February 1995](https://constcourt.md/pageview.php?l=en&idc=11).
- **S9 — 1995 judicial and constitutional-procedure legislation:** State Register,
  [Constitutional Jurisdiction Code 502-XIII](https://www.legis.md/cautare/getResults?lang=ru&doc_id=121232),
  [Law 514-XIII on Judicial Organization](https://www.legis.md/cautare/getResults?lang=ro&doc_id=119115), and
  [Law 544-XIII on the Status of Judges](https://www.legis.md/cautare/getResults?lang=ro&doc_id=16216).
- **S10 — 1996 institutional legislation and amendment:** State Register,
  [Parliamentary Rules 797-XIII](https://www.legis.md/cautare/getResults?lang=ro&doc_id=89066),
  [Law 833-XIII on Presidential Election](https://www.legis.md/cautare/getResults?lang=ro&doc_id=63532), and
  [Law 947-XIII on the Superior Council of Magistracy](https://www.legis.md/cautare/rezultate/111770);
  [Constitutional Amendment 957-XIII of 19 July 1996](https://nad.unimi.it/constitution-of-the-republic-of-moldova/)
  (official-text provenance noted at that source).
- **S11 — Party legislation, 1997 Electoral Code and 1998 restrictions:** official
  primary reproduction, [Law 718-XII of 17 September 1991 on Parties and Other
  Socio-Political Organizations, with the 1993 and 1998 amendments](https://www.refworld.org/sites/default/files/attachments/550996454.pdf);
  State Register, [Electoral Code 1381-XIII](https://www.legis.md/cautare/rezultate/18234);
  CEC/institutional history of party law, including Law 146-XIV of 30 September
  1998 requiring new registration restrictions and re-registration, in
  [Partide politice din Republica Moldova](https://alegeri.md/w/Partide_politice_din_Republica_Moldova).
- **S12 — 1999 International Treaties Act:** State Register,
  [Law 595-XIII](https://www.legis.md/cautare/getResults?doc_id=92552&lang=ro).
- **S13 — 2000 constitutional and presidential-selection reform:** State Register,
  [Constitutional Court Judgment 7 of 4 March 2016](https://www.legis.md/cautare/getResults?lang=ro&doc_id=91383),
  containing Law 1115-XIV, the failed 2000 parliamentary votes, the 2001, 2005,
  2009, and 2012 selections, and the invalidated implementing acts;
  [Constitution as amended through 2006](https://nad.unimi.it/constitution-of-the-republic-of-moldova/).
- **S14 — 2001 legislation:** State Register,
  [Law 780-XV on Legislative Acts](https://www.legis.md/cautare/getResults?lang=ro&doc_id=107726);
  [Constitution through 2003](https://natlex.ilo.org/dyn/natlex2/natlex2/files/download/41173/MDA41173%20Eng%202003.pdf),
  including Amendment 351-XV (rights, detention, and emergency restrictions).
- **S15 — 2002 amendments and 2003 Procuracy Act:** S14;
  State Register, [Law 118-XV on the Procuracy](https://www.legis.md/cautare/getResults?lang=ro&doc_id=28206) and
  [Law 1104-XV on the National Anticorruption Center](https://www.legis.md/cautare/rezultate/94966);
  party-reporting and liquidation amendment 1534-XV, identified in S11.
- **S16 — 2004 emergency legislation:** State Register,
  [Law 212-XIII on State of Emergency](https://www.legis.md/cautare/getResults?lang=ro&doc_id=27022).
- **S17 — 2005 electoral amendments:** [Electoral Code including the 22 July and
  4 November 2005 amendments](https://www.coe.int/en/web/venice-commission/-/electoral-code-of-moldova-of-21-november-1997-law-no.-1381-xiii-including-the-amendments-passed-on-22-july-and-4-november-2005-1),
  including Law 276-XVI and the CEC's five-year mandate.
- **S18 — 2006 constitutional amendment and parliamentary rules:** S13;
  State Register, [republished Parliamentary Rules under Law 430-XVI](https://www.legis.md/cautare/getResults?doc_id=131346&lang=ru).
- **S19 — 2007 Political Parties Act and party-finance operation:** State Register,
  [Law 294-XVI on Political Parties](https://www.legis.md/cautare/getResults?doc_id=134902&lang=ro);
  Promo-LEX, [*Political party financing in the Republic of Moldova: 2016
  Retrospective*](https://promolex.md/wp-content/uploads/2017/05/raport_EN_web.pdf),
  documenting the 2015 reform and first allocations from the third quarter of
  2016, CEC control, ordinary-party expenditure, and reporting.
- **S20 — 2008 electoral-access change:** Inter-Parliamentary Union,
  [April 2008 amendments raising the parliamentary allocation threshold from 4%
  to 6%](http://archive.ipu.org/parline-e/reports/arc/2215_09_apr.htm).
- **S21 — 2010 electoral amendment:** Inter-Parliamentary Union,
  [Law 119 of 18 June 2010 and subsequent allocation procedure](http://archive.ipu.org/parline-e/reports/arc/2215_10.htm).
- **S22 — 2011 electoral amendment:** [Electoral Code as amended through 1 April
  2011](https://www.refworld.org/legal/legislation/natlegbod/2010/104321);
  [Law 66-XVI identified in the UNCAC country review](https://www.unodc.org/documents/treaties/UNCAC/CountryVisitFinalReports/2016_03_08_Moldova_Final_Country_Report.pdf).
- **S23 — 2012 People's Advocate amendment:** official consolidated People's
  Advocate statute, [Law 1349-XIV with Law 187 of 11 July 2012](https://old2.ombudsman.md/wp-content/uploads/2018/10/s7.pdf).
- **S24 — 2013 institutional and finance legislation:** State Register,
  [Constitutional Court Judgment 18 of 2 June 2014](https://www.legis.md/cautare/getResults?doc_id=16367),
  invalidating Law 109 of 3 May 2013; State Register,
  [Judgment 9 of 21 May 2013 on Parliamentary Rules](https://www.legis.md/cautare/getResults?lang=ro&doc_id=14011);
  State Register, [Law 325 of 23 December 2013 on Professional Integrity
  Testing](https://www.legis.md/cautare/getResults?doc_id=94548&lang=ro).
- **S25 — 2014 electoral-access amendment and People's Advocate:** Venice Commission/OSCE,
  [ineligibility of persons connected to parties declared unconstitutional](https://odihr.osce.org/odihr/elections/moldova/555987);
  State Register, [Law 52 of 3 April 2014 on the People's Advocate](https://www.legis.md/cautare/getResults?lang=ro&doc_id=121241).
- **S26 — 2015 mixed public/private party-finance reform:** State Register,
  [Law 36 of 9 April 2015](https://www.legis.md/cautare/getResults?doc_id=90313);
  operative implementation in S19.
- **S27 — 2016 presidential restoration and implementing rules:** S13;
  [OSCE/ODIHR–Venice Commission joint opinion](https://www.osce.org/odihr/elections/moldova/246576);
  [OSCE Parliamentary Assembly observation statement](https://www.oscepa.org/en/documents/election-observation/election-observation-statements/moldova/statements-16/3427-2016-presidential);
  Law 256 of 25 November 2016 on the Prosecutor General's designation, identified
  in the [constitutional record](https://rm.coe.int/republic-of-moldova-en-opinion-16-reply/1680a2d9b3);
  State Register, [Law 133 of 17 June 2016 on declaration of assets and personal
  interests](https://www.legis.md/cautare/getResults?lang=ro&doc_id=94157);
  UN Women/IPU, [Law 71 of 14 April 2016 establishing 40% party-list and cabinet
  representation rules](https://www.unwomen.org/en/news/stories/2016/6/moldova-takes-historic-step-to-promote-gender-equality-in-politics).
- **S28 — 2017 constitutional, government, normative-act and electoral reforms:**
  Venice Commission, [Law 70 on the People's Advocate](https://www.coe.int/en/web/venice-commission/-/opinion-906);
  [Law 136 on Government](https://cis-legislation.com/document.fwx?rgn=98754);
  State Register, [Law 100 on Normative Acts](https://www.legis.md/cautare/getResults?lang=ro&doc_id=142658) and
  [Law 82 on Integrity](https://www.legis.md/cautare/getResults?doc_id=120706&lang=ro);
  Venice Commission, [Law 154 introducing the mixed electoral system](https://www.te.gob.mx/vota_elections/page/download/16416).
- **S29 — 2018 screened acts:** [Law 255 of 22 November 2018 amending
  disability terminology](https://md.lex7.com/paragraph_changes.php?&lex_id=809&doc_language=40&chapter=all&a_id=737&selected_date=2019-01-14&language=1);
  State Register, [Law 302/2018](https://www.legis.md/cautare/getResults?doc_id=109841&lang=ro).
- **S30 — 2019 mixed-system operation and PR restoration:** Inter-Parliamentary
  Union, [50 list-PR and 51 single-member seats in February 2019](https://data.ipu.org/parliament/MD/MD-LC01/election/MD-LC01-E20190224);
  International IDEA, [proportional representation re-enacted in August 2019](https://www.idea.int/node/126990).
- **S31 — Constitutional amendment inventory through 2021:** Lex7's reproduction
  of the State Register's [list of changing laws](https://md.lex7.com/list_of_changing_laws.php?lex_id=809&doc_language=40),
  showing no 2013 amendment, a 2018 amendment, and the 2016–2018 sequence.

## 1. Continuity and national-scope convention

MDA is one continuous panel country covering the Moldavian SSR's operative order,
1990 sovereignty, 1991 independence, the 1994 Constitution, the 2000 reform, and
later orders. The 1937 Ukrainian SSR Constitution included special provisions for
the Moldavian ASSR; the autonomous republic adopted its own constitution in 1938.
The union-republic Moldavian SSR adopted its constitution in 1941. Those are
pre-period antecedents, not events redated into 1945. The amended 1948 text and
the 1978 replacement are screened within the same series (S3). The 1978
Constitution is an accepted replacement, not a new panel country.

USSR-to-Moldova succession does not import USSR or RUS events mechanically. The
1936 and 1977 all-Union constitutions and 1988–1990 all-Union reforms are context.
Republican acts enter when they directly govern Moldova's own national political
access or authority. The 1978 republican constitution, 1981 judicial acts, 1989
provisional association registration and language measures, 1990 sovereignty and
presidency, and 1991 independence and presidential-selection law are separately
assessed. After 1991 the panel follows the Republic of Moldova, not USSR/RUS.

Formal ones require a new general rule directly governing national political
access or authority. Local government, Gagauz/Transnistrian status, symbols,
language and other rights, economic/social policy, technical administration,
individual succession and failed proposals do not qualify alone. Court judgments
operating existing authority are operative evidence, not automatically new formal
rules. Formal dating uses the act's promulgation or formal entry into force.
Structural coding separately requires two different effective dimensions with
`end_year - start_year <= 2`, a legal anchor and operative evidence for each.

## 2. Accepted formal-event ledger

“Non-event” means CCP records no constitutional event in a covered year. Multiple
acts in one year collapse to one annual ID.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-MDA-01 | 1978 | Content-only new system, evntid 3279; no chronology coverage | Replacement Moldavian SSR Constitution supplied national franchise/candidacy, Supreme Soviet selection and authority, executive composition, judicial selection, procuracy and amendment rules | S1–S3 |
| RC-MDA-02 | 1981 | No CCP coverage | Law 1351-X supplied general judicial organization and court formation; companion Law 1352-X supplied election of district/town courts | S4 |
| RC-MDA-03 | 1989 | No CCP coverage | Provisional registration decree created a general route for citizens' alternative political associations to acquire legal status and compete nationally; language-law components are separately excluded | S5 |
| RC-MDA-04 | 1990 | No CCP coverage | Sovereignty declaration allocated supreme legal authority to the republic; Law 64 reorganized the national government; establishment of the presidency changed executive selection and authority | S5, S6 |
| RC-MDA-05 | 1991 | Amendment, evntid 3280 (imputed) | Independence Law 691 established the successor national order; Law 720 supplied universal, equal, direct, secret presidential selection; Law 718 governed establishment, registration, operation and dissolution of national political parties | S1, S2, S6, S7, S11 |
| RC-MDA-06 | 1992 | CCP non-event | Law 902-XII supplied the unified Procuracy's national legal-supervision authority | S15 |
| RC-MDA-07 | 1993 | Amendment, evntid 3281 (imputed) | Law 1609 supplied national parliamentary franchise, candidacy, PR-list competition, allocation thresholds and seat-selection rules; amendments to Law 718 changed national party rules | S1, S2, S7, S11 |
| RC-MDA-08 | 1994 | New, evntid 675 | Replacement Constitution created national executive/legislative selection, tenure, succession/removal, emergency/decree and checking rules, including a two-consecutive-term presidential limit and Constitutional Court; Law 317 supplied general constitutional jurisdiction; Law 39 supplied deputy status and Law 312 supplied the Court of Accounts' national audit authority | S1, S2, S8 |
| RC-MDA-09 | 1995 | CCP non-event | Constitutional Jurisdiction Code supplied standing, review and decision procedure; judicial-organization and judges statutes supplied court formation, appointment, tenure and qualification rules | S9 |
| RC-MDA-10 | 1996 | Amendment, evntid 1858 | Amendment 957 changed initial judicial tenure from ten to five years; Parliamentary Rules supplied substantive organization/checking; Law 833 supplied direct presidential selection; Law 947 created an independent judicial-governance body | S1, S2, S10 |
| RC-MDA-11 | 1997 | CCP non-event | Unified Electoral Code supplied parliamentary/presidential selection, national party/list thresholds, campaign finance and general CEC composition/authority | S11 |
| RC-MDA-12 | 1998 | CCP non-event | Law 146-XIV changed national party registration, imposed new restrictions and required existing parties to re-register | S11 |
| RC-MDA-13 | 1999 | CCP non-event | International Treaties Act allocated national treaty initiation, negotiation, signature, entry-into-force, implementation and parliamentary-consent authority | S12 |
| RC-MDA-14 | 2000 | Amendment, evntid 1859 | Law 1115-XIV transferred presidential selection from citizens to Parliament by a 3/5 vote, changed eligibility, dissolution, removal and other executive/checking rules; implementing presidential-selection and electoral acts supplied the general procedure | S1, S2, S13 |
| RC-MDA-15 | 2001 | Amendment excluded; separate statute | Law 780-XV supplied general hierarchy, legal effect, initiation, drafting, interpretation and termination of national legislative acts, including executive and parliamentary instruments | S14 |
| RC-MDA-16 | 2002 | Amendment, evntid 1861 (three official laws) | Amendment 1470-XV changed parliamentary incompatibilities/immunity; 1471-XV reorganized the national judicial system; party amendment 1534-XV changed annual membership reporting and liquidation grounds; Law 1104 supplied the National Anticorruption Center's general investigation and checking authority | S1, S2, S11, S14, S15 |
| RC-MDA-17 | 2003 | Amendment, evntid 676 | Amendment 344-XV added the Gagauz People's Assembly to national legislative initiative and revised autonomous-authority provisions; Law 118-XV supplied the Procuracy's general organization and legal-supervision authority | S1, S2, S14, S15 |
| RC-MDA-18 | 2004 | CCP non-event | Law 212-XIII supplied general emergency declaration, parliamentary confirmation, emergency administration, election postponement and public-authority rules | S16 |
| RC-MDA-19 | 2005 | CCP non-event | Electoral amendments, including Law 276-XVI, changed the CEC's general mandate and electoral administration/selection rules | S17 |
| RC-MDA-20 | 2006 | Amendment, evntid 3696 | Amendment 185-XVI changed judicial organization, judicial/Constitutional Court appointment and national executive/checking provisions in addition to excluded rights provisions; Law 430-XVI republished substantive Parliamentary Rules | S1, S2, S13, S18 |
| RC-MDA-21 | 2007 | CCP non-event | Replacement Political Parties Act supplied general establishment, nationwide organization, registration, operation, finance, suspension and liquidation rules; related electoral amendments adjusted national competition | S19 |
| RC-MDA-22 | 2008 | CCP non-event | April electoral amendments raised the national parliamentary allocation threshold from 4% to 6%, directly changing party/list access to mandates | S20 |
| RC-MDA-23 | 2010 | CCP non-event | Law 119 changed national parliamentary allocation, undistributed-mandate and electoral-administration rules | S21 |
| RC-MDA-24 | 2011 | CCP non-event | Law 66-XVI changed national electoral/campaign rules and voting access, including overseas electoral arrangements | S22 |
| RC-MDA-25 | 2012 | CCP non-event | Law 187 amended the national People's Advocate's statutory status and checking authority | S23 |
| RC-MDA-26 | 2013 | Chronology-only amendment; separate statutes | Law 101 changed substantive Parliamentary Rules; Law 325 created national professional-integrity testing and eligibility/checking consequences for public agents and institutions | S24 |
| RC-MDA-27 | 2014 | CCP non-event | Electoral amendment added national ineligibility grounds for persons connected to parties declared unconstitutional; Law 52 supplied the People's Advocate's general status and checking authority | S25 |
| RC-MDA-28 | 2015 | CCP non-event | Law 36 introduced annual state-budget subsidies to continuing political parties, allocations based on national parliamentary and local electoral performance, CEC financial control and sanctions | S19, S26 |
| RC-MDA-29 | 2016 | Amendment, evntid 10080 (imputed) | Judgment 7 voided unconstitutional parts of the 2000 reform and restored direct presidential election; Law 256 changed designation of the Prosecutor General; Law 71 changed party-list/cabinet representation and Law 133 supplied asset/interest declaration and integrity-control rules | S1, S2, S27 |
| RC-MDA-30 | 2017 | Amendment, evntid 10240 (imputed) | Law 70 constitutionalized the People's Advocate's status and role; Law 136 supplied general government formation/accountability; Law 100 supplied hierarchy and effect of national instruments; Law 154 introduced mixed parliamentary selection; Law 82 supplied public-sector integrity responsibilities and checking | S1, S2, S28 |
| RC-MDA-31 | 2019 | CCP non-event | August legislation abolished the mixed system and restored nationwide list proportional representation for future parliamentary elections | S30 |

All other years have `regime_change = 0`.

## 3. Complete CCP-event disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1978 new system, content evntid 3279 | **Accepted — RC-MDA-01.** Content-only event, preserved despite missing chronology coverage; replacement republican constitution qualifies directly |
| 1991 amendment, evntid 3280 | **Accepted through separate statutes — RC-MDA-05.** Content is wholly imputed from 1978. Official independence and direct-presidential-election acts independently establish the annual positive; no imputed field is treated as proof of amendment content |
| 1993 amendment, evntid 3281 | **Accepted through separate statute — RC-MDA-07.** Content is wholly imputed from 1978. Official Law 1609 supplies national parliamentary selection/access and independently establishes the annual positive |
| 1994 new, evntid 675 | **Accepted — RC-MDA-08:** replacement national executive, legislature, electoral, emergency and checking rules |
| 1996 amendment, evntid 1858 | **Accepted — RC-MDA-10:** substantive judicial tenure/governance change; same annual ID covers separate institutional statutes |
| 2000 amendment, evntid 1859 | **Accepted — RC-MDA-14:** parliamentary presidential selection and altered executive/checking authority |
| 2001 amendment, evntid 1860 | **CCP amendment excluded; annual positive through separate statute — RC-MDA-15.** Amendment 351-XV concerns capital punishment, detention and rights restrictions, not a direct national political-access/authority rule. Law 780 independently qualifies |
| 2002 amendment, evntid 1861 | **Accepted in part — RC-MDA-16.** Law 1469-XV on citizenship/asylum is excluded; Laws 1470-XV (parliamentary incompatibility/immunity) and 1471-XV (judicial system) qualify; party amendment 1534-XV also qualifies |
| 2003 amendment, evntid 676 | **Accepted — RC-MDA-17:** national legislative initiative and judicial/checking changes; local-autonomy components alone are excluded; Procuracy Act independently qualifies |
| 2006 amendment, evntid 3696 | **Accepted — RC-MDA-20:** judicial organization/appointment and executive/checking changes qualify; rights-only components are excluded |
| 2013 amendment, chronology evntid 10431; content absent | **Chronology label not sustained, annual positive through separate statutes — RC-MDA-26.** The official amendment inventory contains no 2013 constitutional amendment. Laws 101 and 325 nevertheless independently establish a qualifying formal year |
| 2016 amendment, evntid 10080 (imputed) | **Accepted — RC-MDA-29:** binding Court judgment restored direct election; Law 256 separately changed Prosecutor General designation |
| 2017 amendment, evntid 10240 (imputed) | **Accepted — RC-MDA-30:** Law 70 added the People's Advocate's constitutional checking status; separate qualifying statutes collapse into the same year |
| 2018 amendment, chronology evntid 10337; content absent | **Excluded — annual zero.** Law 255 only substitutes “disability” terminology in social-rights provisions and supplies no national political-access/authority rule. Law 302 concerns electoral-staff remuneration/administration and is technical. The 2017 mixed-system rule is not redated to 2018 |

This accounts for all 13 chronology events and the content-only 1978 event. Every
CCP non-event year and the missing-coverage years were separately screened for
national electoral, party/party-finance, constitutional/judicial, emergency and
parliamentary-checking instruments.

## 4. Pre-1991 and other screened candidates rejected

| Act/window | Determination |
|---|---|
| 1937 Ukrainian SSR and 1938 Moldavian ASSR constitutions; 1941 Moldavian SSR Constitution | Pre-period antecedents and the operative union-republic baseline. No event is redated into 1945 (S3) |
| 1948 amended Moldavian SSR text | Screened as the pre-1978 baseline. The source establishes an amended text, but no independent new national political rule beyond the continuing Soviet order was established on the sources reviewed; it is not coded merely because an amended edition exists (S3) |
| 1945–1977 all-Union acts | Assessed for direct republican relevance and not copied from USSR/RUS. Central all-Union changes alone are not MDA events. The 1978 republican replacement is independently accepted (S3) |
| 1980 lawyers' regulation and district-court administration | Professional/routine judicial administration excluded. The general 1981 judicial-organization and court-election statutes are accepted separately (S4) |
| 1989 state-language and alphabet legislation | General language/rights content, without direct national voting, candidacy, party, selection or checking change; the separate provisional association registration decree is accepted (S5) |
| 1990 state flag, emblem, symbols and renaming | Symbols/renaming without a new national political rule; sovereignty, government and presidency are accepted independently (S5, S6) |
| 1991 republic name change, state anthem, symbols, citizenship | Name/symbols/citizenship alone do not meet the national-content test. The independence and presidential-selection instruments control the positive year (S6, S7) |
| 1993 draft Constitution and constitution-making procedure | Drafts and procedure, not a replacement general rule. Official Law 1609 controls the annual positive; the 1994 Constitution is the actual replacement (S7, S8) |
| 1994 deputy-status and Court of Accounts legislation | Already covered by the annual constitutional/institutional event; no extra annual ID |
| 1995–1999 individual judicial/CEC appointments and elections | Individual officeholding and operation under existing rules, not new general rules |
| 2001 Amendment 351-XV | Capital punishment, detention, correspondence and rights restrictions; excluded under the rights-only boundary (S14) |
| 2002 Amendment 1469-XV | Citizenship, extradition and asylum rights, not direct national access/authority; Laws 1470/1471 qualify separately (S14) |
| 2003 local-autonomy and Gagauz provisions | Excluded when standing alone; the same amendment's national legislative-initiative change and the Procuracy Act qualify (S14, S15) |
| 2005 draft party-finance law | Failed proposal; the durable annual-subsidy mechanism was first enacted in 2015 and first paid in 2016 (S19) |
| 2008–2009 presidential deadlock and elections | Individual failed/successful selection under existing rules, not a new general rule; the 2008 threshold change is separately accepted (S13, S20) |
| 2010 referendum on direct presidential election | Failed turnout and failed proposal; no new general rule. Law 119 independently qualifies (S13, S21) |
| 2012 presidential selection | Operation of the 2000 rule and operative corroboration for PS-MDA-04, not a new annual event (S13) |
| 2013 Constitutional Court Judgment 36 on language | Interpretation of existing constitutional/independence language, not a new general national political rule; the separate statutes in RC-MDA-26 control the positive year |
| 2013 Law 109 on Constitutional Court jurisdiction | **Excluded:** the President did not promulgate it and returned it to Parliament. It is a failed proposal rather than an operative formal act. The 2014 judgment invalidating it applies existing review authority and is not a separate formal event (S24) |
| 2016 Constitutional Court Judgment 7 and Law 256 | Both are recorded in the same annual event. The judgment is also direct operative evidence for restoring electoral control, not treated as creating a new judicial-check dimension (S27) |
| 2017 People's Advocate operation and mixed-system constituency preparation | Existing institutional operation and administrative preparation corroborate effectiveness but do not add annual formal events; Law 70 and Law 154 are the formal acts (S28) |
| 2018 Law 255 and Law 302 | Rights terminology and technical electoral-staff remuneration/administration respectively; neither meets the national-content test (S29) |
| 2019 Constitutional Court and government-formation disputes | Operation/contestation of existing constitutional checks, not a new general rule; the PR-restoration statute independently qualifies (S30) |

## 5. Accepted StructuralChange episodes

### PS-MDA-01 — process interval [1989,1990], effective pair 1989–1990, principal year 1990

**Confidence: medium-high. Direction: greater independent representation and
institutional separation within the continuing union-republic framework.**

#### Dimension (b): independence of representation — alternative associations admitted

- **Legal/institutional anchor:** the 25 August 1989 provisional decree supplied
  general registration of citizens' public associations (S5).
- **Effective date:** **1989**, when the first alternative social-political
  organizations were registered; the new representative competition operated in
  the February–March 1990 elections.
- **Operative evidence:** the CEC history records the first four alternative
  organizations registered on 26 October 1989 and the subsequent multi-candidate
  1990 elections. Actual party/opposition admission, rather than seat shares,
  supplies the dimension; the election corroborates implementation (S5).

#### Dimension (a): separation/allocation of authority — sovereign republic and presidency

- **Legal anchors:** Declaration of Sovereignty No. 148-XII asserted republican
  legal supremacy; Law 64 reorganized the national government; the September 1990
  presidential instrument created a new national executive office (S5, S6).
- **Effective date:** **1990**.
- **Operative evidence:** Parliament operated under the new order, adopted the
  sovereignty and government instruments, and selected Mircea Snegur as the first
  President on 3 September 1990 (S5, S6).

The effective pair satisfies `1990 - 1989 = 1`. The 1990 presidential term limit
or later elections are not needed for this episode. **Alternative:** no earlier
principal year is defensible because the new sovereign/presidential allocation was
not operative before 1990; using the first 1989 registration alone would leave only
one dimension.

### PS-MDA-02 — process interval [1990,1991], effective pair 1991–1991, principal year 1991

**Confidence: high. Direction: successor-state institutional independence and
new direct electoral control over presidential continuity.**

#### Dimension (a): separation/allocation of authority — independent national order

- **Legal anchors:** the 1990 sovereignty declaration and Law 691-XII of
  27 August 1991 (S6).
- **Effective date:** **1991**, when independence was proclaimed and operated as
  the successor order.
- **Operative evidence:** Parliament adopted the declaration by nominal vote and
  used it as the controlling national act. This is a new independence order, not
  persistence of the 1990 sovereignty formulation or a copied USSR event (S6).

#### Dimension (d): control of rulers — direct presidential electoral control

- **Legal anchor:** Law 720-XII of 18 September 1991 replaced selection by the
  legislature with universal, equal, direct, secret presidential election (S7).
- **Effective date:** **1991**, when the self-executing selection rule became law.
- **Operative evidence:** the 8 December 1991 presidential election was held under
  that rule. The election corroborates implementation but does not supply the
  dimension or move the threshold date (S7).

Both dimensions were effective in 1991, so the effective pair satisfies
`1991 - 1991 = 0`; 1990 remains the start of the process interval. PS-MDA-02 rests
on independence and the new direct electoral control, not on rolling persistence of
PS-MDA-01.
**Alternative:** dating implementation to the December 1991 election produces the
same principal year and no endpoint change.

### PS-MDA-03 — process interval [1994,1994], effective pair 1994–1994, principal year 1994

**Confidence: high. Direction: a new separated constitutional order with direct
presidential continuity constrained by a two-consecutive-term limit.**

#### Dimension (a): separation/checking — new institutional allocation operating

- **Legal anchors:** the 1994 Constitution allocated legislative, executive and
  judicial authority and created the Constitutional Court; Law 317 supplied its
  general jurisdiction (S8).
- **Effective date:** **27 August 1994**.
- **Operative evidence:** the new order governed the Parliament, President and
  Government, and the Constitutional Court was established on 23 February 1995.
  The court's later operation corroborates the institutional change; the annual
  threshold uses the Constitution's own effective allocation, not the later court
  year (S8).

#### Dimension (d): control of rulers — self-executing two-term limit

- **Legal anchor:** original Article 80(4) limited a person to no more than two
  consecutive presidential terms (S8).
- **Effective date:** **27 August 1994**.
- **Operative evidence:** the prohibition immediately changed legal capacity for
  presidential continuity. It required no later election to become effective;
  direct presidential selection operated subject to it (S8).

The effective pair satisfies `1994 - 1994 = 0`. No alternative endpoint is needed:
the episode rests on the Constitution's institutional allocation and term limit,
not solely on the court's 1995 establishment.

### PS-MDA-04 — process interval [2000,2000], effective pair 2000–2000, principal year 2000

**Confidence: high. Direction: concentration of selection and checking authority
in the parliamentary executive and removal of direct electoral control.**

#### Dimension (a): separation/allocation of authority — parliamentary-selection and checking reform

- **Legal anchor:** Law 1115-XIV of 5 July 2000 gave Parliament presidential
  selection by a 3/5 vote and changed presidential eligibility, dissolution,
  removal and associated executive/checking authority (S13).
- **Effective date:** **28 July 2000**, on publication.
- **Operative evidence:** Parliament actually attempted presidential selection in
  December 2000, dissolved after failure, and selected the President under the new
  rule in April 2001. These events demonstrate operation; they do not move the
  formal capacity's effective year (S13).

#### Dimension (d): control of rulers — removal of direct electoral control

- **Legal anchor:** the same amendment replaced citizens' direct vote with
  parliamentary selection, removing the existing electoral control over executive
  continuity (S13).
- **Effective date:** **28 July 2000**.
- **Operative evidence:** the self-executing rule immediately changed who could
  select the President and the legal continuity mechanism. Subsequent indirect
  elections corroborate but do not create this dimension (S13).

The effective pair satisfies `2000 - 2000 = 0`. The dimensions are distinct:
institutional allocation/checking is not merely a restatement of the removed
popular electoral control. No 2001 alternative is required.

### PS-MDA-05 — process interval [2015,2016], effective pair 2016–2016, principal year 2016

**Confidence: medium-high. Direction: mixed party–state integration through
rule-based multiparty financing, alongside restored direct electoral control. The
Constitutional Court's 2016 reasoning is recorded without treating the decision as
a new checking dimension.**

#### Dimension (c): party–state relationship — first annual financing of permanent parties

- **Legal anchor:** Law 36 of 9 April 2015 introduced annual state-budget
  subsidies to continuing parties based on parliamentary and local electoral
  performance, with recurring CEC reporting/control (S26).
- **Effective date:** **third quarter of 2016**, when the new rule first operated
  through actual allocations (S19).
- **Operative evidence:** S19 documents first-time subsidies beginning in that
  quarter, their use for permanent offices, staff and ordinary party activities,
  monthly reporting and CEC financial oversight. The beneficiaries are durable
  party organizations, support is rule-based and recurring, and payments occurred.
  Direction is mixed integration, not simple party–state separation.

#### Dimension (d): control of rulers — direct presidential election restored

- **Legal anchors:** Constitutional Court Judgment 7 of 4 March 2016 voided the
  unconstitutional parliamentary-selection provisions and revived the original
  direct-election rules; Law 256 and electoral amendments supplied related
  national rules (S27).
- **Effective date:** **4 March 2016**, when the judgment took effect.
- **Operative evidence:** the self-executing restoration immediately changed legal
  capacity for presidential selection. The October–November 2016 direct election
  corroborates implementation but does not supply the dimension or move the date
  (S27).

The effective pair satisfies `2016 - 2016 = 0`. The 2007 Political Parties Act did
not itself create annual public subsidies; S19 identifies the 2015 reform as the
switch from exclusively private to mixed funding. The new 2016 dimension is not
the persistence of campaign reimbursement. **Alternative:** if the restored direct
electoral control is dated to Law 256 on 25 November 2016 rather than Judgment 7
on 4 March, the principal year remains 2016 and the effective pair is unchanged.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1981 | Soviet constitutional replacements and 1981 judicial legislation | Formal national changes, but the continuing party-state monopoly supplies no independently demonstrated second effective dimension; no structural episode |
| 1989–1990 `(a)+(c)` alternative | Association registration and sovereign/presidential institutions | The supported episode is `(a)+(b)`. Ending party monopoly is corroboration, not a second reason to relabel or duplicate the threshold |
| 1990–1991 before direct election | Plural associations and sovereignty | PS-MDA-01 was already complete. PS-MDA-02 requires the new independence order and new direct electoral control, not persistence of the earlier transformation |
| 1991–1994 party law and elections | Party registration, 1991 direct election, 1993 PR rules and 1994 Constitution | Elections and party operations under existing rules do not create a new dimension. PS-MDA-03 begins with the new 1994 institutional allocation and term limit |
| 1994–1996 | Constitutional Court, judicial-tenure and parliamentary reforms | Repeated checking/judicial changes remain dimension (a); no independently effective different pair before 2000 |
| 1997–1999 | Unified Electoral Code, party re-registration and treaty authority | Electoral administration/checking and party-access restrictions do not supply two different effective dimensions. No term-limit change or new party–state integration |
| 2000–2003 | Parliamentary-selection reform, rights amendments, legislative acts, judicial and party changes | PS-MDA-04 was complete in 2000. Later rights-only amendments, routine administration and repeated (a) changes do not establish a new pair |
| 2004–2008 | Emergency law, CEC changes, 6% threshold, Political Parties Act | Emergency text is not shown actually reallocating authority in operation. Threshold/party-registration changes belong to (b), while electoral/judicial administration remains (a); no new durable party-finance dimension yet |
| 2008–2010 | Higher threshold and Law 119 allocation changes | Threshold access is (b), but seat arithmetic alone is not additional (b). Electoral administration is (a); no different effective pair |
| 2011–2015 | People's Advocate, Constitutional Court, parliamentary and campaign-finance changes | Repeated checking is (a), candidate/campaign finance is not durable permanent-party integration, and annual permanent-party subsidies first operate in 2016 |
| 2016–2019 | Restored direct election, constitutional ombudsman, normative acts, Government Act, mixed electoral system and PR restoration | PS-MDA-05 was complete in 2016. The mixed system supplies effective (b) in 2019, but the other acts do not demonstrate a new second effective dimension: party subsidies persist, ombudsman powers operate under existing rules, and the normative-act/government frameworks do not show a new effective checking reallocation. No 2019 episode |

## 7. Annual-file construction and interpretation

The MDA rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows from 1945 through 2019:

- `regime_change = 1` for the 31 ledger years, otherwise 0;
- `structural_change = 1` only in 1990, 1991, 1994, 2000 and 2016;
- `regime_event_id` carries the sequential annual RC-MDA ID and is empty in formal
  zero years;
- `structural_episode_id` appears only in each episode's principal threshold year
  and is empty elsewhere.

A formal one records a new general national rule, not democratic completion.
A structural one records the second effective dimension of a specific episode.
Later persistence, elections, court decisions and officeholder succession do not
create additional annual events.

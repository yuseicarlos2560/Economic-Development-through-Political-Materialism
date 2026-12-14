# Spain Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** Annual rows are merged into
`data_clean/regime_structural.csv`. No economic outcome, V-Dem, Polity, or CHISOLS
evidence was used.

## Result

- `RegimeChange = 1` in **24 country-years**: 1945, 1947, 1958, 1967,
  1976–1978, 1979–1982, 1984, 1985, 1987, 2001–2003, 2006, 2007,
  2011–2013, 2015, and 2018.
- `StructuralChange = 1` in **1977, 1980, and 1987 only**, for
  **PS-ESP-01 [1976,1978]**, **PS-ESP-02 [1978,1980]**, and
  **PS-ESP-03 [1985,1987]**, respectively.
- CCP has seven in-window events. Four are accepted in their CCP year; the
  succession-law event dated 1946 by CCP is accepted in the official year 1947;
  the 1992 and 2011 amendments are excluded on legal content. A separate 2011
  organic law nevertheless makes 2011 a positive formal year.
- The calibration's 1977 threshold is retained, but its original `(c)+(d)`
  rationale is replaced by `(c)+(a)`. Party registration and dismantling of the
  Movement establish (c); the constituted, judicially led electoral administration
  establishes (a). Elections and the 1982 alternation are corroboration only.

The annual calibration file is `data_clean/regime_structural.csv`.

## Source register

S1 supplies the CCP candidate chronology, including its non-events. For CCP events,
the cited BOE/legal source decides content. For non-CCP events, S1 records that CCP
is not the authority for the event and the official text supplies the legal basis.

- **S1 — Comparative Constitutions Project, Chronology v6, Spain rows:** local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; project site
  https://comparativeconstitutionsproject.org/ . Content file checked with
  `read_stata(..., convert_categoricals=False)`:
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`.
- **S2 — BOE, Fuero de los Españoles, 17 July 1945:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1945-7244
- **S3 — BOE, National Referendum Law, 22 October 1945:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1945-10289
- **S4 — BOE, Law of Succession to the Headship of State, 26 July 1947:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1947-7395 ; official PDF:
  https://www.boe.es/gazeta/dias/1947/07/27/pdfs/A04238-04239.pdf
- **S5 — BOE, Fundamental Laws, including Principles of the National Movement,
  17 May 1958:** https://www.boe.es/buscar/doc.php?id=BOE-B-1958-7949 ;
  consolidated official compilation:
  https://www.boe.es/buscar/doc.php?id=BOE-A-1967-40312
- **S6 — BOE, Organic Law of the State 1/1967, 10 January 1967:**
  https://www.boe.es/diario_boe/txt.php?id=BOE-A-1967-5 ; Family Representation
  Law 26/1967: https://www.boe.es/buscar/doc.php?id=BOE-A-1967-10931
- **S7 — BOE, Law 21/1976 on Political Association:**
  https://www.boe.es/diario_boe/txt.php?id=BOE-A-1976-11502
- **S8 — BOE, Law 1/1977 for Political Reform:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1977-165
- **S9 — BOE, Royal Decree-Law 12/1977 on political association:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1977-3663
- **S10 — BOE, Royal Decree-Law 20/1977, Electoral Rules:**
  https://www.boe.es/diario_boe/txt.php?id=BOE-A-1977-7445
- **S11 — BOE, Royal Decree-Law 23/1977, restructuring Movement organs:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1977-8855
- **S12 — BOE, 2 April 1977 resolution publishing the definitively constituted
  Central Electoral Board:** https://www.boe.es/boe/dias/1977/04/04/pdfs/A07524-07525.pdf
- **S13 — Central Electoral Board, official 1977 decisions and consultations:**
  http://www.juntaelectoralcentral.es/cs/jec/doctrina?idsesion=625&anyosesion=1977
- **S14 — BOE, 7 April 1977 order implementing the judgment in the Communist Party
  registration case:** https://www.boe.es/boe/dias/1977/04/09/pdfs/A07837-07837.pdf
- **S15 — BOE, 1978 Constitution:**
  https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229
- **S16 — BOE, Law 54/1978 on Political Parties:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1978-29843
- **S17 — BOE, operative party-finance appropriations:** Law 12/1979,
  https://www.boe.es/buscar/doc.php?id=BOE-A-1979-23764 ; Law 20/1980,
  https://www.boe.es/buscar/doc.php?id=BOE-A-1980-8782
- **S18 — BOE, Organic Law 2/1979 on the Constitutional Court:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1979-23709
- **S19 — Constitutional Court, official institutional history:** first judges in
  February 1980, solemn constitution on 12 July, first jurisdictional order on
  11 August 1980, and first judgment on 26 January 1981:
  https://www.tribunalconstitucional.es/es/tribunal/historia/Paginas/Tribunal-Constitucional-de-Espania.aspx
- **S20 — BOE, Organic Law 1/1980 on the General Council of the Judiciary:**
  https://www.boe.es/diario_boe/txt.php?id=BOE-A-1980-720 ; Organic Law 2/1980
  on national referendums: https://www.boe.es/buscar/doc.php?id=BOE-A-1980-1564
- **S21 — BOE, Organic Law 3/1981 on the Ombudsman:**
  https://www.boe.es/diario_boe/txt.php?id=BOE-A-1981-10325 ; Organic Law 4/1981
  on alarm, emergency, and siege: https://www.boe.es/buscar/doc.php?id=BOE-A-1981-12774
- **S22 — BOE, Organic Law 2/1982 on the Court of Audit:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1982-11584
- **S23 — BOE, Organic Law 3/1984 on popular legislative initiative:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1984-7249
- **S24 — BOE, Organic Law 5/1985, General Electoral Regime:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1985-11672
- **S25 — BOE, Organic Law 6/1985 on the Judiciary:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1985-12666 ; CGPJ institutional history:
  https://www.poderjudicial.es/cgpj/es/Poder-Judicial/Consejo-General-del-Poder-Judicial/Informacion-Institucional/Historia-del-CGPJ/
- **S26 — BOE, 16 October 1985 appointments on congressional and Senate proposals:**
  Royal Decree 1881/1985, https://www.boe.es/diario_boe/txt.php?id=BOE-A-1985-21400 ;
  Royal Decree 1882/1985, https://www.boe.es/diario_boe/txt.php?id=BOE-A-1985-21401 ;
  the reconstituted Council's 1986 operating regulation:
  https://www.boe.es/buscar/doc.php?id=BOE-A-1986-10872
- **S27 — BOE, Organic Law 3/1987 on party financing:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1987-15276 ; official audit record
  referring to the 1987 fiscalization: https://www.boe.es/boe/dias/1994/02/10/pdfs/D00001-00038.pdf
- **S28 — BOE, Organic Law 2/2001 on CGPJ composition:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-2001-12535
- **S29 — BOE, Organic Law 6/2002 on Political Parties:**
  https://www.boe.es/diario_boe/txt.php?id=BOE-A-2002-12756
- **S30 — BOE, Organic Law 1/2003, including national party finance and eligibility:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-2003-4923
- **S31 — BOE, Organic Law 4/2006 reforming popular legislative initiative:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-2006-9290
- **S32 — BOE, Organic Law 8/2007 on party financing:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-2007-13022
- **S33 — BOE, Organic Law 3/2011 on candidacies, eligibility, and national office:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-2011-1640
- **S34 — BOE, Organic Law 5/2012 reforming party financing:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-2012-13123
- **S35 — BOE, Organic Law 4/2013 reforming the CGPJ:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-2013-7061
- **S36 — BOE, Organic Law 3/2015 on party-finance control:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-2015-3441 ; Organic Law 15/2015 on
  execution of Constitutional Court resolutions:
  https://www.boe.es/buscar/doc.php?id=BOE-A-2015-11160
- **S37 — BOE, Organic Law 2/2018 restoring suffrage regardless of disability:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-2018-16672
- **S38 — BOE, 1992 constitutional amendment:**
  https://www.boe.es/buscar/doc.php?id=BOE-A-1992-20403 ; 2011 constitutional
  amendment: https://www.boe.es/buscar/doc.php?id=BOE-A-2011-15210
- **S39 — BOE, individual succession under existing rules:** Law 62/1969,
  https://www.boe.es/buscar/doc.php?id=BOE-A-1969-915 ; Organic Law 3/2014,
  https://www.boe.es/buscar/doc.php?id=BOE-A-2014-6476

## 1. Revised national-scope rule applied to Spain

The Franco Fundamental Laws were an authoritative, uncodified constitutional order.
A CCP non-event therefore does not establish formal continuity. Conversely, CCP's
label `amendment` does not establish qualifying content. The act must directly change
national voting or candidacy, national party registration/competition, selection,
composition, tenure, succession or removal of national executive or legislative
officers, national emergency/decree authority, or checks among national institutions.

For the post-1978 statutory screen, an organic act must supply a new general national
rule, not merely implement an already complete rule through routine administration.
Subnational devolution, local voting, rights or policy, fiscal settings, ordinary
court/electoral procedure, technical changes, individual appointments, and individual
succession are excluded. Mixed acts qualify through a substantive national component.
Multiple acts in one year collapse to one annual event.

## 2. Accepted formal-event ledger

| Event | Year | Formal act and qualifying national content | Sources |
|---|---:|---|---|
| RC-ESP-01 | 1945 | Fuero art. XVII's national corporatist representative participation and the Referendum Law's direct national approval of fundamental legislation | S1, S2, S3 |
| RC-ESP-02 | 1947 | Succession Law arts. 1–15: monarchy, regency, Council of the Realm, head-of-state succession/incapacity, and referendum requirement for fundamental-law revision | S1 (1946 date corrected), S4 |
| RC-ESP-03 | 1958 | Principles of the National Movement: national political organization and binding principles structuring authority and legislation | S1, S5 |
| RC-ESP-04 | 1967 | Organic Law of the State: head of state/government, Cortes, Council of the Realm, national institutions, and direct family representation; Law 26/1967 implements that representation | S1, S6 |
| RC-ESP-05 | 1976 | Law 21/1976: national political association, registration, candidacy support, public subsidy authority, and judicial suspension/dissolution | S1 (non-event), S7 |
| RC-ESP-06 | 1977 | Law 1/1977: elected bicameral Cortes, universal direct secret suffrage and legislative authority; RDL 12/1977: party registration/judicial guarantees; RDL 20/1977: national electoral selection and administration; RDL 23/1977: Movement/state political apparatus | S1 (non-event), S8–S11 |
| RC-ESP-07 | 1978 | Constitution: national monarchy, Cortes, government, emergency powers, judiciary and constitutional adjudication; Law 54/1978: national party creation, registration, dissolution and annual financing | S1, S15, S16 |
| RC-ESP-08 | 1979 | LOTC: composition, appointment, tenure, powers and procedures of national constitutional adjudication | S1 (non-event), S18 |
| RC-ESP-09 | 1980 | LO 1/1980: CGPJ selection, tenure and national judicial-governance powers; LO 2/1980: general national referendum rules | S1 (non-event), S20 |
| RC-ESP-10 | 1981 | LO 3/1981: parliamentary appointment and investigative authority of the Ombudsman; LO 4/1981: national emergency powers and parliamentary controls | S1 (non-event), S21 |
| RC-ESP-11 | 1982 | LO 2/1982: Court of Audit composition and supreme public-sector audit/jurisdictional authority | S1 (non-event), S22 |
| RC-ESP-12 | 1984 | LO 3/1984: direct national popular legislative initiative and its admission/signature rules | S1 (non-event), S23 |
| RC-ESP-13 | 1985 | LOREG: general national suffrage, candidacy, electoral selection and independent electoral administration; LOPJ: national judiciary and transfer of all twenty CGPJ selections to Congress/Senate | S1 (non-event), S24, S25 |
| RC-ESP-14 | 1987 | LO 3/1987: annual unconditional state financing of parties' permanent ordinary activities, private-finance limits and Court of Audit control | S1 (non-event), S27 |
| RC-ESP-15 | 2001 | LO 2/2001: new national procedure for proposing and selecting CGPJ judicial members | S1 (non-event), S28 |
| RC-ESP-16 | 2002 | LO 6/2002: national party registration, internal democratic requirements, judicial suspension/dissolution and competition | S1 (non-event), S29 |
| RC-ESP-17 | 2003 | LO 1/2003: national party-finance entitlement/withdrawal and national eligibility rules in a mixed act | S1 (non-event), S30 |
| RC-ESP-18 | 2006 | LO 4/2006: electronic signatures, longer collection period and new national initiative-processing rights | S1 (non-event), S31 |
| RC-ESP-19 | 2007 | LO 8/2007: replacement general regime for permanent party financing, foundations, audit and sanctions | S1 (non-event), S32 |
| RC-ESP-20 | 2011 | LO 3/2011: national candidacy exclusions, eligibility/incompatibility, congressional seats and judicial electoral review | S1 (CCP amendment separately excluded), S33 |
| RC-ESP-21 | 2012 | LO 5/2012: national party donations, permanent subsidies, linked foundations, audit and sanction authority | S1 (non-event), S34 |
| RC-ESP-22 | 2013 | LO 4/2013: CGPJ selection/renewal, structure, appointment, inspection, disciplinary and budget authority | S1 (non-event), S35 |
| RC-ESP-23 | 2015 | LO 3/2015: national party-finance and audit rules; LO 15/2015: Constitutional Court power to execute and enforce its resolutions | S1 (non-event), S36 |
| RC-ESP-24 | 2018 | LO 2/2018: removes judicial disability-based disfranchisement and restores national voting rights by operation of law | S1 (non-event), S37 |

All other years have `regime_change = 0`.

## 3. Complete CCP-event disposition

| CCP year and event | Disposition | Reason and panel consequence |
|---|---|---|
| 1945 amendment, evntid 1714 | **Accepted** as RC-ESP-01 | Fuero plus 1945 Referendum Law directly govern national representation and national lawmaking access |
| 1946 amendment, evntid 3206 | **Excluded as a 1946 event; accepted in 1947** as RC-ESP-02 | CCP follows sources that misdate the Succession Law 1946. Its official text is dated 26 July and published 27 July **1947**. No separate qualifying 1946 act was verified; 1946 remains zero |
| 1958 amendment, evntid 914 | **Accepted** as RC-ESP-03 | National Movement's constitutional political organization and binding authority |
| 1967 new, evntid 1715 | **Accepted** as RC-ESP-04 | New organic allocation of national executive, legislative, consultative and representative authority |
| 1978 new, evntid 916 | **Accepted** as RC-ESP-07 | Replacement national constitution |
| 1992 amendment, evntid 917 | **Excluded** | Article 13.2 grants EU citizens active/passive suffrage in **municipal** elections. This is local-only political access under the revised national-scope rule (S38) |
| 2011 amendment, evntid 3802 | **Excluded** | Article 135 introduces budget-stability and debt limits. It changes fiscal constraints, not national political selection, access, emergency power or interbranch political authority (S38). RC-ESP-20 rests only on separate LO 3/2011 |

Thus all five CCP amendment years and both CCP new-constitution years are covered.
CCP's 1946 dating discrepancy is not silently converted into an extra annual event.

## 4. Other screened formal candidates rejected

| Act/window | Determination |
|---|---|
| 1969 designation of Juan Carlos; 1975 accession; 2014 abdication/succession | Individual succession under pre-existing rules, not a new general succession rule (S39) |
| Autonomy statutes and territorial reforms, 1979–2006 | Subnational devolution alone; excluded unless a separate national component is identified |
| Organic Law 3/1980, Council of State | National consultative administration; no new national political check demonstrated |
| 1988 Court of Audit functioning law and LOTC arts. 50/86 changes | Operating and ordinary adjudicatory procedure, without a demonstrated new general checking power |
| Organic Law 2/1992, Ombudsman relations | Replaces two parliamentary liaison committees with one; internal coordination, not a new investigative or removal capacity |
| 1994 campaign-length, 1995 census, 1999 electoral-procedure and similar LOREG amendments | Ordinary electoral administration/technical procedure without a direct substantive access or authority change |
| 1994 and 2004 general LOPJ amendments | Court organization, career and administration screened as routine judicial organization; no additional general national political check established for these rows |
| Annual party-finance appropriations (including Laws 12/1979 and 20/1980) | Operative evidence for the 1978 rule, not new general rules themselves (S17) |
| Transitional renewal/extension of incumbent national bodies | Implementation or continuation under existing rules, not a new general rule |

## 5. Accepted StructuralChange episodes

### PS-ESP-01 — interval [1976,1978], principal panel year 1977

**Confidence: high.** The interval is retained for comparability with the existing
calibration. The qualifying effective pair was complete in 1977; the 1978 Constitution
is consolidation within the process, not what moves the threshold.

#### Dimension (c): party–state relation — pluralization and dismantling of the Movement

- **Formal anchors:** Law 21/1976, RDL 12/1977 and RDL 23/1977 (S7, S9, S11).
- **Operative evidence:** RDL 23/1977 extinguished the Movement's national, provincial
  and local purely political organs, transferred social functions, personnel, assets and
  funds to state administration, and subjected its associations to general association
  law. Separately, the 7 April 1977 order implemented a judicial decision in the PCE
  registration case (S14). These are organizational changes, not election results.
- **Effective date:** **7 April 1977**, publication/entry into force of RDL 23/1977.
  The 9 April publication implementing the PCE judgment corroborates actual pluralization.
- **Direction:** mixed. Exclusive one-party integration ended; parties remained linked
  to public institutions and later public finance. Complete party–state separation is
  not asserted.

#### Dimension (a): separation/checking — electoral administration outside executive control

- **Formal anchor:** RDL 20/1977 vested electoral administration and adjudication in
  central/provincial/zone boards chaired and directed by judges, with jurists and
  political-force/elector representation (S10).
- **Operative evidence:** the definitive Central Electoral Board was constituted and its
  membership published on 2 April (S12). Its official 1977 record includes binding
  appellate decisions, candidate disputes, and answers to executive/ministerial
  consultations (S13). This demonstrates actual decision authority, not formal autonomy
  on paper.
- **Effective date:** **2 April 1977**; the second dimension became effective on
  **7 April 1977**. The year pair satisfies `1977 - 1977 = 0`.

The June 1977 election and 1982 alternation corroborate operation only. They supply
neither a dimension nor the threshold date. The original calibration's `(d)` argument
is rejected: Law 1/1977 did not itself establish parliamentary investiture/removal of
the government, and later electoral replacement is not a new institutional check.
Dimension (b) is also unnecessary; provincial party-list seat arithmetic is not
independence of representatives.

### PS-ESP-02 — interval [1978,1980], principal panel year 1980

**Confidence: high.** This detects durable party–state integration plus a new
national constitutional check, not democratic completion.

#### Dimension (c): permanent party organizations integrated into annual state finance

- **Formal anchor:** Law 54/1978 art. 6 required annual payments to each party based on
  seats and votes, distinct from reimbursement of a candidate's campaign costs (S16).
- **Operative evidence:** Law 12/1979 appropriated 1,651,585,520 pesetas specifically
  to pay the article-6 subsidies for 1978; Law 20/1980 made the following payment
  (S17). The recipients were continuing party organizations and the support was annual.
- **Effective date:** **1979**, when the first operative appropriation implemented the
  permanent-organization financing rule.
- **Durable-integration finding:** continuing parties received rule-based annual state
  support. Direction is mixed: support for plural party organization and durable
  integration of those organizations into the state.

#### Dimension (a): operative constitutional adjudication

- **Formal anchors:** Constitution arts. 159–165 and LOTC 2/1979 (S15, S18).
- **Operative evidence:** the official Court history records appointment of the first
  judges in February 1980, solemn constitution on 12 July, its first jurisdictional
  order on 11 August 1980, and first judgment on 26 January 1981 (S19). The 1980 order
  is actual exercise of the new jurisdiction; the 1981 judgment corroborates it.
- **Effective date:** **1980**. The effective pair satisfies `1980 - 1979 = 1`, and
  the principal panel year is therefore **1980**.

CGPJ creation, the 1981 Ombudsman and the 1982 Court of Audit are additional (a)
checking changes, not a second dimension and not grounds for moving the threshold.
The 1979 investiture and 1982 alternation are not used as dimension (d).

### PS-ESP-03 — interval [1985,1987], principal panel year 1987

**Confidence: medium-high.** The direction is explicitly mixed: parliamentary
concentration in judicial appointments plus stronger rule-based party–state integration.

#### Dimension (a): effective transfer of judicial-governance appointment power

- **Formal anchor:** LOPJ 6/1985 replaced the 1980 arrangement under which judges
  elected the twelve judicial members, providing instead for Congress and Senate to
  select all twenty members by three-fifths majorities (S20, S25).
- **Operative evidence:** Royal Decrees 1881/1985 and 1882/1985 actually appointed the
  members on congressional and Senate proposals on 16 October 1985 (S26). The Council
  then issued its 1986 organization/functioning regulation. This is an implemented
  transfer of appointment authority, not seat arithmetic or a court decision under
  existing rules.
- **Effective date:** **1985**. Direction is toward parliamentary/party concentration,
  while the Council retained independent constitutional functions.

#### Dimension (c): statutory annual ordinary-activity finance and external audit

- **Formal anchor:** LO 3/1987 art. 3 created an annual, unconditional state subsidy
  for parties' ordinary operating expenses; arts. 9–11 required continuing accounts
  and external Court of Audit control (S27). It replaced the more discretionary annual
  appropriation framework with a general statutory entitlement.
- **Effective date:** **1987**; the final provision expressly applies the ordinary-
  activity distribution from 1 January 1987. The official audit record for 1987 and
  subsequent published audits document actual operation (S27).
- **Durable-integration finding:** support concerns permanent party organizations and
  ordinary activities, not only candidates or election-cost reimbursement. Direction
  is mixed: stronger statutory support and accountability alongside durable party–state
  integration.

The effective pair satisfies `1987 - 1985 = 2`; the principal panel year is **1987**.
Later financing amendments continue and regulate this integration. They do not create
a new structural episode without a separately demonstrated effective dimension.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1947 | National referendum and head-of-state succession | Formal succession rules are not relabelled as new control of rulers; no second effective dimension |
| 1958–1967 | Movement principles, executive organization and family representation | One-party concentration/checking evidence remains within (a)/(c); corporatist franchise and representation did not demonstrate independent representation or competitive control |
| 1969–1975 | Designation/accession of Juan Carlos | Operation of existing succession rules; no new structural capacity |
| 1976–1978 calibration `(c)+(d)` | Party legalization, election and later alternation | Rejected as stated; retained only through independently operative `(c)+(a)` in PS-ESP-01. Elections/alternation corroborate only |
| 1978–1982 extension | CGPJ, Ombudsman, audit, investiture, no-confidence and alternation | PS-ESP-02 ends with effective constitutional adjudication in 1980. Additional checks remain (a); routine parliamentary/electoral control supplies no new (d) |
| 1984–1985 | Popular initiative, LOREG and LOPJ | Direct participation/franchise is not automatically (b); (a) alone until distinct (c) becomes effective in accepted PS-ESP-03 |
| 1988–2000 | Audit/LOTC procedure, electoral administration and internal committee changes | No two new effective dimensions; routine operation and persistence |
| 2001–2003 | CGPJ nomination procedure, party dissolution/exclusion, finance conditions | 2001 changes nomination channels without demonstrated transfer of final appointment authority; party-exclusion evidence is at most (b), and 2003 modifies an already integrated finance regime without establishing a new separate (c) transformation |
| 2006–2007 | Electronic/longer popular initiative and replacement party-finance law | Easier initiative access is not independence of national representation; finance reform continues durable integration, so no qualifying pair |
| 2011–2013 | Candidacy restrictions, party-finance reform and CGPJ redesign | No demonstrated new effective exclusion beyond the existing party-dissolution regime; 2012 finance changes amounts/regulation, and 2013 largely reorganizes an existing checking body. No operative pair established |
| 2013–2015 | CGPJ reform, finance control and Constitutional Court enforcement | Potential repeated (a)+(c), but both organizational relationships already existed; no new effective party–state integration or distinct dimension demonstrated. A single mixed act cannot supply two dimensions by relabelling |
| 2015–2018 | Constitutional Court enforcement and disability suffrage restoration | (a) candidate plus franchise/access expansion; franchise expansion alone is not (b), and no second distinct effective dimension |
| 2019 | Elections and government formation | Electoral competition/alternation corroborates existing structure only; no qualifying formal/operative pair |

## 7. Annual construction

`data_clean/regime_structural.csv` contains all 75 years. It uses:

- `regime_change`: 1 for RC-ESP-01 through RC-ESP-24, otherwise 0;
- `structural_change`: 1 only in 1977, 1980 and 1987;
- `regime_event_id`: the sequential formal ledger ID, empty in zero years;
- `structural_episode_id`: PS-ESP-01, PS-ESP-02 or PS-ESP-03 only in its
  principal threshold year, empty elsewhere.

These are partial, direction-mixed effective transformations. They are not scores of
democratic quality and do not claim arrival at Trevijano's republican ideal.

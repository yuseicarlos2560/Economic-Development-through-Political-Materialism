# Peru Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status:** country calibration pending user review. Annual rows are merged into
`data_clean/regime_structural.csv`. `StructuralChange` is the episode-level label
for the panel's `power_structure` variable. No economic outcome, V-Dem, Polity, or
CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **31 country-years**: 1945, 1948, 1952, 1955, 1961,
  1962, 1963, 1964, 1968, 1977, 1979, 1981, 1984, 1991, 1992, 1993, 1994,
  1995, 1996, 1997, 1998, 2000, 2003, 2004, 2005, 2006, 2008, 2009, 2016,
  2017, and 2019.
- `StructuralChange = 1` in **9 principal years**: **1948, 1962, 1968, 1980,
  1992, 1995, 1997, 2000, and 2006**.
- The 1933 Constitution is the pre-period baseline, not a 1945 event. Peru is
  one continuous country through the civilian orders, military/de facto orders,
  the 1979 transition, the 1992 autogolpe, and the 1993 Constitution.
- CCP has 20 event years in 1945–2019. Every one is dispositioned below. A CCP
  amendment is neither necessary nor sufficient: 1964, 1995, and 2004 have
  excluded CCP amendments but accepted separate national statutes.
- Elections and alternation corroborate operation only. Seat totals, district
  maintenance, and resulting party shares do not independently establish
  StructuralChange.

## Named source register

- **S1 — Comparative Constitutions Project, Chronology v6:** project download
  page https://comparativeconstitutionsproject.org/ccp-data-downloads/ ; local
  Peru rows `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`.
- **S2 — CCP, Content v3 small:** same project URL; local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with
  `convert_categoricals=False`. Only 1979, 2005, and 2009 in the coding window
  have non-imputed event content. The other event rows are marked unavailable
  and imputed, so their article fields were not used as substantive proof.
- **S3 — Carlos Ramos Núñez, Tribunal Constitucional, _La letra de la ley:
  Historia de las constituciones del Perú_, official constitutional history and
  guide to the historical legal texts:**
  https://www.tc.gob.pe/wp-content/uploads/2018/10/La-letra-de-la-ley.-Historia-de-las-constituciones-del-Peru-TC.pdf
- **S4 — Enrique Chirinos Soto, “Perú: veinticinco años de evolución
  político-constitucional (1950–1975),” UNAM:**
  https://archivos.juridicas.unam.mx/www/bjv/libros/5/2189/4.pdf
- **S5 — Tribunal Constitucional, Exp. 010-2002-AI/TC, legal chronology of the
  1948, 1962, 1968, and 1992 ruptures and their decree-laws:**
  https://www.tc.gob.pe/jurisprudencia/2003/00010-2002-AI.html
- **S6 — Decree-Law 1 of 3 October 1968 (later DL 17063), _Estatuto del
  Gobierno Revolucionario_, primary-text reproduction:**
  https://archivos.juridicas.unam.mx/www/bjv/libros/5/2205/46.pdf
- **S7 — 1979 Constitution, primary-text reproduction, University of Minnesota
  Human Rights Library:**
  http://hrlibrary.umn.edu/research/Peru-Constitucion%201979.pdf
- **S8 — Congress of the Republic, official 1993 Constitution and incorporated
  reform texts (2019 edition):**
  https://www3.congreso.gob.pe/Docs/files/constitucion/Constitucion-politica-08-04-19.pdf
- **S9 — Congress of the Republic, constitutional-reform laws and debates:**
  https://www.congreso.gob.pe/diariodebates/leyesrefconstit/
- **S10 — Law 23903 of 24 August 1984, primary-text reproduction:**
  https://archivos.juridicas.unam.mx/www/bjv/libros/5/2219/11.pdf
- **S11 — Fernando Tuesta Soldevilla, _Los procesos electorales en el Perú:
  1978–1986_, electoral statutes and implementation:**
  https://www2.congreso.gob.pe/sicr/cendocbib/con_uibd.nsf/3B1BF4FC04D187040525751C0075EF16/%24FILE/L-0031.pdf
- **S12 — Fernando Tuesta Soldevilla, “Reforma política en Perú,” UNAM:**
  https://archivos.juridicas.unam.mx/www/bjv/libros/6/2527/21.pdf
- **S13 — Cynthia Vila Ormeño, “Las reformas electorales en el Perú
  (1978–2012),” Tribunal Constitucional:**
  https://revista.tc.gob.pe/index.php/revista/article/download/152/154/303
- **S14 — Carlos Ramos Núñez, _Historia del Tribunal Constitucional del Perú_,
  including Laws 23385, 26435, and 28301 and the court's operation:**
  https://www.cijc.org/es/publicaciones/Publicaciones/Historia%20del%20Tribunal%20Constitucional%20del%20Per%C3%BA.pdf
- **S15 — Inter-American Commission on Human Rights, _Peru 2000_, Chapter II:
  Constitutional Court, National Council of the Magistracy, and judicial
  governance:** https://cidh.oas.org/countryrep/peru2000en/chapter2.htm
- **S16 — Inter-American Court of Human Rights, _Case of the Constitutional
  Court v. Peru_, judgment of 31 January 2001, including Law 26657, the 1997
  dismissals, and Legislative Resolution 007-2000-CR:**
  https://www.corteidh.or.cr/docs/casos/articulos/seriec_71_ing.pdf
- **S17 — Inter-American Commission, _Peru 11.182_, autogolpe and Decree-Law
  25418:** https://cidh.oas.org/annualrep/99eng/Merits/Peru11.182.htm
- **S18 — Fernando Tuesta Soldevilla, “El financiamiento de los partidos
  políticos y el acceso a los medios de comunicación en Perú,” including actual
  media operation and non-implementation of direct cash finance:**
  https://www2.congreso.gob.pe/sicr/cendocbib/con4_uibd.nsf/913B8149BBADD76305257BF90061A70C/$FILE/15.pdf
- **S19 — Tribunal Constitucional, Exp. 0030-2005-PI/TC, Law 28617 electoral
  threshold and its legal/operative effect:**
  https://www.tc.gob.pe/jurisprudencia/2006/00030-2005-AI.pdf
- **S20 — ONPE, application of Law 30414 to party/candidate conduct in 2016:**
  https://www.gob.pe/institucion/onpe/noticias/537725-onpe-inicio-indagacion-sobre-denuncia-de-presunta-entrega-de-dinero-a-electores-comunicado
- **S21 — OAS Electoral Observation Mission, 2018 constitutional referendum,
  final report:** https://www.oas.org/eomdatabase/GetFileA.aspx?id=411-1168-27-0
- **S22 — Tribunal Constitucional, Exp. 013-2009-AI/TC, congressional
  Resolution 008-2007-CR and the 2008 confidence rule:**
  https://www.tc.gob.pe/jurisprudencia/2010/00013-2009-AI.html
- **S23 — Congress, Law 29401 and official debate/text on legislative budget
  review and the General Account:**
  https://www3.congreso.gob.pe/Docs/sites/webs/constitucion/Const93DD/reforconst/Ley29401.pdf
- **S24 — Junta Nacional de Justicia, official institutional record:**
  https://www.gob.pe/jnj
- **S25 — National Elections Board, consolidated electoral-law texts, including
  Law 26859 and Law 28094:**
  https://www.jne.gob.pe/oc/2025/Compendio-de-Legislacion-Electoral/12-Ley-Organica-Elecciones-Ley-N26859.pdf

## 1. National scope, continuity, and dating

The 1933 order supplies the 1945 baseline. Its 1939 plebiscitary changes had
altered presidential tenure and executive-legislative authority; Law 10334 of
29 December 1945 repealed them. The 1948 and 1962 juntas and the 1968
revolutionary government are coded as national de facto legal orders, not as
new countries. DL 17063 subordinated the 1933 Constitution to the military
order and transferred legislative authority to the president, cabinet, and
revolutionary junta (S3–S6).

The 1979 Constitution is a formal 1979 event. Its ordinary elected institutions
became effective in 1980. The 1992 decree is a separate national formal event
although CCP records a constitutional non-event. The 1993 Constitution is a
formal 1993 event; its later institutional operation is dated separately.

National electoral, party, judicial-governance, constitutional-adjudication,
audit, ombudsman, emergency, and parliamentary-checking acts qualify. Police
unification, economic/agrarian reform, pensions, rights procedure, ordinary
criminal rules, subnational autonomy, and routine administration do not qualify
by themselves. Failed bicameralism in the 2018 referendum is excluded.

## 2. Accepted formal-event ledger

“Non-event” in the CCP column means that CCP records no qualifying
constitutional event; the official act independently qualifies. Multiple acts
in one year collapse to one annual ID.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-PER-01 | 1945 | amendment, accepted | Law 10334 repealed the 1939 plebiscitary reforms, restoring general executive-legislative and tenure rules | S1, S3, S4 |
| RC-PER-02 | 1948 | amendment/de facto order, accepted | DL 10889, Junta Militar statute: national executive and legislative authority reallocated after closure of Congress | S1, S3, S5 |
| RC-PER-03 | 1952 | amendment, accepted | Law 11874 changed presidential and congressional terms to six years | S1, S3, S4 |
| RC-PER-04 | 1955 | amendment, accepted | Law 12391 established women's national suffrage | S1, S3, S4 |
| RC-PER-05 | 1961 | amendment, accepted | Law 13739 granted citizenship to clergy, changing national political eligibility/access | S1, S3, S4 |
| RC-PER-06 | 1962 | non-event; separate act | DL 14167 reallocated executive/legislative authority to the Junta Militar | S3, S5 |
| RC-PER-07 | 1963 | non-event; separate acts | DL 14250 introduced D'Hondt national seat allocation; Organic Judiciary Law 15096 operationalized popular action/constitutional review | S3, S4, S11 |
| RC-PER-08 | 1964 | CCP agrarian amendment excluded; separate statute | Law 14816, Organic Budget Law, gave the Contraloría autonomous national budget/patrimonial audit authority; Law 15242 agrarian amendment excluded | S1, S3, S12 |
| RC-PER-09 | 1968 | non-event; separate act | DL 1/17063 transferred legislative authority and subordinated the Constitution to the revolutionary order | S3, S5, S6 |
| RC-PER-10 | 1977 | non-event; separate act | DL 21949 established selection rules for the national Constituent Assembly | S3, S11 |
| RC-PER-11 | 1979 | new, accepted | 1979 Constitution: suffrage, parties, presidency, bicameral Congress, emergency powers, TGC, Contraloría, and electoral bodies; DL 22652 supplied transitional congressional selection | S1, S7, S11, S13 |
| RC-PER-12 | 1981 | non-event; separate act | Law 23385, Organic Law of the Tribunal de Garantías Constitucionales, created national constitutional-review jurisdiction | S3, S14 |
| RC-PER-13 | 1984 | non-event; separate act | Law 23903 changed presidential/congressional election, party inscription, and preferential-vote rules for national office | S10, S11, S13 |
| RC-PER-14 | 1991 | amendment; accepted through statute | Law 25327 delegated national legislative power to the executive for specified matters and a fixed period | S1, S12 |
| RC-PER-15 | 1992 | non-event; separate acts | Law 25397 regulated parliamentary control of presidential normative acts; DL 25418 dissolved Congress/reorganized adjudication; DL 25684 and amendments selected the CCD | S5, S12, S17 |
| RC-PER-16 | 1993 | new, accepted | 1993 Constitution: unicameral Congress, national district, immediate presidential reelection, decree/emergency powers, Constitutional Court, CNM, Ombudsman, and electoral institutions | S1, S8, S12, S13 |
| RC-PER-17 | 1994 | non-event; separate act | Law 26397, Organic Law of the National Council of the Magistracy, governed national judicial/prosecutorial appointment and evaluation | S15 |
| RC-PER-18 | 1995 | CCP amendments excluded; separate statutes | Laws 26435 (Constitutional Court), 26495/26497 (ONPE/RENIEC), and 26520 (Ombudsman) created general national adjudication, electoral-administration, and checking machinery; Laws 26470/26472 excluded | S1, S8, S14, S15 |
| RC-PER-19 | 1996 | non-event; separate act | Law 26657, authentic interpretation of Article 112, changed eligibility for immediate presidential reelection | S15, S16 |
| RC-PER-20 | 1997 | non-event; separate act | Law 26859, Organic Law of Elections: national selection, candidacy/list, gender-quota, party-competition, and electoral-administration rules | S12, S13, S25 |
| RC-PER-21 | 1998 | non-event; separate acts | Laws 26933 and 26973 changed CNM composition/appointment and judicial ratification, altering national judicial governance | S15 |
| RC-PER-22 | 2000 | amendment, accepted; separate statute also | Law 27365 ended immediate presidential reelection and shortened the 2000 mandates; Law 27387 restored multiple territorial districts and changed list/quota rules | S1, S8, S9, S12, S13 |
| RC-PER-23 | 2003 | non-event; separate act | Law 28094, Political Parties Law: continuing registration, organization, competition, finance, and candidate-selection rules | S18, S25 |
| RC-PER-24 | 2004 | CCP amendments excluded; separate statutes | Law 28222 strengthened parliamentary control of executive decrees; Law 28237 regulated constitutional adjudication; Law 28301 replaced the Constitutional Court organic law; Laws 28389/28390 excluded | S1, S9, S12, S14 |
| RC-PER-25 | 2005 | amendments, accepted; separate statute also | Law 28480 granted active military/police suffrage; Law 28607 changed national congressional eligibility; Law 28617 introduced the national electoral threshold; Law 28484's SBS component excluded | S1, S8, S9, S19 |
| RC-PER-26 | 2006 | non-event; separate act | Law 28708, General Law of the National Control System and Contraloría, revised general national audit authority | S12 |
| RC-PER-27 | 2008 | non-event; parliamentary instrument | Legislative Resolution 008-2007-CR changed Article 25 of Congress's Rules on the subject/effect of confidence, a substantive national executive-legislative check | S22 |
| RC-PER-28 | 2009 | amendments, accepted | Law 29401 expanded ministerial budget/result reporting and revised General Account review; Law 29402 changed Congress from 120 to 130 members (formal composition only) | S1, S8, S9, S23 |
| RC-PER-29 | 2016 | non-event; separate act | Law 30414 changed party affiliation, registration/cancellation, organization, and national campaign/competition rules | S20, S25 |
| RC-PER-30 | 2017 | amendments, accepted in part; separate act also | Law 30650 changed public-official accountability; Law 30651 granted the Judiciary's president standing for unconstitutionality; Law 30688 changed political-organization/internal-democracy rules; detention/water amendments excluded | S1, S8, S9, S25 |
| RC-PER-31 | 2019 | amendments, accepted | Laws 30904 (JNJ), 30905 (party finance), and 30906 (no immediate congressional reelection); Laws 30996–30998 also changed electoral/party access and selection | S1, S8, S9, S21, S24 |

All other years have `regime_change = 0`.

## 3. Complete CCP event disposition

| CCP year/event ID | CCP record | Disposition and legal-content decision |
|---|---|---|
| 1945 / 3672 | amendment | **Accepted:** Law 10334 restored national political rules |
| 1948 / 3673 | amendment | **Accepted as de facto national order:** DL 10889, not an ordinary policy amendment |
| 1952 / 2757 | amendment | **Accepted:** Law 11874 national tenure |
| 1955 / 2758 | amendment | **Accepted:** Law 12391 national suffrage |
| 1961 / 2759 | amendment | **Accepted:** Law 13739 clergy citizenship/access |
| 1964 / 1557 | amendment | **CCP act excluded:** Law 15242 concerned expropriation/agrarian payment; **RC-PER-08 accepted through separate Law 14816** |
| 1979 / 1650 | new | **Accepted:** complete national political order |
| 1988 / 1558 | amendment | **Excluded:** Law 24949 unified the Guardia Civil, Guardia Republicana, and Policía de Investigaciones as the PNP; coercive-apparatus restructuring, without a new national access/authority rule |
| 1991 / 2760 | amendment | **Accepted through separate statute:** Law 25327 delegated legislative authority; CCP label does not replace the legal text |
| 1993 / 791 | new | **Accepted:** complete national political order |
| 1995 / 2761 | amendment | **CCP acts excluded:** Law 26470 concerned amparo/habeas-data procedure and Law 26472 subnational resource distribution; **RC-PER-18 accepted through separate organic laws** |
| 2000 / 2762 | amendment | **Accepted:** Law 27365 presidential eligibility/tenure |
| 2002 / 2763 | amendment | **Excluded:** Law 27680 replaced the decentralization chapter; regional/municipal authority alone is outside national scope |
| 2004 / 2764 | amendment | **CCP acts excluded:** Laws 28389/28390 concerned pensions, legal retroactivity, and subnational taxation; **RC-PER-24 accepted through separate national statutes** |
| 2005 / 1865 | amendment | **Accepted in part:** Laws 28480 and 28607 qualify; SBS/regulatory and local components do not; separate Law 28617 also qualifies |
| 2009 / 3972 | amendment | **Accepted:** Law 29401 legislative audit; Law 29402 formal congressional composition, with seat arithmetic excluded from StructuralChange |
| 2015 / 10010 | amendment | **Excluded:** Law 30305 renamed regional executives and barred immediate regional/municipal reelection; subnational only |
| 2017 / 10130 | amendment | **Accepted in part:** Laws 30650/30651 qualify; Laws 30558 (detention) and 30588 (water) do not |
| 2018 / 10174 | amendment | **Excluded:** Law 30738 removed a nationality-registration requirement without changing national political access or authority |
| 2019 / 10253 | amendment | **Accepted:** Laws 30904, 30905, and 30906 |

The CCP **non-event years** are 1946–1947, 1949–1951, 1953–1954,
1956–1960, 1962–1963, 1965–1978, 1980–1987, 1989–1990, 1992, 1994,
1996–1999, 2001, 2003, 2006–2008, 2010–2014, and 2016. Together with the
20 event rows, this partitions all 75 years. The accepted non-event statutes
are in the ledger; the other serious non-event candidates are screened below.

## 4. Additional candidates and rejected formal acts

| Year/window | Candidate | Determination |
|---|---|---|
| 1949–1950 | Internal-security measures and Odría's one-candidate election | Individual/coercive exclusion and an election under the de facto order; no additional general national rule established |
| 1956, 1963, 1980, 1985, 1990, 1995, 2001, 2006, 2011, 2016 | Elections, returns to civilian office, or alternation | Operative corroboration only; no new formal event without a new rule |
| 1969–1974 | Agrarian reform, enterprise/nationalization decrees, SINAMOS, and newspaper expropriation | Economic, administrative, media, or apparatus changes; no qualifying general national access/authority component demonstrated |
| 1975 | Morales Bermúdez replaces Velasco | Leadership succession within the existing military statute |
| 1978 | Constituent Assembly election | Implements DL 21949; no second formal event |
| 1982 | Habeas corpus/amparo legislation and TGC installation | Rights procedure/operative implementation, not another general national rule; TGC organic act is coded in 1981 |
| 1988 | PNP unification | State coercive-apparatus restructuring, not RegimeChange |
| 1989, 2002 | Regional/municipal election and decentralization laws | Subnational only |
| 1993 | January Constitutional Law validating prior decree-laws | Transitional validation, not a separate new general rule; the December Constitution is coded |
| 1999 | Legislative Resolution 27152 withdrawing recognition of Inter-American Court jurisdiction | International adjudication/foreign-jurisdiction act, not a reallocation among national political institutions |
| 2000 | Fujimori's departure and Paniagua succession | Succession under crisis arrangements; formal acts changing general rules are coded separately |
| 2007–2008 | Executive organization and annual budget laws | Routine administration/appropriations; only the substantive congressional confidence rule qualifies |
| 2010–2014 | Civil-service, procurement, university, and regulatory laws | Public administration or policy; no national political-access/authority component |
| 2011 | First operation of 130-member Congress and Lima district change | Implementation/apportionment and constituency maintenance, not a new 2011 rule |
| 2015 | Regional/municipal non-reelection amendment | Subnational only |
| 2018 | Referendum vote and rejected bicameralism | Approved reforms are formally dated to the January 2019 laws; failed bicameral proposal excluded |
| 2019 | Dissolution of Congress and call for elections | Operation of the existing dissolution/selection machinery, disputed in application but no additional general rule |

## 5. Accepted StructuralChange episodes

### PS-PER-01 — process/effective interval [1948,1948], principal year 1948

**Confidence: high; direction: concentration and reduced electoral control.**

- **(a) Separation/checking:** DL 10889 established the Junta Militar after the
  coup and closure of Congress (S3, S5). **Effective 27 October–2 November
  1948.** The junta actually ruled by decree-laws, displacing the legislature.
- **(d) Control of rulers:** the same statute replaced constitutional executive
  selection/continuity with military designation (S3, S5). **Effective 1948.**
  President Bustamante was deposed and the junta governed without the existing
  electoral control. This is distinct from displacing Congress.
- The pair is (a)+(d), `1948-1948=0`. The controlled 1950 election and later
  persistence do not create another episode.

### PS-PER-02 — process/effective interval [1962,1962], principal year 1962

**Confidence: high; direction: temporary concentration and reduced electoral control.**

- **(a):** DL 14167 vested national executive/legislative authority in the
  Junta Militar and displaced Congress (S3–S5). **Effective 18 July 1962.** The
  junta issued decree-laws through 1963.
- **(d):** the junta annulled the pending presidential-selection path and
  assumed executive continuity by military authority (S3–S5). **Effective
  1962.** This removed the existing electoral/congressional control over the
  presidency.
- The pair is (a)+(d), difference zero. The 1963 restoration is not needed for
  this episode and does not independently meet the threshold.

### PS-PER-03 — process/effective interval [1968,1968], principal year 1968

**Confidence: high; direction: durable concentration and reduced electoral control.**

- **(a):** DL 1/17063 Articles 1, 3–6 gave the Armed Forces/junta direction of
  the state and legislative power by decree-law (S5, S6). **Effective 3 October
  1968.** The new organs immediately issued decree-laws.
- **(d):** Article 4 made presidential selection a unanimous decision of the
  Revolutionary Junta, replacing election as the operative control on executive
  continuity (S6). **Effective 1968**, with Velasco designated under DL 17064.
- The independent effects are (a)+(d), difference zero. Agrarian, industrial,
  media, and administrative reforms are not used as additional dimensions.

### PS-PER-04 — process interval [1977,1980], effective pair 1978–1980, principal year 1980

**Confidence: high; direction: restored representation, legislative separation, and electoral control.**

- **(b) Independence/form of representation:** DL 21949 and the constituent
  electoral rules admitted previously excluded parties and used direct national
  election with unblocked lists and preferential choice (S7, S11, S13).
  **Effective 18 June 1978**, when the Constituent Assembly was elected and
  seated. The legal admission/selection rules, not party seat shares, supply
  the dimension.
- **(a) Separation/checking:** the 1979 Constitution restored an elected
  bicameral legislature with independent legislative/checking authority and
  autonomous national institutions (S7). **Effective 28 July 1980**, when the
  new Congress and civilian executive took office and the military legislative
  order ended (S11–S13).
- **(d), additional:** the Constitution restored electoral presidential tenure
  and non-immediate reelection (S7), effective with the 1980 order. It is not
  needed to move the threshold.
- The qualifying pair is (b) 1978 + (a) 1980; `1980-1978=2`. The process
  interval starts with DL 21949 in 1977, but no annual persistence is coded.

### PS-PER-05 — process/effective interval [1992,1992], principal year 1992

**Confidence: high; direction: executive concentration and reduced electoral control.**

- **(a):** DL 25418 dissolved Congress, intervened in the judiciary and other
  checking organs, and created the Emergency and National Reconstruction
  Government (S5, S17). **Effective 5–6 April 1992.** The decree was implemented
  immediately; Congress ceased sitting and the executive issued decree-laws.
- **(d):** the autogolpe displaced constitutional electoral/legislative control
  over presidential continuity by concentrating the constituent and governing
  process in the incumbent executive (S5, S17). **Effective 1992.** This is a
  separate substantive effect from closure of Congress.
- The pair is (a)+(d), difference zero. The CCD election later in 1992
  corroborates the new order but does not erase the effective rupture.

### PS-PER-06 — process interval [1993,1996], effective pair 1995–1995, principal year 1995

**Confidence: medium-high; direction: mixed—new judicial-governance capacity but less territorial representation.**

- **(a) Judicial governance/checking:** Law 26397 organized the National Council
  of the Magistracy under the 1993 Constitution, transferring appointment and
  evaluation authority to that body (S8, S15). **Effective 1995**, when the CNM
  was constituted and began its national appointment/ratification functions.
  The 1998 changes and subsequent capture are later changes, not evidence that
  no authority operated in 1995.
- **(b) Independence/form of representation:** the 1993 order replaced the
  previous multiple territorial congressional districts with one nationwide
  district for a unicameral Congress (S8, S12, S13). **Effective 1995**, when
  the general election and new Congress operated under that rule. This changes
  the territorial representative relationship; the reduction from 240 to 120
  seats is arithmetic and is not relied on.
- The pair is (a)+(b), difference zero; principal year **1995**. The full
  process retains Constitutional Court implementation in 1996. **Alternative
  endpoint 1996:** if one requires the Court rather than the CNM for (a), its
  June 1996 installation pairs with (b) 1995 (`1996-1995=1`). The main code uses
  the earlier, independently documented CNM operation.

### PS-PER-07 — process/effective interval [1996,1997], principal year 1997

**Confidence: high; direction: weakened constitutional checking and electoral control of executive continuity.**

- **(d):** Law 26657 interpreted Article 112 so that Fujimori's 1990–1995 term
  did not count, opening a further consecutive candidacy (S15, S16).
  **Effective 23 August 1996**, as a self-executing eligibility rule. The 2000
  candidacy corroborates operation but does not move the date.
- **(a):** Legislative Resolutions 002-97-CR, 003-97-CR, and 004-97-CR dismissed
  three Constitutional Court justices after the Court addressed Law 26657
  (S15, S16). **Effective 28–29 May 1997.** The justices were actually removed,
  materially weakening independent constitutional adjudication.
- The pair is (d) 1996 + (a) 1997; `1997-1996=1`. Dismissal is not treated as a
  routine court decision or as dimension (d): it changed the Court's operative
  independence, while Law 26657 separately changed presidential continuity.

### PS-PER-08 — process interval [2000,2001], effective pair 2000–2000, principal year 2000

**Confidence: high; direction: restored constitutional checking and electoral control.**

- **(d):** Law 27365 restored the prohibition on immediate presidential
  reelection and shortened the mandates elected in 2000 (S8, S9, S12).
  **Effective 5 November 2000**, immediately changing executive eligibility and
  tenure.
- **(a):** Legislative Resolution 007-2000-CR annulled the 1997 dismissal
  resolutions and restored the three Constitutional Court justices (S16).
  **Effective 17 November 2000.** Reinstatement restored the Court's operative
  composition/independence and was documented before the Inter-American Court's
  January 2001 judgment.
- The pair is (d)+(a), difference zero. **Additional (b), effective 2001:**
  Law 27387 restored multiple territorial districts, implemented in the 2001
  election (S12, S13). That later implementation belongs to the same transition
  episode and does not create a rolling 2001 event. No alternative endpoint is
  needed for the accepted (a)+(d) pair.

### PS-PER-09 — process interval [2003,2006], effective pair 2004–2006, principal year 2006

**Confidence: medium; direction: mixed—durable multiparty state support plus stronger exclusion from mandates.**

- **(c) Party–state relationship:** Law 28094 created continuing, rule-based
  state support for parties. The relevant mechanism is the **monthly
  non-electoral access to state media** for parties with congressional
  representation, not the unimplemented direct cash fund (S18). It benefits
  continuing organizations in ordinary activity and is durable rather than a
  one-campaign reimbursement. **Effective 4 June 2004**, when the first
  non-electoral party broadcasts began; a second annual cycle began in June
  2005. Direction is mixed: multiple permanent parties gained public support,
  while eligibility depended on parliamentary representation.
- **Durable-finance limitation:** the direct cash fund's Third Transitory
  Provision postponed distribution until 2007, and the government did not
  appropriate it; S18 therefore describes it as a law without effective
  application. That cash mechanism is excluded from dimension (c). Campaign
  advertising/tax compensation is also not the basis of this episode.
- **(b) Independence/form of representation:** Law 28617 required at least 4%
  of valid national votes or five representatives in more than one district to
  enter congressional seat allocation (S18, S19). **Effective 9 April 2006**,
  when the threshold actually governed access to national mandates. This is an
  exclusion rule, not a claim based on the resulting number of parties/seats.
- The different dimensions are (c) 2004 + (b) 2006; `2006-2004=2`. Confidence
  is **medium** because (c) rests on recurring in-kind public-media support,
  while the more visible cash mechanism failed implementation. The alternative
  strict-finance reading removes this episode rather than moving its date.

## 6. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1948 | 1945 restoration followed by military order | PS-PER-01 rests on two new 1948 effects; 1945 is not recycled as an earlier dimension |
| 1950–1955 | Congressional restoration, six-year terms, female suffrage | 1950 supplies (a) at most; longer tenure is not automatically (d), and franchise expansion alone is not (b) |
| 1962–1964 | D'Hondt, 1963 elected Congress, 1964 Contraloría | Beyond PS-PER-02, restoration/audit is (a); proportional seat allocation and resulting shares alone do not establish a new (b) |
| 1968–1974 | Military statute plus agrarian, industrial, media, and administrative reforms | PS-PER-03 uses (a)+(d); economic/policy/apparatus changes do not add independent dimensions |
| 1975–1977 | Military succession and Constituent Assembly convocation | Succession under the existing order and formal convocation; new operative (b) begins in 1978 |
| 1981–1985 | TGC installed 1982 and preferential voting effective 1985 | Potential (a)+(b), but `1985-1982=3`, outside `end-start<=2` |
| 1988–1991 | Police unification and delegated legislation | Apparatus change excluded; delegation gives (a) at most without a separate operative second dimension |
| 1993–1996 | New Constitution, CNM/Court, national district, reelection | One accepted consolidation episode is PS-PER-06 in 1995 (alternative 1996); repeated judicial changes remain (a), not extra episodes |
| 1998–1999 | CNM restructuring and withdrawal from Inter-American Court | Repeated judicial-governance effects remain (a); no new distinct dimension; international withdrawal is not relabelled as national party/control change |
| 2001–2002 | Elections, restoration, and decentralization | 2001 belongs to PS-PER-08; subnational devolution is outside national StructuralChange |
| 2003–2007 | Direct party cash fund, media support, threshold | Direct cash fails operative/durable test; only the narrower media (c) + threshold (b) supports PS-PER-09 |
| 2008–2009 | Confidence rule, General Account review, 130 seats | (a) candidates only; reusing 2006 (b) would be rolling persistence, and the seat increase is arithmetic |
| 2010–2014 | 2011 election, 130 seats, Lima constituency | Ordinary implementation, apportionment, and district maintenance; no qualifying pair |
| 2015–2018 | Local non-reelection, party registration/cancellation, internal democracy, Judiciary standing | Subnational reform excluded; national party changes support (b) at most. No documented use of the new Judiciary standing by 2019 establishes a second operative dimension |
| 2018–2019 | Referendum, JNJ, party finance, no congressional reelection | (d) is effective in 2019, but the JNJ was installed in 2020 and new finance administration/payments were not operative by 2019; formal promulgation cannot create a retrospective pair |
| 2019 | Dissolution of Congress | Operation of an existing constitutional mechanism, with contested legality, is not automatically a new transformation; no second new dimension |

## 7. Annual-file construction and interpretation

`data_clean/regime_structural.csv` has exactly 75 ordered rows, 1945–2019, and the schema
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.
Formal IDs are sequential RC-PER-01 through RC-PER-31. Structural IDs appear
only in the nine principal years, not throughout process intervals. Empty ID
fields correspond to zero indicators.

A formal one records a new national rule, including a de facto national rule.
A structural one records the year in which the second different effective
dimension became operative. Thus 1980 is structural without a new 1980 formal
act, while many later electoral and institutional statutes remain formal-only.
No rolling persistence, democratic-completion threshold, seat-arithmetic
structural dimension, campaign-only finance dimension, or subnational-only
criterion is used.

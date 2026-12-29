# Dominican Republic (DOM) — Step 4 coding

**Status:** calibration pending user review. The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel.

## 1. Result and continuity

- **Panel:** 75 annual rows, 1945–2019, one continuous `DOM` country.
- **RegimeChange:** **31 country-years**, with sequential annual IDs `RC-DOM-01`–`RC-DOM-31`.
- **StructuralChange:** **5 principal years**: **1962, 1966, 1998, 2004, 2012**, with IDs `PS-DOM-01`–`PS-DOM-05`.
- **CCP coverage:** all 75 years have `ccp_coverage=True`. The chronology contains ten events (1947, 1955, 1961, 1962, 1963, 1966, 1994, 2002, 2010, 2015), all `new`; the content extract contains those same ten events. All are dispositioned below. The sparse content coding for 2010 was treated only as a navigation problem, not as evidence about the official text.

The 1942 Constitution supplies the pre-period baseline; its rules are not redated into 1945. The Dominican Republic remains one panel country through the Trujillo-era texts, the 1961 Council of State, the 1962 and 1963 Constitutions, the September 1963 coup order restoring the 1962 text and concentrating authority in the Triumvirate, the 1965 Institutional Act, the 1966 Constitution, and the 1994, 2002, 2010 and 2015 reforms. These are changes in the legal order, not new countries. CCP omits the 1959 Constitution, both 1960 reforms, and the 1965 Institutional Act; the official repositories establish all three.

The formal test is applied only to direct national access or authority. Municipal autonomy, territorial divisions, rights or socioeconomic policy without a direct national political rule, ordinary judicial procedure, technical electoral administration, individual succession, and failed proposals do not qualify. Constitutional adjudication, judicial appointment and discipline, national electoral administration, party registration and durable public party finance, national ombudsman and audit powers, emergency/decree authority, and institutional budget autonomy are assessed on their actual content rather than their labels.

## 2. Named source register

- **CCP-CHRON:** `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`, original Comparative Constitutions Project chronology (not the temporary extract).
- **CCP-CONTENT:** `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, original CCP content file, read with `convert_categoricals=False` (not the temporary extract).
- **TC-CONST:** Tribunal Constitucional, [*La Constitución dominicana y sus reformas (1844–2015), tomo II*](https://tribunalsitestorage.blob.core.windows.net/media/55650/libro-constitucion-y-sus-reformas-tomo-ii.pdf), official compilation based on the Gaceta Oficial texts. Used for the 1947–2015 constitutional content, the 1965 Reconciliation Act and Institutional Act.
- **CPE-CONST:** Consultoría Jurídica del Poder Ejecutivo, [constitutional collection](https://consultoria.gob.do/consultas?tab=constituciones), promulgation chronology. Also, the [1961 Gaceta text](https://www.consultoria.gob.do/uploads/1786127752227-734104075.pdf) and [1994 Gaceta text](https://www.consultoria.gob.do/uploads/1786127707882-69279738.pdf).
- **SEN-HIST:** Senado, [institutional history](https://www.senadord.gob.do/historia/), covering the 1963 replacement/coup order, the 1965 interim order, 1966, 1994, 2002 and 2010. Senado Memoria Histórica also supplies the official [1947 record](https://memoriahistorica.senadord.gob.do/items/05edb583-8b17-4ea9-ac18-aa08c3eb25ac), [1955 record](https://memoriahistorica.senadord.gob.do/items/64c0d1de-1e2f-4b8f-8f06-8f3e04a384c8), [June 1960 record](https://memoriahistorica.senadord.gob.do/items/9b059106-c901-452e-8cb8-672c724692da), [December 1960 record](https://memoriahistorica.senadord.gob.do/items/d79011c3-88cf-4c78-8558-2cb60d84b752), [1961 record](https://memoriahistorica.senadord.gob.do/items/ab08e731-d82d-40f3-a048-a527d439ffca/full), and [1962 record](https://memoriahistorica.senadord.gob.do/items/32ea2319-e3a9-412d-a49c-aef2261827a8).
- **PJ-HIST:** Poder Judicial, [*La justicia en libertad, primera parte (1961–1966)*](https://poderjudicial.gob.do/wp-content/uploads/2021/01/Capitulo_XV.pdf), institutional history of the Council of State and judicial reforms through the National Judicial Council.
- **OPD-ELECT:** Observatorio Político Dominicano, [1962–1997 electoral legislation archive and primary-text reproductions](https://www.opd.org.do/index.php/marco-legal-partidos-politicos/legislacion-electoral-dominicana-1962-1997-partidos-politicos), including Laws 5884, 5891, 6068, 179, 252, 271, 484, 600 and 12-92; [Law 11-95 text](https://www.opd.org.do/Partidos%20Politico/Modificaciones%20a%20la%205884/Ley%20no.%2011-95_12_Oct._1995.pdf). Used for content and dates; the operative conclusions use the official institutional records below.
- **JCE-HIST:** Junta Central Electoral, [institutional history](https://jce.gob.do/Institucional/Quienes-Somos/Historia-de-la-Junta-Central-Electoral), covering the 1962 and 1966 elections, Laws 275-97, 12-00, 02-03, 286-04, 136-11, 33-18 and 15-19, and the first overseas deputies in 2012.
- **JCE-FIN:** JCE, [presidential address on party/campaign finance](https://jce.gob.do/logros-y-avances/linea-de-tiempo/el-financiamiento-de-las-campanas-electorales), documenting Law 275-97 articles 45–55, ordinary and campaign support, monthly non-election payments, and the start of actual public financing in 1998. JCE [Law 275-97 and amendments](https://jce.gob.do/portaltransparencia/Repositorio?EntryId=1663&Command=Core_Download) supplies the consolidated legal text, including Law 02-03.
- **JCE-2005:** JCE, [implementation of the Law 289-05 distribution rules](https://jce.gob.do/Noticias/resultados-del-pleno-jce-del-miercoles-5-de-febrero-2014) and [regulation citing Laws 78-05 and 289-05](https://jce.gob.do/portaltransparencia/Repositorio?EntryId=4561&Command=Core_Download).
- **PJ-25:** Poder Judicial, [Law 25-91, Organic Law of the Supreme Court](https://poderjudicial.gob.do/wp-content/uploads/2021/07/ley-25-91.pdf), including its 16-member successor in PJ-HIST (Law 156-97).
- **PJ-327:** Poder Judicial, [Law 327-98, Judicial Career](https://poderjudicial.gob.do/wp-content/uploads/2021/06/LEY_327_98.pdf).
- **CNM-OPER:** Presidencia, [Jorge Subero Isa institutional record](https://presidencia.gob.do/servidores-publicos/jorge-subero-isa), confirming designation in the first National Judicial Council meeting and service beginning in August 1997. The Council's organic act is Law 169-97; PJ-HIST supplies its implementation history.
- **AUTON:** Poder Judicial, [Law 194-04](https://poderjudicial.gob.do/wp-content/uploads/2021/06/LEY_194_04.pdf), which also identifies Law 46-97 and Law 78-03; Senado, [legal basis and autonomy](https://www.senadord.gob.do/quienes-somos/), for Law 46-97.
- **CC-10:** [Law 10-04, Chamber of Accounts](https://www.oas.org/juridico/spanish/mesicic3_repdom_ley10.pdf), primary text; Cámara de Cuentas, [institutional history](https://camaradecuentas.gob.do/index.php/sobre-nosotros/historia) and [control-fiscal history](https://camaradecuentas.gob.do/index.php/historia/item/425-control-fiscal-como-herramienta-en-la-lucha-contra-la-corrupcion), documenting the new system and its operation. Implementing Regulation 06-04 is dated 20 September 2004.
- **CGR-10-07:** Contraloría General, [Law 10-07 institutional basis](https://contraloria.gob.do/faqs/) and [implementing Regulation 491-07](https://contraloria.gob.do/wp-content/uploads/2023/06/Decreto-491-07-Reglamento-de-Aplicacion-del-Sistema-Nacional-de-Control-Interno.pdf).
- **DEF:** Defensor del Pueblo, [history](https://defensordelpueblo.gob.do/historia/) and [legal basis](https://defensordelpueblo.gob.do/transparencia-base-legal-de-la-institucion-leyes/), covering Law 19-01, Law 367-09, and the initially non-operative office.
- **PJ-2011:** Poder Judicial, [Law 28-11, Judicial Council](https://poderjudicial.gob.do/wp-content/uploads/2021/06/Ley_28-11.pdf), [Law 138-11, National Judicial Council](https://poderjudicial.gob.do/wp-content/uploads/2021/06/LEY_138_11.pdf), and [Law 242-11, Supreme Court](https://poderjudicial.gob.do/wp-content/uploads/2021/06/Ley_242-11.pdf). Law 138-11 identifies predecessor Law 132-11.
- **TSE:** Tribunal Superior Electoral, [institutional history](https://tse.do/quienes-somos/historia/), documenting appointment and swearing-in in December 2011, administrative work, and the first public hearing on 25 January 2012; [Law 29-11 primary text in the Senate archive](https://memoriahistorica.senadord.gob.do/bitstreams/bff7eb7d-d335-4dae-b3a0-068a4454fa11/download).
- **TC-OPER:** Tribunal Constitucional, [Law 137-11 publication record](https://www.tribunalconstitucional.gob.do/cec/publicaciones/ley-num-137-11-organica-del-tribunal-constitucional-y-de-los-procedimientos-constitucionales-y-el-reglamento-jurisdiccional-del-tribunal-constitucional/) and [first decisions TC/0001/12 and TC/0002/12](https://www.tribunalconstitucional.gob.do/sala-de-prensa/noticias/tribunal-constitucional-dicta-sentencias-tc000112-y-tc000212/), dated 6 February 2012.
- **MP-133:** [Law 133-11, Organic Law of the Public Ministry](https://www.oas.org/juridico/pdfs/mesicic4_repdom_ley133.pdf), primary text; Procuraduría General, [Consejo Superior del Ministerio Público](https://pgr.gob.do/consejo-superior-del-ministerio-publico/).
- **JCE-136:** JCE, [2012 electoral proclamation and Law 136-11](https://jce.gob.do/portaltransparencia/Repositorio?EntryId=291&Command=Core_Download); JCE-HIST records their actual first election on 20 May 2012. JCE's [Law 37-10 implementation record](https://jce.gob.do/portaltransparencia/Base-Legal-Instituci%C3%B3n?EntryId=4306&Command=Core_Download) covers the separate five national accumulation seats.
- **JCE-33:** JCE, [Law 33-18, Parties, Groups and Political Movements](https://jce.gob.do/portaltransparencia/Repositorio/Vista-Escritorio?EntryId=12323&Command=Core_Download&Method=attachment).
- **TSE-15:** Tribunal Superior Electoral, [Law 15-19, Organic Electoral Regime](https://tse.do/wp-content/uploads/2022/04/Ley-Organica-de-Regimen-Electoral-No.-15-19.pdf).

No economic outcome, V-Dem, Polity, or CHISOLS evidence was used for either coding decision.

## 3. Accepted formal-event ledger

Each year has one annual ID even where several qualifying acts collapse into it. `CCP new` identifies the catalogue event; `non-event` means CCP records no constitutional event, not that no qualifying statute exists.

| ID | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-DOM-01 | 1947 | new, 322 | Constitution proclaimed 10 Jan: five-year presidential, Senate and Chamber terms and national succession/eligibility rules replaced the prior order. | CCP-CHRON/CONTENT; TC-CONST; CPE-CONST; SEN-HIST |
| RC-DOM-02 | 1955 | new, 323 | Constitution proclaimed 1 Dec: direct five-year presidency and Congress, 25-year presidential eligibility, vice-presidential selection and succession. | CCP-CHRON/CONTENT; TC-CONST; CPE-CONST |
| RC-DOM-03 | 1959 | non-event | Constitution proclaimed 7 Nov, article 4 declared communist doctrine/organizations incompatible and mandated sanctions; direct party-competition exclusion. Direct legislative and executive provisions also replaced the text. | TC-CONST; CPE-CONST |
| RC-DOM-04 | 1960 | non-event | Reforms of 28 Jun and 2 Dec: four-year presidential and congressional terms; June removed the 1959 exclusion and retained a vice-president; December removed the vice-presidential office and rewrote succession. Two acts collapse into one annual ID. | TC-CONST; CPE-CONST; SEN-HIST |
| RC-DOM-05 | 1961 | new, 3557 | Constitution published 29 Dec (proclaimed 22 Dec), transitional articles 116–119 vested legislative and executive authority in a president-appointed Council of State through 27 Feb 1963 and established its succession. | CCP-CHRON/CONTENT; TC-CONST; CPE-CONST; PJ-HIST |
| RC-DOM-06 | 1962 | new, 324 | Constitution proclaimed 16 Sep: direct four-year presidency with no immediate re-election, vice-presidential succession and continuation of the Council of State. Laws 5884 (5 May) and 5891 (8 May) created national party/electoral registration, compulsory suffrage and proportional representation; Law 6068 (9 Oct) revised provisional party recognition and D'Hondt allocation. | CCP-CHRON/CONTENT; TC-CONST; OPD-ELECT; JCE-HIST |
| RC-DOM-07 | 1963 | new, 325 | Constitution proclaimed 29 Apr: no immediate presidential/vice-presidential re-election, Senate selection of judges from Chamber shortlists, new legislative and electoral institutions. The September coup subsequently revoked this text, restored the 1962 order, dissolved Congress and vested executive and legislative power in the Triumvirate; all acts collapse into this year. | CCP-CHRON/CONTENT; TC-CONST; SEN-HIST |
| RC-DOM-08 | 1965 | non-event | Reconciliation Act (31 Aug) and Institutional Act (3 Sep): prior constitutions displaced; provisional president legislated and executed, cabinet checks on enumerated laws and emergencies, judicial appointment, party freedom, national elections and constituent process. | TC-CONST; SEN-HIST |
| RC-DOM-09 | 1966 | new, 326 | Law 179 (8 Apr) provisionally recognized three parties for national elections. Constitution proclaimed 28 Nov: direct four-year presidency and Congress, party-terna replacement for legislators, Senate appointment of the JCE and removal of the prior immediate-re-election prohibition. | CCP-CHRON/CONTENT; TC-CONST; OPD-ELECT; SEN-HIST; JCE-HIST |
| RC-DOM-10 | 1968 | non-event | Law 252 (10 Jan) expanded JCE powers, raised party-retention threshold from 3% to 5%, regulated independent candidates and suspended public-official candidates; Law 271 (13 Mar) made independent-candidacy rules permanent. | OPD-ELECT |
| RC-DOM-11 | 1969 | non-event | Law 484 (13 Oct) transferred provincial electoral-board functions to the JCE and set party-recognition procedure; general national electoral-authority transfer. | OPD-ELECT |
| RC-DOM-12 | 1977 | non-event | Law 600 (17 May) changed party affiliation/recognition and extinction thresholds and made JCE powers permanent. | OPD-ELECT |
| RC-DOM-13 | 1991 | non-event | Law 25-91 (15 Oct): eleven Supreme Court judges and a Penal, Administrative and Constitutional Chamber, with national appointment, competence and disciplinary rules. | PJ-25 |
| RC-DOM-14 | 1992 | non-event | Law 12-92 (18 May) reorganized the JCE's regulatory, administrative and jurisdictional powers and national ballot rules. Law 8-92 is separately excluded as civil-registry administration. | OPD-ELECT; JCE-HIST |
| RC-DOM-15 | 1994 | new, 327 | Constitution proclaimed 14 Aug (Gaceta 20 Aug): no immediate presidential re-election, two-year separation of national elections, presidential runoff, closed polling colleges, and National Judicial Council appointment of the Supreme Court. | CCP-CHRON/CONTENT; TC-CONST; CPE-CONST; SEN-HIST |
| RC-DOM-16 | 1995 | non-event | Law 11-95 (12 Oct) implemented closed electoral colleges and the new presidential-election/second-round rules. | OPD-ELECT |
| RC-DOM-17 | 1997 | non-event | Law 46-97 (18 Feb) established legislative/judicial administrative-budget autonomy; Law 156-97 (10 Jul) expanded/reorganized the Supreme Court to 16 judges; Law 169-97 (2 Aug) organized National Judicial Council appointments; Law 275-97 (21 Dec) replaced the national electoral law, including party recognition, national candidacy quotas and permanent ordinary/campaign public finance. | AUTON; PJ-HIST; CNM-OPER; JCE-HIST/FIN |
| RC-DOM-18 | 1998 | non-event | Law 327-98 (11 Aug) created merit-based judicial entry, appointment, evaluation, tenure and discipline, assigning Supreme Court roles and National Judicial Council appointments. | PJ-327 |
| RC-DOM-19 | 2000 | non-event | Law 12-00 (30 Mar) raised the women's candidacy quota from 25% to 33% for congressional and municipal offices; the national congressional component qualifies. Law 13-00 is excluded as municipal-only. | JCE-HIST |
| RC-DOM-20 | 2001 | non-event | Law 19-01 (1 Feb) created the national Defensor del Pueblo to oversee officials and public agents. Its later non-operation is a structural issue, not a reason to erase the general formal rule. | DEF |
| RC-DOM-21 | 2002 | new, 328 | Constitution proclaimed 25 Jul: restored one consecutive presidential re-election and removed the 1994 closed-college rule. | CCP-CHRON/CONTENT; TC-CONST; SEN-HIST; JCE-HIST |
| RC-DOM-22 | 2003 | non-event | Law 02-03 (7 Jan) expanded the JCE to nine members and allocated administrative, contentious and plenary authority to separate chambers; Law 78-03 (15 Apr) gave the Public Ministry economic/budget autonomy. | JCE-HIST/FIN; AUTON |
| RC-DOM-23 | 2004 | non-event | Law 10-04 (20 Jan) created a national control/audit system with external financial/performance audit and executable responsibility decisions; Law 194-04 (28 Jul) extended administrative-budget autonomy and mandatory monthly transfers to the Public Ministry and Chamber of Accounts; Law 286-04 (15 Aug) required universal, direct, secret primary selection for national and other party candidates. | CC-10; AUTON; JCE-HIST |
| RC-DOM-24 | 2005 | non-event | Law 78-05 (23 Feb) and replacement Law 289-05 (18 Aug) changed permanent party-finance distribution, including monthly non-election payments to recognized parties. These are general mechanisms, not annual appropriations. | JCE-2005; JCE-FIN |
| RC-DOM-25 | 2007 | non-event | Law 10-07 (8 Jan) created the national internal-control system, made Contraloría rules binding, reorganized internal-audit units, and authorized administrative/civil responsibility and reports to Congress. Effective after the statutory 180 days, still in 2007. | CGR-10-07 |
| RC-DOM-26 | 2009 | non-event | Law 367-09 (23 Dec) altered Defensor del Pueblo composition and selection, including adjoints. | DEF |
| RC-DOM-27 | 2010 | new, 3716 | Constitution proclaimed 26 Jan: no immediate consecutive presidential election, new Constitutional Court, Judicial Council and Electoral Tribunal, autonomous JCE, referendums, overseas and national-accumulation representation, and revised emergency/institutional checks. Law 37-10 (Feb) implemented the five national accumulation deputies. | CCP-CHRON/CONTENT; TC-CONST; SEN-HIST; JCE-HIST; JCE-136 |
| RC-DOM-28 | 2011 | non-event | Laws 28-11 and 29-11 (20 Jan) transferred judicial administration/discipline and electoral adjudication to new councils/courts; Law 132-11 (31 May) and replacement Law 138-11 (21 Jun) organized National Judicial Council appointments; Law 133-11 (7 Jun) established Public Ministry autonomy, career and discipline; Law 136-11 (7 Jun) implemented seven overseas deputies; Law 137-11 (13 Jun) organized the Constitutional Court; Law 242-11 adjusted Supreme Court composition. | PJ-2011; TSE; TC-OPER; MP-133; JCE-136 |
| RC-DOM-29 | 2015 | new, 4386 | Constitution proclaimed 13 Jun, article 124: permitted one second consecutive presidential term and then permanently barred subsequent presidential or vice-presidential candidacy. | CCP-CHRON/CONTENT; TC-CONST; JCE-HIST |
| RC-DOM-30 | 2018 | non-event | Law 33-18 (13 Aug) created general national rules for party recognition, legal personality, affiliation, organization, competition, sanctions, dissolution and continuing public finance. | JCE-33 |
| RC-DOM-31 | 2019 | non-event | Law 15-19 (18 Feb) replaced the general electoral regime, including national candidacies, selection, party competition, electoral administration and voting rules. | TSE-15; JCE-HIST |

## 4. Complete CCP disposition

| CCP year/event | Disposition and actual-content reason |
|---|---|
| 1947, `new`, 322 | **Accepted.** National tenure, selection and succession changed. |
| 1955, `new`, 323 | **Accepted.** National executive/legislative selection, eligibility and succession changed. |
| 1961, `new`, 3557 | **Accepted.** Transitional Council of State received both legislative and executive authority. |
| 1962, `new`, 324 | **Accepted.** New presidential term restriction plus national succession; separate national electoral statutes qualify in the same annual row. |
| 1963, `new`, 325 | **Accepted.** National re-election and judicial/legislative checks changed. The subsequent coup/restoration also qualifies and remains in this annual row. |
| 1966, `new`, 326 | **Accepted.** National selection, party replacement, JCE appointment and re-election capacity changed; Law 179 also qualifies. |
| 1994, `new`, 327 | **Accepted.** Presidential continuity, runoff/election timing and judicial appointment changed. Official year is 1994; 14 Aug proclamation and 20 Aug publication require no annual correction. |
| 2002, `new`, 328 | **Accepted.** Consecutive presidential re-election and polling-college rules changed. |
| 2010, `new`, 3716 | **Accepted.** Presidential continuity, constitutional/electoral adjudication, judicial governance, representation and electoral autonomy changed; Law 37-10 also qualifies. |
| 2015, `new`, 4386 | **Accepted.** Consecutive re-election followed by a permanent subsequent candidacy bar changed executive continuity. |

All ten CCP events are accepted; none is excluded. The other 65 CCP non-event years were screened through the constitutional, electoral, party/party-finance, judicial-governance, emergency, ombudsman and audit sources above. Twenty of those years have accepted non-CCP formal events and appear in the ledger; the remaining years are formal zeros unless an accepted act appears in a CCP-event year.

## 5. Additional non-CCP candidates and rejected acts

The accepted non-CCP events are fully recorded in the ledger: **1959, 1960, 1965, 1968, 1969, 1977, 1991, 1992, 1995, 1997, 1998, 2000, 2001, 2003, 2004, 2005, 2007, 2009, 2011, 2018 and 2019**. Additional qualifying statutes in CCP-event years are Laws 5884/5891/6068 (1962), 179 (1966), 46-97/156-97/169-97/275-97 (1997), and 37-10 (2010).

The following candidates were screened and rejected on content:

- **Ordinary judicial organization/procedure:** Law 1257 (1946), Law 3726 (1953), Law 4880 (1958), and Law 5243 (1959), including cassation and routine court arrangements. They do not establish a new national check merely by reorganizing courts. Law 25-91 was treated differently because it created a constitutional chamber and national appointment/disciplinary rules; Law 327-98 and the 2011 laws directly govern national appointment, independence and checking.
- **Transitional or technical electoral administration:** Laws 5968/6007 (1962 constituent convocation/repeal without a new general rule), 6093/6111/102 (1962 dates, ballots and internal administration), 227/510 (1964 transitional registration and vote tabulation), 138/212/229/235/237/247 (1966 identification, police, deadlines and appeals procedure), 555 (1970 voting location), and 619 (1973 temporary administration). Their national context does not cure the absence of a substantive new access/authority rule.
- **Civil registry and symbols:** Law 8-92 (civil registry and identification transfer) and Law 30-06 (party symbols), which are administrative rather than a general change in national selection or competition. Law 12-92 was separately accepted for the JCE's actual authority allocation.
- **Local-only acts:** Law 13-00 (municipal candidate alternation), Law 176-07 (Distrito Nacional and municipalities), and Law 157-13 (preference voting for municipal councillors and district members). Their local effects cannot create national RegimeChange.
- **Rights, policy and routine administration:** Law 14-91 (civil service), Law 41-08 and Law 247-12 (public administration), Law 200-04 (information access), Law 107-13 (administrative rights/procedure), Law 169-14 (nationality regularization without a direct national voting/candidacy rule), and Law 155-17 (anti-money-laundering). These lack the required direct national access or institutional-checking component.
- **Failed/transitional proposals:** the 2001 party pact's unimplemented constitutional proposals and other unenacted reform initiatives are excluded. Law 286-04 was enacted and therefore formally accepted in 2004, but its 2005 invalidation prevents operative structural use.
- **Emergency and parliamentary checking:** the emergency content in the constitutions and 1965 Act was included. Targeted screening found no separate disaster/risk-management act that newly allocated national emergency/decree authority. Routine parliamentary procedure and existing oversight operation were not treated as new rules; Laws 10-04 and 10-07 were included because they created binding national audit/internal-control powers and responsibility mechanisms.

## 6. Accepted structural episodes

### PS-DOM-01 — principal year **1962**

**Process interval:** 29 Dec 1961–27 Feb 1963. **Effective pair:** (a) 1961 and (b) 1962; difference **1 year**. The additional (d) change is also 1962.

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (a) Concentration/separation | 1961 Constitution, transitional articles 116–119: Council of State exercises legislative and executive powers from 29 Dec 1961. | The Council actually promulgated the 1962 Constitution and Laws 5884/5891, exercising the combined authority. **Negative concentration.** |
| (b) Independence of representation | Laws 5884 and 5891: direct national elections, party recognition and proportional representation, effective with the 20 Dec 1962 national election. | JCE records the first post-Trujillo democratic national election, with organized national parties competing. This is implementation of admission to competition, not an inference from the winner or seat shares. **Positive representation.** |
| (d) Control of rulers (additional) | 1962 Constitution article 49: president elected for four years and cannot be re-elected in the following period, effective 16 Sep 1962. | Self-executing prohibition immediately changed legal capacity for executive continuity. **Positive control.** |

**Principal year:** 1962, when the second dimension became operative. **Direction:** mixed (interim concentration followed by representation and executive control). **Confidence:** medium-high. **Alternative endpoint:** 1963 if representation were dated to the elected Congress and president taking office on 27 Feb; that interpretation is retained for robustness but does not displace the documented 1962 electoral implementation.

### PS-DOM-02 — principal year **1966**

**Process interval:** 31 Aug–3 Sep 1965 through 28 Nov 1966. **Effective pair:** (a) 1965 and (d) 1966; difference **1 year**. Dimension (b) independently supports the same endpoint.

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (a) Concentration/separation | 1965 Institutional Act articles 1–3: provisional president exercises legislative and executive authority, with cabinet approval required for specified laws and emergency measures; effective 3 Sep 1965. | García Godoy's provisional government operated under the Act and prepared the constitutionally required elections. **Negative concentration.** |
| (b) Independence of representation | Institutional Act articles 27 and 49(3): free formation and JCE registration of national parties; operative in the 1 Jun 1966 national election. Law 179 provisionally recognized three additional parties. | JCE/Senate records establish that national parties competed and a president and bicameral Congress were elected and installed. Election results are used only as implementation evidence. **Positive representation.** |
| (d) Control of rulers | 1966 Constitution article 49: direct four-year presidential election without the 1962/1963 prohibition on election in the following period, effective 28 Nov 1966. | The text's omission of the prior immediate-re-election prohibition removed an existing electoral control over executive continuity. **Negative control.** |

**Principal year:** 1966. **Direction:** mixed (provisional concentration and removal of a continuity control, alongside restored party representation). **Confidence:** medium-high. **Alternative endpoint:** 1965 if article 27's party-forming freedom were treated as self-executing; the retained coding instead requires actual national electoral implementation and still reaches 1966 independently through (a)+(d).

### PS-DOM-03 — principal year **1998**

**Process interval:** 14 Aug 1994 through actual public-party financing in 1998. **Effective pair:** (a) 1997 and (c) 1998; difference **1 year**.

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (a) Separation/checking | 1994 Constitution article 64 and Law 169-97: Supreme Court appointments transferred from the Senate to the mixed National Judicial Council. | The Council's first meeting selected the new Supreme Court; Jorge Subero Isa began service as its president in August 1997. Appointment authority actually changed hands. **Positive checking.** |
| (c) Party–state relationship | Law 275-97 articles 45–55: rule-based state support for continuing parties, including ordinary activity and monthly non-election payments. | JCE states that public financing actually began in 1998 and documents its legal operation and cumulative transfers. Beneficiaries are permanent parties, support includes ordinary activity, and payments are durable and rule-based. **Mixed party–state integration.** |

**Principal year:** 1998. **Direction:** mixed (checking appointments plus permanent multiparty public financing). **Confidence:** medium-high. The 1994 immediate-re-election ban is **not** used as a second dimension because 1994→1997 is three years and fails the two-year rule. Laws 78-05/289-05 later alter distribution but do not restart the party-finance episode.

### PS-DOM-04 — principal year **2004**

**Process interval:** 25 Jul 2002 through Regulation 06-04 on 20 Sep 2004 and operation of the new audit system. **Effective pair:** (d) 2002 and (a) 2004; difference **2 years**.

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (d) Control of rulers | 2002 Constitution article 49: restored eligibility for a consecutive presidential term, effective 25 Jul 2002. | Self-executing removal of the 1994 immediate-re-election bar changed legal capacity for executive continuity. **Negative control.** |
| (a) Checking in practice | Law 10-04: national control/audit system, external financial and management audit, binding recommendations and executable administrative/civil responsibility decisions; Regulation 06-04, 20 Sep 2004. | The Chamber issued implementing rules and operated the expanded national audit role in 2004, rather than merely repeating its pre-existing accounting function. Official institutional history identifies the 2004 reform as a qualitative change in external control. **Positive checking.** |

**Principal year:** 2004. **Direction:** mixed (weakened continuity control with stronger external audit). **Confidence:** medium. **Alternative:** if only a full annual reporting cycle were accepted as proof, the dimension would move to 2005 and the 2002–2005 pair would fail. The accepted reading relies on the 2004 implementing regulation and commencement of the expanded audit operation. Law 286-04 supplies no second dimension because it was invalidated in 2005 before operative primaries.

### PS-DOM-05 — principal year **2012**

**Process interval:** 26 Jan 2010 through the first 2012 judgments and overseas election. **Effective pair:** (d) 2010 and (a) 2012; difference **2 years**. Dimension (b) independently becomes effective in 2012.

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (d) Control of rulers | 2010 Constitution article 124: president cannot be elected for the immediately following constitutional period, effective 26 Jan 2010. | Self-executing term restriction immediately changed legal capacity. **Positive control.** |
| (a) Checking in practice | 2010 Constitution articles 184–185 and 214; Laws 29-11 and 137-11: independent electoral and constitutional adjudication. | TSE heard ten party demands in its first public hearing on 25 Jan 2012; the Constitutional Court issued TC/0001/12 and TC/0002/12 on 6 Feb 2012. **Positive checking.** |
| (b) Independence of representation (additional) | 2010 Constitution's seven overseas deputies and Law 136-11's direct selection rules. | JCE records the first actual election of overseas deputies on 20 May 2012. This introduces a new territorial representative relationship, not merely five accumulation seats or altered seat shares. **Positive representation.** |

**Principal year:** 2012. **Direction:** positive (executive continuity control, operative adjudication and overseas representation). **Confidence:** high. **Alternative endpoint:** 2011, when judges were appointed and the institutions were installed, is recorded but does not control because the protocol requires operative exercise of the new adjudicatory authority.

## 7. Rejected structural windows

- **1947–1960:** the tenure changes and 1959 ideological exclusion have no established second effective dimension. The targeted record did not establish a distinct operative party-competition change for the 1959 exclusion; shorter terms alone cannot create an episode.
- **1963–1964:** the coup/Triumvirate supplies (a), but the record supplies no additional new effective representation, party–state or ruler-control change distinct from the subsequently coded 1965–1966 process. Repeating the 1962 term restriction is persistence, not a new (d).
- **1968–1977:** party-recognition thresholds and JCE centralization are serious representation/administration candidates, but no second different effective dimension falls within the allowed window. Seat arithmetic and routine election administration do not fill the gap.
- **1991–1995:** the 1991 court reorganization and 1994 term restriction cannot pair with the Council's first appointments in 1997 because 1994→1997 is three years. The accepted 1997–1998 pair is (a)+(c), not the stale 1994 (d).
- **2001–2003:** the Defensor statute was not made operative; the JCE chamber split did not remove electoral authority from executive control (Senate appointment already existed). Restored re-election supplies (d), but no second dimension yet meets the test; the threshold occurs only in 2004.
- **2004–2005:** Law 286-04's open-primary rule was declared unconstitutional in 2005 before operative national primaries. It cannot supply (b). Party-finance revisions continue the existing (c) mechanism and do not create a rolling episode.
- **2005–2009:** the 2005 finance amendment and 2007 internal-control reform do not supply different dimensions to one another. The 2009 Defensor amendment still lacked operative implementation.
- **2010–2019 beyond PS-DOM-05:** the 2007 internal-control reform is three years from the 2010 term restriction and cannot pair with it. The 2015 re-election change supplies (d) alone. Laws 33-18 and 15-19 had their first general electoral implementation in 2020, outside the panel, and the permanent-party public-finance relationship already existed; neither persistence nor later implementation creates another 2018–2019 episode.

## 8. Annual-file construction and interpretation

The DOM rows in `data_clean/regime_structural.csv` contain exactly the six fields `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`, with `DOM` throughout and years ordered 1945–2019. Flags are binary. A formal positive year receives its sequential annual `RC-DOM-NN`; zero formal rows have blank `regime_event_id`. A structural ID appears only in its principal threshold year; every other row has blank `structural_episode_id`. Multiple qualifying acts in a year collapse into one annual formal ID. Structural persistence and repeated operation never create additional annual ones.

The positive formal years are **1947, 1955, 1959, 1960, 1961, 1962, 1963, 1965, 1966, 1968, 1969, 1977, 1991, 1992, 1994, 1995, 1997, 1998, 2000, 2001, 2002, 2003, 2004, 2005, 2007, 2009, 2010, 2011, 2015, 2018 and 2019**. The structural principal years are **1962 (`PS-DOM-01`), 1966 (`PS-DOM-02`), 1998 (`PS-DOM-03`), 2004 (`PS-DOM-04`) and 2012 (`PS-DOM-05`)**. Formal dating follows promulgation/formal entry into force; structural dating follows actual operation and is kept separate.

# Costa Rica (CRI), Step 4: RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel.

## 1. Continuity and legal baseline

CRI is one continuous country throughout the 75-year panel. The 1871 Constitution, as amended through 7 December 1946, supplies the opening baseline. Its nationally relevant rules included citizenship and suffrage, a directly elected president and Congress, legislative responsibility and treaty consent, emergency powers, and a Supreme Court with legislative participation in appointments [PGR-1871; HIST-1871]. The 1946 Electoral Code created the Tribunal Nacional Electoral and a national electoral register, but retained representation of the three branches and congressional ratification of the presidential result [PGR-EL1946; TSE-1949].

The civil war did not create a new panel country. Decree-Law 1 of 8 May 1948 constituted the Junta Fundadora de la Segunda República; Decree-Law 2 displaced the 1871 Constitution except for expressly preserved individual, national, and social guarantees and temporarily retained other laws. The Junta exercised both legislative and executive authority without Congress [PGR-JUNTA1; TSE-1948]. This is a constitutional suspension within the same CRI series. The 1948–1949 decrees, the elected Constituent Assembly, and the Constitution approved on 7 November 1949 and fully effective on 8 November 1949 are successive formal orders in that same series [PGR-CP; TSE-1948]. The new Constitution restored a national legislature, introduced two elected vice presidents, gave the Tribunal Supremo de Elecciones (TSE) constitutional status and exclusive electoral authority, extended national suffrage to women, and retained the communist-party proscription [PGR-CP; TSE-1948]. Later amendments are events in this continuing order, not new countries.

Formal years use the act's promulgation/official entry-into-force convention. Constitutional Article 129 supplies the default ten-days-after-publication rule when an act designates no other date; the note does not confuse that formal year with later administrative implementation [PGR-CP]. Economic performance, election winners, government turnover, political labels, V-Dem, Polity, and CHISOLS were not used as coding evidence.

## 2. Results

- **RegimeChange:** 32 country-years and 32 sequential annual IDs, `RC-CRI-01` through `RC-CRI-32`.
- **StructuralChange:** 6 episodes and principal years: `PS-CRI-01` (1948), `PS-CRI-02` (1949), `PS-CRI-03` (1969), `PS-CRI-04` (1975), `PS-CRI-05` (1998), and `PS-CRI-06` (2003).
- **Coverage:** all 75 years have explicit `ccp_coverage = True`. All 38 CCP event rows are dispositioned below. The content extract contains 38 matching event rows; CCP non-events were independently screened rather than treated as proof of no qualifying statute.

Formal positive years are 1946, 1948, 1949, 1952, 1956, 1959, 1961, 1963, 1965, 1968, 1969, 1971, 1972, 1975, 1988, 1989, 1990, 1992, 1993, 1994, 1996, 1997, 2000, 2001, 2002, 2003, 2006, 2009, 2011, 2013, 2016, and 2018. Structural principal years are 1948, 1949, 1969, 1975, 1998, and 2003.

## 3. Named source register

### Candidate chronology and original CCP inputs

- **CCP-CHRON:** Comparative Constitutions Project, chronology, original raw path `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`. Used only for candidates and coverage.
- **CCP-CONTENT:** Comparative Constitutions Project, content, original raw path `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`. Used only for candidate navigation; legal text controls all decisions.

### Official constitutional and legal texts

- **PGR-1871:** Procuraduría General de la República (PGR), [Constitución Política (1871), SINALEVI](https://pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=41241&nValor3=86819&strTipM=TC).
- **HIST-1871:** [Constitución de 1871 con reformas y adiciones al 7 de diciembre de 1946, text prepared for the 1949 Constituent Assembly](https://www.rodolfosaborio.com/actas/const1871.html), primary-text reproduction used to compare the pre-1949 baseline.
- **PGR-JUNTA1:** PGR, [Decree constituting the Consejo de Gobierno Provisorio/Junta Fundadora](https://pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_norma.aspx?param1=NRM&nValor1=1&nValor2=35852&nValor3=122884&strTipM=FN).
- **PGR-DL105:** PGR, [Decree-Law 105, prohibition of parties opposed to representative democratic government](https://www.pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_articulo.aspx?param1=NRA&nValor1=1&nValor2=3114&nValor3=86818&nValor5=210895&strTipM=FA).
- **PGR-CP:** PGR, [Constitución Política de la República de Costa Rica and reform annotations](https://www.pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=871&nValor3=928&strTipM=TC).
- **IN-CP:** Imprenta Nacional, [official digital Constitution with reform history](https://www.imprentanacional.go.cr/editorialdigital/libros/textos%20juridicos/constitucion_politica_digital_edincr.pdf).
- **CP-2003:** Georgetown Political Database of the Americas, [1949 Constitution with amendments through 2003](https://pdba.georgetown.edu/Constitutions/Costa/costa2.html), primary-text reproduction used to compare superseded wording and amendment dates.
- **PGR-EL1946:** PGR, [Código Electoral (1946)](https://pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=32168&nValor3=33937&strTipM=TC).
- **PGR-EL1952:** PGR, [Código Electoral, Law 1536 of 1952](https://pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=64889&nValor3=75522&strTipM=TC).
- **PGR-SALA:** PGR, [Law 7135, Ley de la Jurisdicción Constitucional](https://www.pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?nValor1=1&nValor2=38533&nValor3=81360&param1=NRTC&strTipM=TC).
- **PGR-WOMEN:** PGR, [Law 7142, Ley de Promoción de la Igualdad Social de la Mujer](https://pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=10806&strTipM=TC).
- **PGR-DEF:** PGR, [Law 7319, Defensoría de los Habitantes](https://pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_articulo.aspx?param1=NRA&nValor1=1&nValor2=11296&nValor3=12127&nValor5=65605&nValor6=17/11/1992&strTipM=FA).
- **PGR-CGR:** PGR, [Law 7428, Ley Orgánica de la Contraloría General de la República](https://www.pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?nValor1=1&nValor2=21629).
- **PGR-REF1:** PGR, [Law 8491, Ley de Iniciativa Popular](https://pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=56833&nValor3=62331&strTipM=TC).
- **PGR-REF2:** PGR, [Law 8492, Regulación del Referéndum](https://pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?nValor1=1&nValor2=56821&nValor3=77641&param1=NRTC&strTipM=TC).
- **PGR-EL2009:** PGR, [Law 8765, Código Electoral](https://www.pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=66148&nValor3=88327&strTipM=TC); official TSE [PDF](https://www.tse.go.cr/pdf/normativa/codigoelectoral.pdf).
- **PGR-9003:** PGR, [Law 9003, amendment of Article 102 of Law 7135](https://www.pgrweb.go.cr/scij/Busqueda/Normativa/normas/nrm_articulo.aspx?param1=NRA&nValor1=1&nValor2=71538&nValor3=86861&nValor5=2&nValor6=31/10/2011%2000:00:00&strTipM=FA).
- **PGR-9407:** PGR, [Law 9407, electoral spending limits for 2018 and 2020](https://www.pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&param2=1&nValor1=1&nValor2=83119&nValor3=106570&strTipM=TC&lResultado=3&nValor4=1&strSelect=sel).
- **PGR-9571:** PGR, [Law 9571, loss of a deputy's credential for breach of probity](https://www.pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_articulo.aspx?param1=NRA&nValor1=1&nValor2=87025&nValor3=113182&nValor5=2&nValor6=23/5/2018%2000:00:00&strTipM=FA).
- **PGR-9696:** PGR, [Law 9696, fiscal sustainability and multiyear budgeting](https://www.pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=89352&strTipM=TC).

### Institutional operation and corroboration

- **TSE-1948:** Tribunal Supremo de Elecciones (TSE), Carolina Mora Chinchilla, [“Las elecciones olvidadas: 1948 a 1949”](https://www.tse.go.cr/revista/art/27/mora_chinchilla.htm): Junta decrees, party exclusions, the December 1948 constituent election, the 2 October 1949 national election, installation of the Legislative Assembly, and early TSE operation.
- **TSE-1949:** TSE, Carolina Mora Chinchilla, [“La creación del Tribunal Supremo de Elecciones de Costa Rica en 1949”](https://www.tse.go.cr/revista/art/9/mora_chinchilla.pdf): movement from executive involvement to constitutionally independent electoral administration.
- **TSE-HISTORY:** TSE, [“Hechos relevantes del TSE (1946–2009)”](https://www.tse.go.cr/revista/art/9/hechos_relevantes.pdf), institutional chronology used for the electoral-statute screen.
- **PGR-ICCPR:** PGR, [official legal opinion recording approval of the ICCPR by Law 4229 of 11 December 1968](https://pgrweb.go.cr/scij/Busqueda/Normativa/Pronunciamiento/pro_ref_jur.aspx?param1=PRRJ&param6=1&nDictamen=6873&strTipM=J).
- **PGR-ACHR:** PGR, [Law 4534 of 23 February 1970, approval of the American Convention on Human Rights](https://www.pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=36150&nValor3=38111&strTipM=TC), later corroboration of treaty-consent operation.
- **TSE-FIN:** TSE, Luis Antonio Sobrado González, [“La financiación de los partidos políticos en Costa Rica”](https://www.tse.go.cr/revista/art/8/Sobrado_Gonzalez.pdf): Laws 2036, 4765, 4973, 7094, 7653, 8119 and 8123; campaign reimbursement versus permanent organization/training; TSE/Contraloría verification and Treasury payment operation.
- **TSE-QUOTA:** TSE, [Resolution 1863-1999](https://www.tse.go.cr/juris/electorales/1863-1999.HTM): enforcement of the 40 percent rule and the finding that the old advance-finance reference in Law 7142 had become empty.
- **PEN-JUD:** Estado de la Nación, [“Evolución del nombramiento de magistrados de la Corte Suprema de Justicia”](https://repositorio.conare.ac.cr/server/api/core/bitstreams/4ffc758b-a62c-46a2-821a-162bc34de2c1/content): legislative acts and appointment outcomes under the post-2003 38-vote rule.
- **TSE-REELEC:** TSE, [Resolution 0276-E-2006](https://www.tse.go.cr/juris/electorales/0276-E-2006.HTM): operative effect of Sala Constitucional Resolution 2771-03 and restoration of nonconsecutive presidential eligibility.
- **TSE-REFORM:** TSE, [Reforma Electoral](https://www.tse.go.cr/pdf/publicaciones/Reforma-Electoral.pdf), institutional history and development of electoral governance.
- **TSE-REFLIST:** TSE, [list of approved reforms to the Electoral Code](https://www.tse.go.cr/pdf/ifed/Proyectos_y_leyes_aprobadas_de_reformas_al_cod_electoral.pdf), used for non-event-year statute screening.

## 4. National-scope application

Accepted formal acts directly change national voting/candidacy, party registration or finance, selection/composition/tenure of the national executive or legislature, treaty consent, emergency or decree authority, constitutional adjudication, or national checks including the ombudsman and legislative audit. Constitutional replacement and suspension qualify independently. Local municipal rules, nationality and general rights, education and university finance, social policy, fiscal sustainability, public pay, routine court organization/procedure, routine administration, individual successions and court judgments operating existing rules are excluded unless a mixed act contains a qualifying national component. A separate qualifying statute can make a CCP amendment year positive even where the constitutional amendment itself is excluded.

For StructuralChange, each claimed dimension has a separate legal anchor and operative proof. Franchise expansion alone is not dimension (b); the 1961 seat increase is not (b); campaign reimbursement is not durable party–state integration; repeated checking reforms remain (a); court judgments and elections supply operative evidence rather than new formal events; and no old dimension is carried forward merely because it persists.

## 5. Accepted formal-event ledger

| Annual ID | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-CRI-01 | 1946 | CCP amendment excluded; separate statute accepted | Law 500, first Electoral Code: national voting/candidacy, electoral register and Tribunal Nacional Electoral. Law 540's civil-service rules are excluded as public administration. | CCP-CHRON; PGR-EL1946; TSE-1949 |
| RC-CRI-02 | 1948 | Suspension accepted | Decree-Laws 1–2 suspended the 1871 order and concentrated legislative/executive authority in the Junta; Decree-Law 105 directly excluded parties from national political competition. | PGR-JUNTA1; PGR-DL105; TSE-1948 |
| RC-CRI-03 | 1949 | New constitution accepted | 1949 Constitution replaced the national order: restored the legislature, changed presidential succession, voting and candidacy, established independent constitutional electoral administration, and retained party exclusions. | PGR-CP; TSE-1948; TSE-1949 |
| RC-CRI-04 | 1952 | Non-event; statute accepted | Law 1536, Electoral Code: national voting/candidacy, party registration/competition, and national electoral administration. | PGR-EL1952; TSE-HISTORY |
| RC-CRI-05 | 1956 | Amendment accepted in part | Law 2036 amended Article 96 to create a state contribution to parties' national election expenses. Law 2026's judicial professional qualification is excluded as routine judicial organization. | CP-2003; TSE-FIN |
| RC-CRI-06 | 1959 | Amendment accepted in part | Law 2345 made national suffrage obligatory and altered TSE composition/operation; budget parts of the mixed reform are excluded. | CP-2003; PGR-CP |
| RC-CRI-07 | 1961 | Amendment accepted in part | Laws 2740–2741 altered TSE composition and increased the Legislative Assembly from 45 to 57 deputies; social-security, municipal and budget components are excluded separately. | CP-2003; PGR-CP |
| RC-CRI-08 | 1963 | Amendment accepted in part | Law 3118 amended Article 111 on ministerial service and return to the Assembly, directly affecting national legislative tenure. Article 49's contentious-administrative jurisdiction is excluded. | CP-2003; PGR-CP |
| RC-CRI-09 | 1965 | Amendment accepted | Law 3513 altered TSE membership and six-year renewal terms. | CP-2003; PGR-CP |
| RC-CRI-10 | 1968 | Amendment accepted in part | Law 4123 changed treaty hierarchy and legislative treaty consent, including a two-thirds rule for transfers to a regional legal order and treatment of lower-rank protocols; it also changed general constitutional-reform convocation. Autonomous-administration wording alone is not the qualifying component. | CP-2003; PGR-CP; PGR-ICCPR |
| RC-CRI-11 | 1969 | Amendment accepted | Law 4349 amended Article 132(1) to prohibit presidential reelection absolutely, a direct national executive tenure rule. | CP-2003; PGR-CP |
| RC-CRI-12 | 1971 | Amendment accepted in part | Law 4763 lowered national citizenship/voting age to 18; Law 4765 authorized advance public financing of parties' electoral activity. Law 4764's establishment clause is excluded. | CP-2003; TSE-FIN |
| RC-CRI-13 | 1972 | Amendment accepted | Law 4973 amended Article 96(c), extending state-contribution eligibility to qualifying provincial parties. | CP-2003; TSE-FIN |
| RC-CRI-14 | 1975 | Amendments accepted in part | Laws 5697–5704: Article 9 gave TSE the rank/independence of a state power; Article 10 broadened constitutional review; Article 98 removed party-formation restrictions; Articles 111, 139(5), and 140(19) altered legislative tenure and executive checks. Maritime, education and other nonqualifying components are excluded separately. | CP-2003; PGR-CP; TSE-REFORM |
| RC-CRI-15 | 1988 | Non-event; statute accepted | Law 7094 strengthened national party registration, party statutes and public/private financing rules. | TSE-FIN; TSE-REFLIST |
| RC-CRI-16 | 1989 | Amendment and separate statute accepted | Law 7128 created the specialized constitutional chamber and expanded review, standing and veto-review authority; Law 7135 implemented the new constitutional jurisdiction. | PGR-CP; PGR-SALA |
| RC-CRI-17 | 1990 | Non-event; statute accepted | Law 7142 required party mechanisms for women's participation and earmarked a share of advance public finance for their formation/participation. | PGR-WOMEN; TSE-QUOTA |
| RC-CRI-18 | 1992 | Non-event; statute accepted | Law 7319 created the Defensoría de los Habitantes as a national ombudsman with legislative appointment and investigation/oversight functions. | PGR-DEF |
| RC-CRI-19 | 1993 | Amendment accepted | Law 7347 amended Article 124 to permit delegation of full legislative approval to permanent commissions, while reserving specified national matters and plenary recall. | CP-2003; PGR-CP |
| RC-CRI-20 | 1994 | CCP amendment excluded; separate statute accepted | Law 7428 reorganized the Contraloría as the Assembly's functionally independent national fiscal-audit institution. The Article 50 environmental amendment is excluded as a general right. | PGR-CGR; CP-2003 |
| RC-CRI-21 | 1996 | CCP amendment excluded; separate statute accepted | Law 7653 comprehensively revised party registration, internal organization, the 40 percent candidacy rule and public/private party finance. Article 46's monopoly rule is excluded as economic policy. | TSE-FIN; TSE-QUOTA; CP-2003 |
| RC-CRI-22 | 1997 | Amendments accepted in part | Laws 7674–7675 added non-discrimination in party candidate designation, permanent organization/training finance and democratic internal party rules; Article 139(5) also changed presidential travel checking. Article 78 education finance is excluded. | CP-2003; TSE-FIN; PGR-CP |
| RC-CRI-23 | 2000 | Amendment accepted in part | Law 8004 changed the temporal reach of presidential/ministerial nonpenal responsibility, directly affecting national executive accountability. Law 8003's general evaluation of public administration is excluded separately because a specific new national political check is not established by that text alone. | CP-2003; PGR-CP |
| RC-CRI-24 | 2001 | CCP amendments excluded; separate statute accepted | Law 8123 changed general private-contribution/electoral-finance rules. Laws 8105–8106 are municipal-only; Law 8119 is a one-cycle amount reduction and Law 8121 technical campaign administration, excluded separately. | TSE-FIN; CP-2003 |
| RC-CRI-25 | 2002 | Amendment accepted | Law 8281 introduced popular legislative initiative and referendum, TSE administration of referendums, and a referendum route for partial constitutional reform. Its transitory delayed operation, but not its formal enactment year. | CP-2003; PGR-CP |
| RC-CRI-26 | 2003 | Amendment accepted in part | Law 8365 required a two-thirds Assembly vote for Supreme Court appointment and specified replacement timing, directly changing national judicial-selection checks. Law 8364's addition of “participativo” is excluded as declaratory. | CP-2003; PEN-JUD |
| RC-CRI-27 | 2006 | Non-event; statutes accepted | Laws 8491 and 8492 supplied general operative procedures for national popular initiatives and referendums implementing Article 105. | PGR-REF1; PGR-REF2 |
| RC-CRI-28 | 2009 | Non-event; statute accepted | Law 8765 replaced the Electoral Code, including 50 percent parity and sex alternation in national lists, party registration and internal governance, public/private finance, and electoral administration/adjudication. | PGR-EL2009 |
| RC-CRI-29 | 2011 | CCP amendments excluded; separate statute accepted | Law 9003 amended Article 102 of the Constitutional Jurisdiction Law on execution/effect of constitutional judgments, directly changing the operation of national constitutional review. Laws 8952 (solidarism) and 8954 (education finance) are excluded. | PGR-9003; CP-2003 |
| RC-CRI-30 | 2013 | Non-event; statute accepted | Law 9168 revised advance payment of the state contribution to continuing national/provincial party organizations. | TSE-FIN; PGR-EL2009 |
| RC-CRI-31 | 2016 | Non-event; statute accepted | Law 9407 created a statutory cap on state electoral spending for the 2018 and 2020 campaigns, a direct party-finance/competition rule rather than an annual appropriation. | PGR-9407 |
| RC-CRI-32 | 2018 | Amendment accepted | Law 9571 added loss of a deputy's credential for breach of constitutional probity, directly changing national legislative tenure/removal. | PGR-9571; PGR-CP |

## 6. Complete CCP disposition (38/38)

| CCP year/type | Disposition and actual-content reason |
|---|---|
| 1946 amendment | **Excluded as CCP event; positive through separate statute.** Law 540 established civil-service/public-administration rules. Law 500 qualifies independently: RC-CRI-01. |
| 1948 suspension | **Accepted:** constitutional suspension plus direct party exclusion, RC-CRI-02. |
| 1949 new | **Accepted:** replacement national constitution, RC-CRI-03. |
| 1954 amendment | **Excluded:** Law 1749 concerned Supreme Court size/integration and constitutional procedure for reducing it; no demonstrated new constitutional adjudication or national access/authority rule. |
| 1956 amendment | **Accepted in part:** Law 2036 party finance qualifies, RC-CRI-05; Law 2026 judicial professional qualification excluded. |
| 1957 amendment | **Excluded:** Law 2122 concerned ordinary-budget preparation/execution, not national political access or authority. |
| 1958 amendment | **Excluded:** Law 2214 concerned municipal regidores and local installation, outside national scope. |
| 1959 amendment | **Accepted in part:** compulsory national voting and TSE composition, RC-CRI-06; budget provisions excluded. |
| 1961 amendment | **Accepted in part:** TSE and 57-member national Assembly, RC-CRI-07; social, local and budget parts excluded. |
| 1963 amendment | **Accepted in part:** Article 111 national legislative tenure, RC-CRI-08; Article 49 excluded as ordinary judicial jurisdiction. |
| 1965 amendment | **Accepted:** TSE composition and terms, RC-CRI-09. |
| 1968 amendment | **Accepted in part:** treaty hierarchy/consent and national institutional checks, RC-CRI-10; autonomous-administration wording alone excluded. |
| 1969 amendment | **Accepted:** absolute presidential term prohibition, RC-CRI-11. |
| 1971 amendment | **Accepted in part:** voting age and advance party finance, RC-CRI-12; establishment-clause reform excluded. |
| 1972 amendment | **Accepted:** provincial-party public-finance eligibility, RC-CRI-13. |
| 1973 amendment | **Excluded:** Law 5202 concerned compulsory/free education and administration of scholarships, not national political rules. |
| 1975 amendment | **Accepted in part:** TSE rank, constitutional review, party legalization and national checks, RC-CRI-14; maritime/education and other excluded parts recorded separately. |
| 1977 amendment | **Excluded:** Law 6052 concerned education/university finance; Law 6053 changed a constitutional-commission reporting deadline from 8 to 20 days, routine amendment procedure without changed allocation of national authority. |
| 1981 amendment | **Excluded:** Law 6580 concerned the special university fund and its distribution. |
| 1982 amendment | **Excluded:** Law 6769 concerned routine selection/terms of presidents of the Supreme Court and its chambers. |
| 1984 amendment | **Excluded:** Law 6960 concerned deputies' pay and technical/administrative assistance. |
| 1987 amendment | **Excluded:** Law 7065 concerned naturalization, not national political access or institutional authority. |
| 1989 amendment | **Accepted:** constitutional chamber and implementing jurisdiction statute, RC-CRI-16. |
| 1991 amendment | **Excluded:** Law 7242 protected privacy and communications, a general right without direct national access/checking change. |
| 1993 amendment | **Accepted:** Article 124 delegated lawmaking to permanent commissions with national reservations, RC-CRI-19. |
| 1994 amendment | **Excluded as CCP event; positive through separate statute.** Environmental Article 50 is a general right; Law 7428 independently qualifies: RC-CRI-20. |
| 1995 amendment | **Excluded:** Law 7514 concerned loss/renunciation of nationality, not national political rules. |
| 1996 amendment | **Excluded as CCP event; positive through separate statute.** Article 46 concerned monopoly/economic policy; Law 7653 independently qualifies: RC-CRI-21. |
| 1997 amendment | **Accepted in part:** party candidates, organization/training finance and internal democracy, RC-CRI-22; education budget excluded. |
| 1999 amendment | **Excluded:** Laws 7879–7880 concerned nationality and extradition/general rights, not national access or institutional authority. |
| 2000 amendment | **Accepted in part:** Law 8004 temporal presidential/ministerial responsibility, RC-CRI-23; Law 8003 general public-administration evaluation is excluded without a demonstrated new national political check. |
| 2001 amendment | **Excluded as CCP event; positive through separate statute.** Laws 8105–8106 are municipal; Law 8123 independently qualifies: RC-CRI-24. |
| 2002 amendment | **Accepted:** popular lawmaking/referendum and TSE referendum authority, RC-CRI-25. |
| 2003 amendment | **Accepted in part:** Law 8365 judicial appointment/replacement checks, RC-CRI-26; Law 8364's declaratory “participativo” excluded. |
| 2011 amendment | **Excluded as CCP event; positive through separate statute.** Laws 8952 and 8954 concern solidarism and education finance; Law 9003 independently qualifies: RC-CRI-29. |
| 2015 amendment | **Excluded:** Law 9305 declares the multiethnic/pluricultural character of the Republic without changing national access or authority. |
| 2018 amendment | **Accepted:** Law 9571 national deputy removal for breach of probity, RC-CRI-32. |
| 2019 amendment | **Excluded:** Law 9696 concerns fiscal sustainability/multiyear budgets; Law 9697 concerns special protection of persons with disabilities. Neither directly changes national political access or authority. |

## 7. Additional non-CCP candidates and rejected formal acts

The non-event screen used the TSE reform chronology, PGR legal texts, and institutional records for national electoral, party/party-finance, constitutional/judicial, emergency, ombudsman/audit, and parliamentary-checking instruments. Accepted non-CCP events are already in the ledger: 1952, 1988, 1990, 1992, 1994, 1996, 2001, 2006, 2009, 2011, 2013, and 2016.

Other material candidates were rejected as follows:

- **1947 Tribunal Nacional Electoral begins work:** operation of the 1946 statute, corroboration only; no new general rule.
- **1950 first female municipal vote and 1953 first general-election female vote:** implementation of the 1949 franchise, not new formal acts; local implementation alone is outside scope, and later elections only corroborate effectiveness.
- **1978 Ley General de la Administración Pública (Law 6227) and subsequent disaster/emergency administration:** general executive/administrative organization and implementation of existing constitutional emergency authority, with no independently identified new national emergency/decree allocation.
- **1982 Law 6769:** routine Supreme Court/chamber presidency, also a CCP exclusion above.
- **1998 Código Municipal (Law 7794) and 2001 Laws 8105–8106:** municipal autonomy/offices and local district institutions, outside national scope.
- **2001 Laws 8119 and 8121:** respectively a one-election reduction of the contribution amount and technical campaign/transport rules; no durable new general mechanism. Law 8123 is separately accepted.
- **2003 Sala Constitucional Resolution 2771-03:** authoritative operative removal of the 1969 presidential eligibility prohibition, considered under StructuralChange but excluded from RegimeChange because a court judgment operating existing constitutional-review authority is not a new formal act.
- **2007 first national referendum and Law 8622 implementing its result:** operation of the 2006 framework and a treaty-specific outcome, not another general rule.
- **2010 first national election under the 2009 parity rules and 2014 advance-party-finance payments:** operative corroboration only, not fresh formal events.
- **2017 TSE electoral territorial/administrative regulations:** technical implementation and district maintenance, with no new national selection/access rule.
- **Failed constitutional and electoral proposals:** excluded; only enacted texts were considered.

## 8. Accepted structural episodes

### PS-CRI-01 — 1948: Junta concentration and opposition exclusion

- **Process interval:** 8 May–17 July 1948 (continued operation through the December constituent election).
- **Effective pair:** dimension (a), 8 May 1948; dimension (b), 17 July 1948; difference 0 years. **Principal year: 1948.**
- **Dimension (a), concentration of powers:** Decree-Law 1 created the Junta and, with Decree-Law 2, displaced the constitutional legislature; the Junta exercised legislative and executive powers without Congress [PGR-JUNTA1; TSE-1948]. This was immediately operative, not merely promulgated: the Junta governed from 8 May and issued the decree framework.
- **Dimension (b), independence of representation:** Decree-Law 105 prohibited organization/functioning of parties opposed to the representative democratic regime, applied to the Communist Party [PGR-DL105]. Operatively, Republican and Vanguardia Popular did not participate in the December 1948 constituent election, and communists were also excluded in 1949 [TSE-1948].
- **Direction:** negative on both separation/checks and independent representation. **Confidence: high.** The legal acts and actual exclusion are directly documented.

### PS-CRI-02 — 1949: Independent electoral administration and restored direct national representation

- **Process interval:** constituent preparation through the 2 October election and 7–8 November constitutional installation.
- **Effective pair:** dimension (b), 2 October 1949; dimension (a), November 1949; difference 0 years. **Principal year: 1949.**
- **Dimension (b), restored direct national representation:** Articles 106–107 supplied provincial election of national deputies; TSE actually conducted the 2 October election for vice presidents and deputies, and the Legislative Assembly installed on 8 November [PGR-CP; TSE-1948]. This restored elected national representation after its 1948 displacement; it is not a seat-share inference.
- **Dimension (a), separation/checking in practice:** the 1949 Constitution gave TSE exclusive, independent organization, direction and supervision of suffrage and constitutional status, moving durable electoral administration away from the executive/branch-representative model [PGR-CP; TSE-1949]. TSE used the revised chapters to conduct the October election and subsequently operated under the constitutional order; the official TSE history identifies this as complete separation from the Executive [TSE-1948; TSE-1949].
- **Direction:** positive on both dimensions. **Confidence: high.** These are new 1949 operative changes, not persistence of PS-CRI-01. Women's franchise expansion is not needed for (b).

### PS-CRI-03 — 1969: Treaty-consent/checking change plus an absolute presidential term prohibition

- **Process interval:** 31 May 1968–11 July 1969.
- **Effective pair:** dimension (a), 1968; dimension (d), 1969; difference 1 year. **Principal year: 1969.**
- **Dimension (a), national institutional checks:** Law 4123 rewrote Articles 7 and 121 on treaty hierarchy/consent, required two-thirds legislative approval for transfers to a regional legal order, specified treatment of lower-rank protocols, and changed the constituent-assembly convocation rule [CP-2003; PGR-CP]. Operation began in 1968: the Assembly approved the ICCPR by Law 4229 on 11 December 1968 under the revised treaty order; approval of the American Convention by Law 4534 in 1970 further corroborates operation [PGR-ICCPR; PGR-ACHR].
- **Dimension (d), capacity to control rulers:** Law 4349 amended Article 132(1) to bar anyone who had served as president from being elected again. The self-executing prohibition immediately changed presidential continuity capacity [CP-2003; PGR-CP]. It remained operative until the Constitutional Chamber annulled it in 2003.
- **Direction:** strengthened treaty/checking and executive-continuity control. **Confidence: medium-high.** The term-limit anchor is unambiguous; treaty operation is documented, although the treaty dimension is the review-sensitive part because subsequent reforms also concern treaty implementation.

### PS-CRI-04 — 1975: Electoral/constitutional checking and party legalization

- **Process interval:** 4–13 June 1975, with implementation confirmed in the 1978 election.
- **Effective pair:** dimension (a), June 1975; dimension (b), June 1975; difference 0 years. **Principal year: 1975.**
- **Dimension (a), separation/checking:** Law 5704 added TSE's rank and independence as a state power to Article 9, while Law 5701 broadened the constitutional chamber's review from the prior narrower model to norms of any nature and public-law acts and added competence conflicts/consultations [CP-2003; PGR-CP]. TSE exercised this elevated independent authority in subsequent national elections; constitutional review operated through the specialized chamber [TSE-REFORM; PGR-SALA].
- **Dimension (b), independence of representation:** Law 5698 removed the Article 98 restrictions used to proscribe the Communist Party, restoring lawful national party competition [CP-2003; TSE-1949]. The rule took effect immediately and left-wing parties subsequently registered and competed, including Pueblo Unido in 1978; elections corroborate rather than supply the legal dimension.
- **Direction:** positive on both dimensions. **Confidence: high.** The two effects are institutionally distinct: checking/electoral governance versus opposition access.

### PS-CRI-05 — 1998: Candidacy rules and durable public financing of permanent party organization

- **Process interval:** 28 November 1996–July 1998 (first general-election cycle under the paired rules).
- **Effective pair:** dimension (b), February 1998; dimension (c), July 1998; difference 0 years. **Principal year: 1998.**
- **Dimension (b), representatives' relationship/candidacy:** Law 7653 required a minimum 40 percent of women in party structures, popular-election lists and delegations [TSE-QUOTA]. The rule was applied to the 1998 national lists. TSE Resolution 1863-1999 subsequently required eligible positions and refused noncompliant future registrations, confirming sustained operation rather than a seat-arithmetic inference.
- **Dimension (c), durable party–state integration:** Law 7675 amended Article 96 so that the recurring state contribution covers not only electoral participation but parties' “capacitación y organización política,” with each permanent party setting its allocation and proving expenditure to TSE [CP-2003; TSE-FIN]. TSE's July 1998 session 11437 required expenditure verification for receipt of the contribution; the official financing review records organization and training expenditure across the whole four-year period and the TSE/Contraloría/Treasury payment cycle. This is rule-based support for permanent organizations, unlike the 1956 reimbursement or 1971–1972 electoral advances.
- **Direction:** mixed: broader candidacy access and multiparty public integration while replacing discretionary/private funding dependence. **Confidence: medium-high.** **Alternative:** 2002 is the defensible alternative principal year if review requires the completed post-election Treasury payment rather than TSE's July 1998 operative verification cycle; either pairing remains within two years.

### PS-CRI-06 — 2003: Judicial-selection change and restored nonconsecutive presidential eligibility

- **Process interval:** 4 April–31 July 2003.
- **Effective pair:** dimension (d), 4 April 2003; dimension (a), 31 July 2003; difference 0 years. **Principal year: 2003.**
- **Dimension (d), control over executive continuity:** Sala Constitucional Resolution 2771-03 annulled Law 4349's absolute prohibition and restored the prior nonconsecutive eligibility rule [PGR-CP; TSE-REELEC]. This judicial act immediately changed legal capacity; TSE later treated Óscar Arias's 2006 candidacy as governed by the restored rule, corroborating operation without supplying the dimension through alternation.
- **Dimension (a), judicial-governance checks:** Law 8365, published 31 July, required two-thirds of the entire Assembly (38 votes) to elect Supreme Court magistrates and set replacement timing [CP-2003]. The Estado de la Nación review of legislative acts documents the subsequent 38-vote appointment process and changed nomination practice, including the post-reform appointments and reappointment votes [PEN-JUD].
- **Direction:** mixed: broader cross-party judicial appointment consensus but reduced electoral prohibition on returning presidents. **Confidence: medium-high.** The court judgment is a structural legal/institutional anchor only; it is not counted as RegimeChange.

## 9. Rejected structural windows

- **1946–1947:** the Electoral Code supplied a semi-autonomous electoral-administration change (a), but no second effective dimension. Existing direct territorial representation and campaign administration do not become (b); operation in 1947 proves implementation only.
- **1956–1959:** Law 2036 was post-election expense reimbursement, not demonstrated permanent-party organizational integration (c). Law 2345's compulsory voting does not automatically establish (b), and judicial qualifications/budget changes do not supply another dimension.
- **1961:** increasing the Assembly from 45 to 57 seats is arithmetic representation and cannot supply (b); TSE composition changes remain (a) alone.
- **1968–1971:** PS-CRI-03 uses the valid 1968 (a) + 1969 (d) pair. The 1971 voting-age expansion is not automatically (b), and advance electoral finance does not establish durable (c); it cannot be added to manufacture a second episode.
- **1971–1972:** Laws 4765 and 4973 concerned electoral financing/advances and eligibility, not proof of permanent ordinary party organization and operation; no qualifying second dimension.
- **1975–1977:** PS-CRI-04 is accepted. The 1977 reporting-deadline change and education finance supply no different effective dimension; continued TSE independence is persistence.
- **1988–1992:** the Sala's creation supplies (a) in 1989. Law 7142's text suggested permanent women's formation finance, but its operative premise was advance funding, which was annulled in 1991; TSE later held the reference empty. Actual operation of durable (c) was not established. The Defensoría adds (a) in 1992–1993, both the same dimension and too late to pair with 1989 under `end-start <= 2`.
- **1993–1995:** delegated legislative approval and the 1994 Contraloría framework are checking changes within (a); nationality/environmental rules supply no second dimension.
- **1996–2000:** PS-CRI-05 is retained. The 2000 evaluation/accountability texts do not have enough demonstrated operative change in checking to create another episode, and Law 8004 adjusts an existing responsibility mechanism rather than establishing a new operative dimension.
- **2002–2003 and 2006:** Article 105 referendum/popular-initiative authority did not become operative until the 2006 statutes, so it cannot pair with the 2003 term-limit change (`2006-2003 = 3`). The 2003 judicial-selection and eligibility pair is used once. The 2006 framework itself supplies one effective dimension only; the 2007 referendum is operation, not another dimension.
- **2009–2010:** the 2009 parity/alternation rules establish (b) when applied in 2010, but comprehensive-code restatement does not independently prove another effective transfer, and election outcomes/seat shares cannot supply it.
- **2013–2016:** advance party payments and spending-cap changes alter an existing public-finance relationship; persistence of permanent-party integration is not a new (c). No different operative dimension is established.
- **2018–2019:** deputy probity removal supplies a national formal rule but only one potential checking dimension; fiscal sustainability and disability protection supply no second dimension.

## 10. Annual-file construction and interpretation

The CRI rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows for 1945–2019 and the schema `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`. Every formal act in a year is collapsed into one sequential annual RC ID. IDs are blank on corresponding zero rows. Structural IDs appear only in the six principal years; PS-CRI-05 is a structural-one/formal-zero year because the two anchors were enacted in 1996–1997 and became operative as a pair in 1998. Effective years, rather than enactment years alone, control every structural pair.

No episode is inferred from economic outcomes, party labels, incumbency or electoral winners. Persistence after an episode is not recoded annually.

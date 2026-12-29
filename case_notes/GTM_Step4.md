# Guatemala (GTM), Step 4: RegimeChange and StructuralChange, 1945–2019

**Status:** calibration pending user review. The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel.

## 1. Country continuity and legal baseline

GTM is one continuous country throughout 1945–2019. The revolutionary junta and its 1944 provisional acts supply the pre-period baseline. The 1945 Constitution replaces that provisional order but does not create a new panel country. The 1954 provisional statute, 1956 Constitution, 1963 suspension and Carta Fundamental, 1965 Constitution, 1982–83 military interim orders, 1985 Constitution, 1993–94 reforms, 1996 peace settlement, and later statutory reforms are successive national orders of the same GTM series. The Corte de Constitucionalidad's institutional constitutional history expressly treats the 1963 and 1982 instruments as interim orders that displaced, respectively, the 1956 and 1965 Constitutions [S02].

The formal variable dates promulgation or the legally conditioned entry into force, as appropriate. Thus the 1985 Constitution is a 1985 formal event although it entered into force on 14 January 1986, and the 1965 Constitution is a 1965 formal event although it entered into force on 5 May 1966. The 1993 congressional reform package required popular ratification and publication in 1994; it is dated to 1994, separately from Serrano's 1993 dissolution decree. Structural dates below are operative dates, not constitutional-promulgation dates.

## 2. Results

- Annual rows: **75**, ordered 1945–2019.
- `regime_change = 1`: **29 country-years**, with sequential `RC-GTM-01`–`RC-GTM-29`.
- `structural_change = 1`: **12 principal years**, with `PS-GTM-01`–`PS-GTM-12`.
- Principal structural years: **1945, 1948, 1954, 1956, 1963, 1966, 1982, 1983, 1986, 1989, 2004, 2017**.
- The 1986 CCP amendment row is not supported as a constitutional amendment; separate 1986 constitutional statutes qualify. The 1993 CCP amendment is accepted on content but date-corrected to its 1994 popular-ratification/entry-into-force year.
- Review-sensitive structural judgments are the early statutory pair in 1948, the electoral/judicial pair in 1989, the audit/electoral-access pair in 2004, and especially the judicial-governance/permanent-party-finance pair in 2017. Each is accepted only because distinct legal changes actually operated within the permitted interval.

## 3. Named source register

**S01 — Comparative Constitutions Project raw files:** CCP supplies candidates only. The original raw CCP paths are `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv` and `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`. The supplied 75-year chronology has `ccp_coverage=True` throughout and ten content-event rows.

- **S02 — Corte de Constitucionalidad, “Doscientos años de constitucionalismo guatemalteco (1825–2025)”:** [official constitutional history](https://opusmagna.cc.gob.gt/index.php/revista/article/download/164/144?inline=1). Used for succession of constitutions and interim orders, national institutions, and the 1993 crisis.
- **S03 — 1945 Constitution, primary-text reproduction:** [UNAM legal library](https://archivos.juridicas.unam.mx/www/bjv/libros/5/2210/24.pdf); operative installation corroborated by [Corte Interamericana documentation](https://www.corteidh.or.cr/tablas/29083.pdf).
- **S04 — 1956 Constitution, primary-text reproduction sourced to Ministerio de Relaciones Exteriores:** [GLOBALCIT archive](https://data.globalcit.eu/NationalDB/docs/GU_Constitution%201956_as%20enacted_ORIGINAL%20LANGUAGE.pdf).
- **S05 — 1965 Constitution, primary-text reproduction sourced to Ministerio de Relaciones Exteriores:** [GLOBALCIT archive](https://data.globalcit.eu/NationalDB/docs/GU_Constitution%201965_as%20enacted_ORIGINAL%20LANGUAGE.pdf).
- **S06 — Comisión Interamericana de Derechos Humanos, *Informe de País—Guatemala 1981*, cap. I:** [constitutional institutions and the 1965–68 statute inventory](https://cidh.oas.org/countryrep/Guatemala81sp/cap.1.htm).
- **S07 — Medrano and Conde, “Regulación jurídica de los partidos políticos en Guatemala,” Political Database of the Americas:** [legal history and party-finance rules](https://pdba.georgetown.edu/Parties/Guate/Leyes/regulacionjuridica.pdf).
- **S08 — Decreto-Ley 24-82, Estatuto Fundamental de Gobierno, including later modifications:** [GLOBALCIT primary-text reproduction](https://data.globalcit.eu/NationalDB/docs/GU_Act-Law%2024_1982_as%20enacted_ORIGINAL%20LANGUAGE.pdf); CIDH, [1983 report, cap. VII](https://cidh.oas.org/countryrep/guatemala83sp/Cap.7.htm), records parties suspended and the 1983 reopening.
- **S09 — Decreto-Ley 87-83, second reform to the Estatuto:** [primary decree reproduction](https://plazapublica.com.gt/sites/default/files/decreto_ley_87_-_83_-_segunda_reforma_a_efg.pdf).
- **S10 — Tribunal Supremo Electoral institutional history:** [TSE](https://www.tse.org.gt/homepage/historia), including Decretos 30-83, 31-83 and 32-83 and the 1984 election; OAS, [1983 report, cap. I](https://cidh.oas.org/countryrep/guatemala83sp/Cap.1.htm), records the institutional framework; OAS electoral observation records the first magistrates taking office in August 1983 [here](http://www.oas.org/sap/publications/1999/moe/guatemala/pbl_25_1999_spa.pdf).
- **S11 — 1985 Constitution as reformed in 1993:** [Conferencia Iberoamericana de Justicia Constitucional](https://www.cijc.org/es/NuestrasConstituciones/GUATEMALA-Constitucion.pdf), with [Congreso constitutional framework](https://www.congreso.gob.gt/contenido/20). The text identifies the 1993 reform, not a 1986 constitutional amendment.
- **S12 — Decreto 1-86, Ley de Amparo, Exhibición Personal y de Constitucionalidad:** [primary-text reproduction](https://pdba.georgetown.edu/Parties/Guate/Leyes/Decreto1-86.pdf); Corte de Constitucionalidad records its installation on 9 June 1986 [here](https://cc.gob.gt/index.php/mas-sobre-la-corte/).
- **S13 — Tribunal Supremo Electoral, electoral law and reforms:** [consolidated Decreto 1-85, LEPP](https://www.tse.org.gt/images/LEPP.pdf); [Decreto 10-04](https://www.iidh.ed.cr/images/capel/legislacion-electoral/Guatemala_Reformas%20a%20la%20Ley%20Electoral%20y%20de%20Partidos%20Politicos.pdf); [Decreto 35-2006](https://partylaw.org/download/Guatemala%2035%20-%202006%20-%20Reform%201.pdf); and [Decreto 26-2016](https://www.tse.org.gt/images/descargas/decreto262016.pdf).
- **S14 — Procurador de los Derechos Humanos statutory text:** [Decreto 54-86](https://www.pdh.org.gt/images/Documentos/Ley-del-Procurador.pdf).
- **S15 — Ley del Organismo Judicial:** [Decreto 2-89, Ministerio de Gobernación](https://mingob.gob.gt/wp-content/uploads/2020/10/ley-del-organismo-judicial.pdf); Congreso on its appointment and discipline functions [here](https://www.congreso.gob.gt/noticias_congreso/12220/2024/4).
- **S16 — Judicial career and nomination statutes:** [Decreto 24-95, OAS](https://www.oas.org/juridico/PDFs/mesicic2_gtm_ley_carrera_judicial.pdf); [Decreto 19-2009](https://docs.costa-rica.justia.com/nacionales/leyes/decreto-no-19-2009-may-21-2009.pdf), with the nomination list actually transmitted in the [2009 congressional diary](https://www.congreso.gob.gt/assets/uploads/info_legislativo/diario_de_sesiones/2b045-diario-final-034-2009__22-09-09.pdf); [Decreto 32-2016, Ministerio de Gobernación](https://mingob.gob.gt/wp-content/uploads/2020/10/LCJ_DECRETO_32-2016.pdf); and [Decreto 17-2017, OAS](https://www.oas.org/en/sla/dlc/mesicic/docs/mesicic5_gtm_anexo112.pdf).
- **S17 — Ministerio Público institutional record:** [MP history](https://www.mp.gob.gt/nosotros/) and [Decreto 40-94 record](https://www.congreso.gob.gt/detalle_pdf/decretos/1009); [Decreto 18-2016](https://www.acnur.org/fileadmin/Documentos/BDL/2016/10460.pdf?file=fileadmin/Documentos/BDL/2016/10460).
- **S18 — Parliamentary organic statutes:** [Decreto 63-94, official reproduction](https://mem.gob.gt/wp-content/uploads/2020/08/Ley-Organica-del-Organimos-Legislativo.pdf); the 1986 predecessor is identified in [Decreto 53-89](https://docs.costa-rica.justia.com/nacionales/modificaciones/decreto-no-53-1989-oct-18-1989.pdf).
- **S19 — Contraloría General de Cuentas:** [Decreto 31-2002](https://www.contraloria.gob.gt/imagenes/i_docs/i_leg_ley_org.pdf), [Decreto 13-2013](https://contraloria.gob.gt/imagenes/i_docs/i_leg_ley/2.1%20REFORMAS%20A%20LEY%20DE%20LA%20CGC%20DECRETO%2013-2013.pdf), and [actual audit functions](https://www.contraloria.gob.gt/index.php/atribuciones/).
- **S20 — Emergency statutes:** the first 1956 law is identified in this [constitutional study](https://revistas-colaboracion.juridicas.unam.mx/index.php/anuario-derecho-constitucional/article/download/30300/27350); [Decreto 7 of 1965 with Decreto 89-70, Ministerio de Gobernación](https://mingob.gob.gt/wp-content/uploads/2020/10/LEY-DEL-ORDEN-PUBLICO.pdf).
- **S21 — 2017 judicial implementation:** Organismo Judicial, [public competition CCJ-01-2017](http://www.oj.gob.gt/phocadownload/convocatorias/ccj/conformacion/AMPLIACION%20DE%20LA%20CONVOCATORIA%20CCJ-01-2017.pdf), and the 2017–18 implementation record indexed in [Memoria de Labores](https://web.oj.gob.gt/wp-content/uploads/2023/11/Memoria-de-Labores-2017-2018.pdf).
- **S22 — Party-finance operation:** the 1986–2007 payment series is reported in [ASIES/KAS, *Monografía de los partidos políticos 2004*](https://www.kas.de/c/document_library/get_file?uuid=43bb5866-29bf-d301-3197-b98f2841c5ba&groupId=252038); [TSE, *Memoria de Labores 2018*](https://tse.org.gt/images/memoriaselec/mlb2018.pdf) records finance reporting and auditing; the 2016–18 payment cycle is corroborated by [Prensa Libre, 24 June 2019](https://www.prensalibre.com/guatemala/politica/partidos-podrian-recibir-q79-1-millones-por-deuda-politica/).
- **S23 — 1993 crisis and 1993–94 reform:** Corte de Constitucionalidad, [Expediente 225-93 index](https://jurisprudencia.cc.gob.gt/sjc/), and TSE, [*Consultas Populares 1993–1994*](https://www.tse.org.gt/images/memoriaselec/Memoria_Consultas_93_94.pdf).
- **S24 — Peace settlement and rejected reforms:** [UN Peacemaker, Acuerdo sobre Reformas Constitucionales y Régimen Electoral](https://peacemaker.un.org/sites/default/files/document/files/2024/05/gt961212agreementconstitutionalreformsandelectoralregime28esp29.pdf), and CIDH, [2001 report, cap. XI](https://cidh.oas.org/countryrep/guatemala01sp/cap.11.htm).
- **S25 — 1954 interim order and party exclusion:** [Academia de Geografía e Historia, institutional historical compilation](https://www.academiageohist.org.gt/actividades/HistoriaEconomicaSigloXXJMC.pdf), and the UN Historical Clarification Commission's document collection on Decreto 59 [here](https://plazapublica.com.gt/sites/default/files/tomo_12_anexo_iii_documentos_de_la_comision_para_el_esclarecimiento_historico.pdf).
- **S26 — 1963 legal order:** [constitutional study of the coup and Decreto-Leyes 8 and 9](https://dialnet.unirioja.es/descarga/articulo/7572925.pdf).
- **S27 — 1948 official decree index:** [CIRMA, *103 Decretos*, 1949](https://cirma.org.gt/library/images/c/c2/24463.pdf), including Decretos 512, 515, 535, 538 and 552.

## 4. National-scope application

Accepted acts directly govern national voting/candidacy and party competition, selection and tenure of national officers, emergency/decree authority, constitutional adjudication, judicial appointment and discipline, legislative inquiry and oversight, the national ombudsman, public prosecution, and national audit. Local municipal rules, agrarian reform, economic-emergency legislation, ordinary civil/criminal procedure, general rights, technical administration, individual appointments and successions, and election outcomes are not coding grounds. Constitutional replacements and coup decrees qualify by their national allocation of access and authority even when their legality was contested or short-lived. Court judgments are used as operative evidence, not independently as new general rules.

## 5. Accepted formal-event ledger

Each year below has one annual ID even where several qualifying acts collapse into it.

| ID | Year | CCP status | Act(s) and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-GTM-01 | 1945 | new | Constitution of 11 March: direct national elections, party organization, presidential tenure and succession, legislature, executive and judicial checks. | S01–S03 |
| RC-GTM-02 | 1946 | non-event | Decreto 255, Ley Electoral, and Decreto 313: national party formation/registration, minority representation and restrictions on internationally subordinated parties. | S07, S27 |
| RC-GTM-03 | 1948 | non-event | Decretos 538 and 552 amend national electoral rules; Decreto 512 organizes the Ministerio Público; Decreto 515 creates the Tribunal y Contraloría de Cuentas with national fiscal-audit authority. | S27 |
| RC-GTM-04 | 1954 | interim | Estatuto Político of 10 August replaces the 1945 order and allocates public power to the junta; Decreto 59 excludes communist political organization; Decreto 85 governs Constituent Assembly elections. | S02, S07, S25 |
| RC-GTM-05 | 1956 | new | Constitution of 2 February; Decreto 22, first Ley de Orden Público; Decreto 1069, Ley Electoral, governing national party registration and selection. | S04, S07, S20 |
| RC-GTM-06 | 1963 | suspension | Decreto-Ley 2 suspends the Constitution and displaces Congress; Decreto-Ley 8, Carta Fundamental, concentrates executive/legislative authority; Decreto-Ley 9 restricts opposition organization; Decreto-Ley 141 dissolves named national parties. | S02, S07, S26 |
| RC-GTM-07 | 1964 | non-event | Decreto-Ley 175 restores a general legal framework for national political-party formation and operation. | S07 |
| RC-GTM-08 | 1965 | new | Constitution of 15 September; Decreto-Ley 387, Ley Electoral y de Partidos Políticos; Decreto 7, Ley de Orden Público, allocating national emergency authority and congressional controls. | S05, S06, S20 |
| RC-GTM-09 | 1966 | non-event | Decreto 8, Ley de Amparo, Habeas Corpus y Constitucionalidad, establishing national constitutional-review procedures and standing. | S06 |
| RC-GTM-10 | 1968 | non-event | Decreto 1762, Ley del Organismo Judicial, regulating national judicial appointment, tenure, administration and discipline. | S06 |
| RC-GTM-11 | 1970 | non-event | Decreto 89-70 substantively revises executive emergency classification, measures and controls under the Ley de Orden Público. | S20 |
| RC-GTM-12 | 1982 | interim | Decreto-Ley 2-82 dissolves national institutions; Decreto-Ley 24-82, Estatuto Fundamental, derogates the 1965 Constitution, assigns legislative/executive authority and suspends parties; Decreto-Ley 36-82 changes the national executive arrangement. | S02, S08 |
| RC-GTM-13 | 1983 | amendment | Decreto-Ley 87-83 changes the head-of-state and governmental rules; Decretos 30-83, 31-83 and 32-83 create an autonomous TSE, citizen/party registration and a general political-organization regime. | S08–S10 |
| RC-GTM-14 | 1984 | non-event | Decreto-Ley 3-84 establishes national selection rules for the Constituent Assembly. | S10 |
| RC-GTM-15 | 1985 | new | Constitution of 31 May; Decreto 1-85, LEPP, governing national voting, candidacy, parties, electoral authorities and recurring public party finance. | S11, S13 |
| RC-GTM-16 | 1986 | CCP amendment not supported; separate statutes | Decreto 1-86 creates the permanent constitutional-review framework; Decreto 54-86 establishes the congressional Human Rights Commission and national ombudsman; Decreto 37-86 governs national legislative organization and checking. | S01, S11, S12, S14, S18 |
| RC-GTM-17 | 1987 | non-event | Decreto 74-87 makes 74 substantive LEPP amendments to national party, candidate and electoral rules. Decreto 51-87 is treated only as a technical vacancy correction. | S07, S13 |
| RC-GTM-18 | 1989 | non-event | Decreto 2-89 regulates national judicial appointment, administration and discipline; Decreto 10-89 adds national party-finance control and oversight rights/duties. | S07, S15 |
| RC-GTM-19 | 1990 | non-event | Decreto 35-90 changes national electoral authority and the selection/composition of Congress and Central American Parliament representation. | S07, S13 |
| RC-GTM-20 | 1993 | CCP amendment date-corrected to 1994; separate act | Decreto 1-93/Normas Temporales de Gobierno suspends constitutional rules and displaces Congress and national courts on 25 May. It was an issued operative decree, not a failed proposal. | S02, S23 |
| RC-GTM-21 | 1994 | CCP 1993 amendment effective; other non-events | Acuerdo Legislativo 18-93 reforms executive/legislative selection, judicial nomination, constitutional adjudication and audit after the 30 January referendum; Decreto 40-94 organizes autonomous public prosecution; Decreto 63-94 regulates national legislative sessions, permanent organs, inquiry and interpellation. | S17, S18, S23 |
| RC-GTM-22 | 1995 | non-event | Decreto 24-95 establishes merit-based judicial entry, promotion, evaluation and discipline through the Consejo de la Carrera Judicial. | S16 |
| RC-GTM-23 | 2002 | non-event | Decreto 31-2002 reorganizes the independent national fiscal-control and audit system, access to information and enforcement. | S19 |
| RC-GTM-24 | 2004 | non-event | Decreto 10-04 substantively changes national party formation, membership and organization thresholds, candidate rules, and recurring public/private finance and TSE audit. | S07, S13 |
| RC-GTM-25 | 2006 | non-event | Decreto 35-2006 reforms national party organization, finance, registration and electoral-district/candidacy rules. | S13 |
| RC-GTM-26 | 2009 | non-event | Decreto 19-2009 creates general nomination-commission rules for national judicial and other high-office selection. | S16 |
| RC-GTM-27 | 2013 | non-event | Decreto 13-2013 expands national audit access, resistance to inspection, pecuniary sanctions and related fiscal checks. | S19 |
| RC-GTM-28 | 2016 | non-event | Decreto 26-2016 adds overseas presidential voting and reforms national party access, finance and sanctions; Decreto 18-2016 creates a comprehensive merit-based MP career/oversight regime; Decreto 32-2016 recasts judicial appointment, tenure, evaluation and discipline. | S13, S16, S17 |
| RC-GTM-29 | 2017 | non-event | Decreto 17-2017 changes the integration and selection of the Consejo de la Carrera Judicial and enables the new judicial-governance framework to operate. | S16, S21 |

## 6. Complete CCP disposition

All ten CCP event rows are accounted for:

1. **1945 new (evntid 464): accepted**, RC-GTM-01.
2. **1954 interim (465): accepted**, RC-GTM-04; Decreto 59 and Decreto 85 also qualify as separate statutes in the same annual event.
3. **1956 new (466): accepted**, RC-GTM-05.
4. **1963 suspension (2358): accepted**, RC-GTM-06; the interim Carta and party restrictions qualify on national content.
5. **1965 new (467): accepted**, RC-GTM-08.
6. **1982 interim (1578): accepted**, RC-GTM-12.
7. **1983 amendment (3586): accepted**, RC-GTM-13, through Decreto-Ley 87-83 and the separate electoral trilogy.
8. **1985 new (468): accepted**, RC-GTM-15.
9. **1986 amendment (1437): excluded as an amendment.** The content row is imputed from the 1993 event; the official current Constitution identifies the 1993 reform, and no official 1986 constitutional-amendment act was found. **Accepted through separate 1986 statutes**, RC-GTM-16, not as proof of a CCP amendment [S01, S11, S12].
10. **1993 amendment (469): accepted on content but date-corrected to 1994**, RC-GTM-21, because the referendum and legally conditioned publication occurred in 1994. Serrano's independent 1993 dissolution decree is separately accepted as RC-GTM-20.

All other chronology years are CCP non-events with coverage present. Their statutory screening produced the non-CCP acts above and the rejections below; a non-event was never treated as evidence that no national statute existed.

## 7. Additional non-CCP candidates and rejections

- **1945 economic emergency (Decreto 459), agrarian reform (Decreto 900), social and labor statutes:** excluded as economic/social policy, not direct national access or authority. They play no role in either variable.
- **1946 technical decree amendments and individual appointments:** excluded; Decretos 255/313 and the 1948 general reforms are included only for their national-rule content.
- **1954–55 plebiscitary and constituent procedures:** Decreto 85 is accepted as a national selection rule. Individual installation of Castillo Armas and later presidential succession is not an independent event.
- **1964 family-court and civil/procedure codes:** excluded as ordinary court organization and procedure.
- **1965–81 elections under Decreto-Ley 387, states of siege under the existing emergency law, criminal codes, and ordinary public administration:** no new general national rule; elections and emergency declarations are context/operative evidence only.
- **1986 Decreto 9, Ley de Emisión del Pensamiento, and analogous rights statutes:** excluded as general rights provisions without a new national access/checking rule.
- **1987 Decreto 51-87:** technical treatment of an exhausted nomination list, excluded; Decreto 74-87 accepted separately.
- **1992 contracting/procurement and 1997 budget/probity statutes (including Decretos 101-97 and 8-97):** fiscal administration and ethics implementation, not a new allocation of national political authority. The distinct national-audit acts of 2002 and 2013 are accepted.
- **1996 Decreto 145-96, Ley de Reconciliación Nacional:** principally amnesty, historical clarification and reintegration. It did not itself register URNG as a party. URNG's 1998 TSE registration was an individual application of the existing LEPP and is corroboration of political opening, not a new general rule [S24].
- **1998 Acuerdo Legislativo 41-98 and the 1999 referendum:** the peace-linked constitutional proposals were rejected by voters and created no operative general rule; excluded [S24].
- **2002 Decreto 89-2002 and 2008 Decreto 57-2008:** general administrative-ethics and information-access rules, without a new national checking allocation; excluded. The independent audit authority in Decreto 31-2002 is accepted separately.
- **2005 RENAP and routine civil registration:** technical administration, not national political access.
- **2004 and 2015–16 amendments to the legislative organic law:** internal commission nomenclature and routine legislative administration, not a substantive new parliamentary checking authority; the substantive 1994 framework remains the accepted act.
- **2017 Decreto 17-2017:** accepted as a substantive judicial-governance change enabling the new council's integration, and assigned the definitive annual ID **RC-GTM-29**.
- **2019 Acuerdo Gubernativo 96-2019:** implementation regulation of the existing Contraloría statute, not a new general allocation of national authority.
- **All other CCP non-event years:** no additional qualifying act was established in the targeted electoral, party/party-finance, constitutional/judicial, emergency and parliamentary-checking screens. Individual elections, alternation, court decisions and government turnover remain zeros unless a listed act supplies a new rule.

## 8. Accepted structural episodes

Each effective pair below uses different dimensions and has `end_year - start_year <= 2`. Elections are corroboration only and do not move threshold dates.

### PS-GTM-01 — 1945 constitutional restoration

- **Process:** 1944 provisional revolutionary order to the Constitution's operative installation on 15 March 1945.
- **(b) Representation, 1945:** the Constitution established direct elected national representation and lawful party competition; the elected Congress and president actually took office [S02, S03].
- **(d) Control of rulers, 1945:** the self-executing presidential term/no-relection rule replaced the preceding personalist order and immediately constrained executive continuity [S03].
- **Principal year/direction/confidence:** 1945; increased representation and executive control; **high**.

### PS-GTM-02 — 1948 electoral-access and national-audit transformation

- **Process:** 1946–48; effective pair **1946 + 1948 = 2 years**.
- **(b) Representation, 1946:** Decreto 255 supplied the first general statutory party-formation and minority-representation framework, operating in national elections; it went beyond seat arithmetic by governing party access and opposition representation [S07, S27].
- **(a) Checking in practice, 1948:** Decreto 515 created the Tribunal y Contraloría de Cuentas; Decreto 512 organized public prosecution. The 1948 appointment record in Decreto 535 shows the new audit institution being staffed [S27].
- **Principal year/direction/confidence:** 1948; stronger representation and independent checking; **medium-high**. Review point: this is a statutory pair, not a democratic-completion claim.

### PS-GTM-03 — 1954 military concentration and opposition exclusion

- **Process:** June–August 1954; both dimensions effective in 1954.
- **(a) Concentration, 1954:** Congress was displaced and the 10 August Estatuto assigned public power to the junta, which actually governed [S02, S25].
- **(b) Representation, 1954:** Decreto 59 excluded communist organization and accompanied suppression of revolutionary parties, eliminating lawful opposition competition [S07, S25].
- **Principal year/direction/confidence:** 1954; concentration and exclusion; **high**.

### PS-GTM-04 — 1956 elected-order restoration

- **Process:** 1954 interim order to entry into force on 1 March 1956.
- **(b) Representation, 1956:** direct national legislative selection and party organization resumed under the new Constitution and Decreto 1069 [S04, S07]. Continued anti-communist exclusions are recorded as a limitation on direction, not erased.
- **(d) Control of rulers, 1956:** fixed presidential tenure and a punishable prohibition on reelection/prolongation became operative [S04].
- **Principal year/direction/confidence:** 1956; restoration with continuing ideological exclusion; **medium-high**.

### PS-GTM-05 — 1963 military concentration and party suppression

- **Process:** March–November 1963.
- **(a) Concentration, 1963:** Decreto-Leyes 2 and 8 suspended the Constitution, dissolved Congress and enabled the head of government to legislate [S02, S26].
- **(b) Representation, 1963:** Decreto-Ley 9 restricted opposition associations and Decreto-Ley 141 dissolved Reconciliación Democrática Nacional and Movimiento Democrático Nacionalista [S07, S26].
- **Principal year/direction/confidence:** 1963; concentration and exclusion; **high**.

### PS-GTM-06 — 1966 constitutional adjudication and elected representation

- **Process:** Constitution promulgated in 1965, operative on 5 May 1966, elected government installed on 1 July 1966.
- **(a) Checking, 1966:** the Corte de Constitucionalidad and Decreto 8 supplied operative constitutional adjudication, including standing and final review [S05, S06].
- **(b) Representation, 1966:** directly elected national deputies took office under the new order [S05, S06].
- **(d) Control of rulers, 1966:** the four-year presidential term and categorical reelection/prolongation ban became operative [S06].
- **Principal year/direction/confidence:** 1966; increased checking, representation and executive control; **high**.

### PS-GTM-07 — 1982 military concentration

- **Process:** March–April 1982.
- **(a) Concentration, 1982:** Decreto-Leyes 2-82 and 24-82 dissolved/displaced national institutions and reassigned legislative and executive power to the military government [S08].
- **(b) Representation, 1982:** the electoral law and party activity were suspended, ending lawful national party competition [S08].
- **Principal year/direction/confidence:** 1982; concentration and exclusion; **high**.

### PS-GTM-08 — 1983 electoral reopening under the interim order

- **Process:** Decretos of 23 March through the first TSE magistrates taking office in August 1983.
- **(a) Electoral checking, 1983:** Decreto 30-83 created an autonomous TSE outside executive subordination; its first magistrates actually took office and began institutional operation [S10].
- **(b) Representation, 1983:** Decreto 32-83 restored legal formation and registration of political organizations, reopening party competition [S07, S08, S10].
- **Principal year/direction/confidence:** 1983; increased electoral independence and representation; **high**. The 1984 Constituent Assembly election corroborates operation but does not set the threshold year [S10].

### PS-GTM-09 — 1986 permanent constitutional order

- **Process:** 1985 promulgation to operative institutions in 1986.
- **(a) Checking, 1986:** a permanent, autonomous Corte de Constitucionalidad was installed on 9 June and began exercising review [S11, S12].
- **(b) Representation, 1986:** the directly elected Congress and president took office on 14 January under the new Constitution and LEPP [S11, S13].
- **(c) Party–state relationship, 1986:** the Constitution's transitory article 17 and LEPP established recurring vote-based financing for permanent parties in four annual installments; the documented payment series begins in 1986. Direction is mixed: multiparty public integration displaced discretionary executive control while permanently integrating parties into public finance [S11, S13, S22].
- **(d) Control of rulers, 1986:** fixed presidential tenure and the categorical prohibition on reelection became effective [S11].
- **Principal year/direction/confidence:** 1986; increased checking/representation/control with mixed party–state integration; **high**.

### PS-GTM-10 — 1989 electoral and judicial-governance change

- **Process:** 1987–89; effective pair **1987 + 1989 = 2 years**.
- **(b) Representation, 1987:** Decreto 74-87 changed national party/candidate registration and electoral competition rules, operating in subsequent national electoral administration [S07, S13].
- **(a) Judicial governance, 1989:** Decreto 2-89 transferred national judicial appointment, administration and disciplinary rules into a new framework that operated through appointments and the judicial council [S15]. Decreto 10-89 also strengthened TSE financial oversight, an additional (a) change, not a second dimension [S07].
- **Principal year/direction/confidence:** 1989; adjusted representation and stronger institutional checking; **medium**. Review point: representation is based on changed access rules, not seat totals.

### PS-GTM-11 — 2004 national audit and party-access change

- **Process:** 2002–04; effective pair **2002 + 2004 = 2 years**.
- **(a) Audit/checking, 2002:** Decreto 31-2002 created an operative national system of independent fiscal control, information access and audit enforcement; Contraloría audits exercise those powers [S19].
- **(b) Representation, 2004:** Decreto 10-04 changed party existence/organization thresholds and candidate-access rules, including a 0.30% national-affiliation requirement and cancellation rules, administered by the TSE [S07, S13].
- **Principal year/direction/confidence:** 2004; stronger audit with more restrictive/formalized party access; **medium**. Public finance was already recurring and is not reused as a new (c) dimension.

### PS-GTM-12 — 2017 judicial governance and permanent-party integration

- **Process:** 2016 reforms to effective implementation in 2017.
- **(a) Judicial governance, 2017:** Decreto 32-2016 became effective four months after publication and recast judicial entry, tenure, evaluation and discipline; Decreto 17-2017 enabled the first new council's integration. Public competitions CCJ-01-2017 and the 2017–18 implementation record demonstrate operation [S16, S21].
- **(c) Party–state relationship, 2017:** new LEPP article 21 Bis earmarked recurring public funds specifically for ordinary activities, national headquarters, training and permanent departmental/municipal party organs, with four annual payments and audit. The July 2017 payment/reporting cycle demonstrates operation [S13, S22]. Direction is **mixed**, combining stronger organizational integration with stronger audit and constraints on private finance.
- **Principal year/direction/confidence:** 2017; **medium**. Alternative: zero if the 2016 judicial law is treated as persistence of the 1995 council and article 21 Bis as persistence of the pre-2016 financing mechanism. The accepted reading emphasizes the new disciplinary/appointment procedures and the newly specified permanent-organ financing actually implemented in 2017, not mere continuation.

## 9. Rejected structural windows

- **1946–53:** the 1946 electoral change pairs with 1948 in PS-GTM-02, but later technical electoral adjustments, succession and the economic-emergency regime do not add another different dimension.
- **1954–56:** PS-GTM-03 and PS-GTM-04 are distinct concentration and restoration episodes; continuing anti-communist exclusion does not create a separate annual episode.
- **1964–65:** Decreto-Ley 175 restores one (b) dimension only; it is incorporated into the 1966 episode rather than counted independently.
- **1968–70:** judicial-organization and emergency reforms both belong to (a); no different second dimension exists.
- **1971–81:** elections and applications of Decreto-Ley 387 and states of siege operate existing rules and create no new dimension.
- **1984–85:** the Constituent Assembly election corroborates the 1983 opening but supplies no independent new checking dimension; the 1985 Constitution becomes operative in the 1986 episode.
- **1990–92:** LEPP changes and routine judicial amendments do not supply a distinct second dimension within two years of a qualifying partner; seat/composition arithmetic alone is not (b).
- **1993–95:** Serrano's decree supports (a), but rapid reversal did not establish a separate (b) exclusion rule, and Serrano's removal under existing checks is not a new (d) capacity. The 1993–94 judicial-nomination and legislative/MP changes are likewise (a); the 1995 judicial-career reform repeats that dimension.
- **1996–99:** peace commitments and URNG's eventual registration concern one representation opening at most; no second different operative dimension exists. The rejected 1998–99 constitutional package supplies none.
- **2002–06:** 2002 audit pairs with 2004 access in PS-GTM-11. Recurring finance was not new in 2004, and the 2006 party/electoral changes are same-dimension adjustments, not a fresh episode.
- **2006–09:** the 2009 nomination commissions support (a), but the effective gap from 2006 electoral/party changes is three years, exceeding the permitted two.
- **2009–13:** nomination and audit reforms are repeated (a) strengthening, not different dimensions.
- **2013–16:** the 2013 audit change and 2016 party-finance change are three years apart; 2016 overseas voting expands access but does not automatically establish (b). The accepted 2017 pair instead uses separately demonstrated judicial governance and party–state integration.
- **2018–19:** persistence of the 2017 institutions, later elections, court decisions and appointments creates no rolling episode.

## 10. Annual-file construction and interpretation

The GTM rows in `data_clean/regime_structural.csv` use exactly `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`. There are 75 ordered GTM rows. Every zero has an empty corresponding ID; formal IDs appear only in formal positive years; structural IDs appear only in the 12 principal years.

The definitive formal sequence is: 1945(01), 1946(02), 1948(03), 1954(04), 1956(05), 1963(06), 1964(07), 1965(08), 1966(09), 1968(10), 1970(11), 1982(12), 1983(13), 1984(14), 1985(15), 1986(16), 1987(17), 1989(18), 1990(19), 1993(20), 1994(21), 1995(22), 2002(23), 2004(24), 2006(25), 2009(26), 2013(27), 2016(28), **2017(29)**.

Formal ones identify new national rules, while structural ones identify the second effective dimension of an episode. A formal one can coexist with a structural zero, and 2017 contains both. No economic performance, V-Dem, Polity or CHISOLS classification was used.

# Honduras (HND), Step 4: RegimeChange and StructuralChange, 1945–2019

**Status:** calibration pending user review. The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel.

## 1. Continuity and legal baseline

HND is one continuous country throughout 1945–2019. The 1936 Constitution supplies the pre-period baseline: national executive and legislative selection, presidential tenure and succession, emergency powers, judicial review, and national electoral rules. It is baseline rather than an event redated to 1945. The 1957 and 1965 Constitutions, the 1954–56 Lozano order, the military juntas and the 1972 interim order, the 1980–82 constituent transition and 1982 Constitution, and all subsequent reforms are successive national orders in the same HND series. They do not create additional panel countries.

Formal years use promulgation or the formal entry-into-force rule in the relevant act. Ratifications required for constitutional amendment are separate formal acts, but repeated operation is not an annual event. Structural years use actual operation, not promulgation. The 1957 Constitution was promulgated on 19 December and the 1965 Constitution on 3 June; the 1982 Constitution entered into force on 20 January 1982. The 1980 election and installation of the Constituent Assembly are kept separate from the operative continuity restriction adopted in 1982.

Municipal and other subnational changes, rights and socioeconomic policy without a direct national political rule, ordinary criminal/civil procedure, routine public administration, technical electoral administration, individual succession and appointments, failed proposals, and court judgments operating existing authority do not independently qualify for RegimeChange. National voting and candidacy, party registration and competition, selection and tenure of national officers, electoral administration, constitutional adjudication, judicial appointment and discipline, emergency authority, audit, prosecution and legislative checking are assessed on content. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

## 2. Results

- Annual rows: **75**, ordered 1945–2019.
- `regime_change = 1`: **48 country-years**, with sequential `RC-HND-01`–`RC-HND-48`.
- `structural_change = 1`: **8 principal years**, with `PS-HND-01`–`PS-HND-08`.
- Formal years: **1952, 1954, 1955, 1956, 1957, 1958, 1962, 1963, 1965, 1967, 1972, 1977, 1980, 1981, 1982, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2016, 2018, 2019**.
- Structural principal years: **1954, 1957, 1965, 1982, 1985, 1999, 2005, 2017**.
- CCP coverage is `True` in all 75 years. All **35/35** content-event rows are dispositioned below. Non-events were independently screened through constitutional, electoral, party, judicial, emergency, prosecution, audit and parliamentary sources.

Review-sensitive judgments are: treating the 1954 interim decree as both concentration and removal of electoral continuity control; accepting Decrees 109 and 24 as direct changes in national legislative authority rather than merely fiscal rules; the 1984 military-command change paired with the 1985 candidate-selection reform; treating split ballots in 1997 and open/preference voting in 2005 as changes in representatives' independence rather than seat arithmetic; using the first administered 2005 cycle rather than 2004 promulgation for the preference rule; and pairing the 2015 continuity judgment with annual permanent-party financing that actually began operating in 2017. Confidence and alternatives are stated in §8.

## 3. Named source register

- **S01 — Comparative Constitutions Project:** original chronology `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv` and content `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`. Candidates only; official legal text decides. The supplied extracts cover 75 years with `ccp_coverage=True` and all 35 events.
- **S02 — Constitución de Honduras de 1936 con reformas:** [primary-text reproduction, including Decrees 15, 36, 65, 4, 19, 30 and 133](https://www.cervantesvirtual.com/obra-visor/constitucion-de-honduras-de-1936/html/206e62f5-6a92-4624-8836-1357445ae0fc_2.html).
- **S03 — Constitutional and military-order records:** Manuel Rojas Bolaños, [“Honduras: un ejemplo de transición ordenada,” UNAH](https://historia.unah.edu.hn/dmsdocument/1468-de-la-postguerra-a-la-crisis-1945-1979-manuel-rojas-bolanos); Fuerzas Armadas, [Junta Militar de 1956](https://www.ffaa.mil.hn/?page_id=10161); UNAH-FDH, [official-publications catalogue including Decree 1 of 1954](https://fdh.unah.edu.hn/dmsdocument/16618-catalogo-de-publicaciones-oficiales-pdf).
- **S04 — Constitución de Honduras de 1957 con reformas:** [primary-text reproduction, including Decrees 29, 51, 40, 109 and 24](https://www.cervantesvirtual.com/obra-visor/constitucion-de-honduras-de-1957/html/1b511a0c-7533-4bdb-8672-041aa6acf1e4_2.html).
- **S05 — Constitución de Honduras de 1965 and Decree 1 of 6 December 1972:** [primary-text reproduction](https://www.cervantesvirtual.com/obra-visor/constitucion-de-honduras-de-1936-0/html/d3ec5d03-f0a2-44f9-bb21-e5132757c351_2.html).
- **S06 — Ley de Amparo and 1967 reform:** [Tribunal Superior de Cuentas](https://www.tsc.gob.hn/biblioteca/index.php/leyes/10-ley-de-amparo), with constitutional-history corroboration in [*El Sistema de Justicia Constitucional en Honduras*](https://biblioteca.corteidh.or.cr/tablas/22598-1.pdf).
- **S07 — Party and electoral legal history:** Aguilar González, [*Regulación jurídica de los partidos políticos en Honduras*](https://pdba.georgetown.edu/Parties/Honduras/Leyes/regulacionjuridica.pdf); [*La reforma política electoral en Honduras*](https://pdba.georgetown.edu/Parties/Honduras/Leyes/ReformaElectoral.pdf).
- **S08 — Constituent transition:** Consejo Nacional Anticorrupción, [*100 años de corrupción e impunidad en Honduras*](https://www.cna.hn/wp-content/uploads/2021/08/100-anos-de-Corrupcion-e-impunidad-CNA-WEB.pdf), recording installation and Decree 2 of 1980; CIDH, [1979–80 annual report, cap. IV](https://cidh.oas.org/annualrep/79.80sp/cap.4.htm).
- **S09 — 1981 Ley Electoral y de las Organizaciones Políticas and reforms through 1992:** [primary-text reproduction](https://pdba.georgetown.edu/Electoral/Honduras/hond81.html).
- **S10 — 1982 Constitution and amendments:** [TSC consolidated text](https://tsc.gob.hn/web/leyes/Constitucion_de_la_republica.pdf), cross-checked against the [Poder Judicial/OAS text updated through 2021](https://www.oas.org/ext/Portals/33/adam/Content/RsU8CsGIXU29uci6sllzCw/Text/ConstituciondelaRepublica(actualizadanoviembre2021).pdf).
- **S11 — Ley Constitutiva de las Fuerzas Armadas and 1984 reforms:** [TSC](https://www.tsc.gob.hn/web/leyes/Ley_constitutiva_de_Fuerzas_Armadas.pdf).
- **S12 — Candidate-selection reforms and operation:** [Decreto 89-85, primary-text reproduction](https://partylaw.org/download/Honduras%2089%20-%201985%20-%20Ley%20especial%20relativa%20al%20als%20elecciones%20internas.pdf); Patricia Otero Felipe, [*La evolución del sistema de partidos de Honduras (1980–2014)*, UNAM](https://archivos.juridicas.unam.mx/www/bjv/libros/9/4284/10.pdf), used for the 1985, 1997 and 2005 operative records.
- **S13 — Decreto 189-87, Ley de la Jurisdicción de lo Contencioso-Administrativo:** [OAS primary text](http://www.oas.org/juridico/spanish/mesicic2_hnd_anexo4.pdf).
- **S14 — Emergency frameworks:** [Decreto 9-90-E, Ley de Contingencias Nacionales](https://faolex.fao.org/docs/pdf/hon94936.pdf); [Decreto 151-2009, SINAGER](https://leap.unep.org/en/countries/hn/national-legislation/decreto-no-15109-ley-del-sistema-nacional-de-gestion-de-riesgos).
- **S15 — Decreto 228-93, Ley del Ministerio Público:** [Ministerio Público consolidated text](https://www.mp.hn/wp-content/uploads/2022/03/LEY-MINISTERIO-PUBLICO-1.pdf).
- **S16 — Decreto 153-95, Ley Orgánica del Comisionado Nacional de los Derechos Humanos:** [TSC](https://www.tsc.gob.hn/web/leyes/Ley_Organica_del_CONADEH.pdf).
- **S17 — Decreto 72-2001, overseas presidential voting:** [primary-text reproduction](https://pdba.georgetown.edu/Electoral/Honduras/Leyes/Decreto72-2001.pdf).
- **S18 — Decreto 10-2002-E, Ley Orgánica del Tribunal Superior de Cuentas:** [OAS](http://www.oas.org/juridico/spanish/hnd_res5.pdf); [TSC institutional history and operation](https://www.tsc.gob.hn/index.php/historia-del-tribunal-superior-de-cuentas-honduras/).
- **S19 — Decreto 244-2003, Ley sobre Justicia Constitucional:** [OAS](https://www.oas.org/juridico/pdfs/mesicic4_hnd_justicia.pdf).
- **S20 — Decreto 44-2004, Ley Electoral y de las Organizaciones Políticas:** [TSC](https://www.tsc.gob.hn/web/leyes/LEY%20ELECTORAL%202004.pdf).
- **S21 — Decreto 3-2006, Ley de Participación Ciudadana:** [primary-text reproduction](https://pdba.georgetown.edu/Parties/Honduras/Leyes/LeyParticipacion.pdf).
- **S22 — Decreto 180-2006, Consejo de la Judicatura y la Carrera Judicial:** [TSC](https://www.tsc.gob.hn/web/leyes/Ley%20del%20Consejo%20de%20la%20Judicatura%20y%20la%20Carrera%20Judicial.pdf).
- **S23 — Transparency reforms:** [Decreto 170-2006, OAS](https://www.oas.org/es/sla/ddi/docs/H2%20LeyDeTransparencia.pdf); [Decreto 64-2007 record](https://www.ecolex.org/details/legislation/decreto-no-6407-modifica-el-decreto-no-17006-ley-de-transparencia-y-acceso-a-la-informacion-publica-lex-faoc094379/).
- **S24 — Decreto 185-2007 electoral reforms:** [TSC](https://www.tsc.gob.hn/web/leyes/Reformas%20a%20Ley%20Electoral%20y%20de%20las%20Organizaciones%20Po%C3%ADiticas%20(Decreto%20185-2007)%200001.pdf).
- **S25 — 2010 constitutional reforms:** [Decreto 273-2010](https://www.tsc.gob.hn/web/leyes/Decreto%20273%202010%20Reforma%20al%20art%C3%ADculo%20249%20de%20la%20Constituci%C3%B3n%20de%20la%20Rep%C3%BAblica.pdf) and [Decreto 282-2010](https://www.tsc.gob.hn/web/leyes/Decreto%20282-2010%20Reformar%20las%20Atribuciones%201,%2010%20y%2012%20y%20derogar%20los%20numerales%208%20y%209%20del%20art%C3%ADculo%20313%20de%20la%20Constituci%C3%B3n%20de%20la%20Rep%C3%BAblica.pdf).
- **S26 — Emergency repeal and national-security allocation:** [Decreto 21-2011](https://leyes.hn/ley/derogar-expresamente-el-decreto-6-de-la-ley-de-estado-de-sitio-21-2011); [Decreto 239-2011](https://www.melarayasociados.com/legislacion/diciembre2011/DECRETO-No.-239-2011-Ley-Especial-del-Consejo-Nacional-de-Defensa-y-Seguridad.pdf).
- **S27 — Parliamentary and administrative-checking statutes:** [Decreto 363-2013, Ley Orgánica del Poder Legislativo](https://leyes.hn/ley/organica-del-poder-legislativo-363-2013); [Decreto 266-2013](https://www.tsc.gob.hn/biblioteca/index.php/leyes/527-ley-para-optimizar-la-administracion-publica-mejorar-los-servicios-a-la-ciudadania-y-fortalecimiento-de-la-transparencia-en-el-gobierno).
- **S28 — Electoral and party-finance reforms:** [Decreto 137-2016](https://www.tsc.gob.hn/web/leyes/Ley_transparencia_fisc_Partidos_politicos.pdf), including annual three-installment financing for institutional strengthening, permanent political training and women's/youth leadership; [Decreto 142-2016](https://www.tsc.gob.hn/web/leyes/Ref_adicion_art-116-Ley_electoral.pdf).
- **S29 — CNE/TJE/RNP reform and selection:** [Decreto 71-2019](https://www.tsc.gob.hn/web/leyes/Decreto-71-2019.pdf), with the 2019 reform/ratification recorded in S10.
- **S30 — UFTF operation:** [Unidad de Financiamiento, Transparencia y Fiscalización, *Informe de gestión 2017–2018*](https://utpoliticalimpia.hn/wp-content/uploads/2021/12/Informe-anual-2017-2018-web-UFTF.pdf), recording commissioner appointment on 30 May 2017 and the first national audit/monitoring cycle.
- **S31 — Continuity-control judgment and implementation:** [CSJ, RI-1343-14, 22 April 2015](https://hn.vlex.com/vid/671837089); CIDH, [*Situación de derechos humanos en Honduras*, 2019, ¶¶30–31](https://www.oas.org/es/cidh/informes/pdfs/honduras2019.pdf), recording registration under that judgment.
- **S32 — Women's political rights:** [Decreto 29/1955 record](https://criterio.hn/el-voto-femenino-en-honduras-de-la-lucha-silenciosa-a-la-conquista-ciudadana/), used with the 1954 amendment in S02.

## 4. Accepted formal-event ledger

Each year has one annual ID even where multiple acts collapse. “Non-event” means no CCP constitutional event, not absence of a qualifying statute.

| ID | Year | CCP status | Act(s) and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-HND-01 | 1952 | amendment, 3606 | Decree 36 changes legislative candidacy and incompatibility rules. | S01–S02 |
| RC-HND-02 | 1954 | amendment, 2392; separate interim act | Decree 30 changes citizenship and active voting. Decree 1 of 16 December assigns all state powers to Lozano after the national succession process failed. Decrees 19 and 133 are excluded separately. | S01–S03, S32 |
| RC-HND-03 | 1955 | non-event | Decree 29 ratifies national political rights for women, including optional suffrage and access to public office. | S02, S32 |
| RC-HND-04 | 1956 | non-event | Junta Militar assumes supreme national authority on 21 October and displaces Lozano's order. | S03 |
| RC-HND-05 | 1957 | new, 515 | Constitution, Decree 21: direct national selection, party organization, six-year presidency and alternation, legislative/executive/judicial checks and independent electoral administration. | S01, S03–S04 |
| RC-HND-06 | 1958 | amendment, 3607 | Decree 51 provides joint direct election of president and presidential designates and their prerogatives. Decree 29 is excluded as ordinary professional regulation. Decree 40 is the ratification text, internally date-inconsistent in the reproduction, not a new annual rule. | S01, S04 |
| RC-HND-07 | 1962 | amendment, 3608 | Decree 109 confines exclusive executive tax-bill initiative and veto to bills whose purpose is establishing public charges, changing national legislative/checking authority. | S01, S04 |
| RC-HND-08 | 1963 | amendment accepted; interim act also accepted | Decree 24 authorizes Congress to modify concession contracts and require new contracts incorporating those changes. The 3 October Junta proclamation independently assumes all national powers. | S01, S03–S04 |
| RC-HND-09 | 1965 | new, 516 | Constitution, Decree 20: national selection and parties, fixed presidential tenure and no continuation, national institutional and electoral checks. | S01, S03, S05 |
| RC-HND-10 | 1967 | CCP amendment unsupported; separate statute | Decree 125 substantively revises amparo and national constitutional-remedy rules. | S01, S05–S06 |
| RC-HND-11 | 1972 | amendment, 3613 | Decree 1 of 6 December records the Armed Forces' assumption of all state powers and assigns legislative authority to the head of state in Council of Ministers, while retaining the 1965 text only subject to the new order. | S01, S05 |
| RC-HND-12 | 1977 | non-event | Decree 572 replaces national electoral and political-organization rules, including party formation/registration and candidate selection. | S07 |
| RC-HND-13 | 1980 | non-event | Elected Constituent Assembly installs and Decree 2 selects a provisional president, changing national selection and interim authority. | S08 |
| RC-HND-14 | 1981 | non-event | Decree 53 replaces national electoral and political-organization law. | S07, S09 |
| RC-HND-15 | 1982 | new, 517; separate act | Constitution, Decree 131: national selection, presidential term and no re-election, parties, national electoral administration, checks and emergency powers. Decree 163 changes military command and appointment authority. | S01, S10–S11 |
| RC-HND-16 | 1984 | amendment, 2393 | Decree 10 ratifies Decree 163's direct presidential military command, appointment and organizational rules; Decree 197-84 reforms the constitutive military framework. | S01, S10–S11 |
| RC-HND-17 | 1985 | non-event | Decrees 188/189 alter defense-office rules; Decree 89-85 permits multiple internal party candidacies and changes candidate selection and representatives' dependence on party leadership. | S10–S12 |
| RC-HND-18 | 1986 | amendment, 2395; separate statutes | Decree 169 interprets national legislative, succession, veto, budget and amendment rules; Decree 147-86 reforms internal party/candidate selection and electoral administration. | S09–S10, S12 |
| RC-HND-19 | 1987 | amendment, 2396; separate statute | Decrees 206/207 change congressional composition and office incompatibilities. Decree 189-87 creates a general administrative-review jurisdiction and checking authority. | S10, S13 |
| RC-HND-20 | 1988 | amendment, 2397 | Decrees 28/95 ratify the congressional and office-eligibility changes. | S10 |
| RC-HND-21 | 1989 | non-event | Decree 248 changes office incompatibilities; Decrees 18, 121, 168 and 182 substantively revise national electoral and party rules. | S09–S10 |
| RC-HND-22 | 1990 | amendment, 2398; separate statutes | Decree 122 changes executive ministry organization; Decree 10 interprets judicial-career authority. Decree 9-90-E allocates national emergency/contingency authority. | S10, S14 |
| RC-HND-23 | 1991 | amendment, 518; separate statute | Decree 5 ratifies the executive-ministry change; Decree 11 reforms national electoral rules. | S09–S10 |
| RC-HND-24 | 1992 | non-event | Decree 180 reforms national electoral and party rules. | S09 |
| RC-HND-25 | 1993 | non-event | Decree 295 adds referendum/plebiscite access and electoral rules; Decree 58 defines military jurisdiction; Decree 228-93 creates national public-prosecution authority. | S10, S15 |
| RC-HND-26 | 1994 | non-event | Decree 191-94 creates the national human-rights commissioner; Decree 24 changes military-service authority. | S10 |
| RC-HND-27 | 1995 | amendment, 2401; separate statutes | Decrees 2/65 ratify commissioner and military changes; Decree 136 changes armed-forces and civil-police authority; Decree 153-95 supplies CONADEH's organic checking framework. | S10, S16 |
| RC-HND-28 | 1996 | amendment, 2402 | Decree 229 ratifies the armed-forces and civil-police reallocation. | S10 |
| RC-HND-29 | 1997 | non-event | Decree 188 reorganizes the autonomous Registro Nacional de las Personas; Decree 160 fixes congressional composition at 128. | S10 |
| RC-HND-30 | 1998 | amendment, 2404 | Decrees 245–248, 294, 299 and 307 change electoral authorities, executive/legislative selection and military command; Decree 287-98 interprets congressional sessions/recesses. | S10 |
| RC-HND-31 | 1999 | amendment, 2405 | Decrees 2/3/4 ratify the electoral, executive-selection and civil–military changes. | S10, S12 |
| RC-HND-32 | 2000 | amendment, 2406 | Decree 262 reorganizes the judiciary, judicial nomination, tenure, the Constitutional Chamber and the Judicial Council. Decree 227 is excluded as a teacher tax exemption. | S10 |
| RC-HND-33 | 2001 | amendment, 2407; separate statutes | Decree 38 ratifies the judicial reorganization; Decree 72 creates overseas presidential voting. Decree 13 concerns nationality only and is excluded. | S10, S17 |
| RC-HND-34 | 2002 | amendment, 2408; separate statutes | Decrees 268, 374 and 412 change electoral bodies, executive selection and legislative checking; Decree 10-2002-E creates the national audit system and enforcement powers. Other nationality and notary provisions are excluded. | S10, S18 |
| RC-HND-35 | 2003 | amendment, 2409; separate statutes | Decree 242 institutionalizes referendum/plebiscite access; Decree 243 changes constitutional-review rules; Decree 244-2003 creates the integrated constitutional-justice system. Other legislative changes are included only for direct national content. | S10, S19 |
| RC-HND-36 | 2004 | amendment, 2410; separate statutes | Decrees 105/154/177 ratify the electoral and referendum changes; Decree 44 replaces national electoral and political-organization law, including party primaries and preference voting. Decree 176 is excluded as marriage/adoption policy. | S10, S20 |
| RC-HND-37 | 2005 | amendment excluded; separate statutes | Decree 381-2005 expands habeas data and direct constitutional review; Decree 160 reforms national electoral rules. Decree 36 concerns marriage/adoption and Decree 2 contract interpretation, both excluded. | S10, S20 |
| RC-HND-38 | 2006 | non-event | Decree 3 creates national citizen-participation mechanisms; Decree 180 creates judicial governance, appointment, evaluation and discipline; Decree 170 creates IAIP and national information-review obligations. | S21–S23 |
| RC-HND-39 | 2007 | non-event | Decree 64 substantively revises transparency/information access and review; Decree 185 changes electoral administration and party competition. | S23–S24 |
| RC-HND-40 | 2008 | amendment, 4138 | Decree 166 restores presidential designates and changes executive selection/succession. | S10 |
| RC-HND-41 | 2009 | non-event | Decree 151 creates SINAGER and allocates national emergency declaration and coordination authority. The case-specific curfew and congressional presidential succession are excluded. | S14 |
| RC-HND-42 | 2010 | non-event | Decree 273 changes ministerial eligibility; Decree 282 transfers judicial direction/administration and nomination authority. Decree 283 is excluded as a special territorial-development regime. | S25 |
| RC-HND-43 | 2011 | amendment excluded; separate statutes | Decree 275 expands referendum/plebiscite access; Decree 21 repeals the general state-of-siege framework; Decree 239 creates a permanent national defense/security council with executive, judicial and prosecutorial checking roles. Decrees 106 and 269 concern detention and extradition, not a qualifying allocation. | S26, S10 |
| RC-HND-44 | 2012 | amendment, 3945 | Decrees 234, 235 and 237 change defense-office selection, parliamentary authority and treaty-consent procedure; Decree 54 changes electoral/candidate rules. Decrees 231/232 concern social policy and Decree 236 the special territorial regime and are excluded. | S10, S27 |
| RC-HND-45 | 2013 | amendment, 4139; separate statutes | Decree 10 ratifies treaty-consent changes; Decree 363 organizes legislative procedure, inquiry and checking; Decree 266 reforms administrative-review jurisdiction and transparency. Decree 283 is excluded as special territorial devolution. | S10, S27 |
| RC-HND-46 | 2016 | non-event | Decree 142 changes national electoral/candidate rules; Decree 137 creates a permanent financing, transparency and audit system for continuing parties, including annual ordinary-activity support. Decree 144 is excluded as unratified. | S28 |
| RC-HND-47 | 2018 | non-event | Decree 200 creates the autonomous CNE and TJE, separates electoral administration/adjudication, reorganizes RNP and expands citizen-consultation access. | S10, S29 |
| RC-HND-48 | 2019 | amendment, 10227; separate statute | Decree 2 ratifies the CNE/TJE/RNP reform; Decree 71 creates open selection and nomination rules for electoral authorities and their tenure/prohibitions. | S10, S29 |

## 5. Complete CCP disposition (35/35)

1. **1951 amendment, 3604:** **excluded.** Decree 15 concerns aliens' civil rights and industry/commerce, not national political access or authority [S02].
2. **1952 amendment, 3606:** **accepted**, RC-HND-01, through Decree 36's direct legislative-candidacy changes [S02].
3. **1953 amendment, 2391:** **excluded.** Decree 65 and its ratification regulate night work, women and minors, and dangerous work, not national political rules [S02].
4. **1954 amendment, 2392:** **accepted in part**, RC-HND-02. Decree 30 qualifies on citizenship and voting; Decree 19 (education) and Decree 133 (routine ministry allocation) are excluded. Decree 1 independently supplies the interim event [S02–S03].
5. **1957 new, 515:** **accepted**, RC-HND-05 [S04].
6. **1958 amendment, 3607:** **accepted in part**, RC-HND-06 through Decree 51. Decree 29 is excluded. Decree 40 is the ratification of the same rule, with an internal year inconsistency in the reproduction and no separate qualifying rule [S04].
7. **1962 amendment, 3608:** **accepted**, RC-HND-07. Decree 109 confines exclusive executive tax-bill initiative and veto to bills whose purpose is establishing public charges, directly changing national legislative/checking authority rather than simply setting tax policy [S04].
8. **1963 amendment, 3609:** **accepted**, RC-HND-08 through Decree 24's authorization of congressional modification of concession contracts; the separate Junta proclamation also qualifies [S03–S04].
9. **1965 new, 516:** **accepted**, RC-HND-09 [S05].
10. **1967 amendment, 3610:** **excluded as a CCP amendment; accepted through Decree 125**, RC-HND-10. The 1965 official consolidated text identifies only the 1972 decree, while the amparo reform independently establishes national constitutional remedies [S05–S06].
11. **1968 amendment, 3611:** **excluded.** No qualifying constitutional amendment was established in the consolidated text; civil-service and ordinary administrative measures do not meet the national-content test [S05].
12. **1971 amendment, 3612:** **excluded.** The national-unity pact and election operated existing rules and did not establish a new general act of national access or authority [S03, S05].
13. **1972 amendment, 3613:** **accepted**, RC-HND-11, through Decree 1's interim allocation of state and legislative power [S05].
14. **1982 new, 517:** **accepted**, RC-HND-15 [S10].
15. **1984 amendment, 2393:** **accepted**, RC-HND-16, through the military command and appointment reforms [S10–S11].
16. **1986 amendment, 2395:** **accepted in part**, RC-HND-18 through Decree 169 and Decree 147-86 [S09–S10].
17. **1987 amendment, 2396:** **accepted in part**, RC-HND-19 through Decrees 206/207 and 189-87 [S10, S13].
18. **1988 amendment, 2397:** **accepted**, RC-HND-20 through ratification [S10].
19. **1990 amendment, 2398:** **accepted in part**, RC-HND-22 through Decrees 122/1990 and 10/1990 plus the separate emergency statute [S10, S14].
20. **1991 amendment, 518:** **accepted in part**, RC-HND-23 through Decree 5 and Decree 11 [S09–S10].
21. **1995 amendment, 2401:** **accepted in part**, RC-HND-27 through ratification, armed-forces/police reform and CONADEH [S10, S16].
22. **1996 amendment, 2402:** **accepted**, RC-HND-28 [S10].
23. **1998 amendment, 2404:** **accepted in part**, RC-HND-30 through the electoral, executive and military reforms. Decree 46-97 is separately excluded as penal policy [S10].
24. **1999 amendment, 2405:** **accepted**, RC-HND-31 [S10].
25. **2000 amendment, 2406:** **accepted in part**, RC-HND-32 through Decree 262. Decree 227 is excluded [S10].
26. **2001 amendment, 2407:** **accepted in part**, RC-HND-33 through Decree 38 and Decree 72. Decree 13 is excluded [S10, S17].
27. **2002 amendment, 2408:** **accepted in part**, RC-HND-34 through electoral/judicial reforms and the audit law [S10, S18].
28. **2003 amendment, 2409:** **accepted in part**, RC-HND-35 through referendum, constitutional-review and constitutional-justice rules [S10, S19].
29. **2004 amendment, 2410:** **accepted in part**, RC-HND-36 through ratifications and Decree 44. Decree 176 is excluded [S10, S20].
30. **2005 amendment, 1886:** **excluded as a CCP amendment; accepted through separate statutes**, RC-HND-37. Decree 176-2004/36-2005 concerns marriage/adoption. Decree 381-2005 and Decree 160 independently qualify [S10, S20].
31. **2008 amendment, 4138:** **accepted**, RC-HND-40 through Decree 166's executive-selection changes [S10].
32. **2011 amendment, 4145:** **excluded as an amendment; accepted through separate statutes**, RC-HND-43. Decrees 106 and 269 concern detention and extradition. Decrees 275, 21 and 239 independently qualify [S10, S26].
33. **2012 amendment, 3945:** **accepted in part**, RC-HND-44 through Decrees 234/235/237 and 54; other social-policy and special-development provisions are excluded [S10, S27].
34. **2013 amendment, 4139:** **accepted in part**, RC-HND-45 through treaty consent and the separate parliamentary/administrative-checking statutes. Decree 283 is excluded as subnational devolution [S10, S27].
35. **2019 amendment, 10227:** **accepted**, RC-HND-48 through Decree 2 and Decree 71 [S10, S29].

All other chronology years have coverage but no CCP event. Their statutory screening produced the non-CCP acts above and the rejections below; no non-event was treated as proof of absence.

## 6. Additional non-CCP candidates and rejected formal acts

- **1945–1951:** no qualifying new general national rule was established in the targeted screens. Decree 102 of 1950 concerns territorial waters and sovereignty, not a new national political rule. The 1951 economic/civil-rights amendment is excluded [S02].
- **1954–1955:** Decree 19 concerns education and Decree 133 routine secretarial allocation. Decree 29/1955 is retained as the required ratification of the national suffrage rule rather than evidence of a structural representation transformation [S02, S32].
- **1958:** Decree 29 permits substitute judges to practice law/notary, ordinary professional administration [S04].
- **1967:** the 1965 consolidated text identifies no separate qualifying constitutional amendment; Decree 125 supplies the accepted statutory event [S05–S06].
- **1968 and 1971:** civil-service, university and routine administration, and the unity pact/election under existing rules, supply no qualifying general act [S03, S05].
- **1983:** the Penal Code is ordinary criminal law and does not independently qualify.
- **1986:** Decree 146-86, general public administration, is excluded; Decree 169 and Decree 147-86 independently qualify [S09–S10].
- **1989:** higher-education administration is excluded; Decree 248 and the electoral reforms are accepted [S09–S10].
- **1990:** municipal government and boundary rules are local-only [S14].
- **1997–1998:** Decree 46-97 creates perpetual imprisonment and is penal policy; it supplies no national access or authority [S10].
- **2000:** Decree 227 creates teachers' tax immunity, not a political rule [S10].
- **2001:** Decree 13 interprets nationality and is excluded [S10].
- **2002:** Decree 275-2002 interprets notarial authorization and is routine professional administration [S10].
- **2004–2005:** Decrees 176/36 concern marriage/adoption; Decree 2-2005 concerns contract interpretation. They are excluded [S10].
- **2008:** Decree 67-2008 organizes the police as a public-security apparatus and does not independently change national political access or checks [S10].
- **2009:** PCM-011-2009 is case-specific emergency implementation; the congressional replacement of the president is individual succession under existing rules [S14].
- **2010–2013:** Decrees 283-2010 and 283-2013, and Decree 236-2012, establish special territorial-development regimes and are excluded as subnational devolution. Decree 106-2011 concerns detention and Decree 269-2011 extradition; Decree 231-2012 health and Decree 232-2012 education are policy [S10, S25–S27].
- **2014–2015:** intelligence/administrative restructuring and the 911 technical system supply no new national political rule. The 2015 continuity judgment is operative evidence only, not RegimeChange [S31].
- **2016:** Decree 144-2016 was not ratified and is excluded as a failed proposal [S10]. The Constitutional Chamber's invalidation of the Judicature law is operation of a court, not another formal event.
- **2017:** the election, commissioner appointment and UFTF's Acuerdo 13-2017 implement existing rules and do not create a new formal annual event [S28, S30].
- **All remaining CCP non-event years:** no additional qualifying act was established in the targeted electoral, party/party-finance, constitutional/judicial, emergency and parliamentary-checking screens. Elections, alternation, court decisions and government turnover remain zero unless a listed act supplies a new rule.

## 7. Accepted structural episodes

Each pair uses different dimensions, has `effective_end_year - effective_start_year <= 2`, and has a legal anchor plus operative evidence for each dimension. Elections and alternation corroborate implementation but do not supply dimensions or move threshold dates.

### PS-HND-01 — 1954 interim concentration and loss of continuity control

- **Process:** failed congressional presidential selection through the 16 December 1954 decree and Lozano's government.
- **(a) Concentration, 1954:** Decree 1 assigned all state powers to Lozano after Congress could not select a president. The Armed Forces' institutional record confirms congressional dissolution and Lozano's self-proclamation as head of state; the government then ruled through a consultative council [S03].
- **(d) Control of rulers, 1954:** the same interim act displaced the constitutionally scheduled selection and allowed Lozano to remain beyond the outgoing order rather than restoring electoral continuity. This is an independent removal of electoral control over executive continuity, not a relabelling of the concentration [S03].
- **Principal year/direction/confidence:** 1954; negative concentration and negative continuity control; **medium-high**. The full decree is indexed in UNAH's official-publications catalogue, while the operative record is explicit.

### PS-HND-02 — 1957 constitutional restoration

- **Process:** 1956 military order through promulgation and installation of the 1957 order.
- **(b) Representation, 1957:** Decree 21 restored direct national selection and guaranteed lawful party organization. The elected Constituent Assembly installed and selected Villeda Morales, who took office on 21 December [S03–S04].
- **(d) Control of rulers, 1957:** the Constitution's six-year presidency and mandatory alternation immediately constrained executive continuity [S04].
- **Principal year/direction/confidence:** 1957; restored representation and executive continuity control; **high**.

### PS-HND-03 — 1965 constitutional order under military sponsorship

- **Process:** 1963 coup to the 1965 constituent election and 6 June constitutional commencement.
- **(b) Representation, 1965:** the Constitution restored direct national selection and party organization. A Constituent Assembly was elected and selected López Arellano, who began the constitutional period on 6 June [S03, S05].
- **(d) Control of rulers, 1965:** fixed presidential tenure and prohibition on continuation became self-executing [S05].
- **Principal year/direction/confidence:** 1965; formal restoration of representation and continuity control; **medium-high**. The opposition's fraud allegations limit the direction assessment but do not negate operation of the new rules [S03].

### PS-HND-04 — 1982 constitutional restoration

- **Process:** 1977 electoral statute to the 1982 Constitution; effective pair **1980 + 1982 = 2 years**.
- **(b) Representation, 1980:** direct national election and installation of the Constituent Assembly restored representative national authority after military rule [S08].
- **(d) Control of rulers, 1982:** the new four-year presidential term and categorical no-re-election rule became effective [S10].
- **Electoral-authority background:** the autonomous national electoral body had already been created by Decree 572 in 1977 and operated in the 1981 election. It is not counted as a new 1981 dimension [S07, S09–S10].
- **Principal year/direction/confidence:** 1982; restored representation and continuity control; **high**. The 1981 election is corroboration only.

### PS-HND-05 — 1985 military-command and candidate-selection transformation

- **Process:** 1984 military reform to the 1985 national election; effective pair **1984 + 1985 = 1 year**.
- **(a) Separation/checking, 1984:** Decree 10 ratified direct presidential command, appointment and military-organization rules, replacing the military-autonomy arrangement described in the 1957 order [S03, S10–S11]. The new command framework was executed under the Suazo administration [S03, S10–S11].
- **(b) Representation, 1985:** Decree 89-85 allowed multiple internal party candidacies and direct competition among party movements, changing candidates' dependence on central party leadership. Those candidacies and votes were administered in the 1985 national election [S12].
- **Principal year/direction/confidence:** 1985; increased civilian command and more independent candidate selection; **medium**. Alternative: zero if the command change is treated as persistence of the 1982 text rather than the required 1984 ratified change. The accepted reading uses the ratified reallocation and its operation, not the election winner.

### PS-HND-06 — 1999 split-ballot and civil–military separation

- **Process:** 1997 electoral reform through ratification and operation of the 1998–99 civil–military reforms; effective pair **1997 + 1999 = 2 years**.
- **(b) Representation, 1997:** separate ballots for president/designates, national deputies, PARLACEN and municipal government allowed voters to select different party options across offices, weakening automatic party-list dependence. The rule operated in the 1997 election [S10, S12].
- **(a) Separation/checking, 1999:** Decree 245-1998, ratified by Decree 2-1999, eliminated the commander-in-chief model, assigned defense to a civilian secretary and established a purely civilian national police [S10]. UNAM's institutional history records implementation in 1999 [S12].
- **Principal year/direction/confidence:** 1999; greater independent representation and civilian separation; **medium-high**.

### PS-HND-07 — 2005 autonomous electoral authority and open representation

- **Process:** 2002–03 TSE reform to the first full 2005 electoral cycle; effective pair **2003 + 2005 = 2 years**.
- **(a) Electoral separation/checking, 2003:** Decree 412-2002, ratified by Decree 154-2003, transformed the party-linked TNE into an autonomous TSE elected by two-thirds of Congress and separated RNP. The new framework operated in the 2005 electoral administration [S07, S10, S20].
- **(b) Representation, 2005:** Decree 44 introduced open/preference voting with candidate photographs and cross-party individual choice, and separate internal/primaries. UNAM records their first administration in 2005, changing representatives' dependence on party leadership rather than merely changing seat shares [S12, S20].
- **Principal year/direction/confidence:** 2005; increased electoral independence and voter choice; **medium-high**. Alternative endpoint: 2004 if review treats the statute's commencement alone as operative; 2005 is retained because the protocol requires administered operation.

### PS-HND-08 — 2017 continuity-control and permanent-party integration

- **Process:** 2015 continuity judgment to 2017 party-finance operation; effective pair **2015 + 2017 = 2 years**.
- **(d) Control of rulers, 2015:** RI-1343-14 made the constitutional presidential no-re-election provision inapplicable, immediately changing legal capacity for an incumbent to seek another term. The 2016 plenary rejection of nullity and the 2017 registration corroborate that the changed capacity was operative [S31].
- **(c) Party–state relationship, 2017:** Decree 137-2016 created the UFTF and annual financing in three installments for institutional strengthening, permanent political training and women's/youth leadership of continuing congressional parties, distinct from election-cost debt. Commissioners were appointed on 30 May 2017, and the UFTF conducted the first national financing, reporting and audit cycle [S28, S30]. Direction is **mixed**: rule-based multiparty integration and stronger audit coexist with durable party dependence on public finance.
- **Principal year/direction/confidence:** 2017; reduced continuity control with mixed party–state integration; **medium-high**. Alternative: zero if the court judgment is treated only as ordinary operation of a check or the financing as candidate reimbursement. The accepted reading uses the altered legal capacity and the new annual permanent-activity payments, not the election result.

## 8. Rejected structural windows

- **1945–1953:** the pre-period 1936 order is baseline. The 1951 and 1953 policy amendments create no dimension. The 1952 candidacy change is one possible representation change only and has no different effective partner.
- **1954–1956 beyond PS-HND-01:** women's suffrage expands access but does not automatically establish independent representation under (b). The 1956 coup supplies concentration only; the 1957 restoration is evaluated separately.
- **1962–1972:** the 1962–63 legislative-authority changes and the Junta concentration remain (a); the 1967 amparo reform also strengthens only (a). The 1971 unity pact and election operate existing rules. The 1972 concentration is not relabelled as another representation or continuity-control change.
- **1977–1980:** the 1977 party rules support (b), but no new different effective partner was established in 1978. The 1980 Constituent Assembly and the 1982 term restriction form PS-HND-04; persistence between them does not create another episode.
- **1986–1996:** internal-party and congressional adjustments are same-dimension changes or seat arithmetic. The 1987 administrative-review law, 1993 referendum and 1994 ombudsman are (a). The 1995–96 military/police changes remain (a), not a second dimension.
- **2000–2004 before PS-HND-07:** judicial governance and TSE reform are both (a). Open/preference voting was not administered until 2005, so no 2000–01 episode is created by promulgation alone. The 2002 audit reform also remains (a).
- **2006–2009:** the Judicial Council, IAIP and SINAGER strengthen (a). The debt-politica and other candidate/election-cost reimbursements do not establish permanent ordinary-party integration under (c). Police organization and the 2009 individual succession supply no different dimension.
- **2010–2013:** judicial/administrative reforms and the defense/security council remain (a). Referendum access is not itself independent representation; special territorial-development regimes are devolution. The ZEDE provisions cannot supply a national structural dimension.
- **2014–2016:** intelligence restructuring is administration; the Judicature judgment is operation of existing review, and Decree 144 failed ratification. The new permanent-party financing did not yet have a complete operative cycle to pair with another dimension until 2017.
- **2018–2019:** the CNE/TJE reorganization is (a). Reusing the 2015 continuity change or the 2017 party-finance dimension would manufacture a rolling episode from persistence, so no PS-HND-09 is created. The 2019 election/authority appointments and elections under prior rules do not independently supply another dimension.

## 9. Annual-file construction and interpretation

The HND rows in `data_clean/regime_structural.csv` use exactly `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`, with `HND` throughout and years ordered 1945–2019. Flags are binary. Every zero has an empty corresponding ID. Formal IDs appear only in formal positive years; structural IDs appear only in the eight principal years. Multiple acts in one year collapse into one annual formal ID; persistence and repeated operation do not create annual ones.

The definitive formal sequence is: 1952(01), 1954(02), 1955(03), 1956(04), 1957(05), 1958(06), 1962(07), 1963(08), 1965(09), 1967(10), 1972(11), 1977(12), 1980(13), 1981(14), 1982(15), 1984(16), 1985(17), 1986(18), 1987(19), 1988(20), 1989(21), 1990(22), 1991(23), 1992(24), 1993(25), 1994(26), 1995(27), 1996(28), 1997(29), 1998(30), 1999(31), 2000(32), 2001(33), 2002(34), 2003(35), 2004(36), 2005(37), 2006(38), 2007(39), 2008(40), 2009(41), 2010(42), 2011(43), 2012(44), 2013(45), 2016(46), 2018(47), 2019(48).

The structural IDs are **1954 (`PS-HND-01`), 1957 (`PS-HND-02`), 1965 (`PS-HND-03`), 1982 (`PS-HND-04`), 1985 (`PS-HND-05`), 1999 (`PS-HND-06`), 2005 (`PS-HND-07`), 2017 (`PS-HND-08`)**. A formal one identifies a new national rule; a structural one marks the year the second effective dimension of that episode became operative. Formal and structural ones can coincide, and structural zero can coexist with formal one. No economic performance, V-Dem, Polity, or CHISOLS classification was used.

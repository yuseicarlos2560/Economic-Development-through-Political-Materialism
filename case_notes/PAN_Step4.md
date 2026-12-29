# Panama (PAN), Step 4: RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel.

## 1. Continuity and legal baseline

PAN is one continuous country throughout 1945–2019. The 1941 Constitution and the elected 1945 Constituent Assembly supply the opening baseline; the 1945 constituent process is not redated as a new general rule. The Constitution promulgated on 1 March 1946 replaced that order with direct national elections, fuller women's political rights, a stronger Assembly, and a two-period presidential exclusion [TE-CP46; TE-1946]. The abortive 1951 restoration of the 1941 order, the 1956 amendments, the 1968 partial suspension and provisional military government, the 1972 Constitution, and the reforms of 1978, 1983, 1994 and 2004 are successive orders of the same PAN series [OJ-HIST; TE-CP72; TE-REF72].

The 1968–1972 interim orders did not create another panel country. Cabinet decrees supplied government by the Junta without an ordinary legislature; the 1972 Constitution then institutionalized military authority, a National Assembly of corregimiento representatives and an executive-dominated National Legislative Council [TE-CP72; UNAM-PARTIES]. The 1983 referendum restored a unicameral elected legislature, which operated in 1984. The 1989 Estatuto de Retorno and the post-1989 statutes likewise concern continuity of the Panamanian state, not a successor state [TE-EXEC; INED-1990].

Formal years follow promulgation or formal entry into force, including a legally conditioned second legislative approval or referendum. Structural years use effective implementation. In particular, the 1959 nationality amendment became effective in 1961, while the 1961 session amendment and 1963 judicial/legislative amendments became effective in 1965 [TE-REF46]. Law 60 of 2006 was published and entered into force in January 2007. Economic performance, government turnover, political labels, election outcomes, V-Dem, Polity and CHISOLS were not used as coding evidence.

## 2. Results

- **RegimeChange:** **33 country-years**, with sequential `RC-PAN-01`–`RC-PAN-33`.
- **StructuralChange:** **12 principal years**, with `PS-PAN-01`–`PS-PAN-12`: **1946, 1951, 1969, 1972, 1978, 1984, 1988, 1989, 1999, 2009, 2013 and 2017**.
- **Coverage:** all 75 supplied chronology rows have `ccp_coverage = True`; all **11/11 CCP content events** are dispositioned below. CCP non-events were independently screened and are not treated as proof that no national statute existed.
- Formal positive years are **1946, 1951, 1956, 1963, 1965, 1968, 1969, 1971, 1972, 1977, 1978, 1980, 1982, 1983, 1984, 1988, 1989, 1990, 1992, 1993, 1994, 1997, 2002, 2004, 2007, 2008, 2009, 2010, 2012, 2013, 2015, 2016 and 2017**.
- Review-sensitive judgments are the 1946 effective checking/term-control pair, the durable indirect party support in 1988, the 1989 contested restoration, the 1999 permanent-party finance pair, the 2013 parity/recall pair, and the 2017 judicial-governance/party-access pair. Each accepted episode uses different dimensions and satisfies `effective_end_year - effective_start_year <= 2`.

## 3. Named source register

### Candidate chronology and original CCP inputs

- **CCP-CHRON:** Comparative Constitutions Project chronology, original raw path `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`. Candidate chronology only.
- **CCP-CONTENT:** Comparative Constitutions Project content, original raw path `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`. Navigation only; official text controls. The 1956–1963 content rows are imputed and cannot establish qualifying content.

### Constitutions, military orders and amendments

- **TE-CP46:** Tribunal Electoral, [Constitution of 1946](https://constitucion.te.gob.pa/constitucion-de-1946/), institutional account of political rights and Assembly checks.
- **TE-1946:** Biblioteca Nacional de Panamá, [1946 Constitution with amendments through 1965](http://bdigital.binal.ac.pa/bdp/older/constitucion1946.pdf), primary-text reproduction containing national selection, representation, emergency and checking rules and amendment notes.
- **TE-REF46:** Tribunal Electoral, [Reforms to the 1946 Constitution](https://constitucion.te.gob.pa/reformas-a-la-constitucion-de-1946/), first/second acts, content, Gaceta dates and effective years.
- **TE-CP41:** Tribunal Electoral, [Constitution of 1941](https://constitucion.te.gob.pa/constitucion-de-1941/), baseline comparison; also [1941 primary text](https://es.wikisource.org/wiki/Constituci%C3%B3n_de_la_Rep%C3%BAblica_de_Panam%C3%A1_(1941)) for restricted political rights and one-period presidential exclusion.
- **OJ-HIST:** Órgano Judicial, [*Justicia panameña: sus primeros cien años*, volume 1](https://www.organojudicial.gob.pa/uploads/wp_repo/uploads/2010/06/libro1.pdf) and [volume 2](https://www.organojudicial.gob.pa/uploads/wp_repo/uploads/2010/06/libro2.pdf), institutional succession, 1951 decree/reversal, 1956 reforms and 1968 order.
- **REELECTION:** Salvador Sánchez González, [“La Reelección del presidente de la República en Panamá”](https://www.cidempanama.org/files/2013/05/La-reeleccion-del-presidente-de-la-republica-en-panama-RPP-12.pdf), comparison of 1941/1946 executive-continuity rules and later reforms.
- **DG58-1969:** Junta Provisional de Gobierno, [Cabinet Decree 58 of 3 March 1969, extinguishing existing parties](https://docs.panama.justia.com/federales/decretos-de-gabinete/decreto-de-gabinete-58-de-1969-mar-7-1969.pdf), primary-text reproduction; official Gaceta source is 16314 of 7 March 1969.
- **DG214-1971:** Junta Provisional de Gobierno, [Cabinet Decree 214 of 11 October 1971](https://constitucion.te.gob.pa/wp-content/uploads/2024/01/1971_Creacion_Com_Reformas_Rev_Constitucion_Nac.pdf), constitutional-reform commission and constituent-selection rules.
- **TE-CP72:** Tribunal Electoral, [Constitution of 1972](https://constitucion.te.gob.pa/constitucion-de-1972/), partial suspension, entry into force on 11 October 1972, and military institutionalization.
- **UNAM-PARTIES:** Humberto E. Ricord, [“Partidos políticos y elecciones en Panamá a partir de 1968”](https://archivos.juridicas.unam.mx/www/bjv/libros/5/2123/15.pdf), detailed legal/institutional account of the interim government, 1972 Constitution, 1978 reforms and party legalization.
- **CIDH-1978:** Inter-American Commission on Human Rights, [Panama country report 1978, chapter I](https://cidh.oas.org/countryrep/panama78sp/cap1.htm), constitutional text, 1969 decrees, party exclusion, emergency adjudication and Torrijos's transitory powers.
- **LAW53-1977:** [Law 53 of 2 December 1977, repealing Cabinet Decrees 341 and 342](https://docs.panama.justia.com/federales/leyes/53-de-1977-dec-13-1977.pdf), primary-text reproduction.
- **TE-REF72:** Tribunal Electoral, [Reforms to the 1972 Constitution](https://constitucion.te.gob.pa/reformas-a-la-constitucion-de-1972/), actual 1978, 1983, 1993/1994 and 2004 content and publication dates.
- **LAW81-1978:** [Law 81 of 5 October 1978, political parties](https://docs.panama.justia.com/federales/leyes/81-de-1978-oct-16-1978.pdf), primary-text reproduction.
- **LAW10-1980:** [Law 10 of 30 April 1980, election of provincial representatives to the National Legislative Council](https://docs.panama.justia.com/federales/leyes/10-de-1980-may-9-1980.pdf), primary-text reproduction.
- **LAW10-1982:** [Law 10 of 2 April 1982, amendment of Law 81 on parties](https://docs.panama.justia.com/federales/leyes/10-de-1982-apr-7-1982.pdf), primary-text reproduction.
- **CP1983:** Tribunal Electoral, [official consolidated 1972 Constitution with 1978 and 1983 reforms](https://constitucion.te.gob.pa/wp-content/uploads/2024/01/constitucion-reformas-1-1983_TEXTO_UNICO.pdf), primary text.
- **TE-DEMO:** Tribunal Electoral, [direct democracy and the 1983, 1992 and 1998 referendums](https://constitucion.te.gob.pa/democracia-directa/), approval/rejection records.
- **TE-EXEC:** Tribunal Electoral, [Executive branch, including the 1989 Estatuto de Retorno](https://constitucion.te.gob.pa/organo-ejecutivo/), provisional legislative authority and later presidential rules.
- **DG38-1990:** [Cabinet Decree 38 of 10 February 1990, organizing the Public Force](https://docs.panama.justia.com/federales/decretos-de-gabinete/decreto-de-gabinete-38-de-1990-feb-20-1990.pdf), primary-text reproduction; [official Gaceta 21479](https://gacetas.procuraduria-admon.gob.pa/21479_1990.pdf).
- **DG36-1990:** OAS, [Cabinet Decree 36 of 10 February 1990, Dirección de Responsabilidad Patrimonial](http://www.oas.org/juridico/spanish/pan_res43.pdf), national patrimonial-review authority.
- **CP2004:** Tribunal Electoral, [Acto Legislativo 1 of 27 July 2004 and official text](https://constitucion.te.gob.pa/wp-content/uploads/2024/01/2004_act_00001_25176_.pdf), primary amendment text; also [Assembly repository record](https://repositorio.asamblea.gob.pa/handle/001/616).

### Electoral, party, parliamentary and judicial statutes

- **ELECTORAL:** [2007 official consolidated Electoral Code](https://www.gacetaoficial.gob.pa/pdfTemp/25739/3082.pdf) and [2017 official consolidated Electoral Code](https://www.gacetaoficial.gob.pa/storage/gacetas/2017/12/28422/GacetaNo_28422_20171211.pdf), including amendment history, party access/finance, selection and recall rules. Earlier [1997 consolidated text](https://pdba.georgetown.edu/Electoral/Panama/pancode.html) supplied by the Tribunal Electoral.
- **LAW11-1983:** [Law 11 of 10 August 1983, first Electoral Code](https://docs.panama.justia.com/federales/leyes/11-de-1983-aug-12-1983.pdf), primary-text reproduction.
- **RORI:** Asamblea Nacional/Political Database of the Americas, [Law 49 of 1984 and consolidated Reglamento Orgánico del Régimen Interno](https://pdba.georgetown.edu/Legislative/Panama/PanReg_Int.pdf), parliamentary organization, inquiry and checking.
- **LAW32-1984:** [Law 32 of 8 November 1984, Organic Law of the Contraloría](https://docs.panama.justia.com/federales/leyes/32-de-1984-nov-20-1984.pdf), primary-text reproduction.
- **OJ-CAREER:** Órgano Judicial, [judicial-career institutional history](https://www.organojudicial.gob.pa/cacj/resena), 1963 Law 9, Decree-Law 12 of 1984/effective 1987, and Law 53 of 2015.
- **LAW9-1963:** the 1963 judicial-career statute described in OJ-CAREER; it regulates national judicial appointment, tenure, evaluation and discipline.
- **LAW9-1988:** [Law 9 of 21 September 1988, Electoral Code amendments](https://docs.panama.justia.com/federales/leyes/9-de-1988-sep-22-1988.pdf), primary-text reproduction.
- **LAW17-1993:** [Law 17 of 30 June 1993, Electoral Code amendments](https://rinedtep.edu.pa/entities/publication/80a296d7-f6d0-4934-8f04-26cb45479112), official electoral-institute record.
- **LAW7-1997:** OAS, [Law 7 of 5 February 1997, Defensoría del Pueblo](https://www.oas.org/es/sla/dlc/mesicic/docs/mesicic4_pan_ley7.pdf), independent national ombudsman; [Defensoría institutional history](https://www.defensoria.gob.pa/resena-historica-de-la-defensoria-del-pueblo-de-la-republica-de-panama/).
- **LAW22-1997:** [Law 22 of 14 July 1997, Electoral Code amendments](https://docs.panama.justia.com/federales/leyes/22-de-1997-jul-16-1997.pdf), primary-text reproduction.
- **JUDCODE:** OAS, [Law 10 of 7 March 1997 and the consolidated Judicial Code](https://www.oas.org/juridico/spanish/mesicic2_pan_anexo_3_sp.pdf), national judicial appointment, governance and constitutional guarantees.
- **LAW60-2002:** [Law 60 of 17 December 2002, Electoral Code amendments](https://docs.panama.justia.com/federales/leyes/60-de-2002-dec-23-2002.pdf), primary-text reproduction.
- **LAW60-2006:** [Law 60 of 29 December 2006, published 2 January 2007](https://docs.panama.justia.com/federales/leyes/60-de-2006-jan-2-2007.pdf), primary-text reproduction.
- **LAW67-2008:** OAS, [Law 67 of 14 November 2008, Jurisdiction of Accounts and Contraloría reform](https://www.oas.org/juridico/PDFs/mesicic4_pan_ley67.pdf), primary text; [Tribunal de Cuentas legal history](https://tribunaldecuentas.gob.pa/marco-legal/).
- **LAW66-2009:** [Law 66 of 30 October 2009, RORI reform](https://www.gacetaoficial.gob.pa/pdfTemp/26400_C/GacetaNo_26400c_20091030.pdf), official text; substantive investigation/checking provisions also in RORI.
- **LAW14-2010:** Órgano Judicial, [Law 14 of 13 April 2010](https://www.organojudicial.gob.pa/wp-content/uploads/2016/11/Ley-14-de-2010.pdf), recall and electoral amendments.
- **LAW54-2012:** Órgano Judicial, [Law 54 of 17 September 2012, Electoral Code reform](https://www.organojudicial.gob.pa/uploads/wp_repo/uploads/2016/11/Ley-54-de-2012-QUE-REFORMA-EL-C%C3%93DIGO-ELECTORAL.pdf), primary text.
- **LAW55-2012:** Órgano Judicial, [Law 55 of 21 September 2012, procedures against Assembly members](https://www.organojudicial.gob.pa/uploads/wp_repo/uploads/2016/11/Ley-55-de-2012.pdf), primary text; [Tribunal Electoral analysis of national legislative checking](https://constitucion.te.gob.pa/organo-legislativo/).
- **LAW4-2013:** [Law 4 of 7 February 2013, restoration and reform of recall provisions](https://www.gacetaoficial.gob.pa/storage/gacetas/2013/02/27222_B/GacetaNo_27222b_20130207.pdf), official text.
- **LAW31-2013:** [Law 31 of 22 April 2013, Electoral Code reform](http://gacetas.procuraduria-admon.gob.pa/27271-A_2013.pdf), official text; [Fiscalía General de Cuentas, Law 81 of 2013](https://www.fiscaliadecuentas.gob.pa/?page_id=26986), national patrimonial-checking amendment.
- **LAW53-2015:** Órgano Judicial, [Law 53 of 27 August 2015, judicial career](https://www.organojudicial.gob.pa/uploads/blogs.dir/3/2019/08/406/ley-53-de-27-de-agosto-de-2015.pdf), primary text.
- **LAW68-2015:** [Law 68 of 2 November 2015, electoral-jurisdiction reorganization](https://www.sijusa.com/wp-content/uploads/2020/03/L_68_2015.pdf), primary-text reproduction.
- **LAW5-2016:** [Law 5 of 9 March 2016, Organic Law of the Tribunal Electoral](http://gacetas.procuraduria-admon.gob.pa/27986-A_2016.pdf), official text.
- **LAW29-2017:** [Law 29 of 29 May 2017, Electoral Code reform](https://mujer.gob.pa/wp-content/uploads/2021/11/LEY-No-29-DEL-29-05-2017.pdf), official text; Ministerio de Gobierno, [substantive reform summary](https://www.mingob.gob.pa/varela-reformas-un-paso-importante-de-transparencia-electoral/).

### Operative institutional evidence and corroboration

- **INED-1990:** Lilia Rodríguez de León, Tribunal Electoral/INED, [*Rol del Tribunal Electoral en la construcción de la poliarquía panameña, 1990–1999*, chapter IV](https://libros.ined.ac.pa/index.php/eined/catalog/download/4/4/34?inline=1) and [chapter V](https://libros.ined.ac.pa/index.php/eined/catalog/download/4/4/35?inline=1), election annulment/revocation, Endara installation, proclamation, TE reorganization and operation.
- **CIDH-2001:** Inter-American Commission on Human Rights, [press release 10/01](https://cidh.oas.org/Comunicados/Spanish/2001/10-01.htm), installation of the elected Endara government, restoration, demilitarization and civilian subordination.
- **FINANCE-2003:** Eduardo Valdés Escoffery, OAS/International IDEA, [“Análisis comparativo sobre financiamiento de campañas y partidos políticos: Panamá”](https://archivos.juridicas.unam.mx/www/bjv/libros/4/1593/36.pdf), failed direct-finance proposal in 1993, 1997 rule, actual 1999–2004 permanent-office/training payments, indirect permanent support and audit operation.
- **FINANCE-2011:** Eduardo Valdés Escoffery, [“Principales características de la financiación de partidos políticos en Panamá”](https://archivos.juridicas.unam.mx/www/bjv/libros/7/3014/18.pdf), first effective direct financing in 1999 and the 2006 formula/payment mechanisms.
- **TC-OPERATION:** Tribunal de Cuentas, [“Misión del Tribunal de Cuentas”](https://tribunaldecuentas.gob.pa/mision-del-tribunal-de-cuentas/), independent institution beginning work on 15 January 2009; also [its institutional history](https://www.fiscaliadecuentas.gob.pa/wp-content/uploads/2020/06/1a-Tribunal-de-Cuentas-Historia-y-Derecho-Comparado.pdf).
- **RECALL:** [“Revocatoria popular y revocatoria partidaria en Panamá: diseño institucional y casos de aplicación”](https://www.redalyc.org/journal/5340/534068340004/html/), constitutional/statutory chronology and operation of popular and party recall.
- **JUD-OPERATION:** Órgano Judicial, [Consejo de Administración de la Carrera Judicial](https://www.organojudicial.gob.pa/conacaju) and [2016 internal-regime record](https://repositoriodigital.organojudicial.gob.pa/bitstream/handle/001/156/Informe-Consejo%20de%20Administraci%C3%B3n%20de%20la%20Carrera%20Judicial%20.pdf?sequence=1&isAllowed=y), actual 2016 start-up, including Acuerdo 1 of 22 February 2016.
- **OAS-2019:** OAS Electoral Observation Mission, [preliminary report on Panama's 2019 election](https://www.oas.org/eomdatabase/GetFileA.aspx?id=414-1152-9-0), first operation of the 2017 reforms, including second-instance electoral adjudication and party-access rules.
- **PARITY:** Freidenberg and Brown, [analysis of Panama's parity and candidate rules](https://tse.go.cr/revista/art/27/freidenberg_brown.htm), 2012/2017 parity provisions and their first general-election application in 2014/2019.

## 4. National-scope application

Accepted acts directly change national voting/candidacy, party registration or finance, selection/composition/tenure of national officers, national emergency or decree authority, constitutional adjudication, judicial appointment/discipline, national electoral administration/adjudication, national ombudsman/audit, or substantive parliamentary checking. The Canal administration, ordinary public security/administration, general rights, routine civil/criminal procedure, technical constituency maintenance, individual succession/removal under existing rules, local-only rules, failed proposals and implementation of existing rules are excluded.

For StructuralChange, franchise expansion or seat arithmetic alone is not dimension (b). Permanent party support is distinguished from candidate/campaign subsidy. Judicial and electoral checking remains (a); recall/term limits are (d); direct/territorial or opposition/party-access representation is (b); durable permanent-party integration is (c). Elections, proclamations and appointments provide operative evidence but do not themselves decide coding. No old dimension is carried forward merely because it persists.

## 5. Accepted formal-event ledger

Each year has one annual ID even where several acts collapse into it.

| Annual ID | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-PAN-01 | 1946 | new accepted | 1946 Constitution: national voting/candidacy, direct executive/legislative selection, Assembly checks, emergency authority and constitutional adjudication. Law 33 also revises national contentious-administrative review. | CCP-CHRON; TE-CP46; TE-1946; OJ-HIST |
| RC-PAN-02 | 1951 | non-event | Decree of 7 May declared the 1941 Constitution operative, displaced the 1946 order and suspended ordinary elected institutions; subsequent reversal does not erase the issued national rule. | OJ-HIST; TE-CP41 |
| RC-PAN-03 | 1956 | amendment accepted in part | Acts 1–2 altered Assembly representation/sessions, Supreme Court and prosecutorial appointment, created independent electoral administration and moved contentious-administrative review to the Supreme Court. Laws 46–47 supplied national guarantee and judicial frameworks. | TE-REF46; TE-1946; OJ-HIST |
| RC-PAN-04 | 1963 | CCP first act; separate statute accepted | Law 9 instituted the national judicial career: appointment, promotion, tenure and discipline. CCP's Act 2 required second approval in 1965 and is assigned there. | OJ-CAREER; TE-REF46 |
| RC-PAN-05 | 1965 | CCP 1963 amendment effective | Acts 1–2 of 31 January 1965 completed the 1963 reform of Supreme Court appointments, Assembly judicial functions and Ministerio Público. The separate 1961 annual-session amendment is excluded as routine parliamentary scheduling. | TE-REF46; TE-1946 |
| RC-PAN-06 | 1968 | suspension accepted | October military order partially suspended the 1946 Constitution, dissolved the elected Assembly and installed provisional rule. | TE-CP72; UNAM-PARTIES; OJ-HIST |
| RC-PAN-07 | 1969 | non-event | Provisional-government decrees supplied executive/legislative authority; Decree 58 dissolved national parties; Decree 342 assigned special subversion adjudication to the Executive. | DG58-1969; CIDH-1978; UNAM-PARTIES |
| RC-PAN-08 | 1971 | non-event | Decree 214 created the constitutional-reform commission and supplied national Constituent Assembly selection rules, excluding parties and using individual corregimiento candidacies. | DG214-1971; UNAM-PARTIES |
| RC-PAN-09 | 1972 | new accepted | 1972 Constitution, effective 11 October: corregimiento assembly, indirect presidency, executive-dominated legislative council, emergency authority and Torrijos's transitory national powers. | TE-CP72; UNAM-PARTIES; CIDH-1978 |
| RC-PAN-10 | 1977 | non-event | Law 53 repealed the special public-order regime of Decrees 341–342, restoring guarantees and ending the Executive's special subversion jurisdiction. | LAW53-1977; CIDH-1978 |
| RC-PAN-11 | 1978 | amendment accepted | Acts 1–2 restored direct presidential selection, recomposed the National Legislative Council and reassigned appointment/legislative checks; Law 81 restored national party registration/competition. | TE-REF72; LAW81-1978; UNAM-PARTIES |
| RC-PAN-12 | 1980 | non-event | Law 10 supplied national selection rules for provincial representatives completing the National Legislative Council. | LAW10-1980; UNAM-PARTIES |
| RC-PAN-13 | 1982 | non-event | Law 10 substantively amended Law 81's national party registration and competition rules. | LAW10-1982 |
| RC-PAN-14 | 1983 | amendment accepted | Acto Constitucional approved by referendum restored a unicameral elected Legislative Assembly, direct five-year presidency, judicial/prosecutorial and emergency/decree rules; Law 11 adopted the first national Electoral Code. | CP1983; TE-REF72; LAW11-1983; TE-DEMO |
| RC-PAN-15 | 1984 | non-event | Law 49 supplied substantive parliamentary organization/inquiry; Law 32 created independent national fiscal control and account jurisdiction; Decree-Law 12 replaced the Judicial Code, effective 1987. | RORI; LAW32-1984; OJ-CAREER |
| RC-PAN-16 | 1988 | non-event | Law 9 comprehensively amended national voting/candidacy, alliances, party support and electoral administration/adjudication. | LAW9-1988; ELECTORAL; FINANCE-2003 |
| RC-PAN-17 | 1989 | non-event | Estatuto de Retorno Inmediato a la Plenitud del Orden Constitucional provisionally assigned legislative power to the Executive pending installation of elected organs. | TE-EXEC; INED-1990 |
| RC-PAN-18 | 1990 | non-event | Decree 36 created national patrimonial-review authority; Decree 38 abolished/replaced the military organization with a Public Force under civilian authority. | DG36-1990; DG38-1990; CIDH-2001 |
| RC-PAN-19 | 1992 | non-event | Law 3 amended national electoral/party rules. The separate constitutional package was rejected by referendum and is excluded. | ELECTORAL; TE-DEMO; INED-1990 |
| RC-PAN-20 | 1993 | CCP amendment excluded; separate statute accepted | Law 17 revised national voting, party competition, candidacy and electoral administration. The Canal amendment concerns autonomous economic/technical administration and is excluded. | LAW17-1993; TE-REF72 |
| RC-PAN-21 | 1994 | amendment accepted in part | Acto Legislativo 2 abolished the army, subordinated police services to civilian power and eliminated the Consejo General de Estado. The separate Canal title's effective 1994 publication does not qualify. | TE-REF72; CP2004; CIDH-2001 |
| RC-PAN-22 | 1997 | non-event | Law 7 created the independent national Defensoría; Law 22 comprehensively reformed national electoral access, parties, selection and permanent finance; Law 10 replaced the Judicial Code including national judicial governance and guarantees. | LAW7-1997; LAW22-1997; JUDCODE |
| RC-PAN-23 | 2002 | non-event | Law 60 revised national party access/subsistence, public/private finance, candidacy and electoral adjudication. | LAW60-2002; FINANCE-2003 |
| RC-PAN-24 | 2004 | amendment accepted | Acto Legislativo 1 changed national parties and TE/Fiscalía, legislative composition/checking, one vice president, Defensoría, Contraloría/Tribunal de Cuentas, constitutional reform and popular/party recall. | CP2004; TE-REF72 |
| RC-PAN-25 | 2007 | non-event | Law 60 of 2006, effective January 2007, expanded independent candidacy and recall and revised permanent public finance; Law 27 revised national electoral adjudication. Law 17 is excluded as civil-registry administration. | LAW60-2006; ELECTORAL; FINANCE-2011 |
| RC-PAN-26 | 2008 | non-event | Law 67 implemented the independent Jurisdiction of Accounts and Contraloría checking. Ordinary criminal-procedure and security-administration acts are excluded separately. | LAW67-2008; TC-OPERATION |
| RC-PAN-27 | 2009 | non-event | Law 66 made substantive RORI reforms to parliamentary organization, investigation and checking. | LAW66-2009; RORI |
| RC-PAN-28 | 2010 | non-event | Law 14 revised national recall, candidacy and related electoral rules. | LAW14-2010; RECALL |
| RC-PAN-29 | 2012 | non-event | Law 54 expanded 50 percent candidacy rules and national electoral access; Law 55 created a special evidentiary threshold for criminal complaints against national deputies. | LAW54-2012; LAW55-2012 |
| RC-PAN-30 | 2013 | non-event | Law 4 restored/reformed popular recall; Law 31 revised national candidate rules; Law 81 revised national patrimonial-checking procedures. | LAW4-2013; LAW31-2013 |
| RC-PAN-31 | 2015 | non-event | Law 53 comprehensively recast judicial appointment, evaluation, tenure and discipline; Law 68 reorganized national electoral adjudication. | LAW53-2015; LAW68-2015; OJ-CAREER |
| RC-PAN-32 | 2016 | non-event | Law 5 supplied an organic framework for the Tribunal Electoral's autonomous national electoral administration and adjudication. | LAW5-2016 |
| RC-PAN-33 | 2017 | non-event | Law 29 changed national party-formation/adherence and subsistence barriers, direct PARLACEN selection, campaign-donation/spending rules and second-instance electoral adjudication. | LAW29-2017; OAS-2019 |

## 6. Complete CCP disposition (11/11)

| CCP year/type/event ID | Disposition and actual-content reason |
|---|---|
| 1946 new, 765 | **Accepted:** replacement national order, RC-PAN-01. |
| 1956 amendment, 1551 | **Accepted in part:** national representation/checking/electoral administration, RC-PAN-03; nonpolitical fiscal/social components are not relied on. |
| 1959 amendment, 3660 | **Excluded and date-corrected to 1961:** first act on birth nationality required second approval in 1961; nationality is not direct national political access/authority. |
| 1961 amendment, 3661 | **Excluded:** annual-session scheduling in Act 2 is routine parliamentary procedure. Its second approval occurred in 1965 and does not create a qualifying event. The separate nationality reform is also excluded. |
| 1963 amendment, 3662 | **Accepted on content and date-corrected to 1965:** judicial appointment, Assembly judicial functions and Ministerio Público took effect through Acts 1–2 of 31 January 1965, RC-PAN-05. Law 9 independently makes 1963 positive as RC-PAN-04. |
| 1972 new, 766 | **Accepted:** military constitution and national institutions, RC-PAN-09. |
| 1978 amendment, 1552 | **Accepted:** direct presidential selection and legislative/checking reallocation, RC-PAN-11. |
| 1983 amendment, 1553 | **Accepted:** referendum-approved unicameral legislature and executive/judicial/electoral rules, RC-PAN-14. |
| 1993 amendment, 2735 | **Excluded and date-corrected to 1994:** Canal Authority and natural-resource administration do not directly change national political access/authority. Law 17 independently makes 1993 positive as RC-PAN-20. |
| 1994 amendment, 767 | **Accepted in part:** abolition of army, civilian police subordination and elimination of Consejo General de Estado, RC-PAN-21. |
| 2004 amendment, 2736 | **Accepted:** broad national electoral, legislative, judicial/checking, ombudsman/audit and recall changes, RC-PAN-24. |

## 7. Additional non-CCP candidates and rejected formal acts

The non-event screen covered national electoral, party/party-finance, constitutional/judicial, emergency and parliamentary-checking instruments through 2019. Accepted non-CCP acts are already in the ledger. Material rejections are:

- **1945 constituent process and pre-1946 rules:** baseline, not redated into the panel.
- **1951/1955/1968/1988 presidential judgments, succession and removals:** application of existing checking rules and individual outcomes, not new general rules.
- **1956–1964 apportionment arithmetic:** relevant to formal composition only where the enacted text changes national selection; it does not independently establish structural dimension (b).
- **1969 Decree 341:** restored many individual guarantees, but Decree 342 supplies the qualifying reallocation of special national adjudication; general rights alone would not suffice.
- **1977 Canal plebiscite and treaty approval:** treaty-specific outcome, not a new general national political rule.
- **1980 Law 19:** loss of corregimiento representation is local-only.
- **1984–1987 entry into force of the Judicial Code:** operative corroboration, not another event; Decree-Law 12 is collapsed into RC-PAN-15.
- **1987/1988 declarations of emergency:** implementation of existing emergency rules, not new general authority.
- **1989 annulment of elections and Endara installation:** the annulment is a contested decision under existing rules; installation is evidence of restored representation, not a formal event. The Estatuto is separately accepted.
- **1992 and 1998 constitutional referendum proposals and later unenacted constituent proposals:** failed/rejected rules are excluded.
- **1993 Canal amendment and Panama Canal organic administration:** autonomous technical/economic administration, excluded despite CCP event status.
- **1997 Law 18, National Police organic statute:** professional security organization under existing civilian authority, not another national political allocation.
- **2000 Law 38 and 2001 Judicial Code consolidation:** largely organic restatement and codification of existing prosecutorial/judicial functions; no independently established new national check.
- **2005 Defensoría amendment and Gaceta modernization:** institutional/administrative implementation and publication technique, not new political authority.
- **2006 Law 59 and routine circuit maintenance:** technical apportionment/constituency administration, not substantive selection change; Law 60 is dated to official publication in 2007.
- **2007 Law 17:** civil-registry administration; the year's accepted electoral acts are Law 60 and Law 27.
- **2008 criminal-procedure and public-security statutes:** ordinary procedure/security administration; Law 67 supplies the qualifying national audit change.
- **2010–2014 Contraloría technical amendments, agency-director term alignment and routine public administration:** excluded unless a specific new national checking authority is shown; Law 81 of 2013 is included for its substantive patrimonial procedure.
- **Court judgments, including the 2009 independent-presidential ruling:** operative evidence for structural analysis, not RegimeChange acts.
- **2018–2019 appointments, elections and implementation of the 2017 reforms:** operative corroboration only; no additional qualifying national act established in the targeted screen.

## 8. Accepted structural episodes

### PS-PAN-01 — 1946: stronger legislative checking and longer executive-continuity exclusion

- **Process interval:** 1945 constituent election through constitutional operation in 1946. **Effective pair:** (a) 1946 + (d) 1946 = 0 years. **Principal year: 1946.**
- **(a) Separation/checking:** the 1946 Constitution expanded the Assembly's national checking role, annual sessions and judgment of presidents, while restoring separated elected institutions [TE-CP46; TE-1946]. These rules operated with the new constitutional government rather than remaining a drafting proposal [OJ-HIST].
- **(d) Control of rulers:** Article 135 barred an elected president from the next **two** presidential periods, replacing the 1941 one-period exclusion and reducing the term from six to four years [TE-1946; TE-CP41; REELECTION]. This self-executing rule immediately changed legal capacity for presidential continuity.
- **Direction:** stronger checks and executive control. **Confidence: medium-high.** The 1946 pair rests on institutional text and operation, not on women’s franchise, which is not independently used as (b). Alternative review: zero if the Assembly change is regarded only as formal rebalancing without demonstrated practical reallocation; the retained reading uses the actual restoration and operation of the elected checking order.

### PS-PAN-02 — 1951: executive concentration and restoration of restricted political access

- **Process interval:** 7–10 May 1951, with rapid institutional reversal later that month. **Effective pair:** (a) 1951 + (b) 1951 = 0 years. **Principal year: 1951.**
- **(a) Concentration:** the 7 May decree displaced the 1946 Constitution and ordinary elected institutions, restoring the more executive-centered 1941 framework [OJ-HIST]. The decree was actually issued and briefly operative; its later invalidation does not erase the change.
- **(b) Independence of representation:** restoring the 1941 rules replaced the 1946 universal/equal framework with restricted citizenship and women's political access [TE-CP41; TE-1946]. This was an immediate legal restriction on independent national political participation, not an election-outcome inference.
- **Direction:** negative on both dimensions. **Confidence: high.** The Assembly's later removal of Arias under pre-existing rules is not counted as a new (d) capacity or as a separate episode.

### PS-PAN-03 — 1969: military concentration completed by party extinction

- **Process interval:** October 1968–March 1969. **Effective pair:** (a) 1968 + (b) 1969 = 1 year. **Principal year: 1969.**
- **(a) Concentration:** the October 1968 order partially suspended the Constitution, dissolved the elected Assembly and put provisional executive/legislative rule into operation [TE-CP72; UNAM-PARTIES].
- **(b) Opposition exclusion:** Cabinet Decree 58 of 3 March 1969 extinguished the existing national parties [DG58-1969]. Parties did not lawfully organize or compete thereafter [UNAM-PARTIES; CIDH-1978].
- **Direction:** negative on separation and representation. **Confidence: high.** The coup year supplies (a), while the documented 1969 extinction supplies the second dimension; party dissolution is not backdated merely to the coup.

### PS-PAN-04 — 1972: executive-dominated legislation and corporatist national representation

- **Process interval:** Decree 214 in 1971 through the Constitution's entry into force on 11 October 1972. **Effective pair:** (a) 1972 + (b) 1972 = 0 years. **Principal year: 1972.**
- **(a) Concentration:** the executive-dominated National Legislative Council displaced ordinary legislative authority, and transitory Article 277 assigned named nationwide governmental, appointment and foreign-affairs powers to General Torrijos [CIDH-1978; UNAM-PARTIES]. These arrangements operated immediately.
- **(b) Corporatist representation:** the 505-member National Assembly of corregimiento representatives, selected through individual candidacies without parties, replaced the prior party-based national legislature; the Constituent Assembly became the six-year National Assembly [DG214-1971; UNAM-PARTIES]. This is a changed representative form, not seat arithmetic.
- **Direction:** negative on both dimensions; indirect presidential selection additionally weakened electoral control but is not needed for the threshold. **Confidence: high.**

### PS-PAN-05 — 1978: restored checking and party competition

- **Process interval:** December 1977 reforms through party registrations in 1979. **Effective pair:** (a) 1977 + (b) 1978 = 1 year. **Principal year: 1978.**
- **(a) Checking in practice:** Law 53 ended the special 1969 public-order regime and the Executive's subversion adjudication [LAW53-1977; CIDH-1978]. The 1978 reforms additionally removed the president and ministers from the National Legislative Council and reassigned legislative/appointment checks [TE-REF72; UNAM-PARTIES].
- **(b) Independent representation:** Law 81 restored lawful party formation/registration and competition [LAW81-1978]. The PRD and other parties actually registered from 1979, confirming operation [UNAM-PARTIES].
- **Direction:** positive on checking and representation, though incomplete presidential/military control is recorded as a limitation. **Confidence: high.** The 1978 direct-presidential rule was not operative until 1984 and is not used to date this episode.

### PS-PAN-06 — 1984: elected legislature and restored direct national selection

- **Process interval:** 24 April 1983 referendum through elections/installation in 1984. **Effective pair:** (d) 1983 + (a)/(b) 1984 = 1 year. **Principal year: 1984.**
- **(a) Separation:** the 1983 Act eliminated the dual executive-influenced legislative arrangement and restored a unicameral Legislative Assembly, which operated after the 1984 election [CP1983; TE-REF72].
- **(b) Direct representation:** national deputies and the president/vice presidents were directly elected in 1984 under the new rules [CP1983; UNAM-PARTIES]. Direct territorial/party-based representation is restored, not inferred from winners or seat shares.
- **(d) Control of rulers:** the five-year presidential term and immediate-reelection prohibition became effective with the 1983 Constitution [CP1983; REELECTION]. The direct electoral rule was implemented in 1984.
- **Direction:** positive on all three dimensions, constrained by continuing military dominance. **Confidence: high.** The formal reform year remains 1983, while the second operative dimension dates the structural episode to 1984.

### PS-PAN-07 — 1988: operative judicial governance and durable support for permanent party organizations

- **Process interval:** Decree-Law 12 of 1984 through the Judicial Code's 1987 operation and the 1988 party-support regime. **Effective pair:** (a) 1987 + (c) 1988 = 1 year. **Principal year: 1988.**
- **(a) Judicial/checking:** the Judicial Code effective in 1987 reorganized judicial careers and national constitutional guarantees/review, replacing the prior framework [OJ-CAREER]. Courts then applied the codified rules; this was not merely delayed promulgation.
- **(c) Party–state integration:** Law 9 gave continuing provincial party organizations a free telephone line per seat, a 50 percent electricity discount, recurring state-media access and periodic import privileges [LAW9-1988; FINANCE-2003]. These benefits concern permanent offices and rule-based recurring support, unlike a one-campaign reimbursement; the official finance review records their actual use and government reimbursement.
- **Direction:** mixed: stronger judicial administration alongside durable multiparty integration into public support. **Confidence: medium-high.** The accepted (c) rests on permanent-office benefits, not the separate campaign discounts.

### PS-PAN-08 — 1989: provisional executive concentration and restored elected representation

- **Process interval:** 20–27 December 1989, with legislative/TE reorganization continuing into 1990. **Effective pair:** (a) 1989 + (b) 1989 = 0 years. **Principal year: 1989.**
- **(a) Provisional concentration:** the 21 December Estatuto assigned legislative power to the Executive until elected organs were installed [TE-EXEC]. Cabinet decrees immediately exercised that authority.
- **(b) Restored representation:** TE Decree 127 revoked the election annulment and Resolution 502 proclaimed the elected president/vice presidents, who had taken office on 20–21 December [INED-1990]. Multiparty national executive and legislative selection resumed under the 1983 framework; invasion and alternation are not themselves the legal dimension.
- **Direction:** mixed: restored independent representation with temporary executive legislative concentration and contested external intervention. **Confidence: medium-high.** **Alternative endpoint: 1990** if review requires legislative installation and TE reorganization rather than the December proclamation; 1990 remains within the same one-year effective pair. The 1990/1994 civilian-security reforms are same-dimension (a) changes and are not reused for another episode.

### PS-PAN-09 — 1999: independent ombudsman and direct permanent-party financing

- **Process interval:** Law 7 and Law 22 of 1997 through the first post-election payment cycle in 1999. **Effective pair:** (a) 1997 + (c) 1999 = 2 years. **Principal year: 1999.**
- **(a) Independent checking:** Law 7 created the Defensoría with functional, administrative and financial autonomy, legislative appointment and national investigation/recommendation powers [LAW7-1997]. The institution operated under that framework [LAW7-1997 institutional history].
- **(c) Durable party–state integration:** Law 22 created a fixed subsidy equal to 1 percent of budgeted central-government current revenue. Sixty percent was post-electoral support in five annual installments for continuing provincial/comarcal offices and civic-political training, conditioned on approved budgets and TE/Contraloría audit [LAW22-1997; FINANCE-2003]. Actual 1999 payments began the documented 1999–2004 cycle [FINANCE-2003; FINANCE-2011].
- **Direction:** mixed: independent checking plus rule-based multiparty integration replacing discretionary executive finance. **Confidence: high.** The rejected 1993 direct-finance proposal supplies no dimension; earlier discretionary subsidies do not meet this test.

### PS-PAN-10 — 2009: operative popular recall and independent patrimonial adjudication

- **Process interval:** Acto Legislativo 1 of 2004 through Law 60's January 2007 operation and the Tribunal de Cuentas's start on 15 January 2009. **Effective pair:** (d) 2007 + (a) 2009 = 2 years. **Principal year: 2009.**
- **(d) Capacity to control rulers:** the 2004 Constitution introduced popular recall of national deputies alongside the older party mechanism, and Law 60 supplied the operative petition/signature/referendum procedure in January 2007 [CP2004; LAW60-2006; RECALL]. This immediately changed legal removal capacity; an actual removal is not required.
- **(a) Independent checking:** Acto Legislativo 1 established the Tribunal de Cuentas and Law 67 implemented a separate three-magistrate, nationally exclusive patrimonial jurisdiction [CP2004; LAW67-2008]. It began work on 15 January 2009 and issued 2009 resolutions, separating adjudication from Contraloría's administrative investigation [TC-OPERATION].
- **Direction:** stronger constituency control and independent audit. **Confidence: medium-high.** The 2004 Defensoría/checking reforms cannot pair with recall because 2007–2004 = 3; the actual 2009 Tribunal supplies the valid partner. The 2009 independent-presidential judgment is additional representation corroboration, not needed for this episode.

### PS-PAN-11 — 2013: 50 percent candidacy rules and restored popular recall

- **Process interval:** Law 54 of 2012 through recall restoration in 2013 and candidate implementation in 2014. **Effective pair:** (b) 2012 + (d) 2013 = 1 year. **Principal year: 2013.**
- **(b) Representation and party dependence:** Law 54 raised required women's participation to 50 percent in party candidacies, directly changing the composition/access of national candidate lists rather than seat arithmetic [LAW54-2012; PARITY]. The rule operated in the 2014 selection process [PARITY].
- **(d) Control of rulers:** Law 4 restored and reformed popular recall of national representatives after its 2010 restriction, again supplying an operative constituency-removal mechanism [LAW4-2013; RECALL].
- **Direction:** broader candidate access and restored constituency control. **Confidence: medium-high.** **Alternative principal year: 2014** if review dates (b) to first general-election implementation; 2014–2013 = 1, so the pair remains valid. Law 55's special deputy-complaint threshold is another (a) change, not a substitute for these distinct dimensions.

### PS-PAN-12 — 2017: operative judicial council and lowered national party-access barriers

- **Process interval:** Law 53 of 2015 through council start-up in 2016 and the 2017 electoral reform. **Effective pair:** (a) 2016 + (b) 2017 = 1 year. **Principal year: 2017.**
- **(a) Judicial governance:** Law 53 created a new appointment/evaluation/tenure/discipline system and the Consejo de Administración de la Carrera Judicial [LAW53-2015]. The Council adopted Acuerdo 1 on 22 February 2016 and began administering the new framework [JUD-OPERATION].
- **(b) Opposition/representative access:** Law 29 reduced adherent thresholds for party formation and subsistence and changed direct PARLACEN selection [LAW29-2017]. These are party-access and representative-selection rules, not seat arithmetic. The OAS records the rules' first implementation in 2019 [OAS-2019].
- **Direction:** mixed: formalized merit/discipline and broader party access, with new spending/donation constraints. **Confidence: medium.** **Alternative: zero** if the judicial reform is treated as continuation of the prior career system and the electoral changes as incremental rather than a change in independent representation. The accepted reading relies on the Council's actual start-up and lowered party-access barriers. Campaign caps are not relabelled as durable (c), and 2019 is not substituted because it would exceed the pair window.

## 9. Rejected structural windows

- **1946–1956:** PS-PAN-01 and PS-PAN-02 are distinct adoption/restriction episodes. The 1956 independent TE and contentious-administrative transfer strengthen (a) only; representation apportionment and proportional-seat arithmetic are not independently (b), and no new (d) change is established.
- **1963–1965:** judicial career and appointment/checking changes both remain (a). Nationality and annual-session rules supply no different dimension.
- **1968–1971:** the 1968 concentration pairs with actual 1969 party extinction in PS-PAN-03. Decree 341's general rights restoration and the 1971 constituent-selection framework do not create another different effective dimension before the 1972 Constitution.
- **1972–1983:** PS-PAN-04 and PS-PAN-05 are separate military institutionalization and reopening episodes. The 1980 provincial election and 1982 party amendments continue representation changes; no second different dimension creates another episode.
- **1983–1987:** PS-PAN-06 uses operative 1984 institutions. Entry into force of the Judicial Code in 1987 supplies the (a) anchor used with 1988 permanent party support, not a stand-alone second dimension.
- **1989–1994:** PS-PAN-08 uses the December 1989 pair. Public-force reorganization and the 1994 constitutional demilitarization are further (a) changes; the 1992 failed package supplies none; the 1993 electoral reform and Canal administration supply no different operative dimension.
- **1997–2004:** PS-PAN-09 uses independent checking plus the first permanent direct-finance cycle. The 2002 registration/private-contribution rules do not prove new party–state integration. The 2004 reforms strengthen (a), while popular recall only becomes operative in 2007; seat totals and party-subsistence arithmetic alone do not add (b).
- **2006–2009:** the 2006 equal-share formula changes an existing (c) relationship and is not treated as a wholly new integration. Law 59 is technical apportionment. Popular recall in 2007 and independent patrimonial adjudication in 2009 supply PS-PAN-10; the 2008 RORI changes are same-dimension (a).
- **2010–2013:** PS-PAN-11 pairs candidacy and recall. The 2012 evidentiary threshold and other judicial/electoral administration changes remain (a), and court judgments operating existing review are not new dimensions.
- **2015–2019:** PS-PAN-12 is retained with medium confidence. The 2016 organic TE framework is another (a) change, and campaign donation/spending caps do not demonstrate permanent-party integration (c). The 2017 parity provisions largely confirm the 2012 threshold and are not reused as if wholly new. Later elections and persistence create no rolling episode.

## 10. Annual-file construction and interpretation

The PAN rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows for 1945–2019 with schema `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`. Formal IDs appear only in the 33 formal positive years, and structural IDs only in the 12 principal years. Corresponding IDs are empty on zero rows. Multiple acts in one year collapse to one annual ID.

The definitive formal sequence is: 1946(01), 1951(02), 1956(03), 1963(04), 1965(05), 1968(06), 1969(07), 1971(08), 1972(09), 1977(10), 1978(11), 1980(12), 1982(13), 1983(14), 1984(15), 1988(16), 1989(17), 1990(18), 1992(19), 1993(20), 1994(21), 1997(22), 2002(23), 2004(24), 2007(25), 2008(26), 2009(27), 2010(28), 2012(29), 2013(30), 2015(31), 2016(32), 2017(33).

Structural principal years and IDs are: 1946(01), 1951(02), 1969(03), 1972(04), 1978(05), 1984(06), 1988(07), 1989(08), 1999(09), 2009(10), 2013(11), 2017(12). Formal ones record new national rules; structural ones record the year the second different dimension became effective. A formal one may coexist with a structural zero, and 2013/2017 structural ones occur alongside formal ones without changing that distinction.

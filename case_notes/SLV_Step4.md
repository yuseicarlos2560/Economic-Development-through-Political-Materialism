# El Salvador (SLV) — Step 4 coding

**Status:** calibration pending user review. The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel.

## 1. Continuity and legal baseline

SLV is one continuous country throughout the 75 annual rows, 1945–2019. The pre-period legal baseline is the 1886 Constitution as restored and amended on 29 November 1945. It supplied separation of national powers, a directly elected legislature and president, a four-year presidential term with delayed re-eligibility, national voting and candidacy rules, and national emergency and responsibility rules. Those rules are baseline, not redated from an earlier constitution.

The 1948 Constituent Assembly call and the subsequent Revolutionary Government Council, the 1950 Constitution, the October 1960 Junta, the January 1961 Civic-Military Directorate, the 1962 Constitution, the 1979 Revolutionary Government Junta, the 1982–1983 Constituent Assembly/interim order, and the 1983 Constitution are successive legal orders in that same country. The 1992 peace settlement and all later amendments likewise do not create a new panel country. Interim concentrations of authority are assessed on their texts and operation rather than treated as gaps in state continuity.

Formal years use promulgation or the formal entry-into-force rule in the relevant act. Structural years use actual institutional operation. Municipal-only changes, rights and socioeconomic policy without a direct national political rule, ordinary criminal/civil procedure, routine judicial administration, technical electoral administration, individual appointments or succession, failed proposals, and court judgments operating existing authority do not independently qualify for RegimeChange. Election administration, party registration and competition, national candidacy and representation, constitutional adjudication, judicial appointment, emergency authority, governmental ethics, audit and legislative checking are assessed on their actual content. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

## 2. Results

- **RegimeChange:** **39 country-years**, with sequential annual IDs `RC-SLV-01`–`RC-SLV-39`.
- **StructuralChange:** **8 principal years**: **1950, 1961, 1977, 1982, 1992, 2000, 2012 and 2016**, with IDs `PS-SLV-01`–`PS-SLV-08`.
- **CCP coverage:** all 75 years have `ccp_coverage=True`. The supplied chronology has 17 events; all 17 content rows were reviewed and are dispositioned below. CCP non-events were independently screened through official constitutional, electoral, party, judicial, emergency and accountability sources.

Formal positive years are **1945, 1948, 1950, 1952, 1959, 1960, 1961, 1962, 1963, 1977, 1979, 1981, 1982, 1983, 1984, 1985, 1988, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1999, 2000, 2002, 2003, 2005, 2006, 2007, 2009, 2011, 2013, 2014, 2015, 2016, 2017 and 2019**. Structural principal years are **1950, 1961, 1977, 1982, 1992, 2000, 2012 and 2016**.

## 3. Named source register

### CCP candidate inputs

- **CCP-CHRON:** original Comparative Constitutions Project chronology, `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`. Candidate years and coverage only.
- **CCP-CONTENT:** original CCP content file, `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with `convert_categoricals=False`. Navigation only; official legal text decides.

### Constitutions, interim orders and early electoral orders

- **UNAM-1945:** UNAM Biblioteca Jurídica Virtual, [Constitución de 1886 with the 1945 amendments](https://archivos.juridicas.unam.mx/www/bjv/libros/4/1575/19.pdf), including direct national selection and the four-year/delayed presidential eligibility rule.
- **WS-1948:** [Decrees 5 and 6 of 20 December 1948](https://es.wikisource.org/wiki/Decretos_N%C2%BA_5_y_6,_del_20_de_diciembre_de_1948,_del_Consejo_de_Gobierno_Revolucionario), primary-text reproduction with Diario Oficial metadata, including abrogation of the 1886 order and the Council's interim allocation of authority; Decree 5 also identifies Decree 253, Diario Oficial 273 of 13 December 1948.
- **UEES-1948:** Universidad Evangélica, [*Novedades con viejas tendencias*](https://dsuees.uees.edu.sv/bitstreams/aa0ec802-4517-40fe-b77d-555610381cd1/download), documenting Decree 253's call for a Constituent Assembly and the official Diario Oficial citation.
- **CERV-1950:** [Constitución Política de El Salvador de 1950](https://www.cervantesvirtual.com/obra-visor/constitucion-politica-de-la-republica-de-el-salvador-de-1950/html/ab81ebda-474e-4953-83a4-4e721ee6ab78_2.html), primary-text reproduction.
- **WS-1960:** [Junta Decree 1 of 26 October 1960](https://es.wikisource.org/wiki/Decreto_N%C2%BA_1,_del_26_de_octubre_de_1960,_de_la_Junta_de_Gobierno), primary-text reproduction with Diario Oficial metadata.
- **WS-1961:** [Civic-Military Directorate Decree 1 of 25 January 1961](https://es.wikisource.org/wiki/Decreto_N%C2%BA_1,_del_25_de_enero_de_1961,_del_Directorio_C%C3%ADvico_Militar), primary-text reproduction.
- **CSJ-1962:** Corte Suprema de Justicia documentation, [1962 Constitution](https://www.jurisprudencia.gob.sv/DocumentosBoveda/D/2/1960-1969/1962/01/886EE.PDF).
- **TSE-HIST:** Tribunal Supremo Electoral, [institutional history](https://tse.gob.sv/publico/historia), covering the 1950 transitory law, Laws 601 (1952), 2972 (1959), 292 (1961), proportional representation (1963), the 1983 CCE, the 1991 TSE, its February 1992 transitional operation, FMLN participation in 1994, and the 2012/2015 electoral implementation.
- **BIB-EL1952:** Asamblea Legislative Library, [Decree 601 electoral law record](https://biblioteca.asamblea.gob.sv/27943_ley-electoral-y-decretos-relativos-a-la-misma-no-601?q=).
- **BIB-EL1959:** Asamblea Legislative Library, [Decree 2972 electoral law record](https://biblioteca.asamblea.gob.sv/27941_ley-electoral-1959-decreto-no-2972?q=).
- **BIB-EL1961:** Asamblea Legislative Library, [Decree 292 and reforms record](https://biblioteca.asamblea.gob.sv/30042_ley-electoral-y-sus-reformas-diario-ofi-decreto-no-292?q=).
- **UCA-1963:** Universidad Centroamericana, [study containing the 1963 proportional-representation text](https://revistas.uca.edu.sv/index.php/realidad/article/download/3768/3764), used to confirm content with TSE-HIST.
- **OAS-1977:** Inter-American Commission on Human Rights, [1978 country report discussing Decree 407](https://www.cidh.org/countryrep/ElSalvador78sp/cap1.htm), including its emergency/public-order and special-jurisdiction content and the official date of 25 November 1977.
- **WS-1979:** [Junta Decrees 1, 7 and 114](https://es.wikisource.org/wiki/Decretos_N%C2%BA_1,_7_y_114,_del_15_y_29_de_octubre_de_1979_y_8_de_febrero_de_1980,_de_la_Junta_Revolucionaria_de_Gobierno_de_El_Salvador), primary-text reproduction with Diario Oficial metadata.
- **BIB-1981:** Asamblea Legislative Library, [official historical collection listing Decrees 743 and 914](https://biblioteca.asamblea.gob.sv/38696_antecedentes-o-documentos-histricos-de-la-constitucin-de-la-repblica-de-el-salvador-1983?q=).
- **AL-EL1981:** Asamblea Legislativa, [official record referencing Decree 914's Transitional Electoral Law](https://www.asamblea.gob.sv/sites/default/files/documents/decretos/F53234F8-8733-465A-8BA8-38AC721080EA.pdf).
- **WS-1982:** [Constituent Decree 3 of 26 April 1982](https://es.wikisource.org/wiki/Decreto_Constituyente_N%C2%BA_3,_del_26_de_abril_de_1982) and [Decrees 1 and 2 of 22 April](https://es.wikisource.org/wiki/Decretos_Constituyentes_N%C2%BA_1_y_2,_del_22_de_abril_de_1982), primary-text reproductions documenting the elected Assembly and transfer of ordinary legislative authority.
- **WS-DC36:** [Constituent Decree 36 of 22 November 1983](https://es.wikisource.org/wiki/Decreto_Constituyente_N%C2%BA_36,_del_22_de_noviembre_de_1983), governing the 1984 presidential election and runoff.
- **AL-LOJ:** Asamblea Legislativa, [Decree 123, Ley Orgánica Judicial](https://www.asamblea.gob.sv/sites/default/files/documents/decretos/171117_072959054_archivo_documento_legislativo.pdf), including the Constitutional Chamber, its appointment and national jurisdiction.
- **CSJ-1985EL:** Sala de lo Constitucional, [1985 electoral-law judgment](https://www.jurisprudencia.gob.sv/DocumentosBoveda/D/1/1980-1989/1985/02/9DAAF.PDF), identifying the Transitional Electoral Law published on 18 December 1984 and its subsequent invalidation.
- **AL-LPC:** Asamblea Legislativa, [Decree 2996, Ley de Procedimientos Constitucionales and reform notes](https://www.asamblea.gob.sv/sites/default/files/documents/decretos/171117_072928570_archivo_documento_legislativo.pdf), including generalized unconstitutionality review and amendments through 2006.
- **PDBA-1988:** Political Database of the Americas, [Decree 863, 1988 Electoral Code](https://pdba.georgetown.edu/Electoral/ElSal/code88.html), primary-text reproduction.

### Current Constitution, peace settlement and judicial institutions

- **AL-CP:** Asamblea Legislativa, [Decree 38, consolidated 1983 Constitution with reform notes](https://www.asamblea.gob.sv/sites/default/files/documents/decretos/171117_072857074_archivo_documento_legislativo.pdf), used for the 1983 text and every constitutional amendment through 2014.
- **CSJ-PEACE:** Corte Suprema de Justicia, [judicial changes from the peace agreements](https://www.csj.gob.sv/marco-historico/judicial-acuerdos-de-paz/), including Decree 64, judicial appointment and tenure, the CNJ, and the 1983 order through the peace process.
- **PDDH-HIST:** Procuraduría para la Defensa de los Derechos Humanos, [institutional history](https://www.pddh.gob.sv/historia-2/), including Decree 64 and Decree 183 of 20 February 1992.
- **AL-CNJ:** Asamblea Legislativa, [Ley del Consejo Nacional de la Judicatura](https://www.asamblea.gob.sv/sites/default/files/documents/decretos/171117_072929794_archivo_documento_legislativo.pdf), including Decree 414 of 11 December 1992 and replacement Decree 536 of 1996.
- **OAS-CARRERA:** OAS, [Ley de la Carrera Judicial](http://www.oas.org/juridico/pdfs/mesicic4_slv_carrera.pdf), primary text used for national judicial entry, appointment, evaluation and discipline.
- **TSE-FMLN:** TSE, [resolution recording FMLN's registration history](https://transparencia.tse.gob.sv/laip_tse/documentos_tse/resoluciones/N-A11_VP.pdf), confirming the party's registration on 14 December 1992 and its operation under Decree 417.
- **AL-LEG:** Asamblea Legislativa, [Decree 873, Ley de Ética Gubernamental](https://www.asamblea.gob.sv/sites/default/files/documents/decretos/171117_073028902_archivo_documento_legislativo.pdf), including the Tribunal's autonomy and sanctioning authority.
- **TEG-HIST:** Tribunal de Ética Gubernamental, [institutional antecedents](https://teg.gob.sv/antecedentes/), recording Decree 1038 of 27 April 2006, replacement Decree 873 effective 1 January 2012, and the Tribunal's autonomous prevention and sanction functions.
- **TEG-110:** TEG, [Resolution 110-A-12](https://resoluciones.teg.gob.sv/out/out.ViewDocument.php?documentid=654), demonstrating exercise of the Tribunal's authority in 2012.
- **AL-PROB:** Asamblea Legislativa, [Decree 225, Ley de Probidad](https://www.asamblea.gob.sv/sites/default/files/documents/decretos/171117_073641565_archivo_documento_legislativo.pdf), including national asset-declaration, investigation and checking rules; its later constitutional invalidation is addressed only for structural purposes.

### Electoral statutes, party finance and operation

- **PDBA-EL1992:** Political Database of the Americas, [Decree 417, 1992 Electoral Code as amended through 2000](https://pdba.georgetown.edu/Electoral/ElSal/code92.html), primary-text reproduction, including party registration, cancellation and the vote-based deuda política.
- **FU-REFORMS:** FUNDAUNGO, Álvaro Artiga González, [*Las reformas a la legislación electoral salvadoreña (1993–2007)*](https://www.fundaungo.org.sv/asset/documents/457), a decree-by-decree review of all 184 amendments, including the party-registration/cancellation changes and their operation through 2007.
- **AL-PC2005:** Asamblea Legislativa, [Decree 777, Ley de Protección Civil, Prevención y Mitigación de Desastres](https://www.asamblea.gob.sv/sites/default/files/documents/decretos/171117_073006119_archivo_documento_legislativo.pdf), including national emergency declarations and allocation of authority.
- **AL-EL2013:** Asamblea Legislativa, [Decree 413, replacement Electoral Code and amendment notes through 2019](https://www.asamblea.gob.sv/sites/default/files/documents/decretos/7C56B2F1-8668-43D6-BC49-192606F7786B.pdf), including preference/cross voting, non-party candidates, electoral-board rules and anti-defection sanctions.
- **AL-LPP:** Asamblea Legislativa, [Decree 307, Ley de Partidos Políticos and amendments](https://www.asamblea.gob.sv/sites/default/files/documents/decretos/1794E65B-265A-45C5-91B7-62B7EAF6C460.pdf), including registration, internal democracy, financing, sanctions and 2014–2017 amendments.
- **IIDH-VOTE:** Inter-American Institute of Human Rights/CAPEL, [Decree 273, overseas presidential voting and Decree 355](https://www.iidh.ed.cr/images/capel/legislacion-electoral/ElSalvador_Ley%20Especial%20para%20el%20Ejercicio%20del%20Voto%20desde%20el%20extranjero%20en%20las%20Elecciones%20Presidenciales.pdf), including actual 2014 implementation.
- **CSJ-OPEN57:** Sala de lo Constitucional, [Inconstitucionalidad 57-2011](https://www.jurisprudencia.gob.sv/DocumentosBoveda/D/1/2010-2019/2011/11/9269B.PDF), on open/preference representation.
- **TSE-CAND:** TSE, [2012 candidate-registration record](https://transparencia.tse.gob.sv/laip_tse/documentos_tse/resoluciones/inscrip%20ARENA%20LA%20PAZ.pdf), demonstrating administration of non-party and open-list candidacies; TSE-HIST supplies the institutional sequence.
- **CSJ-CROSS48:** Sala de lo Constitucional, [Inconstitucionalidad 48-2014](https://www.jurisprudencia.gob.sv/DocumentosBoveda/D/1/2010-2019/2014/11/AA3D8.PDF), invalidating the prohibition on cross voting and establishing its implementation.
- **AL-CROSS884:** Sala's official documentation repository, [Decree 884 authorizing implementation of cross voting](https://www.jurisprudencia.gob.sv/DocumentosBoveda/D/2/2010-2019/2014/12/AB66A.PDF); AL-EL2013 records its publication on 11 December 2014 and the permanent 2016 successor rule.
- **AL-CCR:** Asamblea Legislativa, [Decree 438, Ley de la Corte de Cuentas and reforms through 2016](https://www.asamblea.gob.sv/sites/default/files/documents/decretos/171117_072932880_archivo_documento_legislativo.pdf), including the national audit system and reforms of 2000, 2002, 2003 and 2016.
- **AL-CCR548:** Asamblea Legislativa, [Decree 548, 2016 audit reform](https://www.asamblea.gob.sv/sites/default/files/documents/decretos/171117_073721196_archivo_documento_legislativo.pdf), creating the collegial Organismo de Dirección and assigning judgments, responsibility, public reporting and financial-control authority.
- **CCR-HIST:** Corte de Cuentas, [institutional history](https://www.cortedecuentas.gob.sv/index.php/en/institucion/historia), and [memory-of-work catalogue including 2000 and 2002](https://www.cortedecuentas.gob.sv/index.php/es/marco-de-gestion-estrategica/memoria-de-labores?start=25), used for operative audit cycles.
- **CCR-2017:** Corte de Cuentas, [Organismo de Dirección presents the 2017 work report](https://cortedecuentas.gob.sv/index.php/es/noticias/item/67-organismo-de-direccion-de-la-corte-de-cuentas-presenta-informe-de-labores-2017-en-asamblea-legislativa), demonstrating operation of the new collegial body.

## 4. Accepted formal-event ledger

`CCP non-event` means no constitutional event in the catalogue, not an absence of qualifying statutes. Each year has one annual ID even where multiple qualifying acts collapse.

| ID | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-SLV-01 | 1945 | reinstated, 368 | Decree 241 of 29 Nov restored the 1886 Constitution with amendments, replacing national selection and tenure rules and retaining delayed presidential re-eligibility. | CCP-CHRON/CONTENT; UNAM-1945 |
| RC-SLV-02 | 1948 | amendment, 3580 | Decree 253 of 13 Dec called elections for a national Constituent Assembly. Decrees 5–6 of 20–21 Dec then abrogated the 1886 order, established the pre-constitutional Council and assigned it national executive authority and command. All collapse here. | CCP-CHRON/CONTENT; WS-1948; UEES-1948 |
| RC-SLV-03 | 1950 | new, 369 | Constitution proclaimed 8 Sep, effective 14 Sep: national suffrage without sex distinction, direct secret vote, elected national officers, six-year presidency with no continuation, succession, and a supreme CCE composed through all three branches. Decree 7 of 25 Sep separately generalized amparo and is noted but not needed for the annual code. | CCP-CHRON/CONTENT; CERV-1950; TSE-HIST |
| RC-SLV-04 | 1952 | non-event | Decree 601, national Electoral Law: national voting/candidacy, electoral bodies and party monitoring. | BIB-EL1952; TSE-HIST |
| RC-SLV-05 | 1959 | non-event | Decree 2972 replaced the national Electoral Law, including party and national-office rules. | BIB-EL1959; TSE-HIST |
| RC-SLV-06 | 1960 | non-event | Junta Decree 1 of 26 Oct assumed legislative and executive powers, displaced national officers and authorized decree-laws. Decree 2996 created a general binding unconstitutionality action and national amparo/habeas corpus procedures. | WS-1960; AL-LPC |
| RC-SLV-07 | 1961 | suspension, 2235 | Directorate Decree 1 of 25 Jan displaced the constitutional order and concentrated authority. Decree 292 of 12 Sep replaced national electoral, candidacy and electoral-body rules. | CCP-CHRON/CONTENT; WS-1961; BIB-EL1961; TSE-HIST |
| RC-SLV-08 | 1962 | reinstated, 370 | Constitution promulgated 8 Jan (published 16 Jan): direct national selection, presidential and legislative tenure/succession, party and emergency rules, and institutional checks. | CCP-CHRON/CONTENT; CSJ-1962 |
| RC-SLV-09 | 1963 | non-event | Electoral-law reform introduced proportional representation for the national Legislative Assembly, directly changing representative selection. | BIB-EL1961; TSE-HIST; UCA-1963 |
| RC-SLV-10 | 1977 | non-event | Decree 407 of 25 Nov created general public-order rules, including ideological-organisation restrictions, special national jurisdiction and summary procedures. It directly affects party competition and emergency/checking authority. Decree 378 is separately excluded as routine filing procedure. | OAS-1977; AL-LPC |
| RC-SLV-11 | 1979 | non-event | Junta Decrees 1 and 7: Junta assumed legislative and executive powers, displaced national officeholders, suspended rules organizing those powers and authorized decree-laws. Decree 114 is excluded as economic/expropriation content. | WS-1979 |
| RC-SLV-12 | 1981 | non-event | Decree 743 regulated constitution and registration of national parties; Decree 914 supplied the Transitional Electoral Law for a national Constituent Assembly, including party competition and electoral administration. Other changes to the electoral order are included in this annual row. | BIB-1981; AL-EL1981; TSE-HIST |
| RC-SLV-13 | 1982 | amendment, 3581 | Constituent Decree 3 of 26 Apr adopted the 1962 order with exceptions, assigned the Assembly ordinary legislative authority and selection of provisional national officers, and repealed the Junta framework. Decree 994 amended the transitional election rules. | CCP-CHRON/CONTENT; WS-1982; BIB-1981 |
| RC-SLV-14 | 1983 | new, 371 | Decree 38 of 15 Dec, published 16 Dec and effective 20 Dec: replacement Constitution, including national suffrage/candidacy, five-year presidency with no immediate re-election, legislative and judicial checks, emergency authority and succession. Decree 36 separately established the presidential election and runoff. | CCP-CHRON/CONTENT; AL-CP; WS-DC36 |
| RC-SLV-15 | 1984 | non-event | Decree 123 created the Supreme Court's Constitutional Chamber, national appointment and jurisdiction. The Transitional Electoral Law regulated national presidential selection and party competition; its subsequent constitutional invalidation does not erase promulgation as a formal event. | AL-LOJ; CSJ-1985EL |
| RC-SLV-16 | 1985 | non-event | Decree 131 materially revised constitutional processes: citizen standing, generalized review and the Constitutional Chamber's role in inconstitutionality, amparo and habeas corpus. | AL-LPC |
| RC-SLV-17 | 1988 | non-event | Decree 965 expanded amparo to final administrative judgments and required suspension of challenged state action. Decree 863 replaced the Electoral Code, governing national suffrage, parties and electoral administration. | AL-LPC; PDBA-1988 |
| RC-SLV-18 | 1991 | amendment, 1403 | Decree 64 created the TSE as supreme electoral authority and changed national electoral representation, legislative/executive checks, judicial appointment and tenure, the CNJ, Public Ministry and PDDH. | CCP-CHRON/CONTENT; AL-CP; CSJ-PEACE; TSE-HIST |
| RC-SLV-19 | 1992 | amendment, 1404 | Decree 152 implemented the peace settlement: civilian control and distinct PNC, armed-forces role and national-security checks. Decree 183 created the national human-rights Procurator; Decree 414 organized the independent CNJ and judicial nominations/training. | CCP-CHRON/CONTENT; AL-CP; PDDH-HIST; AL-CNJ |
| RC-SLV-20 | 1993 | amendment excluded; separate statute accepted | Decree 583 was a technical erratum, excluded. Decree 417 of 14 Dec 1992, published 25 Jan 1993, replaced the Electoral Code: national voting/candidacy, party registration and competition, electoral administration/adjudication and vote-based public campaign finance. | CCP-CHRON/CONTENT; PDBA-EL1992; TSE-HIST |
| RC-SLV-21 | 1994 | amendment, 1405 | Decree 165 expanded Corte de Cuentas preventive review and audit of autonomous/publicly financed entities. Decree 166 required Assembly approval of public-service concessions and investment amounts. Decree 860 is excluded as economic policy. | CCP-CHRON/CONTENT; AL-CP; AL-CCR |
| RC-SLV-22 | 1995 | non-event | Decree 438 replaced the 1939 audit framework with a national control/audit system: independent external financial and performance audit, information powers, administrative/patrimonial responsibility and reporting to the Assembly. | AL-CCR; CCR-HIST |
| RC-SLV-23 | 1996 | amendment, 372 | Decree 747 required a two-thirds Assembly vote to elect/remove CNJ members; Decree 748 assigned the Fiscal General direction of criminal investigation with PNC. Decree 536 replaced the CNJ law; Decree 144 organized national judicial entry, appointment, promotion and discipline. Other rights, labour and administrative amendments are excluded separately. | CCP-CHRON/CONTENT; AL-CP; AL-CNJ; OAS-CARRERA |
| RC-SLV-24 | 1997 | non-event | Decree 986 raised the vote threshold for retaining party registration and altered coalition cancellation rules, directly affecting national party competition. Decree 182 is excluded as routine constitutional filing procedure; Decrees 949–950 are excluded as transitional candidate administration. | FU-REFORMS; PDBA-EL1992; AL-LPC |
| RC-SLV-25 | 1999 | amendment excluded; separate statutes accepted | Decree 541 (life from conception) is a rights-only amendment, excluded. Decrees 579, 587, 614, 621, 635, 636 and 669 changed party formation, affiliation, registration, coalitions and retention/cancellation thresholds, directly governing national competition. | CCP-CHRON/CONTENT; AL-CP; FU-REFORMS; PDBA-EL1992 |
| RC-SLV-26 | 2000 | amendment, 2236 | Decrees 871–875 changed nuclear-waste policy (excluded) and national bill sanction, veto, constitutional-veto review and publication (accepted). Decree 56 required two-thirds approval of extradition treaties. Decree 84 strengthened national audit responsibility, information and administrative functions. | CCP-CHRON/CONTENT; AL-CP; AL-CCR; CCR-HIST |
| RC-SLV-27 | 2002 | non-event | Decree 998 strengthened audit information, administrative/patrimonial-responsibility and institutional rules. Decree 845 changed national constituency and party/candidacy rules. | AL-CCR; FU-REFORMS |
| RC-SLV-28 | 2003 | amendment, 373 | Decree 154 gave El Salvador's PARLACEN deputies legislative initiative in the same matter as national deputies. Decree 7 (health professions) is excluded. Decrees 1115, 1147 and 151 adjusted the national audit body and responsibilities. Electoral Decrees 132, 181 and 228 changed national electoral administration, party/candidacy and seat-apportionment rules. | CCP-CHRON/CONTENT; AL-CP; AL-CCR; FU-REFORMS |
| RC-SLV-29 | 2005 | non-event | Decree 777 created a national disaster/emergency system and allocated declaration and response authority. Electoral Decrees 632 and 843 changed national election administration, party/candidacy and competition rules. | AL-PC2005; FU-REFORMS |
| RC-SLV-30 | 2006 | non-event | Decree 1038 created the Tribunal de Ética Gubernamental with national prevention, investigation and sanction authority. Decree 45 is excluded as routine constitutional-procedure reform; Decrees 937 and 940 are excluded as transitional candidate administration. | AL-LEG; TEG-HIST; AL-LPC; FU-REFORMS |
| RC-SLV-31 | 2007 | non-event | Decree 502 altered national party-registration/retention thresholds, electoral bodies and ballot/counting rules. | FU-REFORMS; PDBA-EL1992 |
| RC-SLV-32 | 2009 | amendment, 4133 | Decree 36 required a two-thirds Assembly vote to approve or reform the special law restricting constitutional guarantees during emergencies. Decrees 33–35 concern labour contracts, strikes and education and are excluded. | CCP-CHRON/CONTENT; AL-CP |
| RC-SLV-33 | 2011 | non-event | Decree 873 replaced the governmental-ethics law, making the Tribunal autonomous and assigning national prevention and sanction authority. Decree 758 is excluded as technical voter-residence administration. | AL-LEG; TEG-HIST; FU-REFORMS |
| RC-SLV-34 | 2013 | non-event | Decree 307 created a general national party law: registration, organization, internal democracy, financing and sanctions. Decree 273, as amended by Decree 355, created overseas presidential voting from 2014. Decree 413 replaced the Electoral Code, including national candidacy, representation and electoral administration. | AL-LPP; IIDH-VOTE; AL-EL2013 |
| RC-SLV-35 | 2014 | amendment excluded; separate statutes accepted | Decree 707 recognizes indigenous peoples and is a general rights/cultural-policy amendment, excluded. Party Decrees 811 and 843 changed financing and internal-democracy rules. Decree 884 implemented national cross voting; Decree 885 and Decree 914 changed national ballot and candidate-registration rules. | CCP-CHRON/CONTENT; AL-CP; AL-LPP; CSJ-CROSS48; AL-CROSS884; AL-EL2013 |
| RC-SLV-36 | 2015 | non-event | Decree 928 replaced party internal-election and national candidacy rules; Decree 159 added party prohibitions and selection rules. Decree 225 created a national probity/asset-declaration and investigation framework. Later invalidation is not used to erase formal enactment. | AL-LPP; AL-PROB; TSE-HIST |
| RC-SLV-37 | 2016 | non-event | Decree 291 codified open/preference and cross voting for national legislative/PARLACEN elections. Decree 548 created the collegial Organismo de Dirección of the Corte, assigned judgments and responsibility, expanded access and required public audit reports. Other electoral-board and party amendments are included only where they change national selection or competition. | AL-EL2013; AL-CCR548; AL-LPP |
| RC-SLV-38 | 2017 | non-event | Decree 737 prohibited voluntary defection by national deputies and municipal officials, with fines and subsequent candidacy ineligibility. Decrees 609 and 621 revised national electoral-review and nullity rules; other technical appointment/packaging changes are excluded. | AL-EL2013 |
| RC-SLV-39 | 2019 | non-event | Decree 295 revised national independent-candidacy lists and allocation rules; later constitutional invalidation prevents operative structural use but not the formal promulgation code. Decree 450 changed candidate deadlines and Decree 475 ballot presentation and is treated as technical. | AL-EL2013 |

## 5. Complete CCP disposition (17/17)

| CCP year/type/event ID | Disposition and actual-content reason |
|---|---|
| 1945 reinstated, 368 | **Accepted.** Restoration changed the national constitutional order and presidential tenure. RC-SLV-01. |
| 1948 amendment, 3580 | **Accepted.** Constituent-election call plus the later abrogation/interim Council qualifies. RC-SLV-02. |
| 1950 new, 369 | **Accepted.** Replacement national constitution, direct suffrage, CCE and executive tenure. RC-SLV-03. |
| 1961 suspension, 2235 | **Accepted.** Constitutional suspension/concentration and a separate national electoral statute. RC-SLV-07. |
| 1962 reinstated, 370 | **Accepted.** New national constitutional text and rules. RC-SLV-08. |
| 1982 amendment, 3581 | **Accepted.** Interim adoption with exceptions and transfer of ordinary legislative authority. RC-SLV-13. |
| 1983 new, 371 | **Accepted.** Replacement national constitution. RC-SLV-14. |
| 1991 amendment, 1403 | **Accepted.** TSE, judicial governance, PDDH and national checks. RC-SLV-18. |
| 1992 amendment, 1404 | **Accepted.** Peace-settlement authority, PDDH and CNJ. RC-SLV-19. |
| 1993 amendment, 3582 | **Excluded as CCP event; positive through separate statute.** Decree 583 is a technical erratum. Decree 417 independently qualifies: RC-SLV-20. |
| 1994 amendment, 1405 | **Accepted in part.** Corte de Cuentas and Assembly concession checks qualify; economic-service-company content excluded. RC-SLV-21. |
| 1996 amendment, 372 | **Accepted in part.** CNJ appointment/removal and prosecutorial-investigation authority qualify; other rights/labour/routine administration excluded. RC-SLV-23. |
| 1999 amendment, 3583 | **Excluded as CCP event; positive through separate statutes.** Decree 541 is rights-only; party-registration and competition reforms independently qualify: RC-SLV-25. |
| 2000 amendment, 2236 | **Accepted in part.** Legislative veto/publication, treaty-consent and audit rules qualify; nuclear-waste policy excluded. RC-SLV-26. |
| 2003 amendment, 373 | **Accepted in part.** PARLACEN legislative initiative qualifies; health-professional administration excluded. Audit and electoral statutes also qualify: RC-SLV-28. |
| 2009 amendment, 4133 | **Accepted in part.** Supermajority for the special emergency-restriction law qualifies; labour and education excluded. RC-SLV-32. |
| 2014 amendment, 4295 | **Excluded as CCP event; positive through separate statutes.** Indigenous recognition is a general right. Electoral and party statutes independently qualify: RC-SLV-35. |

## 6. Additional non-CCP candidates and rejected formal acts

Accepted non-CCP years are fully recorded in the ledger: **1952, 1959, 1960, 1963, 1977, 1979, 1981, 1984, 1985, 1988, 1995, 1997, 2002, 2005, 2006, 2007, 2011, 2013, 2015, 2016, 2017 and 2019**. Separate qualifying statutes in CCP-event years are identified in the ledger.

The remaining material candidates were screened and rejected as follows:

- **Case-specific emergency implementation:** Decree 119 (1946) declared a state of siege and was lifted in 1948; Decree 43 (1980) declared an emergency under existing authority. Decree 114 (1980) concerned expropriation/economic transformation. They are not a new general political rule. Decree 407 (1977) is different because it created a general public-order, party and special-jurisdiction framework. Decree 777 (2005) is included for the same reason.
- **Routine procedure and administration:** Decree 49 (1960 constitutional-process subject-matter restriction), Decree 378 (1977 duplicate filing), Decree 45 (2006 final-appeal procedure), Decree 182 (1997 filing/admission), Decree 758 (2011 voter-residence administration), Decree 501 (1998 electoral-personnel administration), Decrees 937/940 (2006 transitional candidate administration), Decree 943 (2018 temporary-board appointments), and Decrees 450/475 (2019 deadlines and ballot presentation) are excluded. The original 1960 generalized review and substantive 1985/1988 jurisdiction changes are included instead.
- **Rights, amnesty and policy:** Decree 147 (1992 national reconciliation/amnesty) lacks a direct national access/authority rule; Decree 541 (1999 life) and Decree 707 (2014 indigenous recognition) are rights-only; Decree 860 (1994 services), Decree 7 (2003 health professions), Decrees 33–35 (2009 labour/education) and Decree 871 (2000 nuclear waste) are policy. Decree 573 (1993 special criminal process) is excluded as ordinary criminal jurisdiction, while Decree 417 independently qualifies.
- **Technical/transitional electoral implementation:** Decrees 949–950 (1997), Decree 501 (1998), Decrees 937/940 (2006), and the 2008 and 2010 DUI/registry adjustments are technical or transitional rather than new general selection rules. Decree 295 (2019) is formally accepted because it directly changed national independent-candidacy rules; its later invalidation matters only structurally.
- **Local scope and individual acts:** municipal codes and local-only boundary, candidacy and governmental changes are excluded. TSE/CSJ/Corte/CNJ appointments, individual resignations, exonerations and successions are not general rules. The 2004 controversy over the party-linked TSE seat is an individual appointment issue and supplies no RegimeChange.
- **Failed proposals and court operation:** unenacted party and constitutional reform proposals are excluded. The 2010 and 2011 judgments enabling non-party candidates/open lists, the 2014 cross-vote judgment, and subsequent Supreme Court decisions are not new RegimeChange by themselves; they are considered only as legal/institutional anchors and operative evidence for StructuralChange.
- **Probity continuation:** Decree 2833 (1959) implemented the existing constitutional illicit-enrichment rule and supplies no separate new allocation in a year already positive. Decree 225 (2015) is included because it replaced the national framework with a broader declaration, investigation and review mechanism; its later constitutional invalidation prevents reliance on sustained operation.
- **Party finance as structural (c):** Decree 417 and Article 210 established vote-based deuda política for contenders, an electoral campaign/election-cost mechanism. Later tax and financing amendments did not establish rule-based financing of permanent ordinary party activities. Therefore these acts qualify formally where they create general party-finance rules but do not establish durable permanent-party integration under dimension (c).

## 7. Accepted structural episodes

### PS-SLV-01 — principal year **1950**

**Process interval:** 13 December 1948–14 September 1950. **Effective pair:** (a) 1948 and (b) 1950; difference **2 years**. New (a) and (d) also occur in 1950.

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (a) Concentration/separation | Decrees 5–6, 20–21 Dec 1948: Council exercises executive authority and command during the pre-constitutional period. | The Council actually governed and organized the Constituent Assembly. **Negative concentration.** A distinct additional 1950 change is the CCE's supreme national electoral authority allocated through all three branches, replacing executive-only electoral administration. |
| (b) Independence of representation | The 1950 Constitution's direct, equal and secret national vote and popular election of president, vice-president, constituent/legislative deputies, implemented in the 1950 constituent and subsequent national electoral process. | Direct national representation was restored after the Council. TSE records constituent preparations, universal suffrage and the 1952 legislative election with female participation. This is restoration of the representative relationship, not a seat-share inference. **Positive representation.** |
| (d) Control of rulers (additional) | Articles 5 and 62: indispensable presidential alternation, six-year term and no continuation by the person who exercised the presidency. | Self-executing restriction immediately changed presidential continuity capacity. **Positive control.** |

**Direction:** mixed (interim concentration followed by restored representation, electoral separation and continuity control). **Confidence:** high. **Alternative endpoint:** none required; all effective changes fall in 1950.

### PS-SLV-02 — principal year **1961**

**Process interval:** 26 October 1960–8 January 1962. **Effective pair:** (a) 1960 and (b) 1961; difference **1 year**. The 1961 Directorate and the 1962 term restriction are additional, not needed for the threshold.

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (a) Concentration/separation and checking | Junta Decree 1 (1960), Directorate Decree 1 (1961): combined legislative/executive authority and displacement of national institutions. Decree 2996 separately created generalized constitutional review in 1960. | Both juntas issued decree-laws and governed. The constitutional action also began operating as a new check before the elected order returned. **Negative concentration, with a positive checking counterchange.** |
| (b) Independence of representation | Decree 292: direct national constituent election and party competition under the restored representative order. | The 15 December 1961 Constituent Assembly election actually occurred and its elected deputies installed the new order. This is implementation of restored direct representation after junta displacement. **Positive representation.** |
| (d) Control of rulers (additional) | 1962 Constitution: four-year presidency with delayed eligibility and no continuation. | Self-executing rule restored electoral control over presidential continuity in 1962. **Positive control.** |

**Direction:** mixed. **Confidence:** high. **Alternative endpoint:** 1962 if review insists on the Constitution's term restriction rather than the documented 1961 restoration of elected representation. That alternative is retained for robustness but does not change the first valid 1961 (a)+(b) pair.

### PS-SLV-03 — principal year **1977**

**Process interval:** 24 November 1977–November 1978. **Effective pair:** (a) 1977 and (b) 1977; difference **0 years**. Publication was 25 November and the act took effect eight days later; the November 1978 official report confirms operation.

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (a) Separation/concentration and checking | Decree 407: special national competence of the First and Second Criminal Chambers and the Criminal Chamber of the Supreme Court, summary proceedings, provisional detention and exclusion of jury review. | The Government's November 1978 response to the Inter-American Commission reported 166 accused persons placed before the competent First Criminal Chamber under the new procedure, 64 subject to provisional detention. This was an actual reallocation and exercise of national coercive/checking authority, not merely a general criminal-code restatement. **Negative concentration/checking.** |
| (b) Independence of representation | Article 1(14) of Decree 407 criminalized participating in or joining an organization advocating anarchic or anti-democratic doctrines, directly excluding opposition organizations from lawful political activity. | The same official record establishes that the Act was being applied, rather than remaining dormant. The exclusion operated alongside the special-jurisdiction cases documented above. The official record does not disaggregate those cases by paragraph, so the representation judgment is less precise than the jurisdictional one. **Negative representation.** |

**Direction:** negative on both dimensions. **Confidence:** medium. **Alternative endpoint:** 1978 if review requires the official operational report rather than the Act's self-executing entry into force; 1977 remains the supported principal year because the prohibition and new competence were immediately binding. The evidence limitation on paragraph-specific disaggregation is retained for user review rather than upgraded confidence.

### PS-SLV-04 — principal year **1982**

**Process interval:** 15 October 1979–20 December 1983. **Effective pair:** (a) 1982 and (b) 1982; difference **0 years**. The 1979 concentration cannot itself pair with 1982 because `1982-1979=3`; the operative 1982 separation change supplies (a).

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (a) Separation/checking | Constituent Decree 3, 26 Apr 1982: elected Constituent Assembly assumes ordinary legislative authority, selects provisional national officers and repeals the Junta instruments. | The Assembly installed on 22–26 April and issued Decrees 3–6, exercising its new authority and selecting the provisional president and three vice presidents. **Positive separation.** |
| (b) Independence of representation | Decree 914's Transitional Electoral Law and Constituent Decree 1: direct national election of Constituent Assembly deputies. | CCE declared deputies elected on 3 April, ratified on 14 April, and the Assembly installed. This restored direct national representation following displacement under the Junta. **Positive representation.** |
| (d) Control of rulers (additional) | The adopted 1962 Constitution's delayed presidential eligibility rule. | It restored a legal continuity constraint during the interim order. **Positive control.** |

**Direction:** positive restoration. **Confidence:** high. **Alternative endpoint:** 1983 is retained only as a robustness reading emphasizing the replacement Constitution and its five-year no-immediate-re-election rule; it is not a separate episode or a later pair built from persistence.

### PS-SLV-05 — principal year **1992**

**Process interval:** 20 November 1991–31 July 1994. **Effective pair:** (a) February 1992 and (b) 14 December 1992; difference **0 years**.

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (a) Separation/checking | Decree 64: TSE replaces the CCE as supreme electoral authority; Decree 417 supplies composition, organization and jurisdictional/administrative operation. | The first transitional TSE took office in February 1992 with a president from a CSJ-proposed list and party-linked magistrates, then administered the peace-period process through July 1994. Appointment and authority actually moved outside the old executive-inclusive CCE model. **Positive electoral checking.** The CNJ reforms independently strengthen (a), not another dimension. |
| (b) Independence of representation | Decree 417's national party-registration rules and the peace settlement's political reopening. | TSE registered FMLN as a national party on 14 December 1992, admitting the former armed opposition to lawful competition; it participated in the 1994 elections. Registration and competition are used rather than its vote/seat result. **Positive representation.** |

**Direction:** positive. **Confidence:** high. **Alternative endpoint:** 1994 is corroboration through elections, not the principal year; earlier operation of both dimensions makes 1992 the threshold.

### PS-SLV-06 — principal year **2000**

**Process interval:** 25 September 1995–2000 (2002 reporting confirms operation). **Effective pair:** (a) 2000 and (b) 2000; difference **0 years**.

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (a) Separation/checking | Decree 84, published 3 Oct 2000 and effective eight days later: strengthened Corte responsibility declarations, information access and administrative/patrimonial control. Decrees 872–875 separately changed legislative veto/publication and treaty consent. | The Corte's 2000 and 2002 work cycles document actual performance of the expanded national audit function. The formal changes are not inferred from budget size. **Positive checking.** |
| (b) Independence of representation | Decree 898 (1996), Decree 636 (1999) and related party amendments: higher affiliation and vote thresholds for party registration, coalition formation and retention/cancellation. | FUNDAUNGO's decree-by-decree institutional review records their actual operation in the 2000 elections: fewer parties competed than in 1999, and the barriers protected existing larger parties while excluding/eliminating others. The relevant fact is exclusion from national competition, not the resulting seat shares. **Negative representation.** |

**Direction:** mixed (stronger audit/checking and higher barriers to party competition). **Confidence:** medium. **Alternative endpoint:** 2004 if review requires the documented TSE cancellation proceedings rather than the 2000 reduction in party competition. That interpretation is retained as an alternative, not an additional episode; PCN/PDC's non-cancellation and CDU's cancellation do not create rolling transformations. No separate 1995–1997 episode is coded because the audit reform and party barriers did not yet have the documented 2000 operative pairing.

### PS-SLV-07 — principal year **2012**

**Process interval:** 27 April 2006–2012 (replacement law effective 1 January 2012 and that year's electoral administration). **Effective pair:** (a) 2012 and (b) 2012; difference **0 years**.

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (a) Separation/checking | Decree 873, effective 1 Jan 2012: autonomous Tribunal de Ética with national prevention, investigation and sanction powers. | The Tribunal exercised its authority in 2012, including Resolution 110-A-12. This is an autonomous checking institution actually operating, not a general statement of ethics. **Positive checking.** |
| (b) Independence of representation | Inconstitucionalidad 61-2009 admitted non-party candidates; Inconstitucionalidad 57-2011 required open/preference lists. TSE administered these rules in the 2012 legislative elections. | TSE registered non-party candidates and used open-list ballots in 2012. The change altered candidates' dependence on party leadership and access to representative mandates, not seat arithmetic. **Positive representation.** |

**Direction:** positive. **Confidence:** medium-high. **Alternative endpoint:** 2013 is a defensible robustness year if a full post-judgment administrative cycle is demanded, but the documented 2012 Tribunal action and electoral implementation establish 2012 as the principal year. The 2006 Tribunal's creation is baseline to the replacement, while the new autonomous 2012 authority supplies the new (a) change.

### PS-SLV-08 — principal year **2016**

**Process interval:** 5 November 2014–2017 (2016 statutory effective date and first full reporting cycle). **Effective pair:** (b) 2015 and (a) 2016; difference **1 year**.

| Dimension | Legal/institutional anchor and effective date | Operative evidence and direction |
|---|---|---|
| (b) Independence of representation | Inconstitucionalidad 48-2014 invalidated the cross-vote ban; Decree 884 authorized its implementation, with Decree 291 later codifying preference and cross voting. | TSE implemented cross voting in the March 2015 legislative election, allowing votes for candidates of different parties and non-party candidates. This changed representatives' dependence on party leadership and candidate choice. **Positive representation.** |
| (a) Separation/checking | Decree 548, published 14 Dec 2016 and effective eight days later: collegial Organismo de Dirección, majority decision rules, judgments of accounts, responsibility, unrestricted information access and public audit reports. | The collegial body began operating and presented the 2017 Informe de Labores to the Assembly. This changed actual national audit decision-making and accountability. **Positive checking.** |

**Direction:** positive. **Confidence:** medium-high. **Alternative endpoint:** 2017 if review requires the completed first reporting cycle rather than statutory commencement and initial operation; the effective pair remains within two years. The 2015 Probidad Act is not used as a second anchor because its constitutional fate is contested; the audit anchor is independently sufficient.

## 8. Rejected structural windows

- **1945–1948:** the 1945 restoration and delayed re-eligibility supply (a) and (d), but no demonstrated new independent representation or party–state change. Decree 253 called an assembly that did not operate before the 1948 coup; it cannot supply (b). The 1948 Council's concentration pairs validly with 1950, not a second 1948 transformation.
- **1952–1959:** replacement electoral statutes and the 1959 illicit-enrichment framework do not establish a second different effective dimension beyond those already used in PS-SLV-01. Electoral administration alone is not (b), and no durable permanent-party integration or new ruler-control change is established.
- **1960–1962 beyond PS-SLV-02:** generalized review is (a), while the 1963 proportional-representation change affects seat allocation and does not independently establish (b). PR's effect on opposition seat shares is corroboration, not a new representative relationship. The 1962 term restriction is additional to PS-SLV-02, not a separate event.
- **1978–1979:** PS-SLV-03 is accepted on Decree 407 and its documented application. The 1979 Junta supplies (a); its displacement of representative institutions cannot be relabelled as a second new (b) merely by repetition. The valid 1982 pair is used instead, and 1979→1982 is three years in any event.
- **1980–1988:** the 1982 episode covers the operative transition. The 1983 Constitution, 1984 electoral law, 1984 Constitutional Chamber and the 1985/1988 constitutional-procedure reforms are checking changes within (a), without a different new dimension. Their operation is not used to manufacture successive episodes, and the 1984 electoral law's invalidation precludes structural reliance.
- **1991–1994 beyond PS-SLV-05:** CNJ, PDDH and peace-settlement checking remain (a). The 1993 deuda política is election-cost/contender finance, not durable permanent ordinary-party integration under (c). The 1994 first post-settlement elections corroborate operation and do not move the threshold.
- **1995–1999:** the 1995 audit system and 1996 CNJ/appointment reforms are (a). Raised party thresholds are serious (b) candidates, but the documented first clear operative reduction in national party competition occurred in 2000; therefore the principal year is PS-SLV-06, not 1997 or 1999. The 1997 constitutional-procedure amendment is routine and supplies nothing further.
- **2000–2004 beyond PS-SLV-06:** subsequent audit and electoral reforms are (a), while continued application of party thresholds is persistence of (b). The 2004 cancellation proceedings supply only an alternative operative reading of PS-SLV-06. PARLACEN legislative initiative and seat apportionment do not establish another dimension.
- **2005–2009:** civil-emergency and governmental-ethics reforms are (a). Electoral and party-law changes do not establish durable permanent-party public integration (c), and seat arithmetic or routine elections cannot supply (b). The 2009 special-emergency-law supermajority remains (a), with no second different dimension.
- **2009–2011:** the 2009 emergency amendment cannot pair with the 2012 non-party/open-list representation change because `2012-2009=3`. The 2010 judgment itself does not move implementation back before the 2012 electoral administration.
- **2013–2014:** the 2013 party law and Electoral Code regulate continuing parties but do not prove durable public support for permanent ordinary party activity. Overseas presidential voting expands access rather than automatically changing independence of representation. The 2014 indigenous amendment supplies no dimension. The cross-vote transformation is used once, in PS-SLV-08.
- **2015–2019 beyond PS-SLV-08:** the 2015 Probidad framework is constitutionally contested and later invalidated, so it is not used as an independent operative anchor. The 2017 anti-defection rule concerns party dependence but was subsequently declared ineffective by the Constitutional Chamber, and the reviewed record does not establish a completed different-dimension episode. The 2019 independent-candidate reform was declared unconstitutional in 2021 and lacks the required operative proof. The 2018 temporary-board changes are technical. No new persistence-based episode is created.

## 9. Annual-file construction and interpretation

The SLV rows in `data_clean/regime_structural.csv` contain exactly the six fields `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`, with `SLV` throughout and years ordered 1945–2019. Flags are binary. Formal positive years receive sequential annual `RC-SLV-NN`; zero formal rows have blank `regime_event_id`. Structural IDs appear only in principal threshold years; every other row has blank `structural_episode_id`. Multiple qualifying acts in one year collapse into one annual formal ID. Persistence and repeated institutional operation do not create additional annual ones.

The structural principal years and IDs are **1950 (`PS-SLV-01`), 1961 (`PS-SLV-02`), 1977 (`PS-SLV-03`), 1982 (`PS-SLV-04`), 1992 (`PS-SLV-05`), 2000 (`PS-SLV-06`), 2012 (`PS-SLV-07`) and 2016 (`PS-SLV-08`)**. Formal dating follows promulgation/formal entry into force; structural dating follows actual operation and is kept separate. In particular, the 2012 structural one occurs in a formal-zero year because the ethics replacement took effect in 2012 while the relevant party/representation judgments were not new formal statutes.

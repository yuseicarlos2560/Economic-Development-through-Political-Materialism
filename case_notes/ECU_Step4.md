# Ecuador Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. Ecuador (ECU) is one continuous panel country
through the 1945 revolution, successive republican constitutions, military and
interim orders, the 1978–1979 democratic transition, and the 1998 and 2008
Constitutions. A coup, suspension, interim legal order, codification or new
constitution changes the legal baseline within that same country; it does not
create a new panel country. No economic outcome, V-Dem, Polity or CHISOLS
classification was used. Election results and alternation are used only to show
that changed rules operated, never to decide either variable by themselves.

## Result

- `RegimeChange = 1` in **37 country-years**: 1945–1947, 1963, 1966–1968,
  1970, 1972, 1974, 1976–1979, 1983, 1986, 1987, 1990, 1992, 1995–1998,
  2000, 2002–2005, 2007–2012, 2015, 2017 and 2018. The ranges include only
  those expressly listed years; 1980, 1984, 1988, 1993 and 1999 are zero.
- `StructuralChange = 1` in **nine principal years**: **1947, 1963, 1968,
  1979, 1984, 1996, 1998, 2009 and 2018**.
- CCP covers all 75 years and supplies 29 content-event rows. Eighteen CCP
  event years are accepted for their own qualifying content; 1947 and 2002 are
  positive through separate statutes; nine CCP rows are excluded. Seventeen
  additional non-event years qualify through separate official instruments.
- Formal years follow promulgation or prescribed formal entry into force.
  Structural years use effective operation. Thus 1984 is structural although
  the 1984 codification is not a new formal event, and 1995 is formal although
  the independent-candidacy and Constitutional Tribunal dimensions become
  operative in 1996.

## Named source register

S1 and S2 were used only through the supplied country extracts, which contain
all 75 chronology rows with `ccp_coverage=True` and all 29 content rows. The
register below cites the original raw files, not those temporary extracts.

- **S1 — CCP Chronology v6, Ecuador rows:** local
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
  COW code 130, 75 covered years and event IDs reproduced below.
- **S2 — CCP Content v3, Ecuador rows:** local
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; [CCP
  downloads](https://comparativeconstitutionsproject.org/download-data/).
  The 1945, 1970, 1972, 1974, 1976 and 1997 rows lack coded content, and the
  2015 and 2018 rows are imputed from 2011; the legal instruments therefore
  decide content rather than the repeated CCP snapshot.
- **S3 — Early constitutional texts:** [Asamblea Nacional, 1945 transcribed
  Constitution](https://www.asambleanacional.gob.ec/documentos/biblioteca/constituciones-del-ecuador/Constitucion-1945/1945-Documento-transcrito.pdf);
  [1946 Constitution](https://constitutionnet.org/sites/default/files/1946.pdf);
  [Asamblea Nacional, 1967 transcribed Constitution](https://www.asambleanacional.gob.ec/documentos/biblioteca/constituciones-del-ecuador/Constitucion-1967/1967-Documento-transcrito.pdf);
  [1967 text](https://constitutionnet.org/sites/default/files/1967.pdf).
- **S4 — Later constitutional texts and reform instruments:** [1978
  Constitution](https://www.partylaw.org/download/Constitution%20(1978).pdf);
  [1984 codification](https://constitutionnet.org/sites/default/files/1978-codificada-en-1984.pdf);
  [1993 codification](https://constitutionnet.org/sites/default/files/1978-codificada-en-1993.pdf);
  [1997 codification and reforms](https://constitutionnet.org/sites/default/files/1978-codificada-en-1997.pdf);
  [1996 Constitution](https://pdba.georgetown.edu/Constitutions/Ecuador/ecuador96.html);
  [1998 Constitution, OAS](https://www.oas.org/juridico/spanish/mesicic2_ecu_anexo15.pdf);
  [2008 Constitution, Asamblea Nacional](https://www.asambleanacional.gob.ec/sites/default/files/private/asambleanacional/filesasambleanacionalnameuid-29/constitucion-republica-inc-sent-cc.pdf).
- **S5 — Electoral institutional history:** [CNE, *Historia de la Función
  Electoral*](https://www.cne.gob.ec/historia-de-la-funcion-electoral/), including
  the 18 August 1945 Electoral Law, the Tribunal's 11 March 1947 start-up, and
  the CNE/TCE division in 2008; [Grijalva, *Constitucionalismo en Ecuador*,
  Corte Constitucional](https://agustingrijalva.com/wp-content/uploads/2016/06/constitucionalismo_en_ecuador.pdf),
  electoral representation and constitutional-adjudication history; [CNE,
  1968 electoral strengthening](https://www.cne.gob.ec/wp-content/uploads/2015/03/9.2-Planificacion.pdf).
- **S6 — 1963–1968 legal orders and constitutional adjudication:** [UNESCO,
  history of higher-education legislation, including the 11 July 1963 break](https://unesdoc.unesco.org/ark:/48223/pf0000140470);
  [UASB, *La Junta Militar y sus repercusiones*](https://libros.uasb.edu.ec/index.php/publicaciones/es/catalog/download/67/445/1029?inline=1);
  [Corte Constitucional, *Casos emblemáticos*, including the 15 June 1968
  Organic Law of the Tribunal of Constitutional Guarantees and the succession
  of constitutional-review institutions](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/e2NhcnBldGE6ICJub3RhaXAyMDIzIiwgdXVpZDoiZDEzYjM2MmEtYjVmYy00OTA0LWE0MGYtZTMwNzM2NjhjNzc3LnBkZiJ9).
- **S7 — 1977–1979 transition instruments and operation:** [Freidenberg and
  Pachano, *El sistema político ecuatoriano*, including Decree 1180/1977 and
  the 1978–1979 instruments](http://www.simonpachano.com/uploads/2/1/4/3/21439124/freidenberg-pachano_el_sistema_politico.pdf);
  [Ortiz, *Ingeniería electoral en Ecuador 1978–2020*, including Decrees
  2261–2262, electoral design and operation](https://institutodemocracia.gob.ec/wp-content/uploads/2020/05/richard_ortiz.pdf);
  [1979 National Security Law, primary text](https://elischolar.library.yale.edu/cgi/viewcontent.cgi?article=5381&context=ypfs-documents2);
  [1978 Party Law, primary-text reproduction](https://www.partylaw.org/download/Ecuador%202423%20-%201978%20-%20Reform%202262.pdf).
- **S8 — Party-finance creation, repeal and replacement:** [Pachano,
  *Financiamiento de los partidos políticos en Ecuador*, UNAM/IDEA](https://archivos.juridicas.unam.mx/www/bjv/libros/7/3014/12.pdf),
  especially the 1978 annual Permanent Party Fund, its 1983 elimination and the
  2009 replacement; [Ardaya and Verdesoto, *Financiación de los partidos
  políticos y las campañas electorales en el Ecuador*](https://pdba.georgetown.edu/Parties/Ecuador/Leyes/financiacion.html),
  documenting operation and 21 beneficiary parties.
- **S9 — 1983–1990 constitutional and electoral instruments:** [1983 reform
  and codified 1984 text](https://constitutionnet.org/sites/default/files/1978-codificada-en-1984.pdf);
  [FES, *El Congreso Nacional del Ecuador 1986/88*, including effective dates
  and the 1986 midterm election](https://ecuador.fes.de/fileadmin/user_upload/pdf/531%20CON86881986_0087.pdf);
  [1986 Law 021 record](https://archivo.asambleanacional.gob.ec/index.php/informationobject/browse?media=print&names=67370&onlyMedia=1&page=4&sort=referenceCode&sortDir=desc&topLod=0&view=table);
  [1987 Electoral Law codification](https://pdba.georgetown.edu/Parties/Ecuador/Leyes/codigoelectoral.pdf);
  [1990 Regulation 1257-A and Law 58](https://pdba.georgetown.edu/Electoral/Ecuador/ley1257-A.html).
- **S10 — 1992–1996 judicial and representation reforms:** [1992 Law 20
  analysis and official citation, Registro Oficial 93-S, 23 December 1992](https://repositorio.uasb.edu.ec/bitstreams/0252a879-b324-452b-b7af-0e54722e0f13/download);
  [Corte Constitucional, 21 September 1993 final decision by the former
  Constitutional Chamber](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/e2NhcnBldGE6J3RyYW1pdGUnLCB1dWlkOic0YWVmYTQ5ZS1jZDE0LTRjM2MtOTAxYi1jMDk0ZWM4MGQyNGEuUERGJ30=);
  [TSE adviser, independent candidacy and the 24 January 1995 reform](https://derechoecuador.com/requisitos-para-la-participacioacuten-de-independientes-en-procesos-electorales/);
  [1996 Constitution](https://pdba.georgetown.edu/Constitutions/Ecuador/ecuador96.html);
  [TSE report noting independent organizations' first participation in 1996](https://repositories.lib.utexas.edu/server/api/core/bitstreams/e1489d3e-4cd2-403f-bb62-962895ad40f9/content).
- **S11 — 1997–1998 adjudication and representation:** [1997 constitutional
  reforms](https://constitutionnet.org/sites/default/files/1978-codificada-en-1997.pdf);
  [1997 Constitutional Control Law, Registro Oficial 99, 2 July 1997](https://www.oas.org/juridico/PDFs/mesicic4_ecu_org2.pdf);
  [1998 Constitution](https://www.oas.org/juridico/spanish/mesicic2_ecu_anexo15.pdf);
  [OAS, 1998 election observation and open-list implementation](https://www.oas.org/sap/publications/1998/moe/ecuador/pbl_17_1998_spa.pdf).
- **S12 — 2000 electoral and party statutes:** [TCE, 2000 Organic Electoral
  Law, Registro Oficial 117, 11 July](https://apps.tce.gob.ec/jml/bajar/transparencia/LEY-DE-ELECCIONES.pdf);
  [2000 Party Law codification, Registro Oficial 196, 1 November](https://pdba.georgetown.edu/Parties/Ecuador/Leyes/LeyPartidos.pdf);
  [2000 electoral-spending and party-finance register](https://pdba.georgetown.edu/Parties/Ecuador/Leyes/resumen.pdf).
- **S13 — 2002–2003 national checking and scope decisions:** [Contraloría,
  Organic Law, Registro Oficial 595-S, 12 June 2002](https://www.contraloria.gob.ec/WFDescarga.aspx?id=2847&tipo=tradoc);
  [Corte Constitucional, 2002 Organic Comptroller Law](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/e2NhcnBldGE6ICJub3RhaXAyMDIzIiwgdXVpZDoiZjMxMGNhYzctZjNmZS00OWI5LWIyNTgtODc2YmVhNmU5YTk3LnBkZiJ9);
  [Law 2002-68, provincial councils](https://lexiaec.com/normativa/norma/ley-2002-68-reforma-articulo-233-constitucion-1998/articulo/1);
  [Corte Constitucional, 2003 codified Constitutional Control Law](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/e2NhcnBldGE6J2FsZnJlc2NvJywgdXVpZDonMjRjNTljNDUtZGU3ZS00Zjg5LWIyNDgtYjZmYjI0MjkwMzc1LnBkZid9).
- **S14 — 2004–2005 judicial displacement and restoration:** [IACHR,
  *Quintana Coello y otros Vs. Ecuador*, 2004 Supreme Court replacement and
  2005 nullification](https://www.corteidh.or.cr/docs/casos/articulos/seriec_266_esp.pdf);
  [Asamblea, Resolution 26-021/2005](https://archivo.asambleanacional.gob.ec/uploads/r/repositorio-digital/9/5/7/957a32df823faa1a0c8506deedcf6293bd76a25a8a3baa2c8b2c0c2137b03521/26-021-R.pdf);
  [IACHR, Constitutional Tribunal petition 161-05](https://cidh.oas.org/annualrep/2007sp/Ecuador161.05.sp.htm).
- **S15 — 2007–2009 constituent and institutional orders:** [2007 constituent
  legal framework and Decree 02](https://www.oas.org/es/sap/deco/moe/ecuador2007/docs/marco%20legal/Ecuador-Decreto%20Ejecutivo%2002.pdf);
  [2008 Constitution](https://www.asambleanacional.gob.ec/sites/default/files/private/asambleanacional/filesasambleanacionalnameuid-29/constitucion-republica-inc-sent-cc.pdf);
  [Registro Oficial 446, transitional Constitutional Court](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiYjI5MDRiYTMtMjc1My00OWE0LWFhMWQtODg0ZmZhNTQ3MDM5LnBkZiJ9);
  [OAS/CIM, transitional Court installed November 2008](http://www.oas.org/es/cim/docs/apuestaporlaparidad-final-web.pdf).
- **S16 — 2009–2010 electoral, constitutional and participation statutes:**
  [CNE, 2009 Code of Democracy](https://www.cne.gob.ec/wp-content/uploads/2016/02/Codigo_de_la_Democracia.pdf);
  [Asamblea, 2009 Organic Law of Jurisdictional Guarantees and Constitutional
  Control, RO 52-S, 22 October](https://www.asambleanacional.gob.ec/es/contenido/ley-organica-de-garantias-jurisdiccionales-y-control);
  [2009 Organic CPCCS Law, RO 22-S, 9 September](https://derechoecuador.com/registro-oficial-no-22-miercoles-9-de-septiembre-de-2009-suplemento/);
  [WIPO, 2009 Organic Code of the Judicial Function](https://www.wipo.int/wipolex/en/legislation/details/18930);
  [OAS, 2010 Organic Citizen Participation Law, RO 175-S, 20 April](https://www.oas.org/juridico/pdfs/mesicic4_ecu_org6.pdf);
  [CNE, Permanent Party Fund allocations approved for 2010 and 2011](https://www.cne.gob.ec/asignacion-de-fondo-partidario-permanente-a-organizaciones-politicas/).
- **S17 — 2011–2012 judicial and electoral reforms:** [2011 referendum and
  judicial transition provisions, consolidated Constitution](https://www.lexis.com.ec/biblioteca/PUBLICO-CONSTITUCION_DE_LA_REPUBLICA_DEL_ECUADOR);
  [Consejo de la Judicatura, Resolution 010-2012, transition operation](https://fsweb.funcionjudicial.gob.ec/www/pdf/resoluciones/2012/010-2012.PDF);
  [TCE, 2012 Code of Democracy reform, RO 634-S, 6 February](https://www.tce.gob.ec/wp-content/uploads/2021/11/REFORMA-CODIGO-DEMOCRACIA-1.pdf).
- **S18 — 2015 amendments and deferred re-election rule:** [Cancillería,
  2015 amendments, RO 653-S, 21 December](https://www.cancilleria.gob.ec/wp-content/uploads/2020/07/enmiendas-a-la-constitucion-de-la-republica-del-ecuador.pdf);
  [Asamblea, content and 24 May 2017 deferred operation](https://www.asambleanacional.gob.ec/es/noticia/40572-pleno-aprobo-enmienda-constitucional-se-remitira-al);
  [CNE/Corte, re-election amendment text](https://www.cne.gob.ec/wp-content/uploads/2016/06/Dictamen_de_la_Corte_Constitucional.compressed.pdf).
- **S19 — 2017 electoral reform:** [Lexis, 2017 Code of Democracy reform, RO
  75-S, 8 September](https://www.lexis.com.ec/noticias/registro-oficial-del-dia-ley-reformatoria-al-codigo-de-la-democracia).
- **S20 — 2018 amendments and transitional operation:** [CNE, 2018
  referendum and CPCCS transition resolution](https://www.cne.gob.ec/images/d/2018/CPCCS/RESOLUCI%C3%93N_PLE-CNE-11-4-7-2018.pdf);
  [CPCCS, transition and 17 July 2018 evaluation record](https://www.cpccs.gob.ec/wp-content/uploads/2018/03/e149.pdf);
  [Asamblea, transitional CPCCS functions resolution](https://www.asambleanacional.gob.ec/sites/default/files/resolucion_relacionada_a_las_funciones_y_gestion_del_consejo_de_participacion_ciudadana_y_control_social_transitorio_08-05-2018.pdf);
  [Corte Constitucional, 2018–2019 transition jurisdiction record](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/e2NhcnBldGE6J3RyYW1pdGUyMDIzJywgdXVpZDonN2NkMWJmODItNDExYi00ZjZjLWE5MGQtYzFhMWI3YTI4OTBiLnBkZid9).
- **S21 — 2019 screen:** [CNE, reform documentation showing the subsequent
  2020 electoral reform](https://www.cne.gob.ec/wp-content/uploads/2019/06/reforma.pdf);
  [Asamblea, later approval record](https://www.asambleanacional.gob.ec/es/noticia/107054-reformas-al-codigo-de-la-democracia-son-aprobadas-tras).

## 1. National scope, continuity and dating

The pre-1945 baseline is the republican constitutional order displaced by the
1944 revolution. The 1945 Constitution and Electoral Law established national
political and electoral institutions; the 1946 Constitution replaced that
baseline. The 1963 Junta displaced it, the 1966 interim order prepared a new
constituent process, and the 1967 Constitution succeeded it. Velasco Ibarra's
1970 suspension, the 1972 and 1974 military orders, and the 1976 transition
are changes within ECU. The 1978 Constitution, its substantive reforms and
codifications, and the 1998 and 2008 replacements are likewise events in one
national series.

A formal one requires a new general national rule governing access, parties or
party finance, selection/tenure, emergency/decree authority, or checks among
national institutions. Constitutional adjudication, electoral administration,
national audit and substantive parliamentary checking qualify. Local offices
and devolution alone, general rights and policy, ordinary administration,
technical electoral corrections, individual succession, routine court
organization, and failed proposals do not. Codifications that renumber or
consolidate without a new general rule do not qualify.

Formal and operative dates are kept apart. The 1983 reform is a formal event;
the related electoral-tenure dimension became effective in 1984. The 1984 and
1993 codifications are excluded as technical consolidations. The 1994
consultation required congressional action within 100 days, so the governing
formal act is the 24 January 1995 reform, not an unsupported free-standing 1994
entry. Deferred operation of the 2015 re-election amendment in 2017 does not
move its formal year from 2015.

## 2. Accepted formal-event ledger

“Non-event” in the CCP-status column means CCP records no constitutional event;
it does not mean that no qualifying national statute exists.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-ECU-01 | 1945 | New, evntid 347 | Constitution: national executive/legislative selection and authority, political parties, minority representation, Tribunal of Constitutional Guarantees and independent electoral institutions; 18 August Electoral Law also regulates national parties and creates independent electoral bodies | S1, S2, S3, S5 |
| RC-ECU-02 | 1946 | New, evntid 348 | Replacement Constitution: bicameral national Congress, presidency, national selection/tenure, party and electoral rules, judicial and emergency authority | S1, S2, S3, S5 |
| RC-ECU-03 | 1947 | Amendment, evntid 3569, accepted through separate statute | 1947 Electoral Law: national selection and compulsory voting, party/candidacy rules, electoral quotient, strengthened national electoral adjudication | S1, S2, S5, S7 |
| RC-ECU-04 | 1963 | Non-event | Junta order of 11 July: displacement of the 1946 constitutional order, Congress and ordinary national authority, accompanied by Communist Party exclusion | S1, S2, S6 |
| RC-ECU-05 | 1966 | Non-event | Interim High Government Council order restoring a constituent path and general national governing rules after the Junta | S1, S2, S3, S6 |
| RC-ECU-06 | 1967 | New, evntid 349 | 25 May Constitution: national presidency/Congress, parties, suffrage, electoral administration, emergency and constitutional adjudication | S1, S2, S3, S5 |
| RC-ECU-07 | 1968 | Non-event | Electoral Law: national party registration and selection, proportional allocation and strengthened Supreme Electoral Tribunal; 15 June Organic Law of the Tribunal of Constitutional Guarantees | S1, S2, S5, S6 |
| RC-ECU-08 | 1970 | Suspension, evntid 2222 | 22 June assumption of supreme command, dissolution of Congress and Supreme Court, and displacement of the 1967 constitutional allocation of national authority | S1, S2, S6 |
| RC-ECU-09 | 1972 | Reinstated, evntid 350 | February military order replacing the governing order and allocating national executive/legislative authority under the 1967 text as qualified by the Junta | S1, S2, S6 |
| RC-ECU-10 | 1974 | Suspension, evntid 2223 | Military order again suspending ordinary constitutional authority and replacing it with rule by decree | S1, S2, S6 |
| RC-ECU-11 | 1976 | Reinstated, evntid 351 | 11 January Consejo Supremo order and planned return to constitutionality, allocating national governing and constituent authority | S1, S2, S6 |
| RC-ECU-12 | 1977 | Non-event | Decree 1180/1977: national referendum law, constituent choice and referendum administration | S1, S2, S7 |
| RC-ECU-13 | 1978 | New, evntid 1398 | 15 January/27 March Constitution: restored national selection and authority, universal vote including illiterate citizens, party monopoly and checks; Decrees 2261–2262 also replace national electoral, party and permanent-finance rules | S1, S2, S4, S7, S8 |
| RC-ECU-14 | 1979 | Non-event | Organic Tribunal of Constitutional Guarantees operation under the new order; National Security Law regulating national emergency, zones and executive emergency authority | S1, S2, S6, S7 |
| RC-ECU-15 | 1983 | Amendment, evntid 2224 | 1 September reform, RO 569: four-year presidency and national deputies, two-year provincial deputies and midterm elections, decree/economic-emergency authority, and strengthened Tribunal of Constitutional Guarantees | S1, S2, S4, S8, S9 |
| RC-ECU-16 | 1986 | Non-event | Law 021: substantive national electoral and party rules and implementation of the new staggered national selection system | S1, S2, S9 |
| RC-ECU-17 | 1987 | Non-event | Codified Electoral Law 59, RO 604: national party/candidacy/selection rules and national electoral administration/adjudication | S1, S2, S9 |
| RC-ECU-18 | 1990 | Non-event | Law 58 and Regulation 1257-A: substantive national candidacy, counting, selection and electoral-administration rules | S1, S2, S9 |
| RC-ECU-19 | 1992 | Amendment, evntid 3576 | Law 20, RO 93-S: final constitutional adjudication by a Constitutional Chamber of the Supreme Court rather than Congress, plus judicial organization | S1, S2, S10 |
| RC-ECU-20 | 1995 | Amendment, evntid 2225 | 24 January reform, RO 618-S: independent national candidacy, party/competition and re-election rules, succession and other national institutional changes | S1, S2, S4, S10 |
| RC-ECU-21 | 1996 | New, evntid 1918 | 16 January/18 June reform and codification: Constitutional Tribunal with binding national review, judicial and prosecutorial institutions, independent candidacy and national electoral/party rules | S1, S2, S4, S10 |
| RC-ECU-22 | 1997 | New, evntid 1401 | May–November reforms: open-list candidate choice, party finance, national judicial selection and tenure, Constitutional Tribunal and constituent assembly; 2 July Constitutional Control Law organizes nationwide review | S1, S2, S4, S11 |
| RC-ECU-23 | 1998 | New, evntid 353 | 11 August Constitution: national selection and tenure, open-list voting, parties/movements, Constitutional Tribunal, Ombudsman, emergency and interbranch checks | S1, S2, S4, S11 |
| RC-ECU-24 | 2000 | Non-event | 11 July Organic Electoral Law and 1 November Party Law codification: open-list implementation, party recognition/finance, independent candidates, national selection and electoral adjudication | S1, S2, S12 |
| RC-ECU-25 | 2002 | Amendment, evntid 3578 excluded; accepted through separate statute | Organic Comptroller Law, RO 595-S: national control, audit, investigation and responsibility across public institutions; the separate provincial-council amendment is not a basis | S1, S2, S13 |
| RC-ECU-26 | 2003 | Non-event | Codified Constitutional Control Law, RO 219-S: nationwide public and incidental unconstitutionality review, standing and binding effects | S1, S2, S13 |
| RC-ECU-27 | 2004 | Non-event | 8 December congressional Resolution 25-181 replacing the Supreme Court and altering national judicial appointment/removal and checking | S1, S2, S14 |
| RC-ECU-28 | 2005 | Non-event | April Resolution 26-021 nullifying the 2004 Supreme Court replacement and related Tribunal appointments, again changing national judicial authority | S1, S2, S14 |
| RC-ECU-29 | 2007 | Non-event | Decree 02 and related constituent instruments: elected sovereign Constituent Assembly with plenary national powers and altered ordinary legislative authority | S1, S2, S15 |
| RC-ECU-30 | 2008 | New, evntid 3691 | 20 October Constitution: presidency/Assembly, one immediate re-election, parties and finance, separate CNE/TCE, Constitutional Court, judicial governance, emergency and new transparency/participation checks | S1, S2, S4, S15 |
| RC-ECU-31 | 2009 | Non-event | Code of Democracy: national party/selection/open-list and finance rules; Organic Law of Jurisdictional Guarantees and Constitutional Control; Organic CPCCS Law; Organic Code of the Judicial Function | S1, S2, S16 |
| RC-ECU-32 | 2010 | Non-event | Organic Citizen Participation Law, RO 175-S: national mechanisms for citizen selection, challenge and removal of public authorities | S1, S2, S16 |
| RC-ECU-33 | 2011 | Amendment, evntid 4005 | 13 July referendum and transition rules: replacement Judicial Council, national judicial evaluation/appointment/discipline and related checking authority | S1, S2, S17 |
| RC-ECU-34 | 2012 | Non-event | 6 February Code of Democracy reform: D'Hondt national seat allocation and related candidacy/party rules; arithmetic alone is not used as structural dimension (b) | S1, S2, S17 |
| RC-ECU-35 | 2015 | Amendment, evntid 4392 | 21 December amendments: indefinite re-election from 24 May 2017, lower presidential candidacy age, national consultation and Comptroller responsibility rules | S1, S2, S18 |
| RC-ECU-36 | 2017 | Non-event | 8 September Code of Democracy reform: party/candidate, electoral administration and finance rules | S1, S2, S19 |
| RC-ECU-37 | 2018 | Amendment, evntid 10154 | February amendments: restore presidential term limit, terminate permanent CPCCS and create operative transitional council with evaluation/removal powers | S1, S2, S20 |

## 3. Complete CCP disposition

All 29 supplied content rows are partitioned here. An exclusion is an
evidence-bounded decision, not a claim that CCP's label proves absence of a
qualifying statute.

| Year | CCP event ID/type | Disposition and actual-content reason |
|---|---|---|
| 1945 | 347/new | **Accepted, RC-ECU-01:** direct national access, authority and checking |
| 1946 | 348/new | **Accepted, RC-ECU-02:** replacement national order |
| 1947 | 3569/amendment | **Accepted through separate statute, RC-ECU-03:** 1947 Electoral Law supplies the qualifying national rules |
| 1948 | 3570/amendment | **Excluded:** no event-specific official act establishing a substantive qualifying national change was established; repeated CCP constitutional snapshot is not content evidence |
| 1952 | 3571/amendment | **Excluded:** same evidence limitation; no qualifying act accepted on the CCP label alone |
| 1953 | 3572/amendment | **Excluded:** same evidence limitation; national female suffrage already existed and no new national qualifying rule was established |
| 1960 | 3573/amendment | **Excluded:** no qualifying national act established from the legal record |
| 1967 | 349/new | **Accepted, RC-ECU-06:** replacement national order |
| 1970 | 2222/suspension | **Accepted, RC-ECU-08:** displacement of Congress and ordinary national authority |
| 1972 | 350/reinstated | **Accepted, RC-ECU-09:** new military allocation of national authority |
| 1974 | 2223/suspension | **Accepted, RC-ECU-10:** renewed displacement of ordinary constitutional authority |
| 1976 | 351/reinstated | **Accepted, RC-ECU-11:** new Consejo Supremo and constituent national authority |
| 1978 | 1398/new | **Accepted, RC-ECU-13:** replacement national order and separate electoral/party statutes |
| 1980 | 3574/amendment | **Excluded:** no qualifying national change was established from an event-specific official act; CCP's unchanged content fields do not prove one |
| 1983 | 2224/amendment | **Accepted, RC-ECU-15:** national terms, elections, emergency and checking |
| 1984 | 1399/new | **Excluded:** technical codification and renumbering following the substantive 1983 reform; no independent new general rule |
| 1988 | 3575/amendment | **Excluded:** no event-specific qualifying national change established from the legal record |
| 1992 | 3576/amendment | **Accepted, RC-ECU-19:** final judicial constitutional review and national judicial authority |
| 1993 | 1400/new | **Excluded:** technical codification following substantive reforms; no independent new general rule |
| 1995 | 2225/amendment | **Accepted, RC-ECU-20:** independent national candidacy and institutional rules |
| 1996 | 1918/new | **Accepted, RC-ECU-21:** Constitutional Tribunal and other national political rules |
| 1997 | 1401/new | **Accepted, RC-ECU-22:** open-list representation, judicial and party rules |
| 1998 | 353/new | **Accepted, RC-ECU-23:** replacement national order |
| 1999 | 3577/amendment | **Excluded:** no qualifying national political rule was established from the legal record; no separate statute accepted merely by inference |
| 2002 | 3578/amendment | **CCP content excluded; separate statute accepted, RC-ECU-25:** Article 233 changes provincial councils, outside the national-scope test; the Organic Comptroller Law independently supplies national checking |
| 2008 | 3691/new | **Accepted, RC-ECU-30:** replacement national order |
| 2011 | 4005/amendment | **Accepted, RC-ECU-33:** judicial-governance transition and checking |
| 2015 | 4392/amendment | **Accepted, RC-ECU-35:** re-election, candidacy and national audit/consultation rules |
| 2018 | 10154/amendment | **Accepted, RC-ECU-37:** restored term limit and transitional national council |

## 4. Additional non-CCP candidates and rejected formal acts

The following table records accepted non-event-year instruments not already
explained by a CCP row, followed by the principal rejected candidates.

| Year | Accepted separate act and reason | Sources |
|---|---|---|
| 1963 | Junta constitutional displacement and party exclusion | S6 |
| 1966 | Interim national governing/constituent order | S3, S6 |
| 1968 | Electoral and constitutional-guarantees statutes | S5, S6 |
| 1977 | National referendum law | S7 |
| 1979 | Constitutional-guarantees operation and National Security Law | S6, S7 |
| 1986 | Law 021 national electoral/party rules | S9 |
| 1987 | Electoral Law codification | S9 |
| 1990 | Law 58 and Regulation 1257-A | S9 |
| 2000 | Organic Electoral and Party statutes | S12 |
| 2003 | Constitutional Control codification | S13 |
| 2004 | Supreme Court replacement resolution | S14 |
| 2005 | Nullification of court replacements | S14 |
| 2007 | Sovereign Constituent Assembly and altered legislative authority | S15 |
| 2009 | Code of Democracy, constitutional-control, CPCCS and judicial-function statutes | S16 |
| 2010 | Organic Citizen Participation Law | S16 |
| 2012 | Electoral-seat allocation and party rules | S17 |
| 2017 | Code of Democracy reform | S19 |

Rejected candidates and screening conclusions:

- **1948, 1952, 1953, 1960, 1980, 1988 and 1999:** no separate qualifying
  official act was established beyond the CCP event label. These are review-
  sensitive zeros: an amendment label and unchanged snapshot cannot supply the
  substantive rule required by the protocol.
- **1984 and 1993:** codification/renumbering without a new general rule.
- **1986 referendum proposals:** failed proposals are not formal events; the
  enacted 1986 Law 021 is the basis instead.
- **1994 consultation:** no immediate self-executing independent-candidacy rule
  was inferred; the 1995 congressional reform is the accepted instrument.
- **2001:** TSE procedural and administrative regulations do not establish a new
  general national political rule.
- **2002 Article 233:** provincial councils are local-only and excluded even
  though they involve direct election; the national Comptroller statute is the
  independent basis for a positive year.
- **2006:** electoral/administrative adjustments located did not establish a new
  general rule distinct from the 2000 statutes; no annual event inferred from
  election timing.
- **2013:** communication and general rights policy alone does not satisfy the
  national-access/authority test.
- **2014 and 2016:** routine public administration, technical agency/data and
  implementation changes do not independently qualify.
- **2019:** the electoral reform remained a proposal until its 2020 enactment;
  failed or pending proposals are excluded, and no qualifying 2019 act was
  inferred from the 2018 amendments' persistence.

## 5. Accepted structural episodes

Each episode has two independently supported, different effective dimensions.
Elections are corroboration of operation, not a substitute for a legal anchor.

### PS-ECU-01 — 1947: independent electoral administration and changed representation

- **Dimension (b), effective 1946:** the 1946 Constitution reduced and
  reconstituted corporatist functional representation (25 to 12 senators),
  eliminated the Indigenous organizations' dedicated representative, and
  changed national political/minority representation. The 1947 Electoral Law
  supplied indirect functional-senator selection and proportional national
  selection; the June 1947 national elections implemented the new form. This is
  a substantive change in representation, not a mere seat-count comparison.
- **Dimension (a), effective 1947:** the 1945 Electoral Law and 1946
  Constitution removed direct executive control from electoral bodies. The
  independent Supreme Electoral Tribunal began work on 11 March 1947,
  constituted provincial bodies and administered the 1947 legislative and 1948
  presidential elections. This is an actual transfer of electoral administration
  out of the Ministry of Government.
- **Process/principal:** 1945–1947; effective pair 1946 + 1947 (`1 <= 2`);
  principal year **1947**.
- **Direction/confidence/alternative:** increased independent electoral
  checking; mixed representation. **Medium confidence.** An alternative is to
  reject the episode if the functional-representation change is treated as
  arithmetic composition alone; the accepted reading rests on the changed
  corporatist/exclusion rules and independent electoral operation together.

### PS-ECU-02 — 1963: military concentration and opposition exclusion

- **Dimension (a), effective 1963:** the 11 July Junta displaced the 1946
  constitutional allocation, dissolved Congress and ordinary checks, and ruled
  through military decree.
- **Dimension (b), effective 1963:** the same order illegalized the Communist
  Party of Ecuador and suppressed its national political activity and leadership,
  excluding an opposition organization from national competition.
- **Process/principal:** July 1963; both dimensions effective 1963 (`0 <= 2`);
  principal year **1963**.
- **Direction/confidence/alternative:** concentration and exclusion. **High
  confidence** on the two operative changes; no alternate endpoint is needed.

### PS-ECU-03 — 1968: restored party competition and constitutional checking

- **Dimension (b), effective 1968:** the post-Junta order and 1968 Electoral Law
  restored recognized national parties and proportional multiparty competition;
  eight groupings participated in the 1968 presidential process after the 1963
  exclusion. The operative restoration is distinct from simply holding another
  election.
- **Dimension (a), effective 1968:** the 1967 Constitution recreated the
  Tribunal of Constitutional Guarantees, and the 15 June 1968 Organic Law
  organized its national review and strengthened the Supreme Electoral Tribunal
  as final electoral adjudicator. These reconstituted checking bodies operated
  under the new order.
- **Process/principal:** 1966–1968; effective pair 1968 + 1968 (`0 <= 2`);
  principal year **1968**.
- **Direction/confidence/alternative:** restoration of representation and
  checking. **Medium-high confidence** because institutional operation was
  interrupted again in 1970; that later suspension does not negate the 1968
  transformation.

### PS-ECU-04 — 1979: permanent party–state integration and restored checks

- **Dimension (c), effective 1978:** Decree 2262 created the Permanent Party
  Fund, an annual budget rule for continuing party organizations independent of
  campaign reimbursement, with separated accounts and annual reporting. The
  historical record identifies 21 parties as beneficiaries, establishing actual
  operation rather than a paper mechanism.
- **Dimension (a), effective 1979:** the 1978 Constitution and 1979
  constitutional/electoral institutions restored national selection and checking,
  including the Tribunal of Constitutional Guarantees and reconstituted
  electoral administration. The 1979 elections and new institutional operation
  show effectiveness.
- **Process/principal:** 1978–1979; effective pair 1978 + 1979 (`1 <= 2`);
  principal year **1979**.
- **Direction/confidence/alternative:** mixed—multiparty public integration
  alongside restored electoral/constitutional checks. **Medium-high confidence.**
  The dimension is the first durable permanent-party financing mechanism, not
  the electoral result.

### PS-ECU-05 — 1984: party-fund termination and changed electoral control

- **Dimension (c), effective 1983:** the 1983 reform eliminated the annual
  Permanent Party Fund provision created in 1978, terminating that specific
  durable party–state financing relationship at that time.
- **Dimension (d), effective 1984:** the same reform shortened the presidency
  and national deputies from five to four years and provincial deputies to two,
  introducing midterm provincial elections and changing electoral control over
  the continuity of national officeholders. The new terms took effect in 1984;
  the 1986 midterm election corroborates implementation without supplying the
  dimension.
- **Process/principal:** 1983–1986; effective pair 1983 + 1984 (`1 <= 2`);
  principal year **1984**.
- **Direction/confidence/alternative:** mixed—termination of public party
  integration with more frequent electoral control. **Medium-high confidence.**
  An alternative operative endpoint is 1986, retained as a robustness
  alternative; the principal coding uses the reform's prescribed 1984 effective
  date rather than the first midterm election.

### PS-ECU-06 — 1996: Constitutional Tribunal and independent candidates

- **Dimension (a), effective 1996:** the 1995–1996 reforms established the
  Constitutional Tribunal with nationwide binding review. The reconstituted
  body began operating in 1996 and issued constitutional decisions; this is a
  different checking institution from the 1992 Supreme Court Chamber.
- **Dimension (b), effective 1996:** the 24 January 1995 reform allowed
  non-affiliated citizens to stand as candidates, ending the party-only
  candidacy rule. Independent organizations participated for the first time in
  the May 1996 national elections, directly changing access to representative
  mandates.
- **Process/principal:** 1992–1996; effective pair 1996 + 1996 (`0 <= 2`);
  principal year **1996**.
- **Direction/confidence/alternative:** expanded representation and judicial
  checking. **Medium-high confidence.** Pairing the 1992 Chamber with the 1995
  candidacy rule would fail (`1995 - 1992 = 3`), so the accepted episode uses
  the operative 1996 institutions instead.

### PS-ECU-07 — 1998: operative Constitutional Tribunal and open-list representation

- **Dimension (a), effective 1997:** the 2 July 1997 Constitutional Control Law
  organized nationwide binding review and the reformed Constitutional Tribunal
  actually issued decisions in 1997. This establishes operation rather than
  merely formal court creation.
- **Dimension (b), effective 1998:** the 1997 referendum and 1998 Constitution
  allowed voters to choose candidates from one or multiple lists, reducing
  representatives' dependence on closed party-list ordering. The 1998 national
  election implemented open-list candidate choice under transitional rules and
  OAS observation.
- **Process/principal:** 1997–1998; effective pair 1997 + 1998 (`1 <= 2`);
  principal year **1998**.
- **Direction/confidence/alternative:** expanded judicial checking and voter
  choice. **High confidence** on the two legal/operative changes; later 2000
  implementation is corroboration only and does not create another episode.

### PS-ECU-08 — 2009: new constitutional/electoral checks and candidate choice

- **Dimension (a), effective 2008:** the 2008 Constitution and transitional
  instruments created an independent Constitutional Court and divided electoral
  administration between CNE and TCE, replacing the unitary Supreme Electoral
  Tribunal. The transitional Constitutional Court was installed in November
  2008 and began deciding cases, while the new electoral institutions were
  constituted and operated.
- **Dimension (b), effective 2009:** the Code of Democracy restored open-list,
  personalized candidate choice, again changing dependence on party leadership.
  The April 2009 elections and the CNE's official result process demonstrate
  operation under the new electoral rules.
- **Process/principal:** 2007–2009; effective pair 2008 + 2009 (`1 <= 2`);
  principal year **2009**.
- **Direction/confidence/alternative:** mixed—new constitutional/electoral
  checks with changed party dependence. **High confidence.** The 2007 sovereign
  Constituent Assembly supplies an alternative (a) starting point within the
  same three-year window, but does not change the 2009 principal year.

### PS-ECU-09 — 2018: restored term limits and operative transitional checking

- **Dimension (a), effective 2018:** the February amendments ended the permanent
  CPCCS and created a transitional council with evaluation and removal powers
  over national authorities. The transitional body actually evaluated and
  removed officials and acted in contested constitutional-review proceedings.
- **Dimension (d), effective 2018:** the same amendments restored the rule that
  the President may be re-elected only once, reversing the 2015 indefinite
  re-election capacity and restoring an electoral limit on executive continuity.
- **Process/principal:** 2015–2018; effective pair 2018 + 2018 (`0 <= 2`);
  principal year **2018**.
- **Direction/confidence/alternative:** restored electoral control with a
  contested reallocation of institutional checking. **High confidence** on the
  legal and operative changes; contested legitimacy is recorded as direction
  and review sensitivity, not used to erase the transformation.

## 6. Rejected structural windows

- **1945–1946:** the 1945 legal innovations alone do not show two operative
  dimensions at threshold; the independent tribunal's start-up and actual
  elections make 1947 the defensible principal year. The 1946 replacement is
  evaluated within PS-ECU-01 rather than rolled into another episode.
- **1970, 1972 and 1974:** military displacement supplies dimension (a), but no
  independent second effective dimension was established; general suppression
  is not relabelled as representation or party–state fusion.
- **1976–1978:** the restoration of governing authority is not paired merely
  with its persistence. The new 1978 permanent fund and 1979 restored checks
  form the accepted PS-ECU-04 instead.
- **1983–1986:** additional midterm elections and codifications do not create a
  rolling event beyond PS-ECU-05; 1984 and 1993 technical codifications add no
  independent dimension.
- **1992–1995:** final review by the 1992 Supreme Court Chamber and independent
  candidacy in 1995 are three effective years apart and fail the `<=2` rule.
  PS-ECU-06 uses the different 1996 Tribunal and actual independent-candidate
  operation instead.
- **2000:** open-list implementation and routine elections corroborate the 1998
  transformation but create no new second dimension; campaign reimbursement
  and regulation do not establish a new party–state integration dimension.
- **2002:** provincial councils are subnational. The national Comptroller Law
  supplies only dimension (a), so no episode is accepted.
- **2004–2005:** congressional court replacements and nullifications materially
  alter judicial checking (a), but no independent representation, party–state
  or ruler-control dimension was established.
- **2010–2011:** the 2009 Code of Democracy modified the amount and eligibility
  rules of an already integrated Permanent Party Fund, with allocations approved
  for 2010–2011. That persistence and adjustment is insufficient for a new (c)
  episode. The 2011 Judicial Council transition supplies only dimension (a).
- **2012:** D'Hondt and seat arithmetic alone do not establish dimension (b);
  no second independent dimension is present.
- **2015–2017:** indefinite re-election supplies dimension (d), effective only
  in 2017. The Comptroller amendments refine an existing audit function without
  sufficient evidence of a new operative capacity, and no structural episode is
  inferred from the 2015 judicial/administrative reforms or the 2017 electoral
  reform alone.
- **2019:** persistence of the 2018 changes and the pending electoral reform do
  not create a rolling episode; the enacted reform falls outside the panel in
  2020.

## 7. Annual-file construction and interpretation

The ECU rows in `data_clean/regime_structural.csv` use exactly:

```text
iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id
```

There are 75 ordered ECU rows from 1945 through 2019. Formal IDs `RC-ECU-01`
through `RC-ECU-37` are sequential and appear only in the 37 formal-positive
rows. Multiple acts in one year share one annual formal ID. Structural IDs
`PS-ECU-01` through `PS-ECU-09` appear only in the nine principal years listed
above and link to this note. Corresponding IDs are blank on zero rows.

A formal one records a new general national rule, not an effective structural
transformation or democratic completion. A structural one records the year the
second different dimension became effective, not every process or persistence
year. Thus 1984 has `regime_change=0` and `structural_change=1`, while many
constitutional replacements and national statutes have a formal one and no
structural one.

## 8. Validation record

The completed files were checked for the exact six-column schema, 75 ordered
unique years, one ISO3, binary flags, sequential IDs, IDs absent on
corresponding zeros, counts matching the note, and structural IDs confined to
principal years. The CCP partition contains all 29 supplied events. Every
accepted structural pair has named legal and operative sources and satisfies
`effective_end_year - effective_start_year <= 2`.

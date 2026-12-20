# Colombia Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status:** country calibration pending user review. Annual rows are merged into
`data_clean/regime_structural.csv`. `StructuralChange` is the episode-level label
for the panel's `power_structure` variable. No economic outcomes, V-Dem, Polity, or
CHISOLS classifications were used as coding evidence.

## 1. Continuity and result

COL is the continuous Republic of Colombia. The **1886 Constitution**, as amended,
is the legal baseline on 1 January 1945; its pre-1945 amendments are baseline and
are not redated into the panel. The military government, ANAC, National Front and
states of siege did not create a different panel country. The **1991 Constitution**
replaced the 1886 order within the same COL series.

- `RegimeChange = 1` in **33 country-years**.
- `StructuralChange = 1` in **6 principal years**: **1956, 1958, 1974, 1991,
  2006 and 2018**.
- Structural episodes are **PS-COL-01 [1954,1956]**, **PS-COL-02 [1957,1958]**,
  **PS-COL-03 [1957,1974]**, **PS-COL-04 [1990,1991]**,
  **PS-COL-05 [2003,2006]** and **PS-COL-06 [2015,2018]**.
- CCP has **39 constitutional-event years** in the window (38 amendments and the
  1991 new constitution). All are partitioned below. Ten additional years qualify
  through national statutes or decrees although CCP records no qualifying
  constitutional event in that year.
- The 1958 National Front elections, the 1974 return to open presidential
  competition, the 1990 constituent election and the 2006 elections are operative
  evidence, not independent dimensions based on winners or seat shares.

## 2. Named source register

### Candidate data and constitutional texts

- **S1 — CCP Chronology v6 and Content v3:** Colombia rows in
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv` and
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; project download portal:
  https://comparativeconstitutionsproject.org/download-data/ . Content was read
  with `convert_categoricals=False`. Pre-1991 content is imputed and is only a
  navigation aid.
- **S2 — Secretaría Jurídica Distrital/Rama Judicial, Carlos Restrepo
  Piedrahita, *Recopilación de actos legislativos 1914–1986*, primary-text
  compilation:**
  https://sidn.ramajudicial.gov.co/SIDN/DOCTRINA/TABLAS%20DE%20CONTENIDO%20Y%20TEXTOS%20COMPLETOS/342%20-%20DERECHO%20CONSTITUCIONAL%20Y%20PROCESAL%20CONSTITUCIONAL/3286_Recoplilacion_de_actos_legislativos_Restrepo.pdf
- **S3 — Función Pública, 1991 Constitution, official consolidated text and
  transitory provisions:**
  https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=4125
- **S4 — Secretaría General del Senado, official legislative-act repository:**
  http://www.secretariasenado.gov.co/senado/basedoc/ . Individual acts cited below
  use the file name `acto_legislativo_NN_YYYY.html`; this repository supplies the
  official text for all post-1991 CCP dispositions.
- **S5 — Acto Legislativo 01 de 2003, political reform:**
  http://www.secretariasenado.gov.co/senado/basedoc/acto_legislativo_01_2003.html
- **S6 — Acto Legislativo 02 de 2004, presidential reelection and electoral
  guarantees:**
  http://www.secretariasenado.gov.co/senado/basedoc/acto_legislativo_02_2004.html
- **S7 — Acto Legislativo 01 de 2009, congressional replacements and CNE
  authority:**
  http://www.secretariasenado.gov.co/senado/basedoc/acto_legislativo_01_2009.html
- **S8 — Acto Legislativo 02 de 2011, statutory-law and congressional rules:**
  http://www.secretariasenado.gov.co/senado/basedoc/acto_legislativo_02_2011.html
- **S9 — Acto Legislativo 01 de 2012, Legal Framework for Peace:**
  http://www.secretariasenado.gov.co/senado/basedoc/acto_legislativo_01_2012.html
- **S10 — Acto Legislativo 01 de 2013, international Chamber constituency:**
  http://www.secretariasenado.gov.co/senado/basedoc/acto_legislativo_01_2013.html
- **S11 — Acto Legislativo 02 de 2015, balance of powers, opposition seats and
  presidential term rule:**
  http://www.secretariasenado.gov.co/senado/basedoc/acto_legislativo_02_2015.html
- **S12 — Acto Legislativo 03 de 2017, FARC political reincorporation, party
  status and national representation:**
  http://www.secretariasenado.gov.co/senado/basedoc/acto_legislativo_03_2017.html
- **S13 — Acto Legislativo 04 de 2019, national fiscal-control reform:**
  http://www.secretariasenado.gov.co/senado/basedoc/acto_legislativo_04_2019.html

### Non-CCP national statutes and decrees

- **S14 — RTVC/Señal Memoria, *La voz del poder*, official institutional history,
  including Decree 3521 of 9 November 1949 and closure of Congress:**
  https://s3.amazonaws.com/rtvc-assets-senalmemoria.gov.co/la-voz-del-poder/LIBRO_LA_VOZ_DEL_PODER_TOMO_1_compressed.pdf
- **S15 — Cancillería/SUIN, Law 39 of 1961; article 5 authorizes presidential
  voting at embassies, legations and consulates:**
  https://cancilleria.gov.co/normograma/compilacion/docs/ley_0039_1961.htm
- **S16 — OAS Inter-American Commission, 1981 Colombia report, text and operation
  of Decree 1923 of 1978 (Security Statute):**
  https://cidh.oas.org/countryrep/Colombia81sp/Capitulo6.htm
- **S17 — Cámara de Representantes, official pre-1991 legislation register,
  including Law 58 of 1985:**
  https://www.camara.gov.co/sites/public_html/leyes_hasta_1991/arbol/1338.html
- **S18 — SUIN, Decree 927 of 3 May 1990 (official popular vote on a constituent
  assembly):** https://www.suin-juriscol.gov.co/viewDocument.asp?id=1191574 ;
  Constitutional Court C-544/92 on Decree 1926 of 1990 and constituent authority:
  https://www.corteconstitucional.gov.co/relatoria/1992/c-544-92.htm
- **S19 — MINTIC official normative compilation, Law 5 of 1992, Congress rules,
  oversight, censure and commissions:**
  https://normograma.mintic.gov.co/mintic/compilacion/docs/ley_0005_1992.htm
- **S20 — Función Pública, Law 130 of 1994, party statute and permanent party
  finance:** https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=4814
- **S21 — Función Pública, Law 134 of 1994, national initiatives, referendums and
  other participation mechanisms:**
  https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=330
- **S22 — Senado, Law 137 of 1994, statutory regulation of emergency powers:**
  http://www.secretariasenado.gov.co/senado/basedoc/ley_0137_1994.html
- **S23 — Senado, Law 270 of 1996, statutory administration-of-justice and
  judicial-governance rules:**
  http://www.secretariasenado.gov.co/senado/basedoc/ley_0270_1996.html
- **S24 — Senado, Law 734 of 2002, unified discipline and Procuraduría's
  preferential national accountability power:**
  http://www.secretariasenado.gov.co/senado/basedoc/ley_0734_2002.html
- **S25 — Senado, Law 996 of 2005, presidential-election guarantees and opposition
  rules:** http://www.secretariasenado.gov.co/senado/basedoc/ley_0996_2005.html
- **S26 — Senado, Law 1474 of 2011, Anticorruption Statute, national audit and
  accountability:** http://www.secretariasenado.gov.co/senado/basedoc/ley_1474_2011.html
- **S27 — Senado, Law 1475 of 2011, national electoral organization and party
  rules:** http://www.secretariasenado.gov.co/senado/basedoc/ley_1475_2011.html
- **S28 — Senado, Law 1757 of 2015, democratic-participation statute:**
  http://www.secretariasenado.gov.co/senado/basedoc/ley_1757_2015.html
- **S29 — Senado, Law 1909 of 2018, Opposition Statute:**
  http://www.secretariasenado.gov.co/senado/basedoc/ley_1909_2018.html
- **S30 — Senado, Law 1952 of 2019, General Disciplinary Code:**
  http://www.secretariasenado.gov.co/senado/basedoc/ley_1952_2019.html

### Operative and judicial evidence

- **S31 — *El derecho contra el comunismo en Colombia, 1920–1956*, including Act
  6/1954 and implementing Decree 434 of 1 March 1956:**
  http://www.scielo.cl/scielo.php?script=sci_arttext&pid=S0718-50492020000100201
- **S32 — CLACSO, *Análisis Político* 3, contemporaneous institutional account of
  the ANAC's 1956 expansion by 25 government-selected delegates:**
  https://bibliotecavirtual.clacso.org.ar/ar/libros/colombia/assets/own/analisis03.pdf
- **S33 — Presidencia de la República, official historical account of the Junta,
  1957 plebiscite and National Front:**
  http://historico.presidencia.gov.co/asiescolombia/presidentes/56.htm
- **S34 — *Las elecciones fundacionales del Frente Nacional en Colombia en 1958*,
  election operation and parity:**
  https://revistas.unab.edu.co/reflexion/article/view/5195/4133
- **S35 — *Derecho electoral en Colombia*, National Front exclusion and its
  dismantling:** http://www.scielo.org.co/scielo.php?script=sci_arttext&pid=S0124-05792000000200005
- **S36 — Universidad del Rosario, the 1990 seventh ballot and Decree 927:**
  https://urosario.edu.co/en/node/15681 ; Constituyente installed on 5 February
  1991 after direct election on 9 December 1990:
  https://www.lavozdelderecho.com/opinion/item/3795-certidumbres-e-inquietudes-25-anos-de-la-constitucion-de-1991-por-jose-gregorio-hernandez-galindo
- **S37 — Senado, official CNE election record for 2006–2014 under Act 1/2003:**
  http://www.secretariasenado.gov.co/elecciones-2/eleccion-cne
- **S38 — Consejo de Estado, official bulletin recording Carlos Ariel Sánchez's
  merit-based selection as Registrador by the high-court presidents:**
  https://www.consejodeestado.gov.co/documentos/boletines/91.pdf
- **S39 — OAS Electoral Observation Mission, 2006 operation of single lists,
  thresholds and preference voting:**
  https://aceproject.org/ero-en/regions/americas/CO/colombia-informe-de-la-mission-de-observacion/at_download/file
- **S40 — Constitutional Court C-1040/05, review allowing Act 2/2004 to operate:**
  https://www.corteconstitucional.gov.co/relatoria/2005/C-1040-05.htm
- **S41 — Constitutional Court SU-209/21, official record of CNE Resolutions 1453
  and 1595 of 2018 and the Petro–Robledo opposition mandates:**
  https://www.corteconstitucional.gov.co/relatoria/2021/su209-21.htm
- **S42 — Constitutional Court SU-073/21, operation of Law 1909, including the
  opposition-protection application and CNE Resolution 3084 in 2018:**
  https://www.corteconstitucional.gov.co/relatoria/2021/su073-21.htm
- **S43 — CNE Resolution 3134 of 14 December 2018, Opposition Statute operating
  rules (document reproduction):**
  https://www.enlegislacion.com/files/susc/cdj/conc/rr_cne_3134_18.docx
- **S44 — Registraduría, official institutional study of political finance,
  including Laws 58/1985 and 130/1994:**
  https://registraduria.gov.co/IMG/pdf/financiamiento-poliitico-de-colombia.pdf
- **S45 — Constitutional Court C-042/93, authoritative history of the total 1981
  invalidation of Act 1/1979:**
  https://www.corteconstitucional.gov.co/relatoria/1993/c-042-93.htm
- **S46 — Senado/Court C-524/13, history of Act 2/1977 and constitutional-reform
  review:** http://www.secretariasenado.gov.co/senado/basedoc/c-524_2013.html

## 3. National-scope application

A constitutional label does not decide the formal code. Creation of departments or
districts, municipal elections, fiscal transfers, pensions, health, property,
extradition and ordinary criminal procedure are excluded unless the same act also
changes national access, selection, tenure or institutional authority. National
apportionment and constituency rules qualify formally; their seat arithmetic alone
does not establish structural dimension (b). Judicial and disciplinary acts qualify
only through national adjudication, governance or accountability, not routine court
procedure. Specific emergency declarations are excluded; a general emergency-power
statute or an act displacing Congress qualifies.

The 1957 plebiscite is the formal National Front amendment. Its operative electoral
and congressional changes occurred in **1958**, which is why 1958 is structural but
not an additional formal amendment year. No separate qualifying 1958 constitutional
amendment was found. The scheduled end of National Front restrictions in 1974 is
used as an effective structural date, not as a fictitious new 1974 promulgation.

## 4. Accepted formal-event ledger

All CCP-based rows retain **S1** plus the named official legal source. Multiple acts
in one year share one annual ID.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-COL-01 | 1945 | amendment | Act 1/1945: national legislative powers, executive emergency authority, Supreme Court constitutional review and national public-officer accountability; qualifying national components of a broad mixed reform | S1, S2 |
| RC-COL-02 | 1949 | non-event | Decree 3521/1949 closed the national Congress, directly displacing national legislative authority | S14 |
| RC-COL-03 | 1952 | amendment | Act 1/1952 convened and regulated a National Constituent Assembly, changing national constitutional-decision authority | S1, S2 |
| RC-COL-04 | 1953 | amendment | Act 1/1953: ANAC assumed Senate functions and ruled on the presidency; national executive selection and legislative authority | S1, S2 |
| RC-COL-05 | 1954 | amendment | Acts 1, 2 and 3/1954: ANAC composition and legislative functions, presidential selection and active/passive female suffrage; Act 6 prohibited communist political activity. Local-only Act 4 and mere authorizations do not supply the code | S1, S2 |
| RC-COL-06 | 1956 | amendment | Act 1/1956 enlarged and reconstituted ANAC; Decree 434 implemented national exclusion of communist party activity | S1, S2, S31, S32 |
| RC-COL-07 | 1957 | amendment | Act 1/1957 and Decrees 247 and 251/1957: constituent convocation and plebiscitary constitutional reform restoring the 1886 order, congressional parity and National Front political rules | S1, S2, S33 |
| RC-COL-08 | 1959 | amendment | Act 1/1959 mandated partisan presidential alternation; Act 4 changed national Senate selection/vacancy rules. Act 2 (Meta) and Act 3 (general rights) are excluded components | S1, S2 |
| RC-COL-09 | 1960 | amendment | Act 1/1960 changed Constitution article 121 on state-of-siege/emergency authority | S1, S2 |
| RC-COL-10 | 1961 | non-event | Law 39/1961 article 5 created presidential voting rights for citizens resident abroad | S15 |
| RC-COL-11 | 1968 | amendment | Act 1/1968: national executive-legislative allocation, emergency powers, legislative procedure, national elections and dismantling rules for the National Front | S1, S2 |
| RC-COL-12 | 1975 | amendment | Act 1/1975 lowered citizenship/voting age to 18 and changed national presidential-election timing (articles 14, 15 and 171) | S1, S2 |
| RC-COL-13 | 1977 | amendment | Act 1/1977 changed congressional/presidential terms, succession and election separation (articles 98, 124, 125, 127, 128). Act 2/1977 is separately recorded as invalidated | S1, S2, S46 |
| RC-COL-14 | 1978 | non-event | Decree 1923/1978, a general Security Statute under state of siege, expanded national emergency/military jurisdiction over civilians and executive coercive legal authority | S16 |
| RC-COL-15 | 1985 | non-event | Law 58/1985 created the first general national party statute, party organization/recognition and campaign-finance rules | S17, S44 |
| RC-COL-16 | 1990 | non-event | Decrees 927 and 1926/1990 created an official national constitutional vote and direct competitive selection of the National Constituent Assembly | S18, S36 |
| RC-COL-17 | 1991 | new | 1991 Constitution: national party access and finance, direct national selection, presidential/legislative rules, emergency powers, Constitutional Court, Prosecutor, Ombudsman and legislative checks | S1, S3 |
| RC-COL-18 | 1992 | non-event | Law 5/1992 enacted general congressional checking, censure, investigation, commission and legislative-procedure rules | S19 |
| RC-COL-19 | 1994 | non-event | Law 130 (permanent party finance and opposition), Law 134 (national initiatives/referendums), and Law 137 (emergency powers and judicial/legislative controls) | S20–S22 |
| RC-COL-20 | 1996 | excluded CCP amendment; separate statute | Law 270/1996 reorganized national judicial governance, judicial career/discipline, Fiscalía and administration of constitutional justice; CCP's territorial Act 1 is excluded | S23 |
| RC-COL-21 | 2002 | excluded CCP amendment; separate statute | Law 734/2002 established general national public-officer accountability and Procuraduría's preferential disciplinary power | S24 |
| RC-COL-22 | 2003 | amendment | Act 1/2003: party legal status, bancadas, permanent/campaign finance, opposition rights, single lists, thresholds, preference voting, CNE and Registrador selection | S1, S5 |
| RC-COL-23 | 2004 | amendment | Act 2/2004 allowed one immediate presidential reelection and created candidate/public-resource rules; Act 1's non-political content does not qualify | S1, S6 |
| RC-COL-24 | 2005 | amendment | Acts 2 and 3/2005 changed Chamber selection/apportionment, including foreign-resident representation; Law 996 regulated presidential competition and opposition guarantees. Act 1 pensions excluded | S1, S4, S25 |
| RC-COL-25 | 2007 | amendment | Act 1/2007 changed national ministerial censure under article 135; territorial/fiscal provisions in Acts 1–4 are excluded | S1, S4 |
| RC-COL-26 | 2009 | amendment | Act 1/2009 changed national legislative replacement/tenure and CNE party/electoral adjudication. Act 2 health/drug policy excluded | S1, S7 |
| RC-COL-27 | 2011 | amendment | Act 2 changed national statutory-law authority; Law 1474 created/strengthened national audit and accountability and Law 1475 changed party and national electoral rules. Invalidated Act 1, fiscal/royalty Acts 3–5 excluded | S1, S8, S26, S27 |
| RC-COL-28 | 2012 | amendment | Act 1/2012 created national transitional-justice selection and congressional/executive authority and constitutional-review rules. Act 2 military criminal procedure was invalidated and is excluded | S1, S9 |
| RC-COL-29 | 2013 | amendment | Act 1/2013 changed national Chamber selection and representation of Colombians abroad | S1, S10 |
| RC-COL-30 | 2015 | amendment | Act 2/2015: opposition presidential runner-up mandates, congressional replacement, judicial governance/discipline, Contralor/Defensor selection and restoration of the presidential reelection ban; Law 1757 changed national initiatives and referendums | S1, S11, S28 |
| RC-COL-31 | 2017 | amendment | Acts 1 and 3/2017: national peace jurisdiction/transitional legislative authority and FARC party legalization, finance and national legislative access. Fiscal/arms components of other acts excluded | S1, S4, S12 |
| RC-COL-32 | 2018 | excluded CCP amendments; separate statute | Law 1909/2018 created operative national opposition information, agenda, reply, oversight and protection rights. CCP's double-instance and territorial fiscal amendments do not qualify | S29 |
| RC-COL-33 | 2019 | amendment | Act 4/2019 transformed Contraloría/Auditoría national fiscal checking; Law 1952 replaced the general national disciplinary accountability code. District, Bogotá, royalty and ordinary legislative-procedure components of other acts excluded | S1, S13, S30 |

All other years are formal zero. In particular, 1958 and 1974 are not assigned new
formal IDs merely because earlier rules then became operative or expired.

## 5. Complete CCP event disposition

There are 39 event years and 39 dispositions. “Separate statute accepted” means the
CCP amendment itself is excluded, while the annual formal positive is supported by
the stated national statute.

| CCP year/event ID | Disposition and content decision |
|---|---|
| 1945 / 1367 | **Accepted**, RC-COL-01; national powers and constitutional checks in Act 1 |
| 1946 / 1368 | **Excluded**; Act 1 amended article 186 on departmental/subnational government only |
| 1947 / 3525 | **Excluded**; Acts 51 and 56 of the 1945 reform concern judicial-office qualifications/organization without a demonstrated new national checking authority |
| 1952 / 3526 | **Accepted**, RC-COL-03; national constituent convocation and authority |
| 1953 / 3527 | **Accepted**, RC-COL-04; ANAC/presidential and legislative authority |
| 1954 / 2138 | **Accepted**, RC-COL-05; six acts screened; suffrage, national selection/authority and party prohibition qualify |
| 1956 / 2139 | **Accepted**, RC-COL-06; ANAC composition and operative communist exclusion |
| 1957 / 1370 | **Accepted**, RC-COL-07; plebiscitary National Front reform |
| 1959 / 1371 | **Accepted**, RC-COL-08; Acts 1 and 4 qualify; Meta and general-rights acts do not |
| 1960 / 3177 | **Accepted**, RC-COL-09; article 121 emergency authority |
| 1963 / 3528 | **Excluded**; authorization to create La Guajira department, territorial only |
| 1968 / 2140 | **Accepted**, RC-COL-11; mixed reform with national authority and election rules |
| 1975 / 2141 | **Accepted**, RC-COL-12; national voting age and presidential-election rules |
| 1977 / 2142 | **Accepted**, RC-COL-13 through Act 1; Act 2's constituent/review proposal was declared inexequible in 1978 and is not an additional accepted act (S46) |
| 1979 / 2143 | **Excluded**; Act 1 was declared inexequible in its entirety on 3 November 1981 for defective formation, reviving prior rules; not an enduring valid formal rule (S45) |
| 1981 / 1364 | **Excluded**; Caquetá departmental status and related territorial article 83 |
| 1983 / 3529 | **Excluded**; article 113 congressional remuneration/gastos de representación, routine administration |
| 1986 / 2144 | **Excluded**; popular election and tenure of municipal mayors, subnational only |
| 1991 / 237 | **Accepted new constitution**, RC-COL-17 |
| 1993 / 1366 | **Excluded**; Acts 1–3 concern Barranquilla district, transitory development-plan implementation and administrative-career additions without a national access/checking change |
| 1995 / 2145 | **Excluded**; Act 1 adds fiscal-transfer article 357 |
| 1996 / 2146 | **CCP amendment excluded; separate statute accepted**, RC-COL-20. Act 1 concerns territorial articles 299–300; Law 270 qualifies |
| 1997 / 238 | **Excluded**; Act 1 concerns nationality/extradition article 35 |
| 1999 / 2147 | **Excluded**; Act 1 concerns property article 58 |
| 2000 / 2148 | **Excluded**; Act 1 Bogotá territorial organization and Act 2 sport article 52 |
| 2001 / 2149 | **Excluded**; Act 1 fiscal/territorial transfers |
| 2002 / 2150 | **CCP amendments excluded; separate statute accepted**, RC-COL-21. Acts 1–2 concern nationality and subnational terms; Act 3 is ordinary criminal procedure. Law 734 supplies national accountability |
| 2003 / 239 | **Accepted**, RC-COL-22 through Act 1. Act 2 anti-terrorism amendment was declared inexequible and concerned criminal coercion/procedure |
| 2004 / 1867 | **Accepted**, RC-COL-23 through Act 2; Act 1 has no qualifying national political component |
| 2005 / 1868 | **Accepted**, RC-COL-24 through Acts 2–3; Act 1 pensions excluded |
| 2007 / 4129 | **Accepted**, RC-COL-25 through Act 1 article 135; remaining territorial/fiscal changes excluded |
| 2009 / 3769 | **Accepted**, RC-COL-26 through Act 1; Act 2 excluded |
| 2011 / 4130 | **Accepted**, RC-COL-27 through Act 2; Act 1 was invalidated and Acts 3–5 are fiscal/royalty rules |
| 2012 / 4131 | **Accepted**, RC-COL-28 through Act 1; Act 2 invalidated military criminal procedure excluded |
| 2013 / 4132 | **Accepted**, RC-COL-29 |
| 2015 / 4397 | **Accepted**, RC-COL-30 through Act 2; Act 1 military criminal jurisdiction/procedure excluded |
| 2017 / 10099 | **Accepted**, RC-COL-31 through Acts 1 and 3; other fiscal/security components excluded |
| 2018 / 10152 | **CCP amendments excluded; separate statute accepted**, RC-COL-32. Act 1 ordinary criminal double instance; Act 2 territorial/fiscal; Law 1909 qualifies |
| 2019 / 10222 | **Accepted**, RC-COL-33 through Act 4; Acts 1, 3 and 5 are territorial/local/economic and Act 2's targeted legislative-procedure addition has no demonstrated substantive national checking change |

## 6. Additional non-CCP candidates and rejected formal acts

| Candidate/year | Determination |
|---|---|
| Law 28/1979 Electoral Code | Screened as a recodification of electoral administration; no separate substantive change beyond the existing national access/selection rules demonstrated. CCP's invalidated 1979 amendment remains excluded |
| Decree 2241/1986 Electoral Code | Recodification of Law 28/1979 and subsequent rules; technical consolidation, not another event |
| Law 600/2000 and Law 906/2004 criminal procedure | Ordinary criminal procedure; no national political access/authority component |
| Law 741/2002 | Amendments to participation mechanics screened; annual 2002 already rests on Law 734, and no additional annual ID is created |
| Law 872 and Law 796/2003 | Specific referendum convocation/implementation, not a new general rule beyond the 1994 participation statute and Act 1/2003 |
| Law 1437/2011 and Law 1564/2012 | Ordinary administrative/civil judicial procedure; not constitutional checks merely because courts are involved |
| Law 1908/2018 | Organized-crime investigation and criminal procedure; distinct from qualifying Law 1909/2018 |
| Law 1955/2019 National Development Plan | Economic/administrative planning, not a national political-rule event |
| Annual state-of-siege/emergency declarations | Specific temporary exercises of existing authority are excluded. The 1949 closure of Congress and general 1978 Security Statute are treated separately because they directly changed national authority |
| Elections and alternation (1958, 1974, 1998, 2002, 2010, 2018) | Corroborate operation of rules; no formal event without a qualifying act and no structural dimension based on the winner |

## 7. Accepted StructuralChange episodes

### PS-COL-01 — process [1954,1956], effective pair 1956+1956, principal 1956

**Confidence: medium.** Direction: concentration of legislative power and exclusion
of opposition. The medium grade reflects reliance on the documented ANAC expansion
rather than a complete delegate-by-delegate appointment archive.

- **(a) Separation/concentration:** Act 1/1956 enlarged ANAC by 25 members and
  authorized Rojas to appoint them. ANAC reconvened, the expansion provoked Mariano
  Ospina's resignation and government-aligned delegates supported Rojas's attempted
  continuation. This was a new reconstitution of the body exercising legislative and
  constituent authority, not routine operation (S2, S32). **Effective: 1956.**
- **(b) Independence of representation/opposition access:** Act 6/1954 prohibited
  communist political activity; Decree 434 of 1 March 1956 implemented it with
  criminal penalties and exclusion of communist organizations. The PCC was actually
  illegalized (S2, S31). **Effective: 1956.**
- The two operative changes are different and have `1956 - 1956 = 0`. Female
  suffrage is not relabelled as dimension (b), and the 1953 ANAC is not persisted
  into this window.

### PS-COL-02 — process [1957,1958], effective pair 1958+1958, principal 1958

**Confidence: high.** Direction: restoration of an elected legislature combined with
bipartisan inclusion and third-party exclusion.

- **(a) Legislature restored/reconstituted:** Decrees 247 and 251/1957 restored the
  1886 order and provided for elected Congress under the new rules. Congressional
  elections occurred in March 1958 and Congress resumed ordinary legislative
  operation in July, ending ANAC/military legislative displacement (S2, S33, S34).
  **Effective: 1958.**
- **(b) Representation and party access:** the same plebiscitary rules imposed
  Liberal–Conservative parity and controlled access to national corporations. The
  1958 congressional elections actually administered equal partisan allocation;
  third parties were excluded from the governing duopoly (S2, S34, S35).
  **Effective: 1958.** The dimension rests on exclusion and the representative
  relationship, not the number of seats.
- `1958 - 1958 = 0`. Presidential alternation was refined by Act 1/1959 and is not
  needed for this episode. The 1957 vote is formal evidence, not the effective year.

### PS-COL-03 — process [1957,1974], effective pair 1974+1974, principal 1974

**Confidence: medium-high.** Direction: termination of bipartisan presidential
control. The long process interval preserves the original legal anchors; the
effective pair itself is contemporaneous.

- **(b) Opposition admitted to presidential competition:** the National Front
  restrictions in the 1957 plebiscite and Act 1/1959, as modified by Act 1/1968,
  expired for the 1974 presidential contest. Non-coalition candidacies could compete
  and did so, ending exclusion from national executive access (S2, S35).
  **Effective: 1974.**
- **(d) Control of rulers:** mandatory Liberal–Conservative presidential alternation
  ended, removing a rule that had predetermined which party could hold executive
  continuity. This is distinct from admitting additional candidates: one concerns
  organizational access, the other the binding rotation rule (S2, S35).
  **Effective: 1974.**
- `1974 - 1974 = 0`. López Michelsen's victory only corroborates implementation.
  Later bureaucratic parity and ordinary elections do not create another episode.

### PS-COL-04 — process [1990,1991], effective pair 1990+1991, principal 1991

**Confidence: high.** Direction: broader independent representation plus transfer of
constituent authority.

- **(b) Independent/opposition representation:** Decrees 927 and 1926/1990 created
  an official national constituent vote and direct competitive election open to new
  and former insurgent political organizations. On 9 December 1990 voters elected 70
  delegates; AD M-19 and other nontraditional forces obtained real constituent
  representation (S18, S36). **Effective: 1990.**
- **(a) Authority reallocated:** the directly elected Assembly installed on
  5 February 1991 and exercised national constituent authority outside the ordinary
  congressional amendment route, culminating in the 4 July Constitution. C-544/92
  records this authority (S3, S18, S36). **Effective: 1991.**
- `1991 - 1990 = 1`. These are independent effects: inclusive selection and a new
  locus of authority. The Constitutional Court beginning work in 1992 is later
  strengthening of (a), not a second dimension used to move this episode.

### PS-COL-05 — process [2003,2006], effective pair 2004+2006, principal 2006

**Confidence: high.** Direction: executive continuity expanded while electoral
administration and representative selection were reorganized.

- **(d) Control of rulers:** Act 2/2004 article 197 replaced the one-term rule with
  permission for two presidential periods. Its capacity was immediate and survived
  review in C-1040/05; the 2006 candidacy corroborates, but does not create, the
  change (S6, S40). **Effective: 2004.**
- **(b) Representative independence/access:** Act 1/2003 required one list per party,
  legal-status and mandate thresholds, and optional preference voting. The March
  2006 congressional elections actually used these rules, changing party exclusion
  and candidate dependence on party leadership (S5, S39). **Effective: 2006.**
- **(a) Electoral administration transferred/reconstituted:** Act 1/2003 changed CNE
  nomination/composition and moved Registrador selection to the presidents of the
  three high courts after merit competition. Congress elected the new CNE in 2006
  and Carlos Ariel Sánchez was selected under the new procedure (S5, S37, S38).
  **Effective: 2006.** This is a third supporting dimension, not a separate episode.
- The threshold pair is `2006 - 2004 = 2`; (a) and (b) also became effective
  together in 2006. Election results are not dimensions. The 2003 increase in the
  existing annual party subsidy is an amount revision, not a new (c).

### PS-COL-06 — process [2015,2018], effective pair 2018+2018, principal 2018

**Confidence: medium-high.** Direction: guaranteed opposition representation and
institutionalized checking.

- **(b) Opposition access to national mandates:** Act 2/2015 article 1 granted the
  presidential and vice-presidential runners-up personal Senate and Chamber seats.
  Following the 2018 election, CNE Resolutions 1453 and 1595 implemented the rule
  for Petro and Robledo (S11, S41). **Effective: 2018.** FARC party legalization in
  2017 under Act 3/2017 independently supports (b), but guaranteed seat counts alone
  are not the basis (S12).
- **(a) Operative opposition checking:** Law 1909/2018 created national opposition
  rights to official information, legislative agenda/initiative, reply, participation
  in directing bodies and a CNE protection mechanism. CNE Resolutions 2711 and 3084
  and the November 2018 protection application show the mechanism in use; Resolution
  3134 supplied general operating rules in December (S29, S42, S43).
  **Effective: 2018.** Later congressional applications corroborate persistence.
- `2018 - 2018 = 0`; the alternative FARC start gives `2018 - 2017 = 1`. The 2015
  restoration of the presidential reelection ban is not paired because
  `2018 - 2015 = 3`, outside the rule.

## 8. Rejected structural windows

| Window | Reason for rejection |
|---|---|
| 1945–1947 | National judicial/legislative changes are (a) at most; 1947 supplies no independent representation/party/control change |
| 1949–1954 | 1949 closure is (a). Liberal electoral boycott is not a legal party ban. The 1954 communist text lacked operative regulation until 1956, and `1956 - 1953 = 3`; no valid early pair |
| 1954 suffrage | National franchise expansion qualifies formally but does not by itself change independence of representation |
| 1957 alone | Plebiscite promulgation without the 1958 congressional/party operation cannot establish effective dimensions |
| 1959–1961 | Alternation/Senate changes and overseas suffrage; no two independent operative dimensions within the window |
| 1968–1970 | Executive-legislative/emergency changes are one broad (a) complex; partial National Front dismantling and seat shares do not establish another distinct dimension |
| 1975–1979 | Voting-age expansion is not (b); 1977 invalidated Act 2 is not operative; 1978 Security Statute is (a) only; 1979 Act 1 never supplied a durable valid second dimension |
| 1985–1988 | Law 58's candidate/campaign support fails the durable permanent-party-finance test. Popular mayoral elections are subnational and excluded |
| 1992–1994 after PS-COL-04 | Constitutional Court operation strengthens (a). Law 130/1994 creates durable permanent party finance (c), but pairing it with persistence of the 1991–1992 (a) transformation would manufacture a rolling episode |
| 1994 party finance as a stand-alone claim | Beneficiaries, ordinary activity, durability and the fund/payment machinery support (c) (S20, S44), but no new different dimension in 1994; therefore no episode |
| 1996–2000 | Law 270 judicial governance is (a); extradition, property, Bogotá and sport amendments add no dimension |
| 2002–2005 | Law 734 accountability and 2004 reelection could each support one dimension at different times, but no second new effective dimension is established in 2002–2004. The 2003 party-finance increase is an amount revision of the 1994 mechanism |
| 2007–2009 | Censure, CNE adjudication and legislative replacement strengthen existing (a)/(b); no new pair independent of PS-COL-05 |
| 2011–2013 | Law 1474's new audit institutions required later appointment/operation; overseas Chamber apportionment is arithmetic representation and ordinary justice statutes are excluded |
| 2015–2017 | 2015 presidential ban (d) cannot pair with 2018 changes (`end-start = 3`). Judicial-discipline institutions also had delayed implementation; FARC legalization alone is (b) |
| 2019 | Fiscal and disciplinary checking changes remain (a); no distinct new second dimension by 2019 |
| Routine alternation throughout | Elections, incumbent defeat, succession and court judgments operating existing rules are never independent dimensions |

## 9. Annual-file construction and validation target

`data_clean/regime_structural.csv` contains 75 ordered COL rows and exactly:

`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`

- Formal positives are the 33 ledger years, with sequential RC-COL-01…33.
- Structural positives occur only in 1956 (PS-COL-01), 1958 (PS-COL-02), 1974
  (PS-COL-03), 1991 (PS-COL-04), 2006 (PS-COL-05) and 2018 (PS-COL-06).
- IDs are empty on corresponding zero rows. No rolling persistence is coded.
- Every effective pair satisfies `effective_end_year - effective_start_year <= 2`.
- The annual rows are merged into the canonical file and remain pending calibration
  review.

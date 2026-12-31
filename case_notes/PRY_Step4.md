# Paraguay (PRY) Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel. CCP supplies candidates only. Legal texts determine formal inclusion; institutional records determine operation. Elections, coups, appointments, and alternation are not independent formal events unless an accompanying act creates a qualifying general rule. No economic outcome, V-Dem, Polity, or CHISOLS classification was used.

## 1. Continuity, legal baselines, and result

PRY is one continuous country throughout 1945–2019. The opening baseline is the **1940 Constitution**, which remained formally in force through the 1946 opening, the 1947 civil war, and the repeated changes of president through 1954. The **1967 Constitution**, amended in **1977**, is the next replacement order. The 1989 coup did not itself enact a new constitution: the 1967/1977 order remained the formal baseline until the **1992 Constitution** took effect on 20 June 1992. The 2011 amendment to Article 120 is within that order.

Pre-period institutions are not redated into 1945. In particular, the 1940 Constitution, the 1942 dissolution of the Liberal Party, and the 1936 anticommunist decree are baselines. Municipal-only measures, territorial changes, rights or socioeconomic policy without a direct access/checking component, ordinary judicial and legislative procedure, technical electoral maintenance, individual succession, failed proposals, and seat arithmetic alone are excluded.

- **75 annual rows; 33 RegimeChange years and 5 StructuralChange episodes.** Formal IDs run `RC-PRY-01`–`RC-PRY-33`; structural IDs run `PS-PRY-01`–`PS-PRY-05`.
- `regime_change = 1` in **1946, 1947, 1954, 1955, 1957, 1959, 1960, 1961, 1967, 1970, 1977, 1981, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2003, 2005, 2007, 2009, 2011, 2012, 2018, and 2019**.
- `structural_change = 1` only in **1948, 1989, 1991, 1993, and 1997**.
- All **75 CCP chronology rows have explicit coverage**. Four are constitutional events (1967 new, 1977 amendment, 1992 new, 2011 amendment); the other **71 are non-events**. All four are accepted after legal-text review. Twenty-nine non-event years become positive through separate official acts or party-recognition decisions; 42 remain formal zero.
- Formal and structural measurements remain distinct. In particular, 1948 is structural without a new annual formal rule; 1997 is structural because the second dimension entered its first full annual operating cycle, not because the 1997 judicial statute created party finance.

## 2. Named source register

S1–S2 are the original CCP layers. S6, S8, S15, and S34 are used for institutional operation and historical adjudication, not as substitutes for legal anchors. Justia is used as an accessible primary-text reproduction; BACN, Congress, the Judiciary, JEM, TSJE, OAS, and official gazette reproductions supply institutional or official sources.

- **S1 — Comparative Constitutions Project, Chronology v6:** original raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). All 75 years have explicit `ccp_coverage = True`.
- **S2 — Comparative Constitutions Project, Content v3, four PRY event rows:** original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). Content and imputation fields are navigation aids only.
- **S3 — 1940 baseline:** [Constitution and promulgating Decree-Law 2242](https://paraguay.justia.com/nacionales/leyes/constitucion-nacional-del-10-de-julio-de-1940/gdoc/), especially Articles 39–44, 47, 49, 52–54, 67–85; [Global Citizenship Observatory primary PDF](https://data.globalcit.eu/NationalDB/docs/1940_Constitution.pdf).
- **S4 — 1967 Constitution and 1977 amendment:** [Georgetown PDBA primary-text reproduction](https://pdba.georgetown.edu/Constitutions/Paraguay/para1967.html), including Articles 111, 117–118, 121–170, 173–196, and the appended 25 March 1977 amendment to Article 173; [Justia reproduction](https://paraguay.justia.com/nacionales/leyes/constitucion-nacional-del-25-de-marzo-de-1967-y-su-enmienda-de-1977/gdoc/).
- **S5 — 1992 Constitution:** [OAS primary text](https://www.oas.org/juridico/spanish/mesicic2_pry_anexo3.pdf), especially Articles 3, 118–122, 173–175, 181–225, 229–230, 248–275, and 281–283; [Georgetown reproduction with final/transitional provisions](https://pdba.georgetown.edu/Constitutions/Paraguay/para1992.html).
- **S6 — TSJE historical legal compilation:** [primary reproductions of Decree-Law 15926/1946, Decree-Law 22444/1947, Decree-Law 204/1959, Law 600/1960, Law 886/1981, and Law 10/1989](https://www.portalguarani.com/detalles_museos_otras_obras.php?PqwoiflUYTeslk=MTg4MA==). The 1946 act creates the Central Electoral Board; the 1947 act governs direct selection, complete lists, party recognition, and review; Law 886/1981 includes the two-thirds premium, list dependence, abstention sanction, and party restrictions.
- **S7 — 1946 party restoration and opening:** [25 September 1946 decree lifting the Liberal Party's dissolution/proscription](https://www.portalguarani.com/efemerides/2660_el_25_de_septiembre_se_suspenden_las_actividades_del_partido_comunista_paraguayo.html); Carlos Pérez, [documented political chronology, 1946–1954](https://www.portalguarani.com/2111_carlos_perez_caceres/15090_proceso_politico_1946_1954_antecedentes_al_golpe_de_mayo_de_1954_carlos_perez_.html).
- **S8 — Party–state transformation and authoritarian persistence:** Marcial Antonio Riquelme, [*Stronismo, Golpe Militar y Apertura Tutelada*](https://www.cde.org.py/wp-content/uploads/2014/12/Stronismo-Golpe-Militar-y-apertura-tutelada.pdf), documenting Colorado–military capture from 1947, one-candidate elections, and continuity through 1954; AmeliCA, [single-party February 1948 election](https://portal.amelica.org/ameli/journal/141/1413245003/html/); [political process, 1947–1949](https://portalguarani.com/2591_saturnino_ferreira_perez/19428_proceso_politico_del_paraguay_1947_1949__por_saturnino_ferreira_perez.html).
- **S9 — 1954–1957 statutes:** [Law 245/1954 preserving Paraguayan nationality/citizenship for compelled foreign naturalization](https://paraguay.justia.com/nacionales/leyes/ley-245-dec-23-1954/gdoc/), read with 1940 Constitution Articles 39–41; [Law 294/1955, official public-information PDF](https://informacionpublica.paraguay.gov.py/public/612754-ley294-1955pdf-ley294-1955.pdf); [Law 445/1957 on submission and review of decree-laws](https://paraguay.justia.com/nacionales/leyes/ley-445-aug-12-1957/gdoc/).
- **S10 — 1961 franchise and unverified 1964 recognition candidate:** [Law 704/1961, equal political rights and obligations for women](https://paraguay.justia.com/nacionales/leyes/ley-704-jul-5-1961/gdoc/); [Ministry of Women institutional account](https://mujer.gov.py/el-legado-imborrable-a-64-anos-del-voto-femenino-en-paraguay/); Helio Vera, [historical account of the June 1962 invitation, alleged August 1964 PRF recognition, and 1967 constituent operation](https://www.portalguarani.com/574_helio_vera__/19845_el_gobierno_del_general_alfredo_stroessner__por_helio_vera.html). The later [IACHR 1978 report](https://cidh.oas.org/annualrep/78sp/sec.4b.htm) confirms only that PRF was then duly authorized under the electoral regulations. The targeted search did not recover the competent electoral authority's decision, its number, or an official/primary legal text; these records therefore do not establish a 1964 formal event under the protocol.
- **S11 — 1970 party prohibition:** [Law 209/1970](https://paraguay.justia.com/nacionales/leyes/ley-209-sep-18-1970/gdoc/), especially Article 8 penalizing membership in or support for communist parties and Article 19 replacing parts of Law 294; [BACN record](https://www.bacn.gov.py/leyes-paraguayas/2462/ley-n-209-defensa-de-la-paz-publica-y-libertad-de-las-personas).
- **S12 — 1981 judicial and electoral replacement:** [Law 879/1981, Judicial Organization Code](https://paraguay.justia.com/nacionales/leyes/ley-879-dec-2-1981/gdoc/), especially Articles 190–230 on five-year judicial appointment, eligibility, confirmation, and removal; S6 for Law 886/1981; [IACHR, legal content and actual partisan operation](https://cidh.oas.org/countryrep/Paraguay87sp/cap7.htm).
- **S13 — 1989 repeal and electoral administration:** [Law 9/1989 repealing Laws 294 and 209](https://paraguay.justia.com/nacionales/leyes/ley-9-sep-4-1989/gdoc/); S6 for Law 10/1989 on registry renewal, bipartisan nominations, party scrutiny, and electoral-board reconstruction.
- **S14 — 1989 rupture and representative operation:** Chamber of Deputies, [official institutional history: Congress dissolved and a newly elected Congress assumed on 10 May 1989](https://diputados.gov.py/pdf/breve_historia_hcd.pdf); International IDEA, [1989 electoral and institutional transition](https://www.idea.int/sites/default/files/2024-01/democracia-en-paraguay-elecciones-partidos-y-cuidadania.pdf).
- **S15 — 1990 Electoral Code:** [Law 1/1990](https://paraguay.justia.com/nacionales/leyes/ley-1-mar-2-1990/gdoc/), covering party registration, direct internal selection, national selection, proportional representation, and electoral adjudication.
- **S16 — 1991 constituent order and 1991 audit law:** BACN, [Constituent Assembly documentary record and Law 18/1991](https://informacionpublica.paraguay.gov.py/public/4077-actahtml-acta.html); [Senate resolution declaring the need for total reform](https://digestolegislativo.gov.py/archivos/file/Reforma%20Constitucional%20resoluci%C3%B3n%20senado.pdf); [Law 18 legal-content record](https://online.laley.com.py/search/document/2/5D0F8A8B-8919-11DB-99EE-00A0C9F2A1B1/); Law 95/1991 creating the Comptroller is identified by its express repeal in S17. S14 records the 1 December election and 30 December installation.
- **S17 — 1993 parliamentary and judicial checks:** [Law 137/1993 on joint investigative commissions](https://paraguay.justia.com/nacionales/leyes/ley-137-apr-7-1993/gdoc/); [JEM, Law 131/1993](https://www.jem.gov.py/wp-content/uploads/2022/06/LEY-131-1993.pdf); [Law 241/1993 regulating presidential absence/succession](https://paraguay.justia.com/nacionales/leyes/ley-241-sep-1-1993/gdoc/).
- **S18 — 1994 judicial governance and audit:** [Law 296/1994 organizing the autonomous Council of the Magistracy, nomination ternas, selection, and appointment](https://paraguay.justia.com/nacionales/leyes/ley-296-mar-22-1994/gdoc/); [Law 439/1994 amending it](https://paraguay.justia.com/nacionales/leyes/ley-439-sep-29-1994/gdoc/); [Law 276, promulgated 8 July 1994, establishing autonomous audit, appointment, reporting, and investigation](https://paraguay.justia.com/nacionales/leyes/ley-276-jul-8-1993/gdoc/). The URL's 1993 label is not the formal year: the instrument itself records final legislative action and promulgation in 1994. Council records also document its [first session in October 1994](https://cm.gov.py/wp-content/uploads/2023/09/COMPILACION-NORMAS-MISIONALES-TOMO-I.pdf).
- **S19 — 1995 judicial/electoral framework:** [Law 609/1995 organizing the Supreme Court and Constitutional Chamber](https://paraguay.justia.com/nacionales/leyes/ley-609-jun-23-1995/gdoc/); [Law 635/1995 establishing autonomous electoral justice and transferring electoral administration/adjudication](https://pdba.georgetown.edu/Electoral/Paraguay/ley635.html); [Law 679/1995 restricting party affiliation/activity of active military and police](https://pdba.georgetown.edu/Electoral/Paraguay/ley679.html); [Law 744/1995](https://pdba.georgetown.edu/Electoral/Paraguay/ley744.html); [Law 772/1995 registry renewal](https://pdba.georgetown.edu/Electoral/Paraguay/ley772.html), screened as technical. S14 records the first TSJE integration in 1995 and administration of the 1996 elections.
- **S20 — 1996 Electoral Code and durable party finance:** [Law 834/1996, official BACN text](https://www.bacn.gov.py/leyes-paraguayas/2346/ley-n-834-establece-el-codigo-electoral-paraguay); [PDBA primary reproduction](https://pdba.georgetown.edu/Electoral/Paraguay/ley834.html), especially Articles 8–33, 70–78, 241–258, and 276. Articles 70–72 create an **annual appropriation for continuing recognized parties**, separate from the electoral subsidy, distributed by TSJE within the first sixty days.
- **S21 — 1997 judicial accountability:** [Law 1084/1997 on the Jury for Prosecution of Magistrates, standing, grounds, suspension, and removal](https://www.bacn.gov.py/leyes-paraguayas/2503/ley-n-1084-regula-el-procedimiento-para-el-enjuiciamiento-y-remocion-de-magistrados-br); [JEM institutional compilation](https://www.jem.gov.py/).
- **S22 — 1998 electoral-governance amendments:** [Law 1281/1998 changing the Electoral Registry Council](https://www.bacn.gov.py/leyes-paraguayas/851/ley-n-1281-modifica-el-articulo-25-de-la-ley-n-635-95-que-reglamenta-la-justicia-electoral); S19's consolidated text records the subsequent Law 1346/1998 and the resulting party-proposed council appointed by TSJE.
- **S23 — 1999 succession:** [Law 1428/1999 supplying the general order of temporary presidential replacement](https://paraguay.justia.com/nacionales/leyes/ley-1428-may-3-1999/gdoc/). It is a general succession rule, not the individual 1999 succession itself.
- **S24 — 2000 prosecution and judicial confirmation:** [Ministry Public Organic Law 1562/2000, autonomy, functions, and appointment framework](https://www.ministeriopublico.gov.py/archivos/Archivos_pdf/La_Instituci%C3%B3n/Normativa/Ley_organica_ministerio_publico(2).pdf); [Law 1634/2000 on confirmation of judges](https://www.bacn.gov.py/leyes-paraguayas/1714/establece-el-procedimiento-para-la-confirmacion-de-los-magistrados-del-poder-judicial).
- **S25 — 2001 judicial and electoral amendments:** [Law 1752/2001 modifying JEM grounds and procedure](https://digestolegislativo.gov.py/detalles&id=4693); [JEM source page](https://www.jem.gov.py/ley-1752-2001/); [Law 1830/2001 modifying party statutes and electoral selection/administration](https://www.bacn.gov.py/leyes-paraguayas/2494/ley-n-1830-modifica-el-inciso-e-del-articulo-32-y-los-art-culos-153-154-251-254-257-y-290-y-amplia-las-disposiciones-finales-y-transitorias-de-la-ley-n-834-del-17-de-abril-de-1996-que-establece-el-c-digo-electoral-paraguayo-br).
- **S26 — 2003 removal of audit jurisdiction:** [Law 2248/2003 restricting both Tribunal of Accounts chambers to contentious-administrative cases](https://paraguay.justia.com/nacionales/leyes/ley-2248-oct-9-2003/gdoc/); Judiciary, [confirmation that the prior national-budget control mechanism operated until 2003](https://www.pj.gov.py/contenido/137-tribunal-de-cuentas/). Law 2096/2003, changing ballot photographs, is technical and excluded.
- **S27 — 2005 parliamentary checking:** [Law 2648/2005 making responses to congressional information requests mandatory and establishing veto-deadline and automatic-sanction consequences](https://paraguay.justia.com/nacionales/leyes/ley-2648-aug-18-2005/gdoc/).
- **S28 — 2007 party/electoral access:** [Law 3212/2007 creating and regulating concertaciones, candidate selection, registration, and allocation of public support](https://paraguay.justia.com/nacionales/leyes/ley-3212-may-24-2007/gdoc/). Laws 3166/2007 and 3273/2007 are screened separately as electoral administration/transitory scheduling.
- **S29 — 2009 judicial accountability and rejected emergency/court candidates:** [Law 3759/2009 replacing the JEM procedure and repealing Laws 1084/1997 and 1752/2001](https://www.bacn.gov.py/leyes-paraguayas/1386/ley-n-3759-regula-el-procedimiento-para-el-enjuiciamiento-y-remocion-de-magistrados-y-deroga-las-leyes-antecedentes-br); [Law 3986/2010 adding notification/public access to constitutional decisions](https://paraguay.justia.com/nacionales/leyes/ley-3986-apr-30-2010/gdoc/); [Law 3994/2010 declaring a geographically limited state of exception](https://paraguay.justia.com/nacionales/leyes/ley-3994-apr-24-2010/gdoc/).
- **S30 — 2011 constitutional amendment and electoral change:** [Decree 7671 ordering publication of Amendment 1 to Article 120](https://aceproject.org/ero-en/regions/americas/PY/paraguay-decreto-7671-de-reforma-a-la-constitucion); [congressional amendment text](https://silpy.congreso.gov.py/descarga/ley-134719); [BACN constitutional-modification record](https://www.bacn.gov.py/conoce-tu-ley/5237/modificaciones-de-la-constituci-n-nacional); [Law 4584/2011 amending Electoral Code Articles 247 and 258 for the 2013 elections](https://www.bacn.gov.py/leyes-paraguayas/1267/ley-n-4584-modifica-los-art-culos-247-y-258-de-la-ley-n-834-96-que-establece-el-c-digo-electoral-paraguayo-modificados-por-ley-n-3-166-07-que-modifica-los-art-culos-106-170-246-247-248-y-258-de-la-ley-n-834-96-que-establece-el-c-digo-electoral-paraguayo-br).
- **S31 — 2012 political finance:** [Law 4743/2012, official BACN text](https://www.bacn.gov.py/leyes-paraguayas/1198/ley-n-4743--regula-el-financiamiento-poltico), promulgated 22 October 2012, revising party/campaign accounting, annual public contributions, conditions, and controls; [TSJE institutional explanation](https://www.tsje.gov.py/financiamiento-politico-en-paraguay-1).
- **S32 — 2018 finance revision:** [Law 6167/2018, official BACN text](https://www.bacn.gov.py/leyes-paraguayas/8683/ley-n-6167-modifica-varios-articulos-de-la-ley-n-8341996-), promulgated 18 September 2018, modifying the Electoral Code and Law 4743/2012.
- **S33 — 2019 preference representation:** [Law 6318/2019, official BACN text](https://www.bacn.gov.py/leyes-paraguayas/8850/ley-n-6318-modifica-la-ley-n-83496-que-establece-el-codigo-electoral-paraguayo-modificado-por-la-ley-n-316607-que-modifica-los-articulos-106-170-246-247-248-y-258-de-la-ley-n-83496-que-establece-el-codigo-elec), introducing closed but **unblocked** lists, preference votes, preference-based reordering, and D'Hondt allocation, applicable from the immediately following elections.
- **S34 — Operation and review of party finance:** Line Bareiro and Carmen Echauri, [UNAM/International IDEA/OAS study of annual party operating support, TSJE distribution, recurring appropriations, arrears, and audit](https://archivos.juridicas.unam.mx/www/bjv/libros/7/3014/19.pdf); [OAS 2005 electoral-finance review](http://www.oas.org/sap/publications/2005/fiapp/regimen_financiero/doc/pbl_regimen_005_05_spa.pdf); [Law 1019/1996 budget-cycle record](https://paraguay.justia.com/nacionales/leyes/ley-1019-dec-31-1996/gdoc/). These distinguish recurring ordinary party support from candidate reimbursement.

## 3. National-scope application and dating

A formal year requires a new general rule directly governing national voting/candidacy, party registration or competition, durable public party finance, national selection/tenure/succession, national emergency/decree authority, or institutional checking. Mixed criminal or administrative statutes qualify only through a substantive political component. Law 209/1970 qualifies through Article 8's direct prohibition of party membership and support, not through its ordinary offenses.

Promulgation controls RegimeChange. StructuralChange instead uses operative dates. The discrepancy surrounding Law 276 is resolved by its own promulgation clause: **1994**, notwithstanding frequent “276/93” citations and a 1993-containing Justia URL. The 1992 Constitution is coded in 1992, when the Constituent Assembly sanctioned and promulgated it. The 2011 amendment is accepted through its official publication decree.

Voting rights alone are not relabelled as structural representation. Likewise, the 1961 franchise law is formal but not automatically dimension (b). Candidate quotas, seat totals, premiums, apportionment, and party shares alone are not structural dimensions. Annual finance under Articles 70–72 of Law 834/1996 is dimension (c) because the beneficiaries are continuing parties, support concerns ordinary/permanent organization, the entitlement is rule-based and durable, and appropriations/distribution/audit actually operated.

## 4. Accepted formal-event ledger

“Non-event” below means the supplied CCP chronology explicitly records no constitutional event. The cited act independently supplies the qualifying rule. Multiple acts in one year collapse into one ID.

| ID | Year | CCP status | Qualifying act(s) and national content | Sources |
|---|---:|---|---|---|---|
| RC-PRY-01 | 1946 | Non-event | Decree-Law 15926 created the Central Electoral Board, its appointment, tenure, supervision, and electoral review; the 25 September decree restored the Liberal Party's legal political activity. | S1, S6, S7 |
| RC-PRY-02 | 1947 | Non-event | Decree-Law 22444 replaced national presidential/Chamber selection, party recognition and judicial appeal, complete-list PR, succession, and electoral-board rules. The renewed application of anticommunist restrictions is operative evidence for the later party–state finding, not a second annual ID. | S1, S6, S7, S8 |
| RC-PRY-03 | 1954 | Non-event | Law 245 preserved nationality and citizenship of Paraguayans compelled by a country of residence to naturalize there; read with Articles 39–41 of the 1940 Constitution, this directly preserved national electoral eligibility rather than changing foreign affairs alone. | S1, S3, S9 |
| RC-PRY-04 | 1955 | Non-event | Law 294 criminalized dissemination of communist doctrine and specified organizational activity/support, directly restricting national party and political access despite its broader criminal content. | S1, S9 |
| RC-PRY-05 | 1957 | Non-event | Law 445 changed the timing, submission, continued force, suspension, and legislative review of executive decree-laws under Article 54. | S1, S3, S9 |
| RC-PRY-06 | 1959 | Non-event | Decree-Law 204 replaced the national electoral statute, including suffrage, candidacy, party lists, national selection, and administration. | S1, S6 |
| RC-PRY-07 | 1960 | Non-event | Law 600 approved and modified the 1959 statute, establishing national selection, party recognition, list dependence, and allocation rules used in subsequent national elections. | S1, S6, S8 |
| RC-PRY-08 | 1961 | Non-event | Law 704 recognized the same political rights and obligations for women as for men, directly extending national suffrage and eligibility. | S1, S10 |
| RC-PRY-09 | 1967 | New, evntid 774 | The 25 August Constitution replaced the national order: bicameral Congress, selection and tenure, executive/decree/emergency powers, judicial appointment/removal, party access, and national checks. | S1, S2, S4 |
| RC-PRY-10 | 1970 | Non-event | Law 209 Article 8 penalized membership in and material support for communist parties and replaced parts of Law 294; it directly governed party competition. | S1, S11 |
| RC-PRY-11 | 1977 | Amendment, evntid 1555 | The 25 March amendment replaced Article 173's one-additional-term limit with unrestricted presidential reelection. | S1, S2, S4 |
| RC-PRY-12 | 1981 | Non-event | Law 879 replaced judicial organization, appointment/eligibility, five-year terms, confirmation, and removal; Law 886 replaced national selection, party registration/restriction, list dependence, electoral review, and allocation. | S1, S6, S12 |
| RC-PRY-13 | 1989 | Non-event | Law 9 repealed the party-control provisions of Laws 294 and 209; Law 10 reconstituted electoral registration and board membership with party scrutiny and sanctions. The coup itself is not the formal anchor. | S1, S6, S13 |
| RC-PRY-14 | 1990 | Non-event | Law 1 replaced the Electoral Code, including party formation/registration, direct internal selection, independent candidacy, national PR selection, and electoral adjudication. | S1, S15 |
| RC-PRY-15 | 1991 | Non-event | Law 18 governed election, eligibility, installation, and authority of the National Constituent Assembly; Law 95 created the national Comptroller. Substantive Code amendments collapse here; deadline-only amendments do not. | S1, S16, S18 |
| RC-PRY-16 | 1992 | New, evntid 775 | The 20 June Constitution replaced national access, legislative/executive/judicial authority, checking, emergency, referendum, electoral justice, and absolute presidential non-reelection rules. Electoral amendments 39/1992 and 75/1992 collapse here; Law 72/1992 apportionment alone is not needed. | S1, S2, S5, S15 |
| RC-PRY-17 | 1993 | Non-event | Law 131 implemented judicial prosecution/removal; Law 137 supplied coercive evidence and reporting powers to joint congressional investigative commissions; Law 241 regulated national executive replacement. | S1, S17 |
| RC-PRY-18 | 1994 | Non-event | Law 296 organized autonomous judicial nomination, evaluation, appointment, and tenure; Law 439 amended it; Law 276 created an autonomous national audit mechanism with legislative reporting and investigative authority. | S1, S18 |
| RC-PRY-19 | 1995 | Non-event | Law 609 organized the Supreme Court and its Constitutional Chamber; Law 635 created autonomous electoral justice and transferred administration/adjudication; Law 679 changed party-affiliation rights of active military/police; Law 744 amended electoral justice. | S1, S19 |
| RC-PRY-20 | 1996 | Non-event | Law 834 replaced party formation, internal selection, national electoral selection, adjudication, public campaign support, and **recurring annual party-organizational finance**. | S1, S20 |
| RC-PRY-21 | 1997 | Non-event | Law 1084 replaced JEM appointment, standing, grounds, procedure, suspension, and removal of judges/prosecutors. | S1, S21 |
| RC-PRY-22 | 1998 | Non-event | Laws 1281 and 1346 changed the composition and appointment of the permanent Electoral Registry Council and its relationship to parties and TSJE. | S1, S19, S22 |
| RC-PRY-23 | 1999 | Non-event | Law 1428 supplied the general temporary presidential replacement order following the Vice President, Senate President, Chamber President, and Supreme Court President. | S1, S23 |
| RC-PRY-24 | 2000 | Non-event | Law 1562 established the Ministry Public's functional/administrative autonomy, public prosecution, and appointment/accountability; Law 1634 established judicial confirmation procedures. | S1, S24 |
| RC-PRY-25 | 2001 | Non-event | Law 1752 changed JEM grounds and procedure; Law 1830 changed party-statute and national electoral rules. Electronic-voting Law 1825 is not needed. | S1, S25 |
| RC-PRY-26 | 2003 | Non-event | Law 2248 removed the Tribunal of Accounts' existing national-budget control jurisdiction and confined both chambers to contentious-administrative adjudication, a substantive reduction of checking capacity. | S1, S26 |
| RC-PRY-27 | 2005 | Non-event | Law 2648 made responses to congressional information requests compulsory and created operative consequences for veto inaction and delayed legislative sanction. | S1, S27 |
| RC-PRY-28 | 2007 | Non-event | Law 3212 created concertaciones as a new form of party-electoral organization, registration, candidate selection, and access to public support. | S1, S28 |
| RC-PRY-29 | 2009 | Non-event | Law 3759 replaced the general JEM prosecution/removal regime and expressly repealed the 1997 and 2001 predecessors. Other electoral/technical measures are not needed. | S1, S29 |
| RC-PRY-30 | 2011 | Amendment, evntid 3971 | Amendment 1 extended elector status under Article 120 to Paraguayan citizens resident abroad; Law 4584 separately changed Electoral Code selection rules applicable to the 2013 elections. | S1, S2, S30 |
| RC-PRY-31 | 2012 | Non-event | Law 4743 replaced substantial political-finance accounting, contribution, expenditure, annual-support, disclosure, and control rules. | S1, S31 |
| RC-PRY-32 | 2018 | Non-event | Law 6167 modified party/campaign finance and Electoral Code rules, including the continuing annual-support mechanism and its conditions/controls. | S1, S32 |
| RC-PRY-33 | 2019 | Non-event | Law 6318 replaced blocked list ordering with preference voting and preference-based reordering for national and other collegial offices, directly changing representatives' dependence on party order. | S1, S33 |

All other years have `regime_change = 0`.

## 5. Complete CCP-event disposition

| CCP event | Disposition |
|---|---|
| 1967 new, evntid 774 | **Accepted — RC-PRY-09:** the official text replaces the 1940 national constitutional order. |
| 1977 amendment, evntid 1555 | **Accepted — RC-PRY-11:** the appended amendment text removes the one-additional-term restriction on presidential continuity. |
| 1992 new, evntid 775 | **Accepted — RC-PRY-16:** sanction and promulgation on 20 June 1992 establish the replacement order. |
| 2011 amendment, evntid 3971 | **Accepted — RC-PRY-30:** Article 120's elector definition is extended to citizens resident abroad; the publication decree confirms the formal year. |

There are no CCP amendment/new/suspension/reinstatement rows omitted. CCP's four content records do not screen the statutory candidates, which were independently reviewed as detailed below.

## 6. Complete CCP non-event statutory screen and rejected formal candidates

Every one of the 71 non-event years was screened for national electoral, party/finance, judicial/checking, emergency, and parliamentary instruments. “Accepted” points to the ledger rather than duplicating its legal analysis. Years without a listed candidate were checked against the annual legal compilations and institutional histories; ordinary appropriations, treaties, policy, ministry organization, local acts, appointments, and elections supplied no qualifying act.

| Year | Determination after direct screen |
|---:|---|
| 1945 | **Zero.** Decree-Law 9484 and related municipal measures are local-only; no new national rule established. |
| 1946 | **Accepted — RC-PRY-01.** |
| 1947 | **Accepted — RC-PRY-02.** |
| 1948 | **Zero.** The single-party election and presidential succession implement existing rules; no new general act established. |
| 1949 | **Zero.** Repeated coups and the March dissolution of the Chamber under pre-existing Article 53 do not create a new general rule. |
| 1950 | **Zero.** No qualifying national act identified; emergency persistence is not a new rule. |
| 1951 | **Zero.** PRF's organizational creation is not a state legal act; no qualifying national instrument identified. |
| 1952 | **Zero.** No qualifying national act identified. |
| 1953 | **Zero.** Law 200 merely appointed a commission to draft women's civil-rights legislation; it did not enact political access. |
| 1954 | **Accepted — RC-PRY-03.** The coup itself and individual succession are excluded. |
| 1955 | **Accepted — RC-PRY-04.** |
| 1956 | **Zero.** Military rank/honors and administrative measures do not alter national authority. |
| 1957 | **Accepted — RC-PRY-05.** |
| 1958 | **Zero.** The single-candidate election operates existing rules. |
| 1959 | **Accepted — RC-PRY-06.** The Chamber's dissolution is not relabelled as a new statute. |
| 1960 | **Accepted — RC-PRY-07.** Extension/lifting of an existing state of siege is not a separate new general rule. |
| 1961 | **Accepted — RC-PRY-08.** |
| 1962 | **Zero.** Stroessner's June invitation to opposition groups and factional negotiations are not a newly identified general act; operation of Law 600 supplies implementation evidence only. |
| 1963 | **Zero.** National elections implement Law 600; treaty ratification concerning women's political rights is not a new domestic electoral statute. |
| 1964 | **Zero for insufficient legal verification.** Helio Vera's historical account reports PRF legalization in August 1964, and later IACHR records confirm that PRF was authorized under electoral regulations, but the targeted search recovered neither the competent electoral authority's recognition decision or decision number nor an official/primary legal text. The candidate is therefore excluded rather than accepted on secondary evidence alone. |
| 1965 | **Zero.** Law 1088 modifies voter proof, polling-station logistics, ballots, urns, and registry transcription; it is technical electoral maintenance. |
| 1966 | **Zero.** Decree 18270 declares the need for constitutional reform but does not itself change selection, authority, or tenure. |
| 1968 | **Zero.** Elections under the 1967 Constitution and congressional insignia/administrative acts do not create a new general rule. |
| 1969 | **Zero.** Ordinary public administration, local monuments, and repression under existing emergency rules are excluded. |
| 1970 | **Accepted — RC-PRY-10.** |
| 1971 | **Zero.** Law 284 concerns judicial fees, not judicial authority or checking. |
| 1972 | **Zero.** No qualifying national act identified. |
| 1973 | **Zero.** Law 426 establishes territorial division; boundaries are excluded. |
| 1974 | **Zero.** No qualifying national act identified. |
| 1975 | **Zero.** No qualifying national act identified; judicial-fee revisions are routine administration. |
| 1976 | **Zero.** Law 590 supplies one-off installation/functioning rules for the already convened Constituent Assembly; it is transitional implementation rather than a new continuing general rule. The operative 1977 amendment controls. Law 588 concerns a monument. |
| 1978 | **Zero.** The election operates the amended 1977 rule; postal/treaty and fund legislation is not political authority. |
| 1979 | **Zero.** Judicial fees, banking, and social-policy measures are excluded. |
| 1980 | **Zero.** Law 838 updates judicial pensions, not appointment, tenure, or checking. |
| 1981 | **Accepted — RC-PRY-12.** |
| 1982 | **Zero.** No qualifying national act identified; Law 886/1981 remains the governing electoral statute. |
| 1983 | **Zero.** Elections and limited return from exile do not create a new general rule. |
| 1984 | **Zero.** Law 1066 changes territorial division; boundary maintenance is excluded. |
| 1985 | **Zero.** Law 1110 concerns judicial notifications and procedure, not a national checking allocation. |
| 1986 | **Zero.** Law 1210 makes a transitory technical amendment to Law 886; no substantive access/selection change established. |
| 1987 | **Zero.** Law 1261 changes chamber seat totals (arithmetic alone); Law 1301 protects party names/symbols and associated enforcement without a substantive change in access, representative selection, or authority. |
| 1988 | **Zero.** Law 1337 is the ordinary Civil Procedure Code; the election is routine operation of existing rules. |
| 1989 | **Accepted — RC-PRY-13.** |
| 1990 | **Accepted — RC-PRY-14.** Technical identity-card measures do not independently qualify. |
| 1991 | **Accepted — RC-PRY-15.** Laws 1 and 54 are transitory deadlines/technical amendments; the direct local-election innovations are not needed. |
| 1993 | **Accepted — RC-PRY-17.** Law 153 creates an emergency committee but is disaster administration rather than a new emergency allocation. Electoral Law 154 is screened but not needed. |
| 1994 | **Accepted — RC-PRY-18.** Law 317 regulates intervention in subnational governments and Law 426 departmental government; both are local-only. |
| 1995 | **Accepted — RC-PRY-19.** Law 772 registry renewal and judicial-fee measures are technical/routine. |
| 1996 | **Accepted — RC-PRY-20.** Law 860's ordinary court organization is not needed; Law 834 controls. |
| 1997 | **Accepted — RC-PRY-21.** The ordinary Penal Code and financial statutes are excluded. |
| 1998 | **Accepted — RC-PRY-22.** Law 1376 creates a Judicial School, a training institution rather than a new checking capacity. |
| 1999 | **Accepted — RC-PRY-23.** Law 1535 is financial administration; the actual presidential succession is excluded as an individual event. |
| 2000 | **Accepted — RC-PRY-24.** Congressional approval of an existing state of exception is operative history, not a separate new general power. |
| 2001 | **Accepted — RC-PRY-25.** Law 1825 establishes electronic voting in selected municipalities and suspends procedural provisions; it is technical/local implementation. |
| 2002 | **Zero.** Law 1975 changes registry deadlines/administration; financial stabilization and administration are excluded. |
| 2003 | **Accepted — RC-PRY-26.** Law 2096 ballot photographs and judicial-district creation are technical/ordinary administration. |
| 2004 | **Zero.** Laws 2450/2460 concern municipal tenure; Law 1983 concerns Council designation procedure; judicial-district creation and emergency declarations are not new national general rules. |
| 2005 | **Accepted — RC-PRY-27.** Registry/identity amendments, judicial districts, and disaster-emergency agencies are excluded. |
| 2006 | **Zero.** Laws 2858 and 3017 concern registry maintenance and electronic-ballot implementation; Law 2952 concerns audit personnel/administration. |
| 2007 | **Accepted — RC-PRY-28.** Law 3273 suspends electoral provisions transitorily and Law 3166 changes election logistics; they do not independently qualify. |
| 2008 | **Zero.** Law 3528 regulates presentation of legislative bills but does not substantively alter checking or lawmaking authority; library/administrative measures are excluded. The presidential alternation operates existing rules. |
| 2009 | **Accepted — RC-PRY-29.** Law 3872 concerns application of voting rules; regional/disaster/health emergencies do not establish a new general national political power. |
| 2010 | **Zero.** Law 3986 adds notification and public access to constitutional decisions without changing jurisdiction or standing; Law 3994 invokes emergency authority in named departments rather than creating a new general power. The Municipal Organic Law is local-only. |
| 2012 | **Accepted — RC-PRY-31.** President Lugo's impeachment operated the existing constitutional mechanism and supplies no new rule or dimension. |
| 2013 | **Zero.** Ordinary elections and treaty/protocol approvals do not change national political rules. |
| 2014 | **Zero.** Law 5376 modifies electoral allocation/administration without a demonstrated change in exclusion or representative independence; information/access and development statutes are policy/administration. |
| 2015 | **Zero.** No qualifying national act identified; ordinary budget and administrative measures are excluded. |
| 2016 | **Zero.** Police, labor, tax, and administrative amendments do not directly alter national political access or authority. |
| 2017 | **Zero.** The proposed presidential-reelection constitutional amendment failed and never entered into force; no enacted general replacement was identified. |
| 2018 | **Accepted — RC-PRY-32.** |
| 2019 | **Accepted — RC-PRY-33.** Other disability, procurement, tax, and administrative statutes are excluded. |

Ordinary elections, court judgments under existing jurisdiction, appointments, government formation, and individual succession throughout are used only as operative evidence where expressly stated.

## 7. Accepted StructuralChange episodes

### PS-PRY-01 — process [1946,1948], principal year 1948

**Effective pair: (c) 1947 + (b) 1948. Confidence: medium-high. Direction: Colorado party–state capture followed by exclusion of independent national representation. Window: `1948-1947 = 1`.**

- **(c) Party–state relationship — institutional/legal anchor:** the January 1947 replacement of the coalition government by a Colorado–military government, renewed application of Decree 5484's anticommunist restrictions, and the post-civil-war organizational settlement. The 1947 electoral decree then conditioned legal party participation (S6–S8).
- **Effective evidence:** in 1947 Colorado captured the executive and its alliance with the armed forces; opposition parties were driven underground/exile and the requirement of Colorado affiliation for public and military careers began in this period, before Stroessner (S7, S8).
- **(b) Independence/form of representation — legal anchor:** Decree-Law 22444 established party recognition and national list selection, but actual access was restricted to the ruling organization (S6).
- **Effective evidence:** the **15 February 1948** national election had only ANR/Colorado participation. This operative exclusion, not the resulting seat share, establishes the end of independent competition for national mandates (S8).
- **Review sensitivity:** treating the cabinet change alone as a coup would be insufficient. The episode requires the documented durable party–state capture in 1947 plus the actual single-party national election in 1948. The 1946 Liberal restoration and electoral-board creation show the preceding opening but are not recycled as a second dimension.

### PS-PRY-02 — process [1989,1989], principal year 1989

**Effective pair: (a) 1989 + (b) 1989. Confidence: high. Direction: restoration of elected legislative authority and independent opposition representation after the coup. Window: zero years.**

- **(a) Displacement and reconstitution of legislative authority — institutional/legal anchor:** the February 1989 dissolution/convocation instruments operated against the existing Congress under the 1967 order; the ensuing election supplied a reconstituted national legislature (S4, S14).
- **Effective evidence:** the old Congress was dissolved in February; following the **1 May** election, a new Congress assumed on **10 May 1989** and operated with genuine opposition (S14).
- **(b) Independent representation — legal anchors:** the government's legalization of previously excluded noncommunist opposition and the existing Law 886 selection rules governed the May election; Law 9/1989 subsequently repealed Laws 294/209 and Law 10 reconstituted electoral registration and party scrutiny (S6, S13).
- **Effective evidence:** PLRA and other independent organizations competed through their own leadership and obtained national representation in May; the September repeal removed the continuing statutory basis of ideological party control (S13, S14).
- **Scope:** the result is not inferred from Rodriguez's vote share. The communist organization remained excluded at the May election, which is why the finding is renewed independent opposition representation rather than completed universal party inclusion.

### PS-PRY-03 — process [1990,1991], principal year 1991

**Effective pair: (b) 1991 + (a) 1991. Confidence: medium-high. Direction: direct plural constituent representation and operative constituent authority. Window: zero years.**

- **(b) Independence/form of representation — legal anchors:** Law 18/1991, together with Law 1/1990, governed direct election, eligibility, party/independent participation, installation, and functioning of 198 national constituent representatives (S15, S16).
- **Effective evidence:** competing parties and a new independent movement actually contested the **1 December 1991** national constituent election. The new representative channel, not the resulting ANR seat share, supplies (b) (S14, S16).
- **(a) Constituent authority — legal anchor:** Law 18 and the Senate's total-reform resolution constituted a body independent for the specific task of replacing the national Constitution (S16).
- **Effective evidence:** the Assembly installed on **30 December 1991**, organized, deliberated, and exercised that authority through the 1992 constitutional text (S5, S14, S16).
- **Alternative/review sensitivity:** a reviewer who treats a one-off constitution-making body as lacking a transformation of effective political authority would reject (a) and the episode. The retained reading is supported by its actual independent constituent operation, not by calling the election both dimensions indiscriminately. Local innovations in May 1991 are excluded.

### PS-PRY-04 — process [1992,1993], principal year 1993

**Effective pair: (d) 1992 + (a) 1993. Confidence: high. Direction: restored electoral control of presidential continuity and operative constitutional checking. Window: `1993-1992 = 1`.**

- **(d) Capacity to control rulers — legal anchor:** 1992 Constitution Article 229 imposed a five-year term and barred presidential and vice-presidential reelection **in any case**, replacing the unrestricted reelection established in 1977; the transitional provision counted the current period (S4, S5).
- **Effective evidence:** the prohibition was self-executing on **20 June 1992**, immediately removing the incumbent's legal capacity for another term. No later defeat is needed (S5, S14).
- **(a) Reconstituted legislative/checking authority — legal anchor:** the 1992 Constitution established bicameral selection, interpellation, investigation, impeachment, judicial appointment/review, autonomous electoral justice, and audit institutions (S5).
- **Effective evidence:** voters elected the new constitutional institutions in **May 1993**, the newly elected Congress and President assumed their authority in 1993, and Congress was no longer composed under the coup-era settlement. Laws 131 and 137 implemented judicial and investigative checking (S14, S17).
- **Alternative endpoint:** the legal term prohibition remains 1992. If only formal promulgation of all checking provisions were counted, the pair would also collapse in 1992, but the retained operative date is the actual 1993 assumption of the reconstituted institutions. No structural flag is placed in both years.

### PS-PRY-05 — process [1995,1997], principal year 1997

**Effective pair: (a) 1996 + (c) 1997. Confidence: medium. Direction: operative autonomous electoral checking followed by durable integration of permanent parties into ordinary public finance. Window: `1997-1996 = 1`.**

- **(a) Electoral administration/adjudication removed from executive control — legal anchors:** 1992 Constitution Articles 273–275 and Law 635/1995 created autonomous electoral justice, transferred the old Central Electoral Board's assets/functions, and gave TSJE supreme electoral administration/adjudication and party-finance control (S5, S19).
- **Effective evidence:** the first TSJE integration occurred in 1995; the new institution actually administered and adjudicated the **1996 elections**, replacing the prior executive-controlled machinery (S14, S19).
- **(c) Permanent party–state finance — legal anchor:** Law 834/1996 Articles 70–72 gave continuing recognized parties an annual ordinary contribution in addition to election subsidies, required an annual national appropriation, and assigned distribution to TSJE (S20).
- **Effective evidence:** **1997** is the first full annual appropriation/distribution cycle under Law 1019/1996 and the new Code. The rule concerned permanent organizations' ordinary bureaucracy/infrastructure, was durable and formula-based, and operated through recurring appropriations, TSJE distribution, accounting, and audit; later research documents both transfers and arrears (S20, S34).
- **Alternative and limitation:** the formal legal entitlement arose in 1996. A reviewer treating that self-executing entitlement as sufficient operation would use **1996**, `1996-1996 = 0` if the Court's legal capacity is used, or `1996-1995 = 1` if first integration is used. A reviewer requiring a documented audit/payment rather than the first annual cycle could use **1998**, paired with operative TSJE in 1996 (`2` years). The retained **1997** date follows the first full annual operating cycle and avoids assuming that campaign reimbursement proves permanent integration.

## 8. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1946 | Authoritarian baseline, Liberal restoration, Central Electoral Board | The opening supports party access, but the Board remained executive-appointed and no different second effective dimension is established. No episode. |
| 1947–1949 | Party–state capture, single-party election, coups, 1949 Chamber dissolution | PS-PRY-01 uses (c) 1947 + (b) 1948. The 1949 dissolution under existing Article 53 is at most (a); it cannot reuse prior capture/exclusion to create a rolling 1949 episode. |
| 1950–1953 | Repeated presidents and one-party rule | Individual succession and persistence only; no new effective pair. |
| 1954–1955 | Stroessner coup, Law 294 | The Colorado–military party–state relationship and opposition exclusion already operated from 1947–1948. The coup changes the ruler and Law 294 strengthens existing exclusion; no new different dimension established. |
| 1957–1960 | Decree-law review, new electoral statutes, 1959 Chamber dissolution | Decree review and dissolution are at most (a). Electoral-law replacement does not by itself prove a newly independent representative channel; no qualifying second dimension. |
| 1961–1965 | Women's franchise, controlled opposition admission, PRF recognition | Franchise expansion is formal access but not automatically structural (b). Opposition admission is (b), but no independent new (a), (c), or (d) within two years is shown; 1960 electoral machinery is too distant from 1964. |
| 1967–1968 | New bicameral Constitution, PLR legalization, 1968 election | The new legislature supports (a), but additional controlled party admission continues the existing restricted pluralism. Creating and electing the Senate is not split into two independent dimensions. No episode. |
| 1970–1973 | Law 209 party prohibition, elections | One strengthened exclusion dimension (b); no independent new checking or ruler-control change. |
| 1976–1978 | Constituent implementation and 1977 unrestricted reelection | Only (d) is substantively new and immediately operative. The one-off constituent procedure is not another dimension; the 1978 election is operation, not a second dimension. |
| 1981–1983 | Judicial organization, Law 886 premium/lists/party restrictions, 1983 election | Judicial/checking and party/representation effects remain within existing authoritarian allocation; no newly effective different pair is shown. Seat premium and seat shares alone are excluded. |
| 1989–1990 | Coup/election, Law 9, Law 10, Law 1/1990 | PS-PRY-02 is complete in 1989. The 1990 Code strengthens electoral administration and representation but cannot reuse the completed transformation to manufacture another event. |
| 1991–1992 | Elected Constituent Assembly and new Constitution | PS-PRY-03 uses actual constituent representation/authority in 1991. The later Constitution is not used to move that pair; PS-PRY-04 instead starts with its independent 1992 term prohibition. |
| 1992–1994 | Constitution, 1993 institutions, Council and Comptroller | PS-PRY-04 is complete with (d) 1992 + (a) 1993. Council and Comptroller operation in 1994 repeats (a), not a new second dimension. |
| 1995–1998 | TSJE, annual party finance, JEM, registry amendments | PS-PRY-05 uses (a) 1996 + (c) 1997. JEM and registry reforms repeat (a); later payment/audit persistence cannot create annual episodes. |
| 1999–2001 | Presidential succession, Ministry Public, judicial confirmation/JEM | The general succession rule is not a new term-control dimension (d). Prosecutorial and judicial changes are (a); no independent representation/party/ruler-control change is established. |
| 2002–2004 | Registry amendments, 2003 Tribunal of Accounts restriction, local tenure | Registry and local measures are excluded. The 2003 reduction of audit jurisdiction is only (a), with no second dimension. |
| 2005–2008 | Parliamentary deadlines, concertaciones, electronic voting, 2008 alternation | Parliamentary checking is (a). Concertación registration/access is not by itself a changed representative relationship (b); ordinary alternation in 2008 is not a dimension. |
| 2009–2012 | JEM replacement, 2010 emergency/court publicity, overseas electors, 2012 finance | JEM is repeated (a); overseas elector status is not (b); Law 4743 strengthens an already operating (c) relationship. The 2012 impeachment uses existing authority. No pair. |
| 2013–2017 | Elections, electoral maintenance, failed reelection proposal | Routine operation and failed proposals supply no new dimension. |
| 2018–2019 | Finance revision and unblocked preference lists | Law 6167 revises an existing (c) relationship rather than creating or ending durable party integration. Law 6318 supplies a strong candidate (b), but no different new effective dimension within two years; persistence of finance cannot complete the pair. |

All remaining windows have at most one new supported dimension, repeat checking or party–state persistence, involve excluded local/technical/policy content, or fail `effective_end_year-effective_start_year <= 2`.

## 9. Annual-file construction, validation target, and interpretation

`data_clean/regime_structural.csv` has exactly `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id` and 75 ordered PRY rows for 1945–2019.

- `regime_change = 1` for the 33 ledger years, with sequential `RC-PRY` IDs; all other formal IDs are blank.
- `structural_change = 1` only for the five principal years, with sequential `PS-PRY` IDs; all other structural IDs are blank.
- Multiple acts in one year collapse into one annual ID.
- Formal one means a new qualifying national rule. Structural one means the second different effective dimension of a specified episode became operative that year. Neither variable scores democracy or measures persistence.

### Review-sensitive judgments

1. **1954 nationality/franchise link:** Law 245 is included because the 1940 Constitution ties suffrage to citizenship and the statute directly prevents loss of that eligibility. A narrower nationality-only reading would remove RC-PRY-03.
2. **1964 PRF recognition excluded:** the historical account and later evidence of PRF's authorized status do not identify the competent authority's recognition decision or an official/primary legal text. The year is therefore zero; any future archival recovery should identify the actual instrument before reconsideration.
3. **1976 exclusion:** Law 590 is excluded as one-off constituent implementation; this prevents a formal event based solely on preparation for the 1977 amendment.
4. **1998 electoral registry:** Laws 1281/1346 are included because they reallocate a permanent national governance function and its appointment relationship, not because they alter technical registry details.
5. **2003 negative checking change:** Law 2248 qualifies by removing existing national-budget control jurisdiction; direction toward weaker checking does not affect formal inclusion.
6. **2005 parliamentary deadlines:** Law 2648 is substantive because it compels responses and changes the legal consequences of inaction, unlike routine internal scheduling.
7. **PS-PRY-01:** durable Colorado–military capture in 1947 and the actual single-party 1948 national election are independently required; repeated coups alone would not suffice.
8. **PS-PRY-03:** the elected Constituent Assembly supplies distinct representation and operative constituent-authority dimensions. Rejecting independent constituent authority would remove the 1991 episode.
9. **PS-PRY-05:** 1997 is the first full annual finance cycle. Alternatives are 1996 for immediate legal entitlement and 1998 for a payment/audit-based operational threshold. The episode does not rest on candidate reimbursement or a one-off grant.
10. **2018–2019 rejection:** revised permanent finance is not reused as a new (c) to pair with the 2019 preference-vote transformation; this prevents a rolling episode from persistence.

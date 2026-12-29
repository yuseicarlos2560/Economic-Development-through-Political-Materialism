# Haiti (HTI) — Step 4: RegimeChange and StructuralChange, 1945–2019

**Status:** calibration pending user review. The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel.

## 1. Continuity and legal baseline

HTI is one continuous country throughout the 75 annual rows, 1945–2019. The pre-period baseline is the **1935 Constitution as revised in 1939 and 1944**. It supplied the national executive, bicameral legislature, primary-election rules, succession and judicial checks. The January 1946 Military Executive Committee, the 1946, 1950, 1957, 1964, 1971, 1983 and 1987 constitutional orders, the 1958 and recurring full-powers statutes, the Duvalier orders, military and interim governments, the 1988 abrogation and 1989 restoration, the 1991–1994 de facto order, the 2004–2006 transition, and the authentic 2012 amendment are successive legal orders of that same country. None creates a new panel country or redates the baseline into 1945.

Formal years follow promulgation, publication or the act's legally conditioned entry into force. Structural years follow actual operation. The 2011 publication was annulled; the authentic constitutional text was published on 19 June 2012. The 1987 Constitution remains the reference order through 2019, with the 1988–1989 suspension, the de facto 1991–1994 displacement and the 2004–2006 transition treated as effective-power questions rather than new ISO units.

The formal test is limited to a new general rule directly governing national political access or authority. Municipal autonomy and other local-only changes, rights and socioeconomic policy without a direct national political rule, ordinary criminal/civil procedure, routine judicial organization, technical electoral administration, ministry inventories, individual appointments and successions, failed proposals, and election outcomes do not qualify. Party registration and competition, national candidacy and selection, emergency/decree authority, judicial appointment and discipline, national audit and ombudsman powers, and substantive parliamentary checking are assessed on actual content. No economic outcome, V-Dem, Polity or CHISOLS evidence was used.

## 2. Results

- **Annual rows:** 75, ordered 1945–2019.
- **RegimeChange:** **34 country-years**, `RC-HTI-01`–`RC-HTI-34`.
- **StructuralChange:** **14 principal years**, `PS-HTI-01`–`PS-HTI-14`: **1946, 1950, 1957, 1964, 1986, 1987, 1988, 1990, 1991, 1994, 2000, 2004, 2006 and 2018**.
- **CCP coverage:** all 75 years have `ccp_coverage=True`. All 13 supplied content-event rows were reviewed and are dispositioned below. CCP's 1949 amendment is excluded because the revision failed. The 1958, 1977 and 1978 rows are accepted through the actual emergency/full-powers statutes rather than treated as clean textual amendments. The other 62 chronology years were independently screened for national electoral, party/party-finance, judicial, emergency, ombudsman, audit and parliamentary-checking acts.
- **Review-sensitive judgments:** treating the 1991 military displacement as a formal suspension; accepting the 2004 Consensus as a transition rule while excluding individual succession; using coercive removal of an elected president as dimension (d) in 1988, 1991 and 2004; and using the first documented ordinary-party financing payment in 2018 rather than treating the 2015 campaign subsidy as proof of permanent-party integration.

## 3. Named source register

- **CCP-CHRON:** original Comparative Constitutions Project chronology, `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`.
- **CCP-CONTENT:** original CCP content file, `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with `convert_categoricals=False`. Candidate chronology and navigation only; the supplied compact extracts were used instead of reloading full CCP files.
- **MJP-1935:** Digithèque MJP, [1935 Constitution with revision history](https://mjp.univ-perp.fr/constit/ht1935.htm), baseline.
- **MJP-1946:** Digithèque MJP, [22 November 1946 Constitution](https://mjp.univ-perp.fr/constit/ht1946.htm), including primary legislative selection and article 81's six-year/no-immediate-re-election rule.
- **HR-1946:** Haiti-Référence, [1946 Constitution and historical note](https://www.haiti-reference.info/pages/plan/histoire-et-societe/documents-historiques/constitutions/1946-text/), recording the Military Executive Committee's electoral process and the failed 1949 revision.
- **MJP-1950:** Digithèque MJP, [25 November 1950 Constitution](https://mjp.univ-perp.fr/constit/ht1950.htm), including direct presidential selection and national tenure.
- **MJP-1957:** Digithèque MJP, [19 December 1957 Constitution](https://mjp.univ-perp.fr/constit/ht1957.htm); Direction Générale du Budget, [official reproduction](https://budget.gouv.ht/storage/app/uploads/public/650/b58/956/650b58956210b394162318.pdf).
- **IACHR-1979:** Inter-American Commission on Human Rights, [1979 report, chapter I](https://cidh.oas.org/countryrep/Haiti79eng/chap.1.htm), documenting the 1958 state of siege/full powers, 1971 amendment, recurring delegations, and the 1977/1978 suspension and decree-law texts.
- **UFDC-ELECT:** University of Florida Digital Collections, official-gazette reproductions of the [22 October 1966 electoral decree](https://ufdcimages.uflib.ufl.edu/UF/00/07/68/54/07756/11-07-1966.pdf) and [27 November 1972 electoral decree](https://ufdcimages.uflib.ufl.edu/UF/00/07/68/54/08150/1972-12-04-B.pdf).
- **UFDC-1978:** University of Florida Digital Collections, [19 April 1979 official-gazette recitals of the 19 September 1978 full-powers decree](https://ufdcimages.uflib.ufl.edu/UF/00/07/68/54/08721/1979-04-19-B.pdf).
- **REST-1989:** IFRC, [14 September 1989 decree citing the 13 March 1989 constitutional-restoration decree](https://www.ifrc.org/docs/IDRL/Haiti/Decret_modifiant%20_la_loi_ONGs.pdf).
- **MJP-1964:** Digithèque MJP, [1964 Constitution as amended in 1971](https://mjp.univ-perp.fr/constit/ht1964.htm), including unicameral institutions, life presidency and succession.
- **IACHR-1985:** IACHR, [1984–1985 annual report, Haiti](https://cidh.oas.org/annualrep/84.85eng/chap.4c.htm), documenting the June 1985 constitutional amendments and party-registration law.
- **MJP-1983:** Digithèque MJP, [27 August 1983 Constitution](https://mjp.univ-perp.fr/constit/ht1983.htm); Cour supérieure des comptes et du contentieux administratif, [fundamental texts, including the 4 November 1983 decree](https://cscca.gouv.ht/document/textes_fondamentaux).
- **IACHR-1988:** IACHR, [1988 report, chapter I](https://cidh.oas.org/countryrep/haiti88eng/chap.1.htm), covering Duvalier institutions, CNG rule, Namphy's 1988 abrogation, and 1985–1988 political rights; [chapter II](https://hrlibrary.umn.edu/iachr/country-reports/haiti1988-ch2.html), covering party formation and the CEP.
- **OMRH-1987:** Office de la protection du citoyen / MPP, [official 1987 Constitution](https://www.omrh.gouv.ht/Media/Publications/1-Constitution/Constitution1987.pdf).
- **IACHR-1986:** IACHR, [1985–1986 annual report, transition timetable](https://cidh.oas.org/annualrep/85.86eng/chap4.a.htm), including the 30 July 1986 party decree.
- **IACHR-1991:** IACHR, [1991 annual report, Haiti](https://cidh.oas.org/annualrep/91eng/chap.4c.htm), covering the 1990 election and September 1991 coup.
- **IACHR-1994:** IACHR, [1994 report, chapter III](https://cidh.oas.org/countryrep/EnHa94/eh94c3.htm), covering the coup and restoration process.
- **JUD-1995:** OAS, [22 August 1995 judicial-organization decree](https://www.oas.org/ext/Portals/33/Files/Member-States/Haiti_intro_text_fra_4.pdf); ACCPUF, [primary excerpts](https://cdn.accf-francophonie.org/2019/03/haiti-loi-1995.pdf).
- **JUD-1998:** HaitiDocs, [17 August 1998 Judicial Reform Law](https://www.haitidocs.org/doc/cl-1998-loi-reforme-judiciaire?lang=fr).
- **PDBA-1999:** Georgetown/OAS Political Database of the Americas, [1999 electoral law](https://pdba.georgetown.edu/Electoral/Haiti/haiti.html); IPU, [2000 Senate election and 1999 decree-government background](http://archive.ipu.org/parline-e/reports/arc/2138_00.htm).
- **TRANS-2004:** IACHR, [2004 annual report, Haiti](https://cidh.oas.org/annualrep/2004fr/chapitre4haiti.htm), covering the transition and 4 April Consensus; OAS, [8 September 2004 ULCC decree](https://www.oas.org/en/sla/dlc/mesicic/docs/mesicic4_hti_dec04.pdf).
- **ELECT-2005:** OAS/Francophone observation, [2005 electoral framework and implementation](https://aceproject.org/ero-en/regions/americas/HT/haiti-rapport-de-la-mission-francophone/at_download/file); CEP, [2005 general regulations citing the February decree and amendments](https://cephaiti.ht/wp-content/uploads/2025/05/Reglements_generaux_CEP.pdf); OAS, [23 November 2005 CSCCA decree](http://www.oas.org/juridico/pdfs/mesicic4_hti_dec.pdf).
- **FIN-2005:** MEF, [12 October 2005 party-subsidy order](https://mef.gouv.ht/cadre-reglementaire/arretes), and [16 February 2005 finance-process decree](https://www.oas.org/es/sla/dlc/mesicic/docs/mesicic4_hti_dec05_exe.pdf).
- **JUD-2007:** OAS, [13 November 2007 CSPJ law](http://www.oas.org/juridico/PDFs/mesicic4_hti_loi07.pdf) and [Magistrature statute](https://www.oas.org/juridico/PDFs/mesicic4_hti_loi_magis.pdf); UN, [installation and operation account](https://www.un.org/ruleoflaw/sites/default/files/2025-10/Statement_Haiti.pdf).
- **ELECT-2008:** CEP, [current decree's legal history identifying the 9 July 2008 electoral law and 11 May 2009 amendment](https://cephaiti.ht/wp-content/uploads/2025/07/Special-N-36-Decret-Electoral.pdf); OAS, [12 February 2008 declaration-of-assets law](http://www.oas.org/juridico/PDFs/mesicic4_hti_loi_pat.pdf).
- **EMERG:** IFRC, [15 April 2010 amendment to the 9 September 2008 emergency law](https://disasterlaw.ifrc.org/sites/default/files/media/disaster_law/2020-08/Loi_portant_amendement_de_la_loi_sur_l%27Etat_d%27Urgence.pdf), with the 2008 act identified in the official amendment text.
- **CONST-2012:** OAS, [official 19 June 2012 amendment and annulment of the 2011 publication](http://www.oas.org/juridico/pdfs/mesicic4_hti_amend.pdf); CEPAL reproduction, [authentic text](https://oig.cepal.org/sites/default/files/2012_amendconst1987_hti.pdf).
- **OPC-2012:** International Ombudsman Institute, [2009–2012 OPC report and 3 May 2012 organic law](https://www.theioi.org/downloads/164r3/Haiti_Protection%20du%20Citoyen_Annual%20Report_2009%20bis%202012_FR.pdf).
- **ELECT-2013:** UCREF, [official 27 November 2013 electoral-law publication](https://ucref.gouv.ht/doc/loi/Loi%20nov%202013.pdf); CEP legal-history text above (ELECT-2008), with the 27 November 2013 law and 2 March 2015 decree; EU Election Observation Mission, [2015 final report](https://www.eods.eu/library/EU%20EOM%20FR%20HAITI%202015.pdf).
- **PARTY-2014:** CEP, [16 January 2014 Law on Formation, Functioning and Financing of Political Parties](https://cephaiti.ht/wp-content/uploads/2025/08/Loi_sur_les_Partis_Politiques.pdf), especially articles 35–42 and transitional article 58.
- **ULCC-2014:** OMRH, [7 May 2014 official anti-corruption law](https://www.omrh.gouv.ht/Media/Publications/4-Arretes/Loi_Anticorruption-7Mai2014.pdf); ULCC, [2014–2015 annual report](https://ulcc.gouv.ht/wp-content/uploads/2024/04/Bilan-2014-2015.doc) and [institutional history](https://ulcc.gouv.ht/historique/).
- **ELECT-2015:** CEP legal-history text above; [2 March 2015 electoral decree reproduction](https://www.haitilibre.com/docs/decretelectoral2015.pdf).
- **LEELF-2016:** MEF, [legal register including the 4 May 2016 budget-process law](https://mef.gouv.ht/cadre-reglementaire/lois); CSCCA, [2017–2018 budget opinion applying articles 44 and 49](https://cscca.gouv.ht/uploads/documents/1748322662_avis_de_la_cscca_sur_le_projet_de_loi_de_finances_2017_2018.pdf).
- **FIN-OPER:** EU 2015 report above; HaitiLibre's reproduction of the MEF's [27 July 2015 financing statement](https://www.haitilibre.com/article-14664-haiti-elections-plus-d-un-milliard-de-gourdes-deja-decaisse-par-le-tresor-public.html); Juno7, [30 November 2017 ordinary-party financing recommendations](https://www.juno7.ht/financement-des-partis-politiques-66-millions-de-gourdes-par-mois-pour-le-phtk/); Le Nouvelliste, [record of the first payment on 22 January 2018](https://lenouvelliste.com/article/200451/echec-du-projet-de-renforcement-des-partis-politiques-selon-mathias-pierre); OIF, [2015–2017 campaign-finance control review](https://www.haitidocs.org/doc/ocid-2018-financement-campagnes-electorales?lang=fr).
- **FIU-HIST:** FIU Island Luminous, [Magloire and the 1950 military junta](https://islandluminous.fiu.edu/part09-slide20.html), with MJP-1950 and IACHR-1988 supplying operative constitutional/electoral history.
- **IPU-1995:** IPU, [1995 Senate election and 17 February electoral law](http://archive.ipu.org/parline-f/reports/arc/1138_95.htm).
- **IPU-2006:** IPU, [2006 Chamber of Deputies election](http://archive.ipu.org/parline-e/reports/arc/2137_06.htm).

## 4. Accepted formal-event ledger

`Non-event` means no constitutional event in CCP, not the absence of a qualifying national statute. Each year has one annual ID even where several qualifying acts collapse.

| ID | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-HTI-01 | 1946 | new, 496 | Military Executive Committee's electoral proclamation and 22 November Constitution: bicameral primary selection, indirect presidential selection by the National Assembly, six-year/no-immediate-re-election rule, succession and checks. | CCP-CHRON/CONTENT; MJP-1946; HR-1946 |
| RC-HTI-02 | 1950 | new, 498 | 25 November Constitution: direct presidential and legislative selection, six-year/no-immediate-re-election rule, national succession and checks. | CCP-CHRON/CONTENT; MJP-1950; FIU-HIST |
| RC-HTI-03 | 1957 | new, 499 | 19 December Constitution and 28 August electoral decree: direct national selection, six-year presidency and no immediate re-election, emergency and institutional rules. | CCP-CHRON/CONTENT; MJP-1957; IACHR-1988 |
| RC-HTI-04 | 1958 | amendment, 3595 | 2 May state-of-siege law and 31 July full-powers decree: temporary national suspension of guarantees and authority to legislate by decree. | CCP-CHRON/CONTENT; IACHR-1979 |
| RC-HTI-05 | 1964 | new, 500 | 25 May Constitution: unicameral legislature, expanded executive authority, life presidency and succession/election rules. | CCP-CHRON/CONTENT; MJP-1964; IACHR-1988 |
| RC-HTI-06 | 1966 | non-event | 22 October electoral decree: national voting/candidacy and electoral administration rules. | UFDC-ELECT |
| RC-HTI-07 | 1967 | non-event | 28 April anti-communist law: direct exclusion of communist political expression/organization from lawful national competition. | IACHR-1979 |
| RC-HTI-08 | 1969 | non-event | 29 April law condemning imported doctrines, including Marxism-Leninism: direct national ideological/party exclusion. | IACHR-1979; OMRH-1987, art. 297 |
| RC-HTI-09 | 1971 | amendment, 1581 | 14 January constitutional reform: minimum presidential age reduced from 40 to 18 and President-for-Life empowered to designate a successor. | CCP-CHRON/CONTENT; IACHR-1979; MJP-1964 |
| RC-HTI-10 | 1972 | non-event | 27 November electoral decree: national electoral rights, exclusions and administration. | UFDC-ELECT |
| RC-HTI-11 | 1977 | amendment, 2379 | 2 August State Security Tribunal law creating special national political jurisdiction; 25 August decree suspending guarantees and granting decree-law authority through April 1978. | CCP-CHRON/CONTENT; IACHR-1979; OMRH-1987, art. 297 |
| RC-HTI-12 | 1978 | amendment, 2380 | 19 September decree suspending named constitutional guarantees and granting full decree-law authority through April 1979. | CCP-CHRON/CONTENT; IACHR-1979; UFDC-1978 |
| RC-HTI-13 | 1983 | new, 501 | 27 August Constitution: life presidency and designated succession, unicameral selection, emergency and institutional rules; 4 November CSCCA decree organizing national audit/administrative review. | CCP-CHRON/CONTENT; MJP-1983; IACHR-1985/1988 |
| RC-HTI-14 | 1985 | amendment, 3596 | June constitutional amendments creating Prime Minister and dissolution/appointment powers; June party law governing recognition, registration, ideological exclusions and finance; 18 September judicial-organization law. | CCP-CHRON/CONTENT; IACHR-1985/1988; JUD-1995 |
| RC-HTI-15 | 1986 | non-event | 7 February CNG dissolution of the Legislative Chamber and assumption of national authority; 30 July decree regulating party recognition, organization and competition. | IACHR-1986/1988 |
| RC-HTI-16 | 1987 | new, 502 | 29 March Constitution, published 28 April: direct bicameral selection, five-year/no-consecutive presidency, independent CEP, audit/ombudsman institutions, judicial and emergency checks; 3 July CEP decree. | CCP-CHRON/CONTENT; OMRH-1987; IACHR-1988 |
| RC-HTI-17 | 1988 | non-event | 20 June Namphy proclamation abolishing the legislature and abrogating the Constitution, with rule by decree; September military succession is included only as operative context, not a separate annual act. | IACHR-1988 |
| RC-HTI-18 | 1989 | non-event | 13 March decree restoring the 1987 Constitution and national institutional rules. | IACHR-1988; REST-1989 |
| RC-HTI-19 | 1990 | non-event | 6 April decree reactivating the 1987 CEP framework and 9 July electoral law governing national selection, parties and administration. | IACHR-1991; PDBA-1999 recitals; ELECT-2005 |
| RC-HTI-20 | 1991 | non-event | 29 September military displacement of the elected president and national institutions, an effective suspension/replacement of the constitutional allocation of authority. Joseph Nérette's individual provisional appointment under article 149 is not an independent ground. | IACHR-1991 |
| RC-HTI-21 | 1995 | non-event | 17 February electoral law governing national selection and party competition; 22 August judicial-organization decree governing independence, appointment and national jurisdiction; 16 October OPC framework. | JUD-1995; IPU-1995; OPC-2012 |
| RC-HTI-22 | 1998 | non-event | 17 August Judicial Reform Law establishing the general framework for national judicial organization, independence and checking. | JUD-1998 |
| RC-HTI-23 | 1999 | non-event | 16 March CEP order and 16 July electoral law: independent electoral administration/adjudication, national voting, party registration, candidacy and selection. | PDBA-1999 |
| RC-HTI-24 | 2004 | non-event | 4 April Political Transition Consensus assigning the interim government's mandate, Council of Wise Men and CEP formation/election timetable; 8 September ULCC decree creating autonomous national corruption investigation. | TRANS-2004 |
| RC-HTI-25 | 2005 | non-event | 3 February electoral decree; 16 February general budget-preparation/execution and public-accounting rules; 12 October party-subsidy mechanism; 23 November CSCCA organization and judicial/audit authority. | ELECT-2005; FIN-2005 |
| RC-HTI-26 | 2007 | non-event | 13 November CSPJ law transferring judicial governance, appointment, evaluation and discipline to the Council; 27 November Magistrature statute governing national judicial tenure/career. | JUD-2007 |
| RC-HTI-27 | 2008 | non-event | 12 February declaration-of-assets rules and enforcement; 9 July replacement electoral law; 9 September emergency law allocating national declaration and executive response authority. | ELECT-2008; EMERG |
| RC-HTI-28 | 2009 | non-event | 11 May amendment to the 2008 electoral law changing national selection/administration rules. | ELECT-2008 |
| RC-HTI-29 | 2010 | non-event | 15 April amendment to the emergency law expanding the executive's post-earthquake emergency and reconstruction authority. | EMERG |
| RC-HTI-30 | 2012 | amendment, 3944 | Authentic 19 June constitutional amendment: nationality/candidacy, prime-ministerial confidence and removal, CSPJ and CEP composition, constitutional adjudication, and national emergency/institutional authority; 3 May OPC organic law. | CCP-CHRON/CONTENT; CONST-2012; OPC-2012 |
| RC-HTI-31 | 2013 | non-event | 27 November replacement electoral law governing CEP structure, party/candidate access, selection and electoral adjudication. | ELECT-2013 |
| RC-HTI-32 | 2014 | non-event | 16 January party law: recognition, organization, opposition, sanctions and annual ordinary public finance for continuing parties; 12 March anti-corruption law expanding ULCC investigative and public-official accountability rules. | PARTY-2014; ULCC-2014 |
| RC-HTI-33 | 2015 | non-event | 2 March electoral decree replacing the general framework for national selection, party competition, electoral administration and adjudication. | ELECT-2015 |
| RC-HTI-34 | 2016 | non-event | 4 May LEELF replacing the general national budget-preparation/execution framework and assigning executive, parliamentary and CSCCA authority and review. | LEELF-2016 |

## 5. Complete CCP disposition (13/13)

| CCP year/type/event ID | Disposition and actual-content reason |
|---|---|
| 1946 new, 496 | **Accepted — RC-HTI-01.** Replacement national selection, tenure, succession and checking rules. |
| 1949 amendment, 2378 | **Excluded.** The attempted revision failed and created no general rule. CCP's imputed content does not override that record. |
| 1950 new, 498 | **Accepted — RC-HTI-02.** Direct presidential/legislative selection and executive continuity rules. |
| 1957 new, 499 | **Accepted — RC-HTI-03.** Replacement national constitution and electoral order. |
| 1958 amendment, 3595 | **Accepted through the actual statutes — RC-HTI-04.** The May state-of-siege law and July full-powers decree changed national emergency/decree authority. |
| 1964 new, 500 | **Accepted — RC-HTI-05.** Unicameral institutions, executive concentration and life presidency. |
| 1971 amendment, 1581 | **Accepted — RC-HTI-09.** Presidential eligibility and designated succession changed directly. |
| 1977 amendment, 2379 | **Accepted through separate statutes — RC-HTI-11.** The State Security Tribunal and temporary full-powers/decree-law framework qualify on national content. |
| 1978 amendment, 2380 | **Accepted through the 19 September full-powers decree — RC-HTI-12.** Temporary national suspension and decree-law authority. |
| 1983 new, 501 | **Accepted — RC-HTI-13.** Replacement national constitutional order and separate national audit decree. |
| 1985 amendment, 3596 | **Accepted — RC-HTI-14.** Prime Minister/dissolution powers and party registration/competition; judicial organization collapses here. |
| 1987 new, 502 | **Accepted — RC-HTI-16.** Replacement national constitutional and electoral order. |
| 2012 amendment, 3944 | **Accepted — RC-HTI-30.** Authentic June 2012 publication; the annulled 2011 version supplies no separate event. |

## 6. Additional non-CCP candidates and rejected formal acts

The 22 accepted standalone non-CCP years are **1966, 1967, 1969, 1972, 1986, 1988, 1989, 1990, 1991, 1995, 1998, 1999, 2004, 2005, 2007, 2008, 2009, 2010, 2013, 2014, 2015 and 2016**. Qualifying statutes in CCP-event years are included in the ledger.

The targeted screen produced the following exclusions and boundary decisions:

- **Recurring full powers:** after the initial 1958 delegation, similar annual recess decrees through 1985 repeat a temporary arrangement rather than establish a new general rule each year. They remain relevant operative evidence of concentration, but are not counted annually. The CCP-flagged 1977 and 1978 instruments are recorded because they are the catalogue candidates and their texts directly suspend guarantees and grant decree-law authority; they are not represented as clean constitutional amendments.
- **Rights, policy and routine administration:** the 1978 territorial-delimitation law, central-bank statutes, tax/customs measures, civil-service and central-administration rules, procurement rules, disability/social-policy statutes, general association rules, and ordinary budget appropriations do not directly change national political access or authority. The 2005 and 2016 budget-process acts are treated separately because they allocate national executive, legislative and audit authority rather than merely appropriate funds.
- **Local-only changes:** communal organization, municipal/sectional government, territorial collectivities and the Nippes department are excluded. The section-chief reform is not used as a national political rule.
- **Routine courts and criminal/financial regulation:** ordinary judicial procedure, general criminal codes, anti-money-laundering rules and special criminal administration are excluded unless they directly create a national checking allocation. The 1977 State Security Tribunal is included because it created a special national political jurisdiction; the 1995 and 2007 judicial frameworks directly govern national independence and appointment/discipline.
- **Police and public apparatus:** the 1994 National Police law, security restructuring and ordinary ministry organization are state-apparatus questions, not independent RegimeChange grounds.
- **Individual officeholding:** Estimé, Magloire and Duvalier successions, Nérette's 1991 provisional appointment, Boniface Alexandre's 2004 succession under article 149, later presidential successions, individual CEP/CSPJ/CSCCA appointments, and government formation are excluded. The 1991 code rests on displacement of the national order, and the 2004 code rests on the Consensus and ULCC, not the individual succession.
- **Restorations and routine operation:** Aristide's 1994 return, the 1995/2000/2006 elections, later elections and alternation, ordinary states of emergency, court decisions and existing audit operation are not new annual formal events. They are used only as operative evidence. The 1989 restoration decree is itself a general national rule.
- **Failed or annulled proposals:** the 1949 revision, unenacted electoral/constitutional proposals, the disputed 2011 publication and post-2016 constitutional initiatives are excluded. The 2009 National Assembly text becomes relevant only through the authentic 2012 act.
- **Technical/transitional instruments:** CEP regulations, identification/registry administration, election calendars, the temporary 2016 electoral-evaluation bodies, and temporary appointment instruments are excluded unless they create a substantive general selection or authority rule. The 2005 and 2015 general electoral decrees are included; routine amendments collapse into their annual IDs.
- **Party finance:** the 2005 subsidy and the 2015 electoral subsidy are formal general party-finance mechanisms and are included in their respective years. They are not automatically evidence of StructuralChange dimension (c), which requires durable ordinary-party integration. The 2014 law independently establishes that durable mechanism.
- **2017–2019:** targeted official electoral, party, judicial, emergency and parliamentary screens found no additional qualifying national act. Existing LEELF/CSCCA operation, anti-corruption investigations, and continued party financing are persistence, not new annual formal events.

## 7. Accepted structural episodes

Each episode pairs **different** dimensions with legal/institutional anchors and operative evidence. Effective years satisfy `end-start <= 2`. Coups are assessed by effective authority, while legality and election outcomes are not treated as coding substitutes.

### PS-HTI-01 — principal year **1946**

**Process:** January–November 1946. **Effective pair:** (a) 1946 and (d) 1946; difference **0**. Dimension (b) independently supports the same year.

- **(a) Interim concentration to separated authority:** the Military Executive Committee governed before the elected constitutional order. The new Constitution allocated legislative, executive and judicial authority to distinct institutions (MJP-1946; HR-1946).
- **(d) Executive continuity control:** article 81 imposed a six-year term and categorically barred immediate re-election and extension. The self-executing rule immediately changed legal capacity (MJP-1946).
- **(b) Representation (additional):** primary assemblies selected deputies and senators in the actual 1946 national elections, restoring territorial representation after the interim committee (MJP-1946; HR-1946).

**Direction:** positive restoration. **Confidence:** high. **Alternative:** none required; the committee's interim concentration and elected order both belong to the process, not two separate episodes.

### PS-HTI-02 — principal year **1950**

**Process:** May–November 1950. **Effective pair:** (a) 1950 and (b) 1950; difference **0**.

- **(a) Military/interim to elected authority:** the May junta displaced the incumbent order, then the new Constitution reallocated national authority to elected institutions (MJP-1950; FIU-HIST).
- **(b) Direct representation:** article 88 introduced direct secret presidential selection, with direct legislative selection and actual implementation in the 8 October national election (MJP-1950; FIU-HIST). The winner is irrelevant to the dimension.

**Direction:** positive representation and separation. **Confidence:** high.

### PS-HTI-03 — principal year **1957**

**Process:** June–December 1957. **Effective pair:** (a) 1957 and (d) 1957; difference **0**. Dimension (b) also supports the episode.

- **(a) Military council to elected constitutional institutions:** the June military council governed during the vacancy, then the 19 December Constitution and actual elected executive/legislature reconstituted authority (MJP-1957; IACHR-1988).
- **(d) Executive continuity control:** article 87 fixed a six-year presidential term and barred immediate continuation, a self-executing capacity change (MJP-1957).
- **(b) Representation (additional):** direct national legislative selection operated in the September election (MJP-1957; IACHR-1988).

**Direction:** positive restoration. **Confidence:** high.

### PS-HTI-04 — principal year **1964**

**Process:** 25 May–21 June 1964. **Effective pair:** (a) 1964 and (d) 1964; difference **0**.

- **(a) Executive/legislative concentration:** the replacement text moved from bicameralism to a unicameral legislature and expanded presidential control over national institutions (MJP-1964; IACHR-1988).
- **(d) Abolition of electoral continuity control:** the life presidency removed regular electoral control over executive continuity. The text and subsequent hereditary succession operated immediately (MJP-1964; IACHR-1988).

**Direction:** negative concentration and weakened ruler control. **Confidence:** high.

### PS-HTI-05 — principal year **1986**

**Process:** 1985–July 1986. **Effective pair:** (b) 1985 and (a) 1986; difference **1**. The 1986 party decree independently confirms (b).

- **(b) Conditional reopening of party competition:** the June 1985 party law replaced blanket suppression with ministerial registration. Parties actually formed and sought registration, including the National Progressive Party and Grégoire Eugène's organization (IACHR-1985/1988).
- **(a) CNG concentration:** on 7 February 1986 the CNG dissolved the Legislative Chamber and exercised national authority by decree (IACHR-1986/1988).

**Direction:** mixed (limited party opening followed by military concentration). **Confidence:** medium-high. **Alternative:** 1985 alone is rejected because the new prime-ministerial/dissolution framework had not yet changed authority in operation and the party opening alone could not complete an episode.

### PS-HTI-06 — principal year **1987**

**Process:** 1986–1987. **Effective pair:** (a) 1987 and (d) 1987; difference **0**. Dimension (b) independently supports the same year.

- **(a) Independent checking:** the Constitution created a permanent independent CEP, CSCCA, citizen-protection office and new judicial/legislative checks. The CEP was actually constituted and administered the 1987 electoral process (OMRH-1987; IACHR-1988).
- **(d) Executive continuity control:** article 135 imposed a five-year term and barred a consecutive presidential term, immediately changing capacity (OMRH-1987).
- **(b) Representation (additional):** direct bicameral selection and multiparty competition replaced the unicameral Duvalier arrangement and operated under the new order (OMRH-1987; IACHR-1988).

**Direction:** positive checking, representation and executive control. **Confidence:** high. The November 1987 violence does not erase the CEP's actual operation.

### PS-HTI-07 — principal year **1988**

**Process:** June 1988. **Effective pair:** (a) 1988 and (d) 1988; difference **0**.

- **(a) Military concentration:** Namphy abolished the legislature and abrogated the Constitution, then governed by decree (IACHR-1988).
- **(d) Removal of electoral control:** the elected president was ousted before his five-year term and the military repudiated the election timetable, eliminating existing electoral control over continuity (IACHR-1988).

**Direction:** negative on both dimensions. **Confidence:** medium-high. **Alternative:** the September Avril succession is not a new episode; it is part of the subsequent restoration process.

### PS-HTI-08 — principal year **1990**

**Process:** March 1989–December 1990. **Effective pair:** (a) 1989 and (b) 1990; difference **1**.

- **(a) Restored constitutional/electoral authority:** the 13 March 1989 decree restored the 1987 Constitution; the April 1990 CEP decree restored independent electoral administration, which operated in the December process (IACHR-1988/1991; PDBA-1999 recitals).
- **(b) Direct representation:** the 1990 electoral law and actual 16 December national elections restored direct presidential and legislative representation after the military period (IACHR-1991).
- **(d) Additional restored continuity control:** the restored article 135 again bound presidential continuity (OMRH-1987).

**Direction:** positive restoration. **Confidence:** high.

### PS-HTI-09 — principal year **1991**

**Process:** September 1991. **Effective pair:** (a) 1991 and (d) 1991; difference **0**.

- **(a) Military displacement:** the armed forces overthrew the constitutional government and replaced effective national authority with the de facto order (IACHR-1991).
- **(d) Removal of electoral control:** Aristide was coercively removed before completing his elected term, eliminating the existing electoral constraint on executive continuity (IACHR-1991).

**Direction:** negative on both dimensions. **Confidence:** medium-high. Nérette's provisional appointment is not used as a separate rule or as dimension (d).

### PS-HTI-10 — principal year **1994**

**Process:** 1991–October 1994. **Effective pair:** (a) 1994 and (b) 1994; difference **0**. A 1995 alternative is recorded below.

- **(a) Constitutional separation restored:** the de facto military order yielded to Aristide's return and the restoration of constitutional executive authority and national institutions (IACHR-1991/1994).
- **(b) Representative order restored:** the elected president and representative party/parliamentary framework resumed effective operation after the de facto period (IACHR-1994; IPU-2006 supplies later implementation only as corroboration).

**Direction:** positive restoration. **Confidence:** medium-high. **Alternative endpoint:** 1995 if a reviewer requires new legislative elections as operative proof of representation. The accepted reading uses the actual October 1994 restoration of the elected presidency and representative order, not the election result.

### PS-HTI-11 — principal year **2000**

**Process:** January 1999–May 2000. **Effective pair:** (a) 1999 and (b) 2000; difference **1**.

- **(a) Executive decree government:** on 11 January 1999 Préval declared the National Assembly's term expired and began governing by decree (PDBA-1999/IPU).
- **(b) Direct representation restored:** the CEP order/electoral law supplied a new independent electoral framework and the 21 May 2000 parliamentary elections reconstituted the legislature (PDBA-1999/IPU).

**Direction:** mixed (interim executive concentration followed by restored representation). **Confidence:** medium-high.

### PS-HTI-12 — principal year **2004**

**Process:** February–April 2004. **Effective pair:** (a) 2004 and (d) 2004; difference **0**.

- **(a) Interim institutional reallocation:** the 4 April Consensus assigned the interim government, Council of Wise Men and CEP a new transition mandate and operated through the transition (TRANS-2004).
- **(d) Removal of electoral control:** Aristide's coercive departure before the end of his term removed the existing electoral constraint on executive continuity (TRANS-2004; IACHR-1991 supplies the institutional history, not a rating).

**Direction:** negative concentration followed by a managed transition. **Confidence:** medium-high. **Alternative:** zero if the departure were treated solely as ordinary succession under article 149. The accepted reading rests on the documented coercive displacement and the new operative transition arrangement, not on Boniface Alexandre's individual succession.

### PS-HTI-13 — principal year **2006**

**Process:** 2004–April 2006. **Effective pair:** (a) 2004 and (b) 2006; difference **2**.

- **(a) Interim to elected authority:** the 2004 transition framework transferred authority to the elected order by the end of the process (TRANS-2004; ELECT-2005).
- **(b) Direct representation:** the February 2005 electoral decree governed national selection and was implemented in the February–April 2006 presidential and parliamentary elections (ELECT-2005; IPU-2006).

**Direction:** positive restoration. **Confidence:** high. The 2005 CSCCA reform independently strengthens (a) but is not relabelled as another dimension.

### PS-HTI-14 — principal year **2018**

**Process:** 2014–22 January 2018. **Effective pair:** (a) 2016 and (c) 2018; difference **2**.

- **(a) Operative national budget/checking authority:** the 4 May 2016 LEELF replaced the general budget framework and assigned national executive, parliamentary and CSCCA preparation, execution, reporting and review powers (LEELF-2016). CSCCA actually applied the new framework in its 2017–2018 budget opinion, rather than merely administering an annual appropriation.
- **(c) Durable permanent-party integration:** the January 2014 party law established annual, rule-based Treasury support for legally recognized continuing parties' ordinary operations, including monthly payments after accepted quarterly expenditure reports and CSCCA audit (PARTY-2014, arts. 35–42 and 58). The implementation sequence culminated in a documented first payment on 22 January 2018 (FIN-OPER). Beneficiaries are continuing organizations, support concerns ordinary activity, the mechanism is durable and rule-based, and an actual payment occurred.

**Direction:** mixed (stronger budget checks with multiparty public integration). **Confidence:** medium-high. **Alternative:** zero if LEELF is treated as ordinary fiscal procedure without an institutional authority change. The accepted reading relies on its allocation of national preparation/execution/review authority and its actual application by CSCCA. The 2015 electoral subsidy is not used as the (c) anchor because it was campaign-specific; the 2018 ordinary-financing payment supplies the necessary evidence.

## 8. Rejected structural windows

- **1949:** the failed revision created neither a formal act nor an effective dimension.
- **1958–1978 full-powers period:** repeated temporary delegations and the State Security Tribunal concern dimension (a). The 1967/1969 ideological exclusions supply a serious (b) candidate, but no new different dimension is established within the allowed window; repeating 1964 concentration or annual delegations cannot manufacture a pair. The 1971 designated succession supplies (d) alone, while lower age eligibility is access, not independent representation.
- **1983–1985:** continued life presidency was persistence. The 1985 party opening is used only in PS-HTI-05; the new prime-ministerial/dissolution text did not supply an independently documented second effective dimension in 1985.
- **1989–1990 beyond PS-HTI-08:** the restored Constitution and CEP are not treated as a second new transformation separate from the coup/restoration already coded. Technical section-chief and police changes supply no additional national representation or party-state dimension.
- **1995–1999:** electoral, judicial-organization and judicial-reform statutes support at most (a). Routine elections and parliamentary operation cannot supply another dimension. The 1999 decree-government is used once in PS-HTI-11.
- **2005 campaign subsidy and CSCCA:** the 2005 subsidy was electoral support, not proof of durable ordinary-party integration. The CSCCA reform supports (a), and 2006 representation is used once in PS-HTI-13; campaign finance cannot complete another episode.
- **2007–2012 judicial governance:** the 2007 CSPJ framework was installed only in 2012 and supports (a). The 2006 representation change had already been used and cannot be rolled into another episode. Emergency, electoral and declaration-of-assets changes in 2008–2010 do not add a distinct effective dimension; the 2009 electoral amendment and 2010 emergency amendment likewise leave only (a).
- **2012 constitutional amendment:** the Constitutional Court was not made operative through 2019. CSPJ installation under the 2007 statute and the new OPC framework are (a) changes, not additional dimensions. Nationality/candidacy access does not automatically establish (b).
- **2013–2015 electoral and anti-corruption changes:** the 2013 electoral framework and 2014 ULCC expansion are (a). The 2015 electoral subsidy was campaign-specific and did not prove the permanent ordinary-party relationship required by (c). No accepted 2015 structural episode results.
- **2016 transition instruments:** the February political agreement and temporary electoral-evaluation commission supplied no durable new general representation or checking transformation. LEELF is used once in PS-HTI-14.
- **2017–2019:** continued operation of CSPJ, CSCCA, ULCC and party financing is persistence. No new different effective dimension was established; failed electoral and constitutional proposals supply none.
- **All earlier alternative pairings:** no structural ID was assigned where two descriptions were the same dimension, seat arithmetic was the only representation claim, a candidate/campaign subsidy was the only party-finance claim, an institution had not begun operating, effective dates exceeded two years, or a previous dimension was merely rolled forward.

## 9. Annual-file construction and interpretation

The HTI rows in `data_clean/regime_structural.csv` contain exactly the six fields `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`, with `HTI` throughout and years ordered 1945–2019. Flags are binary. Formal positive years receive sequential annual `RC-HTI-NN`; zero formal rows have blank `regime_event_id`. Structural IDs appear only in their principal threshold years; every other row has blank `structural_episode_id`. Multiple qualifying acts in a year collapse into one annual formal ID. Structural persistence and repeated operation never create additional annual ones.

The positive formal years are **1946, 1950, 1957, 1958, 1964, 1966, 1967, 1969, 1971, 1972, 1977, 1978, 1983, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1995, 1998, 1999, 2004, 2005, 2007, 2008, 2009, 2010, 2012, 2013, 2014, 2015 and 2016**. The structural principal years and IDs are **1946 (`PS-HTI-01`), 1950 (`PS-HTI-02`), 1957 (`PS-HTI-03`), 1964 (`PS-HTI-04`), 1986 (`PS-HTI-05`), 1987 (`PS-HTI-06`), 1988 (`PS-HTI-07`), 1990 (`PS-HTI-08`), 1991 (`PS-HTI-09`), 1994 (`PS-HTI-10`), 2000 (`PS-HTI-11`), 2004 (`PS-HTI-12`), 2006 (`PS-HTI-13`) and 2018 (`PS-HTI-14`)**. The 2018 structural one occurs in a formal-zero year because the legal anchors were enacted earlier; effective implementation, not promulgation, controls the structural threshold. These are event series, not democracy scores.

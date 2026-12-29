# Suriname Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status:** calibration pending user review. The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel.
`StructuralChange` is the episode-level label for the panel's `power_structure`
variable. No economic outcomes, V-Dem, Polity or CHISOLS classifications were used
as coding evidence.

## 1. Continuity and result

SUR is one continuous country through the Dutch-colonial order, internal self-government,
independence on 25 November 1975, the military orders of 1980–1987, the 1987
Constitution, and the democratic restoration and later reforms through 2019.
Independence and constitutional replacement do not create new panel countries.

The **Surinaamse Staatsregeling of 1936**, in force at 1 January 1945, supplies the
baseline: the Staten had ten elected and five Governor-appointed members under a
restricted franchise, executive authority was Governor-centred, and the pre-1948
instruments were baseline rather than events redated into 1945. The 1948, 1950,
1954 and 1955 orders are successive instruments in the same country series. The 1975
Constitution replaced the 1955 order at independence; the 1980 decrees suspended the
1975 order; military decrees supplied interim rules until the 1987 Constitution.

- `RegimeChange = 1` in **24 country-years**: **1948, 1950, 1952–1955, 1963, 1966,
  1975, 1980, 1982, 1984, 1987, 1988, 1990, 1992, 1994, 2001, 2005, 2007, 2010,
  2016, 2017 and 2019**.
- `StructuralChange = 1` in **6 principal years**: **1949, 1975, 1980, 1985, 1987
  and 2007**.
- Episodes are **PS-SUR-01 [1948,1949]**, **PS-SUR-02 [1975,1975]**,
  **PS-SUR-03 [1980,1980]**, **PS-SUR-04 [1984,1985]**,
  **PS-SUR-05 [1987,1987]**, and **PS-SUR-06 [2005,2007]**.
- The supplied chronology has **6 CCP events** (new, suspension, two interim entries,
  new and amendment) and **39 CCP non-event years**. The 1945–1974 period is outside
  CCP coverage and was screened directly, not treated as CCP non-event. All six CCP
  events are partitioned below. Five CCP event years qualify, one through separate
  decrees; the 1981 proposed interim constitution is excluded. Nineteen additional
  years qualify through pre-coverage or non-CCP legal instruments.

## 2. Named source register

### Candidate data and institutional chronology

- **S1 — Comparative Constitutions Project, Chronology v6 and Content v3:** original
  raw paths `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv` and
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; project portal:
  https://comparativeconstitutionsproject.org/download-data/ . The supplied 75-year
  chronology with explicit `ccp_coverage` and all six content rows were used without
  reloading the full CCP files.
- **S2 — De Nationale Assemblée, official parliamentary history:** colonial Staten,
  1948 universal suffrage, 1963 and 1966 electoral changes, 1980 suspension, the
  appointed 1984 Assembly, 1987 Constitution and elections, and the 1990 coup:
  https://www.dna.sr/achtergrond-info/geschiedenis-dna/een-korte-geschiedenis/ .
- **S3 — 1948 order and representation:** National Archive institutional record of
  the 21 May 1948 Staatsregeling and College van Algemeen Bestuur:
  https://nationaalarchief.sr/onderzoeken/archives/details/1.05.08.01/descgrp/bioghist/findingAidId/2.10.18/path/2.2.5.1.1.1.4/deep:view/scans ;
  Constitutional Court's official historical account confirming that 1948 ended
  appointed members and that 1966 introduced preference votes in two constituencies:
  https://www.sris.sr/wp-content/uploads/2022/12/SB-2022-no-85_-Bekendm-Beslissing-CHOF-5-augu_221212_150414.pdf .
- **S4 — Interimregeling/Landsregeling van Suriname, official text:** effective
  20 January 1950:
  https://www.grondwet.sr/images/document/19847959/1950no1-90-YwUUTRw1o5hBJ8Gu0wZx5g.pdf ;
  National Archive on ministers' responsibility to the Staten:
  https://nationaalarchief.sr/onderzoeken/archives/details/2.10.26/descgrp/bioghist/path/2.4.4.2.3.2.8/deep:view/scans/deep:start/50/section/allied .
- **S5 — Comptabiliteitswet 1952, consolidated official text:** budget management,
  accounts, supporting documents and Rekenkamer examination:
  https://www.dna.sr/media/5ioj0qc3/comptabiliteitswet.pdf .
- **S6 — Rekenkamer:** the 1953 establishing ordinance and installation in 1954 are
  recorded in the official 2019 act's explanatory memorandum:
  https://www.sris.sr/wp-content/uploads/2020/10/Wet-op-de-Rekenkamer-2018.pdf ;
  institutional annual-report record: https://www.rekenkamer.sr/nieuws-en-gallerij/nieuws-items/185-jaarverslag-2017-van-de-rekenkamer-van-suriname-gepubliceerd .
- **S7 — 1954 Kingdom Charter:** Statuut voor het Koninkrijk der Nederlanden:
  https://wetten.overheid.nl/BWBR0002154 ; proclamation of the new legal order on
  29 December 1954: https://wetten.overheid.nl/BWBR0002167/1954-12-29/0 .
- **S8 — Staatsregeling van Suriname, 29 March 1955, official text:**
  https://zoek.officielebekendmakingen.nl/stb-1955-133.pdf .
- **S9 — 1963 and 1966 electoral instruments:** S2 and S3. The Constitutional Court
  identifies the 1963 Kiesreglement as G.B. 1963 no. 5 and the 1966 expansion to 39
  with preference voting in Paramaribo and the Suriname district.
- **S10 — 1975 Constitution, official Staatsblad text:**
  http://ub1.uvs.edu/site/local/Staatsbladen/SB%201975%20no.%202.pdf .

### Military orders and restoration

- **S11 — 1980 suspension:** Algemeen Decreet A, emergency, transfer of governing
  authority and suspension: http://ub1.uvs.edu/site/local/SB/SB%201980/SB%201980,%20No%2059.pdf ;
  Algemeen Decreet A-1, Parliament and Council of Advice:
  http://ub1.uvs.edu/site/local/SB/SB%201980/SB%201980,%20No%2060.pdf ;
  Decreet B-4 on retained law: http://ub1.uvs.edu/site/local/SB/SB%201980/SB%201980,%20No%2064.pdf .
- **S12 — 1981–1982 instruments:** Oxford constitutional overview recording that the
  March 1981 provisional constitution never entered into force:
  https://oxcon.ouplaw.com/abstract/10.1093/law:ocw/law-ocw-cm166.document.1/law-ocw-cm166 ;
  Algemeen Decreet A-3, exclusive governing authority:
  http://ub1.uvs.edu/site/local/SB/SB%201982/SB%201982,%20No%209.pdf ;
  Algemeen Decreet A-4: http://ub1.uvs.edu/site/local/SB/SB%201982/SB%201982,%20No%2021.pdf ;
  Algemeen Decreet A-11, rights and duties only:
  http://ub1.uvs.edu/site/local/SB/SB%201982/SB%201982,%20No%2063.pdf ;
  contemporaneous official Inter-American Commission account of these orders:
  https://cidh.oas.org/countryrep/Suriname83eng/chap.1.htm .
- **S13 — 1984–1985 appointed Assembly:** Algemeen Decreet A-17, composition,
  appointment and joint legislative authority:
  http://ub1.uvs.edu/site/local/SB/SB%201984/SB%201984,%20No%20116.pdf ;
  S2 records its operation from 1 January 1985.
- **S14 — 1987 Constitution and implementation:** consolidated official text with
  the 1992 amendment: https://gov.sr/wp-content/uploads/2023/09/grondwet_suriname-1.pdf ;
  Decreet Politieke Organisaties: https://www.dna.sr/media/upycxpqg/decreet_politieke_organisaties.pdf ;
  Kiesregeling and amendment annotations:
  https://www.sris.sr/wp-content/uploads/2020/06/Kiesregeling-bijgewerkt-tm-S.B.-2019-no.-55.pdf ;
  Inter-American Commission's record of the referendum, election and January 1988
  presidential election/inauguration: https://cidh.oas.org/annualrep/87.88eng/chap4e.htm .
- **S15 — Staatsraad:** 1988 Act landing page:
  https://www.dna.sr/wetgeving/surinaamse-wetten/geldende-teksten-t-m-2005/wet-staatsraad/ ;
  1994 amendment, nomination, composition and removal of policy/control/suspension
  powers: https://staatsraad.gov.sr/wp-content/uploads/2026/03/Wet-wijziging-WET-Staatsraad-S.B.-1994-no.-93.pdf .
- **S16 — 1990 parliamentary rules:** standing orders, including the Vaste Commissie
  voor de Staatsuitgaven: https://www.dna.sr/media/luvdk3az/reglement_van_orde_dna.pdf ;
  S2 distinguishes the December 1990 coup from a new general rule.
- **S17 — 1992 constitutional amendment:** WIPO primary-text reproduction with the
  explanatory memorandum on ending military political functions, State Council powers
  and Constitutional Court design: https://www.wipo.int/wipolex/en/text/498490 ;
  the Constitutional Court's own history is also in S14. The Court's later
  non-installation is recorded in the 2020 judgment:
  https://rechtspraak.sr/sru-hvj-2020-6/ .
- **S18 — 1989 regional bodies:** Wet Regionale Organen:
  https://www.dna.sr/wetgeving/surinaamse-wetten/geldende-teksten-t-m-2005/wet-regionale-organen/ .

### Electoral, accountability and party statutes

- **S19 — 2001 accusation procedure and 2007 appellate procedure:** 2001 Act:
  https://www.sris.sr/wp-content/uploads/2022/10/SB-2001-No-72-wet-in-staat-van-beschuldigingstelling-politieke-ambtsdrager.pdf ;
  2007 Act: https://www.sris.sr/wp-content/uploads/2017/12/S.B.-2007-no.-101-Wijziging-Wet-In-Staat-van-Beschuldigingstelling-Politieke-Ambtsdragers.pdf ;
  November 2007 December-murder proceedings: https://www.icj.org/country/suriname/ .
- **S20 — 2005 recall and electoral acts:** Wet Terugroeping
  Volksvertegenwoordigers: http://ub1.uvs.edu/site/local/SB/SB%202005/SB%202005,%20No%2015.pdf ;
  Kiesregeling amendment: https://www.dna.sr/media/auzhjqvs/sb-2005-no-6.pdf ;
  2009 recall litigation: https://rechtspraak.sr/sru-k1-2009-1/ .
- **S21 — 2010 franchise amendment:** actual voting eligibility through election day:
  http://ub1.uvs.edu/site/local/SB/SB%202010/SB%202010,%20No%2029.pdf .
- **S22 — 2016 replacement recall act and operation:** S.B. 2016 no. 114 and no. 122
  landing record: https://www.dna.sr/wetgeving/surinaamse-wetten/wijzigingen-na-2005/wet-beeindiging-lidmaatschap-dna/ ;
  the 2005 Act's actual use in 2015 and the final judicial account:
  https://rechtspraak.sr/sru-hvj-2020-4/ .
- **S23 — 2017 Anti-corruptiewet:** independent commission, declarations, preventive
  investigations and reporting to the Assembly and government:
  http://www.oas.org/juridico/PDFs/mesicic5_sur_resp_annex3.pdf ;
  the Commission's actual installation only on 5 May 2023:
  https://gov.sr/anti-corruptie-commissie-geinstalleerd-als-meerwaarde-voor-rechtstaat/ .
- **S24 — Party finance:** OAS electoral report recording no direct or indirect public
  funding of parties: http://www.oas.org/EOMDatabase/GetFileA.aspx?id=426-1290-5-0 .

### 2003–2019 fiscal and 2019 institutional acts

- **S25 — 2003 budget-presentation amendment:** technical restructuring only:
  http://ub1.uvs.edu/site/local/SB/SB%202003/SB%202003,%20No%2076.pdf .
- **S26 — 2015 Comptabiliteitswet amendment record:**
  https://www.dna.sr/wetgeving/surinaamse-wetten/wetten-na-2005/comptabiliteitswet-2015/ .
- **S27 — 2019 party and electoral amendments:** S.B. 2019 no. 54 primary Gazette:
  https://tile.loc.gov/storage-services/service/ll/llflg/77/64/09/66/_2/01/90/52/3_/01/77640966_20190523_01/77640966_20190523_01.pdf ;
  S.B. 2019 no. 55: https://www.dna.sr/media/whqffgje/sb_2019_no_55.pdf ;
  judicial account of the combination ban and deposit:
  https://rechtspraak.sr/sru-k1-2019-26/ .
- **S28 — Comptabiliteitswet 2019:** budget management and national audit:
  https://gov.sr/wp-content/uploads/2022/11/SB-2019-98-Comptabiliteitswet-1.pdf .
- **S29 — Wet Rekenkamer Suriname 2019:** appointments, investigative powers and
  reporting; article 45 sets commencement on 1 January 2020:
  https://www.sris.sr/wp-content/uploads/2020/10/Wet-op-de-Rekenkamer-2018.pdf .
- **S30 — Wet Constitutioneel Hof:** official record:
  https://www.dna.sr/wetgeving/surinaamse-wetten/wetten-na-2005/wet-constitutioneel-hof/ ;
  Assembly passage: https://www.dna.sr/nieuws/nieuwsoverzicht/overig/wet-constitutioneel-hof-goedgekeurd-door-dna/ ;
  official UN report recording entry into force on 11 October 2019 and execution on
  14 January 2020: https://docstore.ohchr.org/SelfServices/FilesHandler.ashx?enc=PvvEOHkF3YOtRUl4NC4loOOKalW96yDb4nsWOalug4GEnVN8x4CBQ36i5oDDhxlPjH7HZRexSR0yK9ZKMg2BWA%3D%3D ;
  the 2020 judgment records installation by May 2020 (S17).

## 3. National-scope application and baseline reasoning

The formal test is a new general rule directly governing national access or authority.
The colonial Staten are the relevant pre-independence national representative organ;
colonial acts are not excluded merely because Suriname was not yet sovereign. Rights,
citizenship, local/regional institutions, ordinary administration, criminal procedure,
police organization, fiscal settings and regulatory agencies do not qualify by
themselves. Seat totals and apportionment qualify formally as legislative composition,
but do not by themselves establish structural dimension (b). Voting and party-access
changes do not automatically prove independent representation. Special accusation,
audit and anti-corruption institutions qualify as national checks, while ordinary court
organization and personnel status are excluded.

The 1948 change is more than franchise expansion: it ended appointed members and
introduced a College van Algemeen Bestuur. The 1966 preference vote is a genuine
candidate-choice rule, but the 1963 and 1966 seat totals alone remain arithmetic.
The 2005 recall rule directly changes representatives' dependence on party leadership;
the 2016 replacement is not recycled into a rolling structural episode. The 2010
franchise timing change is substantive access, while passport and list-maintenance
changes are technical. Party deposits and campaign regulation do not establish durable
permanent-party state integration. OAS records no direct or indirect public party
funding (S24).

## 4. Accepted formal-event ledger

| ID | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---|---|---|---|
| RC-SUR-01 | 1948 | Outside coverage | Surinaamse Staatsregeling amendment: universal male and female suffrage, 21 elected members replacing the mixed elected/appointed body, and College van Algemeen Bestuur assisting the Governor. Direct national access, representation and executive composition. | S2, S3 |
| RC-SUR-02 | 1950 | Outside coverage | Interimregeling/Landsregeling: full internal self-government, a Regeringsraad and ministers responsible to the Staten. National executive authority and accountability. | S4 |
| RC-SUR-03 | 1952 | Outside coverage | Comptabiliteitswet: general national budget management, accounts, supporting records and Rekenkamer examination/reporting. | S5 |
| RC-SUR-04 | 1953 | Outside coverage | Landsverordening of 12 March establishes the independent Rekenkamer to supervise state finances and report; installation followed in 1954. | S6 |
| RC-SUR-05 | 1954 | Outside coverage | Statuut voor het Koninkrijk: Suriname becomes an autonomous country within the Kingdom, allocating domestic authority to national organs and reserving Kingdom affairs. | S7 |
| RC-SUR-06 | 1955 | Outside coverage | New Staatsregeling implements the Charter: King/Governor, ministers responsible to the Staten, national legislation and institutions. | S8 |
| RC-SUR-07 | 1963 | Outside coverage | Kiesreglement G.B. 1963 no. 5 increases the Staten to 36, with 24 person-majority and 12 nationwide proportional members. National legislative composition and selection. | S2, S3, S9 |
| RC-SUR-08 | 1966 | Outside coverage | Kieswet of 28 December expands the Staten to 39 and introduces preference voting in Paramaribo and the Suriname district. Composition and candidate choice. | S2, S3, S9 |
| RC-SUR-09 | 1975 | New | Independence Constitution: republic, elected President with two-consecutive-term restriction, ministers responsible to Parliament, 39-member Parliament, independent electoral bureau, audit, emergency and judicial checking. | S1, S10 |
| RC-SUR-10 | 1980 | Suspension | Algemeen Decreet A transfers governing authority to the Military Authority, declares emergency and suspends the Constitution; A-1 suspends Parliament and Council of Advice; B-4 preserves unaffected law. One annual ID. | S1, S11 |
| RC-SUR-11 | 1982 | Accepted through separate decrees | A-3 transfers governing authority exclusively to the Military Authority and suspends the shared rule in Decree A; A-4 constitutes that authority. A-11 is excluded as rights-and-duties content only. | S1, S12 |
| RC-SUR-12 | 1984 | CCP non-event | Algemeen Decreet A-17 creates a 31-member appointed National Assembly nominated by the military, unions and business, with appointment/recall and joint legislative, amendment, question and budget authority. | S1, S13 |
| RC-SUR-13 | 1987 | New | 1987 Constitution: President as head of government accountable to the elected Assembly, district PR legislature, emergency and national institutions. Decreet Politieke Organisaties adds registration and exclusion from elections; Kiesregeling creates independent electoral administration and direct district selection. One annual ID. | S1, S14 |
| RC-SUR-14 | 1988 | CCP non-event | Wet Staatsraad regulates composition, nomination and advisory/control/suspension powers of the national Council of State. | S15 |
| RC-SUR-15 | 1990 | CCP non-event | Reglement van Orde creates parliamentary operating rules and the Vaste Commissie voor de Staatsuitgaven with recurrent information and reporting authority. The December coup is not a formal rule. | S2, S16 |
| RC-SUR-16 | 1992 | Amendment | S.B. 1992 no. 38 removes the army's constitutional political role and State Council policy/control/suspension powers, changes ministerial accountability, Assembly and emergency institutions, and creates a Constitutional Court with abstract and concrete review. | S1, S17 |
| RC-SUR-17 | 1994 | CCP non-event | Wet Staatsraad amendment recasts party/functional nomination and composition, quorum and advice procedure and removes residual provisions after the 1992 reduction of Council powers. | S15 |
| RC-SUR-18 | 2001 | CCP non-event | Wet In Staat van Beschuldigingstelling Politieke Ambtsdragers creates Assembly consideration of prosecutions of national political officeholders, investigation, decision deadlines and automatic suspension. | S19 |
| RC-SUR-19 | 2005 | CCP non-event | Wet Terugroeping Volksvertegenwoordigers permits parties/combinations to recall national representatives for party-membership termination, defection or leaving the faction, and fills vacancies through the electoral authority. Other Kiesregeling changes are screened separately below. | S20 |
| RC-SUR-20 | 2007 | CCP non-event | Amendment adds articles 12a–12b: prosecution of political officeholders before the Court of Justice with three judges at first instance and five to nine on appeal. | S19 |
| RC-SUR-21 | 2010 | CCP non-event | Kiesregeling amendment lets a voter who turns 18 on or before election day vote, replacing exclusion based on age at the earlier nomination-list cutoff. | S21 |
| RC-SUR-22 | 2016 | CCP non-event | S.B. 2016 no. 114 and no. 122 replace the recall procedure for Assembly members, regulating grounds, authorized organ, service and termination. | S22 |
| RC-SUR-23 | 2017 | CCP non-event | Anti-corruptiewet creates an independent Anti-corruption Commission, public-official income/asset declarations, preventive investigation, reporting and prosecutorial referral. | S23 |
| RC-SUR-24 | 2019 | CCP non-event | S.B. 2019 nos. 54–55 change party-combination and deposit/access rules; Comptabiliteitswet 2019 recasts budget and audit authority; Wet Rekenkamer creates a new audit framework; Wet Constitutioneel Hof implements appointment, standing and review of laws and official acts. One annual ID. | S27–S30 |

## 5. Complete CCP disposition

| CCP year/type | Disposition |
|---|---|
| 1975 new | Accepted as RC-SUR-09 on the actual independence Constitution. |
| 1980 suspension | Accepted as RC-SUR-10 on Decrees A and A-1; B-4 is included in the same annual collapse. |
| 1981 interim | **Excluded.** The proposed provisional constitution never entered into force; no qualifying act is inferred from the CCP label (S12). |
| 1982 interim | **A-11 excluded as rights-only; year accepted through separate decrees A-3 and A-4 as RC-SUR-11.** A-3 exclusively reallocates governing authority and A-4 constitutes the Military Authority (S12). |
| 1987 new | Accepted as RC-SUR-13 on the Constitution, Decreet Politieke Organisaties and Kiesregeling. |
| 1992 amendment | Accepted as RC-SUR-16 on military/civilian authority, State Council, Assembly and constitutional review. |

This is a complete partition of all six supplied CCP event rows. The label difference
between chronology `Surinam` and content `Suriname` does not affect the reconciled
extracts or coding.

## 6. Additional non-CCP candidates and rejected formal acts

- **1936 Staatsregeling:** baseline only, not redated into 1945 (S2, S3).
- **1971 Politiehandvest:** police organization, powers and administration, not a new
  national political check. Official text:
  https://www.sris.sr/wp-content/uploads/2022/10/G.B.-1971-no.-70-Politiehandvest.pdf .
- **1981 proposed interim constitution:** failed to enter into force (S12).
- **1984 Wet Rechtspositie Rechterlijke Macht:** judicial employment status, not a new
  national checking capacity; record:
  https://www.dna.sr/wetgeving/surinaamse-wetten/wetten-na-2005/wet-rechtspositie-rechterlijke-macht-2024/ .
- **1987 Kiesregeling amendments nos. 70, 71, 83 and 84:** technical corrections and
  administration within RC-SUR-13, not separate annual IDs (S14).
- **1989 Wet Regionale Organen:** district and resort organization and local
  decentralization, outside national scope by itself (S18).
- **1990 December coup and 1991 early election:** coercive replacement and electoral
  operation under existing rules, not new general rules; the separate 1990 standing
  orders qualify instead (S2, S16).
- **1991 temporary Staatsraad continuation:** transitional continuity pending new
  appointments, not a new general rule (S15).
- **1996 consolidated Kiesregeling text:** consolidation, not a demonstrated new
  national access or authority rule (S14).
- **2003 Comptabiliteitswet amendment:** budget presentation by directorate, a technical
  accounting change rather than a new national check (S25). Interimregeling Financiële
  Decentralisatie is local financial decentralization:
  https://www.dna.sr/wetgeving/surinaamse-wetten/geldende-teksten-t-m-2005/interimregeling-financiele-decentralisatie/ .
- **2005 Kiesregeling amendment:** article 6a restates constitutional candidacy and
  the other provisions concern labels, local substitutes, identity documents and polling
  administration; the national Central Polling Bureau's composition alone creates no new
  authority. The separate 2005 recall act supplies RC-SUR-19 (S20).
- **2005 Wet Regionale Organen amendment and local substitutes:** local-only, not a
  second national event (S18).
- **2010 other Kiesregeling changes:** passport identification and polling-list
  clarification are technical administration; the actual franchise timing rule is
  accepted (S21).
- **2013 Rekenkamer chair legal-status/financial measures:** personnel and financial
  administration, not a new general audit authority:
  https://www.dna.sr/media/tlaalxr0/s-b-_2013_no-_171_wet_van_3_okt-_2013_inz-_rechtspositie_en_rechtmatigheid_van_de_voorzitter_rekenkamer_2013.pdf .
- **2015 Comptabiliteitswet amendment and electronic Gazette:** technical financial and
  publication administration (S26). The comprehensive Penal Code is ordinary criminal
  law and procedure.
- **2016 Energie Autoriteit Suriname:** regulatory administration, not national
  political authority:
  https://www.dna.sr/wetgeving/surinaamse-wetten/wetten-na-2005/wet-energie-autoriteit-suriname/ .
- **2017 Wet op de Jaarrekening and Maritieme Zones:** private/commercial accounting
  and territorial/resource regulation, excluded on national scope:
  https://gov.sr/wp-content/uploads/2022/05/wet-op-de-jaarrekening-sb-2017-no-84.pdf and
  https://www.dna.sr/wetgeving/surinaamse-wetten/wetten-na-2005/wet-maritieme-zones/ .
- **2019 nos. 54–55:** the deposit is an electoral-access condition, not durable
  financing of permanent ordinary party organizations; it cannot establish dimension
  (c) (S24, S27).
- **Elections, government formation, presidential succession and alternation:** routine
  operation of existing rules throughout, including 1987–2019, not new formal events.

## 7. Accepted structural episodes

### PS-SUR-01 — 1948–1949: proto-ministerial government and fully elected representation

- **Dimension (a), 1948 — separation and executive responsibility:** the 1948 order
  creates the College van Algemeen Bestuur to assist the Governor in everyday
  government, moving beyond the prior Governor/College van Bijstand arrangement.
  Direction: increased national institutional responsibility. Anchors: S2, S3.
- **Dimension (b), 1949 — independence/form of representation:** universal suffrage
  replaces the mixed body of ten elected and five Governor-appointed members with 21
  elected members. This is appointed selection replaced by direct national selection,
  not an inference from seat shares. Direction: more independent representation.
  Anchors: S2, S3.
- **Operative evidence:** the first general election under the order was held on
  30 May 1949, and the new College operated with the Governor. Election supplies
  implementation evidence, not the dimension by itself.
- **Effective pair:** 1948 (a) and 1949 (b), satisfying `1949-1948=1`. Principal year:
  **1949**. Process interval: 1948–1949. Confidence: **high**. Alternative: 1948 if
  coding only the legal capacity before its first electoral operation; 1949 is retained
  because operative evidence controls.

### PS-SUR-02 — 1975: sovereign parliamentary government and a new presidential term limit

- **Dimension (a), 1975 — national authority in practice:** independence replaces the
  Kingdom's residual foreign-affairs/defence allocation with a sovereign republic,
  Parliament and responsible ministers. Direction: sovereign separation of national
  authority. Anchor: S10; continuity from S7.
- **Dimension (d), 1975 — control of rulers:** article 28 creates a five-year presidency
  and bars a person after two consecutive terms for ten years. This is a new
  self-executing limit on executive continuity, not an election result. Direction:
  increased control. Anchor: S10.
- **Operative evidence:** the Constitution entered into force on 25 November 1975;
  Johan Ferrier became the first President and Henck Arron's ministerial government
  operated under the new order. The term rule immediately limited legal capacity and
  did not require two completed terms for proof (S10).
- **Effective pair:** both dimensions effective in **1975**, satisfying `1975-1975=0`.
  Principal year: **1975**. Confidence: **medium-high** because the President was largely
  ceremonial but the new office and self-executing continuity rule are explicit. A more
  restrictive alternative that treats the term rule as only a selection rule would reject
  the episode; it is retained under workflow §9(d).

### PS-SUR-03 — 1980: constitutional suspension and removal of elected representation

- **Dimension (a), 1980 — concentration in practice:** Decree A transfers governing
  authority to the Military Authority, suspends the Constitution and establishes decree
  rule; A-1 suspends Parliament and the Council of Advice. Direction: negative.
  Anchors: S11.
- **Dimension (b), 1980 — independence/form of representation:** A-1 removes the
  directly elected national Parliament without an elected replacement. Direct
  representation is removed, not merely weakened. Direction: negative. Anchors: S11.
- **Operative evidence:** both decrees took effect immediately on 13 August; the
  official parliamentary history records the legislature's suspension and subsequent
  military decree rule (S2).
- **Effective pair:** both in **1980**, satisfying `1980-1980=0`. Principal year:
  **1980**. Confidence: **high**. The February coup alone is not the legal anchor; the
  August decrees supply the required formal and operative changes.

### PS-SUR-04 — 1984–1985: appointed corporatist legislature restores a checking channel

- **Dimension (a), 1985 — changed checking in practice:** A-17 creates the National
  Assembly and gives it joint legislative, amendment, initiative, questioning and budget
  authority after decree-only government. Direction: restoration of a checking channel,
  though appointment remains military/corporatist. Anchors: S13.
- **Dimension (b), 1985 — independence/form of representation:** 14 members are
  nominated by the Military Authority, 11 by unions and 6 by business, and the President
  appoints/recalls them on nomination. Corporatist/appointed selection replaces general
  direct national selection. Direction: negative for electoral independence. Anchors:
  S13.
- **Operative evidence:** A-17 took effect on 1 January 1985 and the appointed Assembly
  operated through 14 December 1987 (S2, S13).
- **Effective pair:** both in **1985**, satisfying `1985-1985=0`. Principal year:
  **1985**. Process interval: 1984–1985. Confidence: **high**. Alternative: 1984 if
  promulgation were used instead of the decree's actual commencement; workflow §§10–12
  requires the operative year, so 1984 remains the formal year only.

### PS-SUR-05 — 1987: elected parliamentary government and direct party representation restored

- **Dimension (a), 1987 — changed authority in practice:** the Constitution replaces
  exclusive military government with an elected National Assembly, a President as head
  of government accountable to it, and ordinary legislative/checking institutions. The
  retained military political role is recorded as mixed direction. Anchors: S14, S17.
- **Dimension (b), 1987 — independence/form of representation:** district-based direct
  proportional election replaces the appointed corporatist Assembly. The party decree
  legalizes/regulates party organization and permits registered parties to submit lists,
  while excluding unregistered parties and those below the statutory condition. Direction:
  restored direct party representation with regulated access. Anchors: S14.
- **Operative evidence:** the Constitution took effect on 30 October 1987 and general,
  free and secret elections were administered on 25 November. The elected Assembly then
  elected and inaugurated the President in January 1988; these corroborate operation
  without moving the threshold date (S2, S14).
- **Effective pair:** both in **1987**, satisfying `1987-1987=0`. Principal year:
  **1987**. Confidence: **high** on the (a)+(b) pair; the military's continuing role is
  why direction is mixed rather than unqualified democratic completion. Alternative:
  1988 inauguration is corroboration only and does not create a later principal year.

### PS-SUR-06 — 2005–2007: party recall and appellate prosecution of political officeholders

- **Dimension (b), 2005 — independence of representation:** the Terugroepwet permits a
  party or combination to recall an elected representative for party-membership
  termination, defection or leaving the faction. This increases representatives'
  dependence on party leadership and is not seat arithmetic. Direction: negative for
  representative independence. Anchors: S20.
- **Dimension (a), 2007 — changed judicial checking in practice:** articles 12a–12b give
  the Court of Justice first-instance and appellate jurisdiction over political
  officeholders, with three judges at first instance and five to nine on appeal.
  Direction: strengthened judicial checking. Anchors: S19.
- **Operative evidence:** a recall was served on 30 November 2005 and litigated in 2009
  (S20); the court established the December-murder proceedings in November 2007 (S19).
  A second 2015 recall and the 2020 judgment further corroborate the recall mechanism
  but are not used to move the pair (S22).
- **Effective pair:** 2005 (b) and 2007 (a), satisfying `2007-2005=2`. Principal year:
  **2007**. Process interval: 2005–2007. Confidence: **medium-high** because the two
  substantive effects are distinct and both operated. The 2016 replacement is not an
  alternative endpoint: it is a later same-dimension change with no different operative
  partner by 2019.

## 8. Rejected structural windows

- **1948–1955:** responsible government was introduced in 1948 and strengthened in 1950
  and again under the 1954/1955 orders. Those later transfers and the 1952–1953 audit
  acts remain dimension (a); no different second dimension justifies an episode beyond
  PS-SUR-01.
- **1963–1966:** the 1963 nationwide PR supplement and 1966 increase to 39 are seat
  arithmetic. The 1966 preference vote is a real candidate-choice change (b), but no new
  (a), (c) or (d) within two years. No episode results.
- **1975–1980:** PS-SUR-02 and PS-SUR-03 are separate because each uses new effective
  changes: sovereignty/presidential limit in 1975 and military suspension/removal in
  1980. The 1980 episode does not rely on persistence of 1975.
- **1981–1984:** the 1981 proposal failed. A-3 in 1982 concentrates authority further
  (a); A-11 supplies only rights/duties and cannot add representation or another
  dimension. The 1984 appointed Assembly forms PS-SUR-04 on its own new (a)+(b) effects.
- **1987–1992:** the 1988 Council of State and 1990 standing orders are checking (a).
  The 1990 coup is not a new legal dimension. The 1992 military/civilian and State
  Council changes remain (a); the Constitutional Court was not staffed or operative in
  the window, so no different second dimension exists (S17).
- **1994–2001:** the 1994 Council amendment and the 2001 special accusation procedure
  are repeated dimension (a). They cannot be paired merely by giving checking two labels.
- **2001–2005:** the special 2001 procedure is (a) and the 2005 recall is (b), but the
  four-year gap fails `2005-2001=4>2`. The 2007 appellate change closes the valid
  2005–2007 pair instead.
- **2010–2016:** franchise timing expands access but does not automatically create
  independent representation. The 2016 recall replacement is dimension (b) only; no new
  operative (a), (c) or (d) closes an episode by 2019.
- **2017–2019:** the Anti-corruption Commission was not installed until May 2023, so the
  2017 Act cannot provide operative dimension (a) by 2019 (S23). The 2019 party-access
  changes are (b), but the Constitutional Court and new Rekenkamer framework began
  execution only in 2020 (S29, S30). No in-window (a)+(b) episode results.
- **Party finance throughout:** no durable rule-based financing of permanent ordinary
  party organizations was established (S24). Deposits and electoral-cost conditions do
  not supply dimension (c).
- **Later judgments and elections:** routine operation of existing checks corroborates
  effectiveness but does not create new dimensions or rolling episodes.

## 9. Annual-file construction and interpretation

The SUR rows in `data_clean/regime_structural.csv` use exactly
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.
It contains **75 ordered SUR rows for 1945–2019**, with no duplicate country-year.
The 24 formal-positive years carry sequential IDs RC-SUR-01 through RC-SUR-24. IDs
are empty in corresponding zero rows. Structural IDs appear only in principal years:
PS-SUR-01 in 1949, PS-SUR-02 in 1975, PS-SUR-03 in 1980, PS-SUR-04 in 1985,
PS-SUR-05 in 1987 and PS-SUR-06 in 2007. Alternative interpretations and later
implementation dates do not create additional annual flags. Persistence, elections,
appointments and later operation are not new episodes.

The annual IDs link back to the sourced ledger and episodes above. Formal and structural
counts, effective-window arithmetic and source coverage were checked against this note
before staging. The file remains calibration output pending user review.

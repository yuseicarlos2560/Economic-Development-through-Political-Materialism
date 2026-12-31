# Czechia (CZE) Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel. CCP supplies candidates only. Inclusion is determined from legal texts and operative evidence, not from CCP labels, missing rows, economic outcomes, V-Dem, Polity, or CHISOLS. Court judgments and elections are used as operative evidence only where expressly identified; they do not independently create a new general rule.

## 1. Continuity and result

CZE is coded as one continuous 75-year country series. Before 1993 the relevant national legal order is Czechoslovakia: the restored 1920 constitutional order and the provisional 1945 settlement, followed by the 1948, 1960, and 1968 federal orders. The Czech Republic is the successor Czech national order from 1 January 1993. Federal acts enter when they govern the whole predecessor state or establish the Czech republic's institutions. Slovak-only acts are excluded, as are local-only instruments, rights or policy alone, routine administration/procedure, individual successions, and failed proposals.

- **75 annual rows; 36 RegimeChange years and 10 StructuralChange episodes.** Formal IDs run RC-CZE-01 through RC-CZE-36; structural IDs run PS-CZE-01 through PS-CZE-10.
- `regime_change = 1` in **1945, 1946, 1947, 1948, 1949, 1952, 1954, 1957, 1960, 1964, 1967, 1968, 1969, 1970, 1971, 1975, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1998, 1999, 2000, 2001, 2002, 2003, 2006, 2009, 2012, 2013, 2016, and 2017**.
- `structural_change = 1` in **1946, 1948, 1954, 1971, 1990, 1994, 2004, 2009, 2013, and 2018**.
- CCP has no coverage for **1945–1992**, which are researched independently rather than treated as non-events. It has explicit coverage for all **27 years 1993–2019**, with one new constitution and seven amendment events. All eight CCP events are dispositioned below. Nineteen covered years are CCP non-events.
- There are **39 formal-zero years**: 48 uncovered years and 11 covered non-event years. The other eight covered non-event years are positive through separate statutes.

## 2. Named source register

S1–S2 are the original CCP sources. S3 is the official Chamber of Deputies gazette index used to screen all 75 years for national electoral, party/finance, judicial/checking, emergency, and parliamentary instruments. Zákony pro lidi is used as an authoritative primary-text reproduction alongside the official Chamber and e-Sbírka records. Later institutional records establish operation.

- **S1 — Comparative Constitutions Project, Chronology v6:** original raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). The supplied 75-year extract has 48 `ccp_coverage = False` years and 27 covered years.
- **S2 — Comparative Constitutions Project, Content v3, all eight CZE event rows:** original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). Content and imputation fields were treated only as navigation.
- **S3 — Chamber of Deputies, official Collection of Laws index:** [annual index](https://www.psp.cz/sqw/sbirka.sqw?cz=l), screened for every year 1945–2019, including non-CCP years and non-constitutional instruments.
- **S4 — 1945 provisional order and operation:** [Constitutional Decree 47/1945 on the Provisional National Assembly](https://www.zakonyprolidi.cz/cs/1945-47); [Government, decrees ended when the Assembly first met on 28 October 1945](https://vlada.gov.cz/cz/clenove-vlady/historie-minulych-vlad/decrees-of-the-president-of-the-republic-from-the-contemporary-perspective-2040/); [Chamber Archives, first session](https://pspen.psp.cz/public-media/the-archives-of-the-chamber/1890-2/).
- **S5 — 1946 constituent order and election:** [Constitutional Act 65/1946](https://www.zakonyprolidi.cz/cs/1946-65); [Election Act 67/1946](https://www.zakonyprolidi.cz/cs/1946-67); [Chamber, tradition of parliamentarism](https://pspen.psp.cz/chamber-members/legal-framework/tradition-parliamentarism/).
- **S6 — Parliamentary checking:** [Standing Orders Act 140/1947](https://www.zakonyprolidi.cz/cs/1947-140); [replacement Standing Orders Act 195/1949](https://www.zakonyprolidi.cz/cs/1949-195).
- **S7 — 1948 order and effective takeover:** [Constitutional Act 150/1948](https://czecon.law.muni.cz/content/en/ustavy/1948/); [Election Act 75/1948](https://www.zakonyprolidi.cz/cs/1948-75); [institutional history of the February takeover and Action Committees](https://politicalprisoners.eu/en/government-in-crisis.html); [scholarly review of constitution-making, including the single-list election](https://bazhum.muzhp.pl/media/texts/krakowskie-studia-z-historii-panstwa-i-prawa/2025-tom-18-numer-3/2_hablovic_knoll_pezl_kszhpip_18-3-2025.pdf).
- **S8 — 1952 judicial/checking and 1954 representation:** [Constitutional Act 64/1952 on courts and the prosecutor](https://www.zakonyprolidi.cz/cs/1952-64); [Election Act 27/1954](https://www.zakonyprolidi.cz/cs/1954-27); [Czech Statistical Office, electoral laws and operation 1954–1986](https://csu.gov.cz/docs/107508/6d48d2b0-1aaa-b953-a33a-97a4f6f4de22/422008k022.pdf?version=1.0).
- **S9 — Judicial selection and tenure:** [Act 36/1957 on election of judges](https://www.zakonyprolidi.cz/cs/1957-36).
- **S10 — 1960 Constitution:** [Constitutional Act 100/1960](https://czecon.law.muni.cz/content/en/ustavy/1960/), especially Articles 4 and 6 on KSČ and the National Front and Articles 39–45 on national institutions.
- **S11 — 1964 electoral and judicial rules:** [Election Act 34/1964](https://www.zakonyprolidi.cz/cs/1964-34); [Act 36/1964 on court organization and judicial elections](https://www.zakonyprolidi.cz/cs/1964-36); S8.
- **S12 — 1967 term and unimplemented electoral reform:** [Constitutional Act 112/1967](https://www.zakonyprolidi.cz/cs/1967-112); [Election Act 113/1967](https://www.zakonyprolidi.cz/cs/1967-113); S8 confirms that no election was held under the multi-candidate rules.
- **S13 — 1968 federation:** [Constitutional Act 143/1968](https://czecon.law.muni.cz/content/en/ustavy/1968/); [Masaryk University analysis of the new chambers, checking, and republic institutions](https://czecon.law.muni.cz/dokumenty/31564); S8 records interim and first-election arrangements.
- **S14 — 1969 implementation and judicial/parliamentary rules:** [Constitutional Act 10/1969 on the State Defence Council](https://www.zakonyprolidi.cz/cs/1969-10); [Federal Assembly Standing Orders Act 56/1969](https://www.zakonyprolidi.cz/cs/1969-56); [Constitutional Act 117/1969 extending terms](https://www.zakonyprolidi.cz/cs/1969-117); [Constitutional Act 155/1969 on courts and prosecution](https://czecon.law.muni.cz/dokumenty/31567/); [Senate history, Federal Assembly from 1 January 1969](https://www.senat.cz/informace/z_historie/studie/sbornik/bikameralismus-eng.php?O=14&ke_dni=2.2.2022).
- **S15 — 1970–1971 federal, succession, and electoral rules:** [Constitutional Act 125/1970](https://www.zakonyprolidi.cz/cs/1970-125); [Constitutional Act 43/1971 on five-year terms](https://czecon.law.muni.cz/dokumenty/31568/); [Election Act 44/1971](https://www.zakonyprolidi.cz/cs/1971-44); [Czech National Council Election Act 53/1971](https://www.zakonyprolidi.cz/cs/1971-53); [IPU, 1971 first federal elections](http://archive.ipu.org/parline-e/reports/arc/CZECHOSLOVAKIA_1971_E.PDF); S8.
- **S16 — Presidential succession:** [Constitutional Act 50/1975 permitting a new election when incapacity exceeds one year](https://www.zakonyprolidi.cz/cs/1975-50).
- **S17 — 1989 transition:** [Constitutional Act 135/1989 deleting KSČ's leading role](https://www.zakonyprolidi.cz/cs/1989-135); [Federal Assembly Standing Orders Act 31/1989](https://www.zakonyprolidi.cz/cs/1989-31); [Constitutional Acts 161/1989 and 182/1989](https://www.zakonyprolidi.cz/cs/1989-161) and [182/1989](https://www.zakonyprolidi.cz/cs/1989-182); [Constitutional Act 183/1989 on co-optation](https://www.zakonyprolidi.cz/cs/1989-183); [Roubal, documented parliamentary reconstruction and actual co-optations](https://www.sistory.si/cdn/publikacije/36001-37000/36118/ojs-130-article.html).
- **S18 — 1990 pluralist representation and party–state change:** [Act 15/1990 on political parties](https://www.zakonyprolidi.cz/cs/1990-15); [Constitutional Act 45/1990 shortening terms](https://www.zakonyprolidi.cz/cs/1990-45); [Constitutional Act 46/1990 on free mandate and selection](https://czecon.law.muni.cz/dokumenty/31596/); [Federal Assembly Election Act 47/1990](https://www.zakonyprolidi.cz/cs/1990-47); [Czech National Council Election Act 54/1990](https://www.zakonyprolidi.cz/cs/1990-54); [Constitutional Act 160/1990 on the State Defence Council](https://www.zakonyprolidi.cz/cs/1990-160); [Constitutional Act 376/1990 on the judiciary](https://www.zakonyprolidi.cz/cs/1990-376); [Constitutional Act 496/1990 returning KSČ property to the people](https://www.zakonyprolidi.cz/cs/1990-496); [IPU, June 1990 first multiparty elections](http://archive.ipu.org/parline-e/reports/arc/2084_90.htm).
- **S19 — 1991 Charter, constitutional adjudication, audit, parties, referendum, and judiciary:** [Constitutional Act 23/1991 and Charter](https://czecon.law.muni.cz/dokumenty/31575/); [Federal Assembly Standing Orders Act 56/1991](https://www.zakonyprolidi.cz/cs/1991-56); [Constitutional Act 91/1991 on the CSFR Constitutional Court](https://www.zakonyprolidi.cz/cs/1991-91); [Constitutional Act 133/1991 on the State Defence Council](https://www.zakonyprolidi.cz/cs/1991-133); [Constitutional Act 326/1991 on independent courts and appointment](https://czecon.law.muni.cz/dokumenty/31602/); [Constitutional Act 327/1991 on referendums](https://www.zakonyprolidi.cz/cs/1991-327); [Act 424/1991 on parties and movements](https://www.zakonyprolidi.cz/cs/1991-424); [Constitutional Act 481/1991 creating the Supreme Audit Office](https://www.zakonyprolidi.cz/cs/1991-481); [Act 491/1991 organizing the CSFR Constitutional Court](https://www.zakonyprolidi.cz/cs/1991-491); [scholarly account of establishment and delayed operation in 1992](https://repository.law.umich.edu/cgi/viewcontent.cgi?article=1628&context=mjil); [SAO official institutional history](https://www.nku.cz/en/about-us/conferences-seminars/the-supreme-audit-office-act-from-a-different-perspective---the-sao-board-member--mr-rudolf-nemecek-id6382/).
- **S20 — 1992 electoral/term reforms and 1993 succession:** [Election amendment 59/1992](https://www.zakonyprolidi.cz/cs/1992-59); [Federal Assembly election consolidated Act 60/1992](https://www.zakonyprolidi.cz/cs/1992-60); [Czech National Council election amendment 94/1992](https://www.zakonyprolidi.cz/cs/1992-94); [Czech National Council consolidated election Act 120/1992](https://www.zakonyprolidi.cz/cs/1992-120); [Constitutional Act 205/1992](https://www.zakonyprolidi.cz/cs/1992-205); [Constitutional Act 237/1992 on the Czech National Council term](https://www.zakonyprolidi.cz/cs/1992-237); [Government, Constitution 1/1993, adopted 16 December 1992 and effective 1 January 1993](https://vlada.gov.cz/en/za-premierem-a-vladou/constitution-of-the-czech-republic-new-8073/).
- **S21 — 1993 Constitutional Court and Supreme Audit Office:** [Act 166/1993 on the Supreme Audit Office](https://www.zakonyprolidi.cz/cs/1993-166); [Act 182/1993 on the Constitutional Court](https://www.zakonyprolidi.cz/cs/1993-182); [Kosař and Vyhnánek, commencement in July 1993 and first decision in December 1993](https://justin.law.muni.cz/media/3433661/justin-wp-202002-david-kosar-ladislav-vyhnanek-the-constitutional-court-of-czechia.pdf); S19 for audit operation.
- **S22 — Durable party finance:** [Act 117/1994, permanent and per-mandate subsidies, semiannual payment cycle, and payment authorized by 30 September 1994](https://e-sbirka.gov.cz/sb/1994/117); [Havlík and Pinková, transformation in 1994 and actual annual reports cross-checked with Ministry of Finance data](https://ozp-journal.uibk.ac.at/OEZP/article/download/1476/1161).
- **S23 — 1995 parliamentary and electoral rules and Senate operation:** [Chamber Standing Orders Act 90/1995](https://www.zakonyprolidi.cz/cs/1995-90); [Election Act 247/1995](https://www.zakonyprolidi.cz/cs/1995-247); [Senate, first election and constitutive session on 18 December 1996](https://www.senat.cz/informace/pro_verejnost/infocentrum/infocentrum_informace_o_senatu-eng.php).
- **S24 — 1996 party-finance and reporting changes:** [Act 322/1996](https://www.zakonyprolidi.cz/cs/1996-322).
- **S25 — 1998 tenure/emergency, 1999 Senate rules and Ombudsman:** [Constitutional Act 69/1998 shortening the Chamber term](https://www.zakonyprolidi.cz/cs/1998-69); [Constitutional Act 110/1998 on security](https://www.zakonyprolidi.cz/cs/1998-110); [Charter amendment 162/1998](https://www.zakonyprolidi.cz/cs/1998-162); [Senate Standing Orders Act 107/1999](https://www.zakonyprolidi.cz/cs/1999-107); [Act 349/1999 on the Public Defender of Rights](https://www.zakonyprolidi.cz/cs/1999-349); [Ombudsman, first election on 18 December 2000](https://www.ochrance.cz/en/aktualne/otakar-motejl-justice-democracy-and-serving-the-people/).
- **S26 — 2000 electoral, security, and party-finance rules:** [Election amendment 204/2000](https://www.zakonyprolidi.cz/cs/2000-204); [Constitutional Act 300/2000 on parliamentary control of armed forces](https://www.zakonyprolidi.cz/cs/2000-300); [party-finance amendment 340/2000](https://www.zakonyprolidi.cz/cs/2000-340).
- **S27 — 2001 party finance, EU checking, and excluded regional/central-bank amendments:** [party-finance amendment 104/2001](https://www.zakonyprolidi.cz/cs/2001-104); [State Bond Program Act 170/2001 and permanent-subsidy change](https://www.zakonyprolidi.cz/cs/2001-170); [regional amendment 176/2001](https://www.zakonyprolidi.cz/cs/2001-176); [Constitutional Act 395/2001 on international organizations, parliamentary information, and treaty review](https://www.zakonyprolidi.cz/cs/2001-395); [Constitutional Act 448/2001 on the central bank](https://www.zakonyprolidi.cz/cs/2001-448).
- **S28 — 2002 EU instruments and 2003–2004 operation:** [Election amendments 37/2002](https://www.zakonyprolidi.cz/cs/2002-37), [171/2002](https://www.zakonyprolidi.cz/cs/2002-171), and [230/2002](https://www.zakonyprolidi.cz/cs/2002-230); [Constitutional Act 515/2002 on the EU-accession referendum](https://www.zakonyprolidi.cz/cs/2002-515); [Act 62/2003 on European Parliament elections](https://www.zakonyprolidi.cz/cs/2003-62); [Czech Statistical Office, first European Parliament election on 11–12 June 2004](https://csu.gov.cz/produkty-archiv/10n1-04-2004-elections___methodology_); [Government statement on the June 2003 accession referendum](https://mzv.gov.cz/jnp/en/issues_and_press/archive/statements/x2003/x2003_06_20_statement_of_the_government_of_the_czech_1.html); [Senate activity in 2003](https://www.senat.cz/cinnost/zpravy/vyrzpr2003/index-eng.php?ke_dni=9.1.2024&O=14).
- **S29 — 2006 preventive checking:** [Act 342/2006, including amendment of the Ombudsman Act](https://www.zakonyprolidi.cz/cs/2006-342); [Association for the Prevention of Torture, 2006 OPCAT amendment designating the Ombudsman](https://www.apt.ch/sites/default/files/publications/NPM.Guide%20%281%29.pdf).
- **S30 — 2009 annulled and valid dissolution rules and treaty review:** [one-off Constitutional Act 195/2009](https://www.zakonyprolidi.cz/cs/2009-195); [Constitutional Court judgment annulling Act 195 on 10 September 2009](https://www.zakonyprolidi.cz/cs/2009-318); [Constitutional Act 319/2009 on mandatory dissolution upon the Chamber's proposal](https://e-sbirka.gov.cz/sb/2009/319); [Constitutional Court, *Treaty of Lisbon I*, 26 November 2008](https://www.usoud.cz/en/decisions/20081126-pl-us-1908-treaty-of-lisbon-i-1/).
- **S31 — 2012 direct presidential selection and 2013 operation/accountability:** [Constitutional Act 71/2012](https://www.zakonyprolidi.cz/cs/2012-71); [Presidential Election Act 275/2012](https://www.zakonyprolidi.cz/cs/2012-275); [Constitutional Act 98/2013 on prosecution during mandates](https://www.zakonyprolidi.cz/cs/2013-98); [OSCE, first direct presidential election, 11–12 January 2013](https://odihr.osce.org/odihr/elections/101126).
- **S32 — 2016 party-finance oversight and operation:** [Act 302/2016 creating the independent party-finance oversight office and reporting/sanction regime](https://www.zakonyprolidi.cz/cs/2016-302); [Office, 2017 campaign-finance sanction decision](https://udhpsh.cz/wp-content/uploads/2017/10/2017-10-31.pdf).
- **S33 — 2017 inter-chamber and EU checking:** [Act 300/2017 on relations between the Chamber of Deputies and Senate](https://www.zakonyprolidi.cz/cs/2017-300); [Senate 2018 report describing the Act's implementation](https://www.senat.cz/cinnost/zpravy/vyrzpr2018/vyrzpr18.pdf).
- **S34 — Political-institute financing in operation:** [Ministry of Finance, 2018 final account recording CZK 34.746 million in political-institute contributions](https://mf.gov.cz/assets/attachments/Zaverecny-ucet_Kap-398_2018_Vseobecna-pokladni-sprava.pdf); [Transparency International, eligibility beginning in 2018 and recurring payments](https://www.transparentnivolby.cz/kraje2020/2020/09/16/cssd-ods-a-ano-ziskaly-na-statnich-prispevcich-za-poslednich-deset-let-tri-a-pul-miliardy-korun-ze-statniho-rozpoctu/).

## 3. National-scope application and dating

Formal acceptance requires a new general rule directly governing national political access or authority. Accepted components include national voting/candidacy and party competition, durable public party finance, selection/tenure/succession of national officers, judicial appointment/governance and prosecutorial checking, constitutional adjudication, emergency/decree allocation, legislative audit, ombudsman and substantive parliamentary checking. National-scope rules governing judicial selection are assessed by their allocation of authority, not by assuming ordinary court organization is a check. Local-only government, boundaries, rights and socioeconomic policy alone, technical electoral administration, routine court organization/procedure, ministries, individual officeholders, transitional implementation, court judgments under existing rules, and failed or annulled proposals are excluded.

Formal years use promulgation or the legal order's formal entry-into-force convention. The Czech Constitution was adopted in December 1992 but expressly entered into force on **1 January 1993**, so it is coded in 1993. The 1968 federation was promulgated in 1968 and took effect on 1 January 1969; formal and structural dates remain separate. Structural pairing uses effective years and requires different dimensions with `end-start <= 2`. Seat totals, mandate formulas, apportionment, and party shares alone are arithmetic. A formally enacted electoral reform that was never applied supplies no operative representation dimension. Persistence and repeated checking are not recycled as new episodes.

## 4. Accepted formal-event ledger

“Uncovered” means CCP has no row and is not evidence of a non-event. “Non-event” means CCP explicitly records no constitutional event; the official act independently establishes the qualifying rule. Multiple acts in one year collapse into one annual ID.

| ID | Year | CCP status | Qualifying act(s) and national content | Sources |
|---|---:|---|---|---|
| RC-CZE-01 | 1945 | Uncovered | Constitutional Decrees 20–21/1945 allocated provisional legislative authority; Decree 47/1945 created a 300-member Provisional National Assembly, franchise, eligibility, and national legislative/checking powers. | S1, S3, S4 |
| RC-CZE-02 | 1946 | Uncovered | Constitutional Act 65/1946 constituted the unicameral Constituent National Assembly; Act 67/1946 established direct, equal, secret PR selection in 28 territorial constituencies. | S1, S3, S5 |
| RC-CZE-03 | 1947 | Uncovered | Act 140/1947 supplied substantive parliamentary questioning, committee, confidence, and government-relations rules. | S1, S3, S6 |
| RC-CZE-04 | 1948 | Uncovered | Constitutional Act 74/1948 altered interim selection/authority; Act 75/1948 established National Front electoral selection; Constitutional Act 150/1948 replaced the national constitution, unicameral legislature, executive, and judicial rules. | S1, S3, S7 |
| RC-CZE-05 | 1949 | Uncovered | Act 195/1949 replaced the National Assembly's general standing orders, including government questioning, confidence, committees, and presidial authority. | S1, S3, S6 |
| RC-CZE-06 | 1952 | Uncovered | Constitutional Act 64/1952 reorganized courts and the prosecutor, judicial election, military-court reach, and the General Prosecutor's supervision of ministries and other public authorities. | S1, S3, S8 |
| RC-CZE-07 | 1954 | Uncovered | Constitutional Act 26/1954 and Act 27/1954 replaced PR with single-member majority districts, ended compulsory voting and nationality restrictions, expanded armed-forces franchise, and supplied candidate recall rules. | S1, S3, S8 |
| RC-CZE-08 | 1957 | Uncovered | Act 36/1957 introduced three-year elected judicial tenure, eligibility, removal, reporting, and prosecutorial-consent rules for people's and regional courts. | S1, S3, S9 |
| RC-CZE-09 | 1960 | Uncovered | Constitutional Act 100/1960 replaced the national order, expressly constitutionalized KSČ's guiding role and the National Front, shortened legislative terms, and reallocated national legislative, executive, and judicial authority. | S1, S3, S10 |
| RC-CZE-10 | 1964 | Uncovered | Act 34/1964 replaced national electoral legislation; Act 36/1964 replaced court organization and judicial selection/tenure, including four-year terms and removal/reporting rules. | S1, S3, S11 |
| RC-CZE-11 | 1967 | Uncovered | Constitutional Act 112/1967 set the next electoral term; Act 113/1967 introduced four-to-eight-member districts and more candidates than seats, while retaining National Front nomination. Non-application prevents a structural dimension, not formal inclusion. | S1, S3, S12 |
| RC-CZE-12 | 1968 | Uncovered | Constitutional Acts 77/1968 and 143/1968 prepared and established the federation, bicameral Federal Assembly, Czech and Slovak National Councils, national-republic governments, checking, and selection rules. Acts 81/1968 and 28/1968 also altered judicial/national-committee rules; 144/1968 and 171/1968 are screened separately. | S1, S3, S13 |
| RC-CZE-13 | 1969 | Uncovered | Constitutional Act 10/1969 on defence/emergency authority; Act 56/1969 supplied substantive bicameral relations, interrogation, committees, and confidence rules; Constitutional Act 117/1969 extended national terms; Constitutional Act 155/1969 reallocated judicial appointment and prosecutorial accountability. | S1, S3, S14 |
| RC-CZE-14 | 1970 | Uncovered | Constitutional Act 125/1970 recentralized federal economic, administrative, legislative, and executive authority and expanded Federal Assembly consent requirements. | S1, S3, S15 |
| RC-CZE-15 | 1971 | Uncovered | Constitutional Act 43/1971 set five-year terms; Acts 44/1971 and 53/1971 restored single-member majority electoral selection and public candidate recall for the Federal Assembly and Czech National Council. | S1, S3, S15 |
| RC-CZE-16 | 1975 | Uncovered | Constitutional Act 50/1975 allowed the Federal Assembly to elect a new president for a new term when incapacity exceeds one year, a general succession rule rather than an individual succession. | S1, S3, S16 |
| RC-CZE-17 | 1989 | Uncovered | Act 31/1989 supplied parliamentary checking; Constitutional Act 135/1989 removed KSČ's leading role and redefined the National Front; Acts 161/1989 and 182/1989 changed federal authority; Act 183/1989 authorized co-optation to national legislatures. | S1, S3, S17 |
| RC-CZE-18 | 1990 | Uncovered | Act 15/1990 legalized and registered parties/movements; Constitutional Act 45/1990 shortened terms; Act 46/1990 established free mandate and direct selection; Acts 47/1990 and 54/1990 introduced competitive PR; Act 160/1990 changed defence authority; Act 376/1990 changed judicial independence/appointment; Acts 496–497/1990 transferred former ruling-party assets. | S1, S3, S18 |
| RC-CZE-19 | 1991 | Uncovered | Act 56/1991 supplied parliamentary checking; Constitutional Act 23/1991 included national political association/electoral access, not merely rights; Acts 91/1991 and 491/1991 created the CSFR Constitutional Court; Act 133/1991 altered defence authority; Act 326/1991 altered judicial independence and appointment; Act 327/1991 created referendum access; Act 424/1991 replaced party registration/competition; Act 481/1991 created an independent audit institution. | S1, S3, S19 |
| RC-CZE-20 | 1992 | Uncovered | Acts 59/1992, 60/1992, 94/1992, and 120/1992 changed federal and Czech electoral selection; Acts 205/1992 and 237/1992 changed national legislative terms. The new Czech Constitution is coded in 1993 by its express effective date. | S1, S3, S20 |
| RC-CZE-21 | 1993 | New, evntid 280 | Constitution 1/1993 created the sovereign Czech parliamentary order, direct PR Chamber and majority Senate selection, executive tenure/checking, Constitutional Court, and independent audit. Act 166/1993 organized the Supreme Audit Office; Act 182/1993 organized the Constitutional Court's appointment, jurisdiction, and operation. | S1, S2, S20, S21 |
| RC-CZE-22 | 1994 | Non-event | Act 117/1994 created recurring permanent and per-mandate public subsidies for continuing parties, annual reporting and independent audit, and a payment cycle beginning in 1994. | S1, S22 |
| RC-CZE-23 | 1995 | Non-event | Act 90/1995 supplied substantive Chamber checking; Act 247/1995 codified PR Chamber and two-round majority Senate selection, eligibility, candidate access, preference voting, and electoral review. | S1, S23 |
| RC-CZE-24 | 1996 | Non-event | Act 322/1996 revised recurring party contributions, permitted business forms, public annual financial reporting, and payment suspension. | S1, S24 |
| RC-CZE-25 | 1998 | Amendment, evntid 2202 | Constitutional Act 69/1998 shortened the Chamber's term; Act 110/1998 created emergency declaration, time-limit, parliamentary-consent, armed-forces, and expedited-legislation rules. Charter amendment 162/1998 is not needed. | S1, S2, S25 |
| RC-CZE-26 | 1999 | Non-event | Act 107/1999 supplied Senate checking; Act 349/1999 created an independently elected Public Defender with investigation, reporting, and public-authority checking powers. | S1, S25 |
| RC-CZE-27 | 2000 | Amendment, evntid 2203 | Act 204/2000 changed overseas voting, selection/allocation, and electoral review; Act 300/2000 revised parliamentary and governmental armed-forces authority; Act 340/2000 changed party financing. | S1, S2, S26 |
| RC-CZE-28 | 2001 | Amendment, evntid 282 | Acts 104/2001 and 170/2001 changed permanent party subsidies; Constitutional Act 395/2001 added international-transfer consent, advance parliamentary information/opinion, and pre-ratification Constitutional Court review. Regional Act 176/2001 and central-bank Act 448/2001 are excluded. | S1, S2, S27 |
| RC-CZE-29 | 2002 | Amendment, evntid 283 | Constitutional Act 515/2002 required an EU-accession referendum, made its result substitute for parliamentary ratification, and added presidential and Constitutional Court review. Electoral amendments 37/2002, 171/2002, and 230/2002 are screened; the constitutional component independently qualifies. | S1, S2, S28 |
| RC-CZE-30 | 2003 | Non-event | Act 62/2003 established direct PR selection of the Czech European Parliament delegation, eligibility, preference choice, and electoral administration/review. | S1, S28 |
| RC-CZE-31 | 2006 | Non-event | Act 342/2006 amended the Ombudsman's authority and information access for preventive monitoring, implementing the OPCAT framework. | S1, S29 |
| RC-CZE-32 | 2009 | Amendment, evntid 4006 | Constitutional Act 319/2009 required the President to dissolve the Chamber when it so resolves by a three-fifths vote, adding a general early-election/control mechanism. Act 195/2009 is excluded separately as annulled. | S1, S2, S30 |
| RC-CZE-33 | 2012 | Amendment, evntid 4007 | Constitutional Act 71/2012 replaced indirect with direct two-round presidential election, changed nomination/succession, and expanded gross constitutional-violation impeachment; Act 275/2012 supplied the general electoral procedure and judicial review. | S1, S2, S31 |
| RC-CZE-34 | 2013 | Amendment, evntid 4008 | Constitutional Act 98/2013 limited Chamber and Constitutional Court judicial immunity to the duration of a mandate, a direct tenure/checking rule. | S1, S2, S31 |
| RC-CZE-35 | 2016 | Non-event | Act 302/2016 created an independent central party-finance oversight office with appointment safeguards, public accounts/reporting, audit, sanctions, and new party-institute financing rules. | S1, S32 |
| RC-CZE-36 | 2017 | Non-event | Act 300/2017 supplied general inter-chamber/external-relations rules and implemented the constitutional EU-information/opinion and possible joint-organ mechanism. | S1, S33 |

All other years have `regime_change = 0`.

## 5. Complete CCP-event disposition

| CCP year/event | Disposition |
|---|---|
| 1993 new, evntid 280 | **Accepted — RC-CZE-21:** express entry into force on 1 January 1993, with the Court and audit statutes independently identified. |
| 1998 amendment, evntid 2202 | **Accepted — RC-CZE-25:** Act 69/1998 changes legislative tenure and Act 110/1998 changes emergency/security authority. Act 162/1998 concerns rights/property and is not needed. |
| 2000 amendment, evntid 2203 | **Accepted — RC-CZE-27:** Act 300/2000 changes armed-forces checks; Acts 204/2000 and 340/2000 independently qualify. |
| 2001 amendment, evntid 282 | **Accepted — RC-CZE-28:** Act 395/2001 supplies EU/parliamentary/treaty checks; Acts 104/2001 and 170/2001 change permanent party finance. Regional Act 176/2001 and central-bank Act 448/2001 are excluded. |
| 2002 amendment, evntid 283 | **Accepted — RC-CZE-29:** Act 515/2002 creates referendum access, ratification substitution, and review. |
| 2009 amendment, evntid 4006 | **Accepted — RC-CZE-32:** Act 319/2009 creates general Chamber self-dissolution. The separate one-off Act 195/2009 was annulled and is excluded. |
| 2012 amendment, evntid 4007 | **Accepted — RC-CZE-33:** direct presidential selection and impeachment. |
| 2013 amendment, evntid 4008 | **Accepted — RC-CZE-34:** time-limited parliamentary and judicial immunity. |

The **19 covered CCP non-event years** are 1994–1997, 1999, 2003–2008, 2010–2011, and 2014–2019. Eight become positive through separate official acts (1994, 1995, 1996, 1999, 2003, 2006, 2016, and 2017); eleven remain zero (1997, 2004, 2005, 2007, 2008, 2010, 2011, 2014, 2015, 2018, and 2019).

## 6. Additional non-CCP candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1945–1946 citizenship, confiscation, extraordinary criminal courts, local national committees | Citizenship/property and ordinary criminal adjudication or local government are excluded. Constitutional Decree 57/1946 ratifying presidential decrees is not separately treated as a new substantive rule; Acts 65/1946 and 67/1946 control. |
| 1948 Act 74/1948 and post-coup administration | Act 74 is included as an interim national selection/authority rule; the coup itself is not a formal act. It supplies operative party–state evidence only. |
| 1950 constitutional public-administration act; 1951 Ministry of State Control | Routine administration and executive inventory, excluded. The General Prosecutor's distinct 1952 national supervisory rule is included. |
| 1953–1956 Slovak national organs and local national committees | Slovak-only and local instruments are excluded, never imported into CZE. |
| 1961 and 1963 electoral-term/district measures; 1966 amendment | Technical dates, constituency maintenance, and implementation without a new general rule, excluded. |
| 1967 national committees; 1968 nationality rights and ministry inventories | Local government, rights alone, and administration are excluded. Act 143/1968 supplies the qualifying national/federal content. |
| 1973–1983 boundaries, education, ministries, State Defence restructuring | Territorial changes, policy, and routine administration are excluded. Act 50/1975 is the only qualifying national rule in this interval; no rolling events are inferred. |
| 1988 central ministries and ordinary court amendments | Routine public administration and judicial organization are excluded. |
| 1989–1990 state names/symbols and economic reform | Renaming and rights/economic policy alone are excluded. Acts 135/1989 and 46/1990 control the political transformation. Act 100/1990 is screened as economic/ownership/federal-competence content, not an independent qualifying rule. |
| 1990–1992 Constitutional Court proposals | Failed constitutional and direct-presidential proposals are excluded. Only enacted Acts 91/1991 and 491/1991 supply the court. |
| 1992 Slovak Constitution and Slovak-only electoral/judicial acts | Excluded from CZE. Czech federal and Czech National Council instruments control. Act 542/1992 is not needed because the electoral/term rules qualify independently; dissolution is not treated as a new general rule by itself. |
| 1993 transitional acts 4/1993 and 29/1993 | Transitional implementation without an additional general rule is excluded. |
| 1994–2019 Constitutional Court judgments | Judgments operating existing jurisdiction are operative evidence only, not annual formal events. |
| 1996 electoral amendment 212/1996 | Constituency and place-name corrections are excluded; Act 322/1996 independently qualifies. |
| 1997 higher territorial self-government Act 347/1997 | Subnational devolution alone is excluded. |
| 1998 Charter amendment 162/1998 | Property/rights content alone is excluded; Acts 69/1998 and 110/1998 qualify. |
| 2001 regional Act 176/2001 and central-bank Act 448/2001 | Subnational government and monetary/bank organization are excluded; Act 395/2001 and party-finance acts qualify. |
| 2002 Courts and Judges Act 6/2002 | Ordinary court organization and administration without a demonstrated new general national checking rule is excluded; Act 515/2002 controls. |
| 2004 electoral Act 418/2004 and party-finance Act 556/2004 | Technical electoral/amount administration without a new general mechanism is excluded. |
| 2005 administrative and ordinary judicial measures | No qualifying national access or authority change is established. |
| 2006 electoral amendments 323/2006 and 480/2006 | Technical administration is excluded; Act 342/2006 independently qualifies through preventive checking. |
| 2007–2008 routine electoral, judicial, and administrative measures | No new general national rule is established. |
| 2009 one-off Act 195/2009 | **Excluded as annulled** by the Constitutional Court on 10 September 2009; it never supplies a structural dimension. Act 319/2009 is valid and general. |
| 2010 regional referendum Act 118/2010, electoral Act 195/2010, party-finance Act 345/2010 | Regional-only and technical/amount administration are excluded. |
| 2011 regional Act 135/2011 | Subnational devolution alone is excluded. |
| 2014 electoral Acts 58/2014 and 59/2014 | Technical administration without substantive selection/access change is excluded. |
| 2015 parliamentary and judicial routine measures | No new qualifying general rule is established. |
| 2016 electoral Act 114/2016 | Technical electoral administration is excluded; Act 302/2016 independently qualifies. |
| 2017 European political parties Act 246/2017 | EU-level implementation without an independent new national party-competition mechanism is excluded; Act 300/2017 qualifies. |
| 2018 electoral Act 72/2018 | Technical administration is excluded. |
| 2019 omnibus electoral Act 38/2019 | Training, commission administration, and technical changes are excluded; no new substantive selection/access rule is established. |
| Ordinary elections, appointments, government formation, and succession throughout | Operate existing rules; used only as implementation evidence where expressly stated. |

## 7. Accepted StructuralChange episodes

### PS-CZE-01 — process [1945,1946], principal year 1946

**Effective pair: (a) 1945 + (b) 1946. Confidence: high. Direction: restoration of representative legislation and direct national selection.**

- **(a) Legislative authority — anchor:** Decrees 20–21/1945 and 47/1945 replaced rule by presidential decree with a provisional national legislature and its checking powers (S4).
- **Effective evidence:** the Provisional National Assembly held its first session on **28 October 1945**, ending decree legislation (S4).
- **(b) Independence/form of representation — anchor:** Constitutional Act 65/1946 and Election Act 67/1946 restored direct, equal, secret PR national selection in territorial constituencies (S5).
- **Effective evidence:** the May 1946 election constituted the new Assembly under those rules (S5).
- **Window:** `1946-1945 = 1`.

### PS-CZE-02 — process [1948,1948], principal year 1948

**Effective pair: (c) 1948 + (b) 1948. Confidence: medium-high. Direction: party–state concentration and exclusion of independent national representation.**

- **(c) Party–state relationship — anchor:** the February 1948 government reconstruction and National Front Action Committees transferred durable state and organizational control to KSČ; the 1948 Constitution supplied the subsequent national order (S7).
- **Effective evidence:** Action Committees actually operated, a KSČ-dominated government was constituted, and the former ruling-party monopoly governed the May election and new state order (S7).
- **(b) Independence/form of representation — anchor:** Act 75/1948 and the new Constitution established National Front-controlled selection (S7).
- **Effective evidence:** the **30 May 1948** election presented one National Front list, eliminating independent party competition for national mandates (S7).
- **Window:** `1948-1948 = 0`.

**Review sensitivity:** the code rests on the actual single list and party–state takeover, not on labeling the Constitution socialist. The alternative of treating formal multiparty text as continued competitive representation is rejected by operative evidence.

### PS-CZE-03 — process [1952,1954], principal year 1954

**Effective pair: (a) 1953 + (b) 1954. Confidence: medium-high. Direction: centralized prosecutorial checking alongside single-member territorial representation.**

- **(a) Prosecutorial/judicial checking — anchor:** Constitutional Act 64/1952 gave the General Prosecutor supreme supervision over ministries, courts, national committees, institutions, officials, and citizens, and introduced elected judicial tenure (S8).
- **Effective evidence:** the Act took effect on **1 January 1953**, placing the new prosecutorial hierarchy and judicial selection into operation (S8).
- **(b) Independence/form of representation — anchor:** Act 27/1954 replaced PR with single-member majority districts and National Front candidates (S8).
- **Effective evidence:** the 1954 national election used the new single-member districts; the official electoral history confirms the system change and actual operation (S8).
- **Window:** `1954-1953 = 1`.

This is a changed territorial representative relationship, not the increase from 300 to 368 seats, which is excluded as arithmetic.

### PS-CZE-04 — process [1968,1971], principal year 1971

**Effective pair: (a) 1969 + (b) 1971. Confidence: medium-high. Direction: new bicameral/federal checking followed by direct national-republic representation.**

- **(a) Reconstituted legislature and checking — anchor:** Constitutional Act 143/1968 created the bicameral Federal Assembly, separate Czech and Slovak National Councils, confidence rules, and anti-majoritarian protections (S13).
- **Effective evidence:** the Federal Assembly and Czech National Council began operating on **1 January 1969**, with the existing National Assembly becoming the House of People and a House of Nations selected under transitional rules (S13, S14).
- **(b) Independence/form of representation — anchor:** Acts 43/1971, 44/1971, and 53/1971 established direct single-member elections for the Federal Assembly and Czech National Council (S15).
- **Effective evidence:** the first direct federal and Czech National Council elections occurred on **26–27 November 1971** (S15).
- **Window:** `1971-1969 = 2`.

The Federal Assembly's new authority supplies (a); federal devolution alone is not used as (b). Direct selection after the interim appointed/continued arrangement supplies (b).

### PS-CZE-05 — process [1989,1990], principal year 1990

**Effective pair: (c) 1989 + (b) 1990. Confidence: high. Direction: end of ruling-party monopoly and restoration of competitive national representation.**

- **(c) End of ruling-party monopoly — anchor:** Constitutional Act 135/1989 deleted Article 4 and redefined the National Front as a voluntary association (S17).
- **Effective evidence:** parliamentary reconstruction and co-optations brought Civic Forum/Public Against Violence into national legislatures in December 1989–January 1990, ending KSČ's effective monopoly; Acts 496–497/1990 subsequently transferred ruling-party property (S17, S18).
- **(b) Competitive independent representation — anchor:** Act 15/1990 registered parties/movements; Acts 46/1990, 47/1990, and 54/1990 established free mandate and competitive PR selection (S18).
- **Effective evidence:** the **8–9 June 1990** elections were the first multiparty national elections in over 40 years (S18).
- **Window:** `1990-1989 = 1`.

The 1991 Constitutional Court and audit office are not used to manufacture another episode from this transformation.

### PS-CZE-06 — process [1993,1994], principal year 1994

**Effective pair: (a) 1993 + (c) 1994. Confidence: high. Direction: operative constitutional adjudication and durable multiparty integration into public finance.**

- **(a) Constitutional adjudication — anchor:** Constitution 1/1993 and Act 182/1993 created the Constitutional Court's appointment, jurisdiction, and operation (S20, S21).
- **Effective evidence:** the Court began work in **July 1993** and issued its first decision in **December 1993**, demonstrating actual constitutional review (S21).
- **(c) Permanent party–state finance — anchor:** Act 117/1994 created recurring permanent and per-mandate subsidies for continuing parties, with reporting, independent audit, and semiannual payments (S22).
- **Effective evidence:** the statute authorized and required payment by **30 September 1994**; annual financial reports and Ministry of Finance data establish recurring operation. Beneficiaries were continuing parties, support concerned ordinary activity, the rule was durable, and payments/audit operated (S22).
- **Window:** `1994-1993 = 1`.

The direction is mixed: opposition organizations gained ordinary capacity while permanent parties became integrated into state finance. Election reimbursement alone would not satisfy dimension (c); the permanent and per-mandate mechanisms control.

### PS-CZE-07 — process [2001,2004], principal year 2004

**Effective pair: (a) 2002 + (b) 2004. Confidence: medium-high. Direction: new EU parliamentary/treaty checking and a new direct channel of representation.**

- **(a) Parliamentary and constitutional EU checking — anchor:** Constitutional Act 395/2001, effective **1 June 2002**, required parliamentary consent to transfers of national authority, advance government information and chamber opinions, and pre-ratification Constitutional Court review (S27).
- **Effective evidence:** the new framework operated during EU accession, including the 2003 referendum and Senate consideration of EU instruments (S28). The 2002 Act 515 supplied the referendum and review implementation.
- **(b) Independence/form of representation — anchor:** Act 62/2003 created direct PR selection of Czech MEPs, with candidate preference and electoral review (S28).
- **Effective evidence:** Czech voters elected 24 MEPs for the first time on **11–12 June 2004** under that Act (S28).
- **Window:** `2004-2002 = 2`.

**Review alternative:** if the European Parliament is treated as only another electoral arena with no independent representative relationship, the episode fails. The retained interpretation rests on a newly created direct supranational representative channel and new EU checking, not seat totals. The 2003 accession referendum corroborates operation but is not relabelled as a separate dimension.

### PS-CZE-08 — process [2001,2009], principal year 2009

**Effective pair: (a) 2008 + (d) 2009. Confidence: high. Direction: operative treaty review and a new legislative early-election mechanism.**

- **(a) Constitutional treaty adjudication — anchor:** Article 87(2), inserted by Constitutional Act 395/2001, authorized the Constitutional Court to block ratification of incompatible treaties (S27).
- **Effective evidence:** the Court actually exercised this distinct review in *Treaty of Lisbon I*, decided **26 November 2008** (S30). The judgment is operative evidence, not a new formal event.
- **(d) Capacity to control rulers/legislature — anchor:** Constitutional Act 319/2009 required the President to dissolve the Chamber when it resolves by three-fifths, adding an early-election mechanism independent of the President's prior discretionary grounds (S30).
- **Effective evidence:** the amendment was self-executing on **14 September 2009**, immediately changing the Chamber's legal capacity to terminate its term; no election is needed to prove a new legal capacity (S30).
- **Window:** `2009-2008 = 1`.

The annulled one-off Act 195/2009 is not used. Act 319/2009 remains valid and is not treated as a failed proposal.

### PS-CZE-09 — process [2012,2013], principal year 2013

**Effective pair: (d) 2013 + (a) 2013. Confidence: high. Direction: direct electoral control of the presidency and expanded constitutional accountability.**

- **(d) Electoral control of executive continuity — anchor:** Constitutional Act 71/2012 replaced indirect parliamentary selection with direct two-round presidential election and new nomination rules (S31).
- **Effective evidence:** voters directly elected the President for the first time on **11–12 January 2013**, replacing indirect executive selection (S31).
- **(a) Presidential/parliamentary/judicial checking — anchor:** the same Act expanded impeachment from high treason to gross violation of the Constitution, effective **8 March 2013**, with Senate and Chamber consent and Constitutional Court adjudication; Act 98/2013 separately limited immunity to the mandate (S31).
- **Effective evidence:** the new impeachment and mandate-limited immunity rules took effect in 2013, creating a general enforceable accountability capacity (S31).
- **Window:** `2013-2013 = 0`.

Direct election supplies (d), not a second representation dimension. The 2016 party-finance oversight office is too distant to pair and is assessed separately.

### PS-CZE-10 — process [2016,2018], principal year 2018

**Effective pair: (a) 2017 + (c) 2018. Confidence: medium-high. Direction: independent party-finance oversight and new durable integration of party-linked institutes into public finance.**

- **(a) Party-finance checking — anchor:** Act 302/2016 created an independent central oversight office with appointment safeguards, reporting, audit, and sanction powers (S32).
- **Effective evidence:** the office operated in 2017, reviewing accounts and imposing campaign-finance sanctions (S32).
- **(c) Party-linked institute financing — anchor:** the same Act created political institutes as continuing research, publication, educational, and cultural organizations and a recurring public subsidy equal to 10% of the party's ordinary activity contribution, with semiannual payments (S32, S34).
- **Effective evidence:** Ministry of Finance recorded **CZK 34.746 million** in political-institute contributions in 2018, followed by recurring payments. The beneficiaries are continuing party-linked institutes, the support concerns ordinary non-campaign activity, the entitlement is rule-based and durable, and payments actually operated (S34).
- **Window:** `2018-2017 = 1`.

The two effects are independently substantive: new independent checking is (a), while integration of continuing party-linked research/education organizations into state finance is (c). Campaign regulation alone would not establish (c); the actual recurring institute payments supply it.

## 8. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1948 as a rolling sequence | Provisional legislature, 1946 election, 1948 takeover | PS-CZE-01 and PS-CZE-02 are separated by the actual takeover. The 1947 standing orders and 1948 Constitution are not used to infer additional dimensions from routine parliamentary persistence. |
| 1949–1951 | Replacement standing orders, Ministry of State Control, administration | At most one new checking/administrative dimension; no independent representation, party–state, or ruler-control change is established. |
| 1957–1960 | Elected judicial tenure; 1960 KSČ constitutionalization | Judicial governance repeats (a). KSČ's effective monopoly already existed from 1948; constitutionalizing it in 1960 is not a new operative (c). No episode. |
| 1964–1967 | Judicial election and multi-candidate electoral reform | Act 113/1967 was never used, so it supplies no effective (b). The 1964 judicial change is only (a). |
| 1968–1971 as federation-only devolution | Federal Assembly and republic institutions | PS-CZE-04 requires and retains both (a) bicameral/federal checking and (b) direct representation in 1971. Without the first direct elections, the window would fail for one dimension. |
| 1975–1988 | Presidential incapacity rule, administrative and boundary reforms | One succession rule and administration, with no different effective dimension. No new structural episode. |
| 1991–1992 | CSFR Constitutional Court, independent audit, referendum, Charter | The Court began operating in 1992 and audit is also (a). A referendum does not independently establish (b). The 1990 party/election transformation is not recycled as persistence. |
| 1993–1996 | Constitutional Court, permanent finance, Senate | PS-CZE-06 uses (a) 1993 + (c) 1994. Senate operation in 1996 is one (b). Pairing it with 1994 finance would recycle the dimension already used; the Court in 1993 and audit creation in 1992 exceed the permitted intervals. No additional 1996 event. |
| 1998–2002 | Emergency powers, Ombudsman, electoral reform, EU checking | Emergency and Ombudsman are both (a). The 5%/10%/15%/20% mandate thresholds already existed, and overseas franchise and allocation changes do not establish (b). No 2002 episode. |
| 2001–2004 alternative | EU referendum, parliamentary checks, MEP selection | PS-CZE-07 is retained only with the new EU checking and direct representative channel. A referendum is not an extra dimension, and MEP seat arithmetic is not evidence. |
| 2006–2009 | Ombudsman expansion, Lisbon review, self-dissolution | PS-CZE-08 uses the actual first treaty review (a) and the new self-executing early-election capacity (d). The 2006 ombudsman expansion is repeated (a), and annulled Act 195 supplies nothing. |
| 2010–2015 | Regional referendums, direct presidential election, immunity | PS-CZE-09 uses direct election (d) and 2013 accountability (a). Regional-only instruments and routine administration provide no additional pair. |
| 2016–2018 | Oversight office and political-institute financing | PS-CZE-10 is retained because the independent office became operative in 2017 and recurring institute payments began in 2018, `2018-2017 = 1`. A construction based only on campaign transparency would fail (c); the actual durable institute payments distinguish it. |

All remaining windows have at most one supported new dimension, repeated dimension (a), excluded local/policy content, unimplemented text, or persistence of a prior transformation.

## 9. Annual-file construction and interpretation

The CZE rows in `data_clean/regime_structural.csv` have exactly the six columns in the required order: `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.

- 75 ordered CZE rows, 1945–2019, with no duplicates;
- `regime_change = 1` for RC-CZE-01 through RC-CZE-36, otherwise 0;
- `structural_change = 1` only for PS-CZE-01 through PS-CZE-10;
- formal IDs are sequential and blank in formal-zero years;
- structural IDs are sequential and blank outside principal years;
- corresponding zero rows have blank IDs;
- multiple acts in a year collapse into one annual ID.

Formal one marks a new national rule. Structural one marks the second effective dimension of a specific episode, not its enactment year or later persistence. Thus 2004 and 2018 have `regime_change = 0` and `structural_change = 1`: the EU-checking rule took effect in 2002, while the second dimension became operative with the 2004 MEP election; the oversight office operated in 2017 and recurring institute payments began in 2018.

### Review-sensitive judgments

1. **PS-CZE-02 (1948):** the effective KSČ takeover and single National Front list establish (c)+(b), rather than treating constitutional multiparty forms as continuing competition. Removing that operative evidence would defeat the episode.
2. **PS-CZE-03 (1954):** the General Prosecutor's national supervisory hierarchy is treated as a real checking/governance allocation, while the seat increase is excluded. Single-member territorial representation supplies (b).
3. **PS-CZE-04 (1971):** bicameral federal checking is not relabelled as representation. The interim Federal Assembly became effective in 1969; direct federal/Czech elections in 1971 supply the second dimension within two years.
4. **PS-CZE-06 (1994):** Act 117/1994 meets all four permanent-integration tests: continuing parties, ordinary recurring support, durable entitlement, and actual payments/audit. The principal year is 1994, not a later election year.
5. **PS-CZE-07 (2004):** the retained interpretation treats the first direct MEP delegation as a new representative channel and the 2002 EU-consent/review framework as (a). Rejecting the independent-channel interpretation removes the episode; no inference is drawn from MEP seat shares.
6. **PS-CZE-08 (2009):** the 2008 Lisbon judgment supplies actual treaty review, while Act 319/2009 is self-executing. The separate annulled Act 195 is excluded.
7. **PS-CZE-09 (2013):** direct presidential election is (d); the new gross-violation impeachment rule and time-limited immunity supply (a), with both effective in 2013.
8. **PS-CZE-10 (2018):** independent party-finance checking and political-institute financing are distinct effects, not two labels for campaign regulation. The principal year is the first actual recurring-payment year, 2018, not the Act's promulgation year or the oversight office's first year alone.
9. **Formal-only sensitivities:** Act 113/1967 is formal despite non-use; Act 50/1975 is a general succession rule rather than an individual succession; Act 515/2002 qualifies through referendum access and review, while ordinary judicial administration is excluded; Act 319/2009 is accepted while Act 195/2009 is excluded as annulled; Act 300/2017 is included as substantive inter-chamber/EU checking rather than routine parliamentary procedure.

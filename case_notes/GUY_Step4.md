# Guyana Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status:** calibration pending user review. The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel.
`StructuralChange` is the episode-level label for the panel's `power_structure`
variable. No economic outcomes, V-Dem, Polity or CHISOLS classifications were used as
coding evidence.

## 1. Continuity and result

GUY is one continuous country through the British Guiana constitutional orders,
independence on 26 May 1966, the republic on 23 February 1970, the 1980 Constitution,
and later reforms. The **1928 British Guiana Constitution Order**, as amended in 1943
and 1945, supplies the baseline at 1 January 1945: a Legislative Council with elected
and nominated members, appointed executive government and restricted franchise. Pre-
1945 instruments are baseline and are not redated into the panel. The 1953 bicameral
and ministerial order, its October 1953 suspension, the 1956 temporary order, the
1961 internal-self-government order, the 1964 unicameral/PR order, the 1965 orders,
and the 1966 independence order are successive instruments in this same series, not
new panel countries.

- `RegimeChange = 1` in **28 country-years**.
- `StructuralChange = 1` in **7 principal years**: **1953, 1961, 1964, 1978, 1980,
  1991 and 2000**.
- Episodes are **PS-GUY-01 [1952,1953]**, **PS-GUY-02 [1961,1961]**,
  **PS-GUY-03 [1964,1964]**, **PS-GUY-04 [1978,1978]**, **PS-GUY-05 [1980,1980]**,
  **PS-GUY-06 [1990,1992]** and **PS-GUY-07 [2000,2000]**. The effective pair for
  PS-GUY-06 is 1990–1991, with 1992 as the alternative operative endpoint.
- The supplied chronology has **24 CCP events** (three new constitutions and 21
  amendments) and **30 CCP non-event years**. The 1945–1965 period is outside CCP
  coverage and was screened directly, not treated as CCP non-event. All 24 CCP events
  are partitioned below. Two additional years qualify through statutes: 1990 (separate
  electoral statute) and 1997 (Integrity Commission). The 2003 and 2004 accepted
  ledgers also include the non-CCP fiscal and audit statutes.

## 2. Named source register

### Candidate data and early constitutional instruments

- **S1 — CCP Chronology v6 and Content v3:** Guyana rows in
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv` and
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; project portal:
  https://comparativeconstitutionsproject.org/download-data/ . The supplied 75-year
  chronology and all 24 content rows were used without reloading the full CCP files.
- **S2 — 1928 British Guiana Constitution Order, primary-text reproduction:**
  https://vlex.co.uk/vid/british-guiana-constitution-order-812313269 . The 1945 No.
  990 amendment adds the electoral-income definition.
- **S3 — 1945 franchise instrument and 1949 amendment:** UK Hansard, *British Guiana
  (Franchise)*, 17 October 1945:
  https://api.parliament.uk/historic-hansard/people/mr-george-hall/1945 ; 1949 No.
  2200 (remuneration and title only): https://www.legislation.gov.uk/uksi/1949/2200/made .
- **S4 — Legislative Council—Extension of Duration Order in Council 1952, No. 2055:**
  https://www.legislation.gov.uk/uksi/1952/2055/pdfs/uksi_19522055_en.pdf .
- **S5 — 1953 instruments:** Constitution Order No. 586:
  https://www.legislation.gov.uk/uksi/1953/586/pdfs/uksi_19530586_en.pdf ; Emergency
  Order No. 1479: https://www.legislation.gov.uk/uksi/1953/1479/pdfs/uksi_19531479_en.pdf ;
  Temporary Provisions Order No. 1910:
  https://www.legislation.gov.uk/uksi/1953/1910/pdfs/uksi_19531910_en.pdf ; declassified
  British records of dismissal and interim government:
  http://www.guyananews.org/govt/declassified_british_documents_1953.html .
- **S6 — British Guiana (Constitution) (Temporary Provisions) (Amendment) Order in
  Council 1956, No. 2030:** https://www.legislation.gov.uk/uksi/1956/2030/pdfs/uksi_19562030_en.pdf .
- **S7 — 1961 Constitution and operation:** Order No. 1188:
  https://www.legislation.gov.uk/uksi/1961/1188/contents/made ; Wynn Parry Commission
  account of the August 1961 order and internal self-government:
  https://www.guyananews.org/govt/wynnparry_report.html ; official parliamentary
  history: https://parliament.gov.gy/about-parliament/history-of-parliament/1000 .
- **S8 — 1964 instruments:** Constitution Order No. 921:
  https://www.legislation.gov.uk/uksi/1964/921/contents/made ; Emergency Provisions
  Order No. 776: https://www.legislation.gov.uk/uksi/1964/776/pdfs/uksi_19640776_en.pdf ;
  No. 2 Order (unicameral substitution): https://www.legislation.gov.uk/uksi/1964/1970/pdfs/uksi_19641970_en.pdf ;
  No. 3 Order (ministerial limit removed): https://www.legislation.gov.uk/uksi/1964/2040/pdfs/uksi_19642040_en.pdf .
- **S9 — 1965 orders and responsible-government restoration:** No. 587:
  https://www.legislation.gov.uk/uksi/1965/587/contents/made ; No. 979:
  https://www.legislation.gov.uk/uksi/1965/979/contents/made ; No. 2161 (police
  recruitment exception and Premier retitling): https://www.legislation.gov.uk/uksi/1965/2161/pdfs/uksi_19652161_en.pdf ;
  UK Hansard's account of restored ministerial government:
  https://api.parliament.uk/historic-hansard/commons/1966/apr/29/guyana-independence-bill .
- **S10 — Guyana Independence Order 1966, No. 575, including Schedule 2 Constitution:**
  https://parliament.gov.gy/documents/proclamations/18059-statutory_instrument_guyana_independence_order_1966_no_575.pdf .

### Post-independence constitutional and electoral acts

- **S11 — Constitution of Guyana (Amendment) Act 1969, Act 1, article 34:**
  https://parliament.gov.gy/documents/acts/11840-act_no_1_of_1969-_constitution_of_guyana.pdf .
- **S12 — Republic Act 1970, Act 9:** https://parliament.gov.gy/documents/acts/11568-act_no_9_of_1970-_republic_act.pdf ;
  1970 Constitution primary-text reproduction: https://pdba.georgetown.edu/Constitutions/Guyana/guyana70.html .
- **S13 — 1973 Privy Council termination:** Constitution (Amendment) Act 1973, Act 19,
  discussed at https://www.fhylaw-gy.com/law-review/fundamental-rights-in-guyana-after-the-constitutional-reforms ;
  parliamentary bill record: https://parliament.gov.gy/bill-status/detail/constitution-amendment-bill-1973 .
- **S14 — 1978 amendment and Constituent Assembly:** bill record:
  https://parliament.gov.gy/bill-status/detail/constitution-amendment-bill-1978 ;
  official minutes of the No. 2 amendment and the 21 July Constituent Assembly:
  https://parliament.gov.gy/documents/minutes/10594-161st_sitting_minutes_of_proceeding_17th_july_1978_-_14th_january_1980.pdf .
- **S15 — 1980 Constitution, official consolidated text and amendment annotations:**
  https://parliament.gov.gy/constitution.pdf ; alternative primary-text reproduction:
  https://www.refworld.org/legal/legislation/natlegbod/1980/en/91586 ; Parliament's
  institutional history: https://parliament.gov.gy/GUYANA%20PARLIAMENT%20HISTORY%202009-1.pdf .
- **S16 — 1984 Public Service Appellate Tribunal Act and 1987 Order:** act record:
  https://parliament.gov.gy/publications/acts-of-parliament/public-service-appellate-tribunal-act-1984 ;
  Order No. 38 record: https://parliament.gov.gy/publications/subsidiary-legislation/orders/order-no-38-of-1987-the-constitution-constitution-amendment-order-1987 .
- **S17 — Constitution (Amendment) Act 1988, Act 1:** https://www.parliament.gov.gy/documents/acts/8533-act_1_of_1988_constitution_amendment.pdf .
- **S18 — 1990 instruments:** Constitution (Amendment) Act 1990, Act 23 (property):
  https://www.parliament.gov.gy/documents/acts/8503-act_23__of_1990_constitution_amendment.pdf ;
  Election Law (Reform) Act 1990, Act 25, and Election Laws (Amendment) (No. 2) Act
  1990, Act 29: https://www.parliament.gov.gy/documents/acts/8509-act_29_of_1990_electuon_laws.pdf ;
  IFES implementation report: https://www.ifes.org/publications/final-report-guyana-election-assistance-project-october-1990-november-1992 ;
  Carter Center observation report: https://www.cartercenter.org/publication/final-report-guyana-1990-1992/ .
- **S19 — 1991 constitutional amendments:** Act 1 (parliamentary life):
  https://oxcon.ouplaw.com/display/10.1093/law:ocw/law-ocw-cd390.regGroup.1/law-ocw-cd390 ;
  Act 12 (elections): https://oxcon.ouplaw.com/display/10.1093/law:ocw/law-ocw-cd392.regGroup.1/law-ocw-cd392 ;
  Act 35 (recall of Parliament): https://oxcon.ouplaw.com/display/10.1093/law:ocw/law-ocw-cd394.regGroup.1/law-ocw-cd394 ;
  Act 36 (residency and elections): https://oxcon.ouplaw.com/display/10.1093/law:ocw/law-ocw-cd395.regGroup.1/law-ocw-cd395 .
- **S20 — Election Laws (Amendment) Act 1992, Act 11:**
  https://www.parliament.gov.gy/documents/acts/5890-11_of_1992_election_laws_(_amendment)_act_1992.pdf .
- **S21 — Constitution (Amendment) Act 1993, Act 21 (local-election-only temporary
  commission):** https://www.parliament.gov.gy/documents/acts/5939-21_of_1993_constitution_(amendment)_act_1993.pdf .
- **S22 — Constitution (Amendment) Act 1995, Act 15:**
  https://www.parliament.gov.gy/documents/acts/6021-15_of_1995_constitution_(amendment)_act_1995.pdf .
- **S23 — Integrity Commission Act 1997, Act 20:** https://www.integritycommission.gov.gy/downloads/send/2-the-act/1-integrity-commission-act-1997 ;
  consolidated primary text: http://www.oas.org/juridico/spanish/mesicic2_guy_integrity_comm_act.pdf .
- **S24 — 2000 amendments and GECOM operation:** Act 2 (permanent GECOM and Leader of
  Opposition): https://parliament.gov.gy/documents/acts/6473-act_no._2_of_2000_constitution_(amendment)_acr_2000.pdf ;
  Act 11 (Ethnic Relations Commission): https://parliament.gov.gy/documents/acts/6481-act_no.11_opf_2000_constitution_(amendment)_(no.2_act_2000.pdf ;
  Act 14 (assembly lists, party defections and representation):
  https://parliament.gov.gy/documents/acts/6483-act_14_of_2000_constitution_(amendment)_(no.3)_act_2000.pdf ;
  Act 17 (presidential eligibility/two-term limit and confidence):
  https://www.parliament.gov.gy/documents/acts/6486-act_no.17_of_2000_constitution_(amendment)_(no.4)_act_2000.pdf ;
  GECOM institutional history: https://www.gecom.org.gy/public/home/about .
- **S25 — 2001 amendments:** Act 3 (electoral list):
  https://www.parliament.gov.gy/documents/acts/4458-act_no._3_of_2001.pdf ; Act 4 (local
  government only): https://www.parliament.gov.gy/documents/acts/4459-act_no._4_of_2001.pdf ;
  Act 5 (service and rights commissions): https://www.parliament.gov.gy/documents/acts/4557-act_no._5_of_2001.pdf ;
  Act 6 (judiciary, CCJ, autonomy and appointments): https://www.parliament.gov.gy/documents/acts/4558-act_no._6_of_2001.pdf ;
  Act 7 (defence/security): https://www.parliament.gov.gy/documents/acts/4559-act_no._7_of_2001.pdf ;
  Act 8 (parliamentary scrutiny and appointments): https://www.parliament.gov.gy/documents/acts/4560-act_no._8_of_2001.pdf .
- **S26 — 2003 instruments:** Act 5 (two-clause amendment) official bill record:
  https://parliament.gov.gy/chamber-business/bill-status/constitution-amendment-act-2003 ;
  Act 10 (rights): https://parliament.gov.gy/documents/acts/4619-act_no_10_of_2003.pdf ;
  Fiscal Management and Accountability Act 2003, Act 20:
  https://finance.gov.gy/wp-content/uploads/2021/01/fiscal_management_and_accountability_act_2003-1.pdf .
- **S27 — 2004 Caribbean Court of Justice Act and Audit Act:** CCJ Act 16:
  https://parliament.gov.gy/documents/acts/4644-act_no._16_of_2004.pdf ; Audit Act 5:
  https://finance.gov.gy/wp-content/uploads/2021/01/audit_act_2004-2.pdf .
- **S28 — Constitution (Amendment) Act 2006, Act 24, election-period account from the
  published act:** https://www.fhylaw-gy.com/commentary/2006-05-the-first-application-to-the-ccj-from-guyana-tax-on-a-property-company-and-no-equitable-interests-in-land .
- **S29 — Constitution (Amendment) Act 2007, Act 22 (party recall):**
  https://parliament.gov.gy/documents/acts/2795-act_no_22.pdf .
- **S30 — Constitution (Amendment) Act 2009, Act 5 (security-sector committee):**
  https://parliament.gov.gy/documents/acts/2938-act_no._5.pdf ; 18 March 2010 debate
  showing terms of reference were only then being addressed:
  https://parliament.gov.gy/documents/hansards/march_18,_2010.pdf ; later non-operation:
  https://guyanachronicle.com/2014/10/23/parliamentary-security-oversight-committee-still-to-be-convened-speaker-to-write-house-leaders-on-issue/ .
- **S31 — Constitution (Amendment) Act 2015, Act 2, official Gazette:**
  https://officialegazette.gov.gy/api/pdf/d7800615-1e76-4257-8006-151e7622570b.pdf .
- **S32 — Constitution (Amendment) Act 2016, Act 1 (Parliament Office):**
  https://parliament.gov.gy/documents/acts/5713-act_no._1_of_2016.pdf .
- **S33 — 1971 official act inventory used for the discrepancy check:** Act 25 fiscal
  act and surrounding years: https://www.parliament.gov.gy/publications/acts-of-parliament/P960 ,
  https://www.parliament.gov.gy/publications/acts-of-parliament/P970 , and
  https://www.parliament.gov.gy/publications/acts-of-parliament/P980 ; the 1971 local-
  authority election bill: https://www.parliament.gov.gy/bill-status/detail/local-authorities-elections-amendment-act-1971 .
- **S34 — 1976 education/property amendment:** Act 9:
  https://parliament.gov.gy/documents/acts/10943-act_no._9_of_1976_-_constitution_%28amendment%29_act_1976.pdf .

## 3. National-scope application and baseline

A constitutional label does not decide the formal code. Local-government elections and
autonomy, municipal or village institutions, ordinary public administration, rights,
education, property, citizenship and routine judicial procedure are excluded unless the
same act directly changes national political access, selection/tenure or institutional
authority. Legislative seat totals and apportionment qualify formally as composition,
but do not by themselves establish structural dimension (b). A public-service tribunal
or police-complaints process is not automatically a constitutional check on rulers.
General emergency powers and restrictions on constitutional review qualify when they
alter national authority, but a specific emergency declaration is only implementation.

The 1945 election ordinance is a direct national electoral-access change. The 1949
remuneration/title amendment is excluded as administration. The 1952 extension is a
national tenure change. The 1953 order, emergency/temporary orders, 1956 restoration,
1961 order, 1964 order and emergency order, first two 1965 orders, and 1966 order are
accepted. The third 1965 order is excluded as a time-limited police recruitment
exception plus retitling. The 1971 CCP entry is excluded because the complete official
1971 act inventory contains no constitutional amendment and no separate national
qualifying act; the nearby local-authority bill is local-only. The 1976, 1984, 1987 and
1990 constitutional amendments are excluded on their own content. The 1990 CCP year is
nevertheless accepted through Act 25's transfer of national election-administration
authority. The 1993 temporary commission is expressly limited to local elections and
is excluded. The 2003 formal event rests on the FMAA, not on the rights amendment.
Act 5 of 2003 remains review-sensitive: its two-clause official record did not supply
an independent qualifying component in this review; no attempt is made to infer a
national rule from the CCP label alone.

## 4. Accepted formal-event ledger

| ID | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---|---|---|---|
| RC-GUY-01 | 1945 | Outside coverage | Legislative Council (Elections) Ordinance 1945: reduced electoral-income/property threshold; No. 990 supplies the general income definition. Direct national electoral access. | S2, S3 |
| RC-GUY-02 | 1952 | Outside coverage | No. 2055: suspends the five-year dissolution rule until a fresh Council is appointed/elected, extending legislative tenure and delaying electoral replacement. | S4 |
| RC-GUY-03 | 1953 | Outside coverage | No. 586 creates bicameral legislature, universal adult suffrage and ministerial government; Emergency No. 1479 and Temporary Provisions No. 1910 suspend that order and substitute nominated interim institutions and Governor-centred emergency authority. Collapsed to one annual ID. | S5 |
| RC-GUY-04 | 1956 | Outside coverage | No. 2030 restores elected members to the Legislative Council, candidacy rules and dissolution timing; also creates a Police Service Commission and emergency powers. | S6 |
| RC-GUY-05 | 1961 | Outside coverage | No. 1188 creates internal self-government: elected Legislative Assembly, Senate, Premier and ministerial responsibility, with reserved Governor powers. | S7 |
| RC-GUY-06 | 1964 | Outside coverage | No. 921 replaces the Senate and first-past-the-post constituencies with a unicameral House elected by proportional representation; No. 776 alters emergency authority/expenditure; No. 1970 completes unicameral substitutions; No. 2040 removes the cap on ministers. | S8 |
| RC-GUY-07 | 1965 | Outside coverage | Nos. 587 and 979 restore and adjust responsible ministerial government and the constitutional allocation of executive authority. | S9 |
| RC-GUY-08 | 1966 | New | Independence Order and Schedule 2 Constitution: sovereign state, Governor-General, Prime Minister/Cabinet, National Assembly, electoral system, judicature and service commissions. | S10 |
| RC-GUY-09 | 1969 | Amendment | Act 1 amends article 34 to alter the National Assembly's permitted non-elected membership from four to six or more as Parliament determines. National legislative composition. | S11 |
| RC-GUY-10 | 1970 | New | Republic Constitution and Act 9: President replaces monarch/Governor-General, republican executive and succession, continuance and Privy Council termination. | S12 |
| RC-GUY-11 | 1973 | Amendment | Act 19 completes termination of remaining Privy Council appeals/references and reallocates final national adjudication to Guyana's Court of Appeal. | S13 |
| RC-GUY-12 | 1978 | Amendment | Referendum-backed constitutional amendment removes referendum entrenchment and enables a Constituent Assembly; No. 2 alters article 82/parliamentary tenure. | S14 |
| RC-GUY-13 | 1980 | New | Act 2 replaces the 1970 order with executive presidency, presidential election by list plurality, National Assembly, Parliament, emergency powers and judicial/service institutions. | S15 |
| RC-GUY-14 | 1988 | Amendment | Act 1 bars specified court challenges to pre-1980-law validity and to alleged failures of consultation/participation under Chapter II, directly restricting national constitutional review. | S17 |
| RC-GUY-15 | 1990 | Accepted through separate statute | Election Law (Reform) Act 25 transfers national election preparation/administration and personnel authority to the Elections Commission; Act 29 completes the national registration/list regime. Act 23 is excluded as property-only. | S18 |
| RC-GUY-16 | 1991 | Amendment | Act 1 extends Parliament's life; Act 12 reconstitutes the Elections Commission and appointment/control; Act 35 recalls Parliament and regulates its membership; Act 36 restores elector-residency and changes commission quorum. One annual ID. | S19 |
| RC-GUY-17 | 1992 | Amendment | Act 11 temporarily vests appointment, removal and discipline of national election/registration staff in the Elections Commission chair, subordinates the Chief Election Officer and Commissioner of Registration, and changes voter-list rules. | S20 |
| RC-GUY-18 | 1995 | Amendment | Act 15 temporarily reconstitutes GECOM with opposition-nominated chair list, six bipartisan members and direct appointment/discipline of national election and registration staff. | S22 |
| RC-GUY-19 | 1997 | CCP non-event | Act 20 creates the independent Integrity Commission, declarations by national officeholders, inquiry and report-to-DPP accountability. | S23 |
| RC-GUY-20 | 2000 | Amendment | Act 2 makes GECOM permanent and transfers staff/control; Act 11 creates the Ethnic Relations Commission and parliamentary/ethnic-party oversight; Act 14 rewrites PR constituencies and party-defection vacancies; Act 17 imposes a two-term presidential limit and adds confidence and appointment rules. One annual ID. | S24 |
| RC-GUY-21 | 2001 | Amendment | Act 3 controls entry to the official electors list; Acts 5–8 create independent rights/procurement commissions, judicial and financial autonomy, CCJ/appointment rules and parliamentary scrutiny. Act 4 is local-only. | S25 |
| RC-GUY-22 | 2003 | Amendment | FMAA Act 20 establishes national appropriation, budget execution, public-fund, reporting and accountability rules. Acts 5 and 10 are excluded from the accepted component. | S26 |
| RC-GUY-23 | 2004 | Accepted through separate statute | CCJ Act 16 implements final appellate jurisdiction, CCJ original jurisdiction and binding precedent; Audit Act 5 creates the independent Audit Office, external audit and Public Accounts Committee supervision. | S27 |
| RC-GUY-24 | 2006 | Amendment | Act 24 substitutes four months for three months as the election deadline after dissolution of the Eighth Parliament. Direct national electoral timing. | S28 |
| RC-GUY-25 | 2007 | Amendment | Act 22 makes list MPs vacate their seats on declared defection or on a party-list representative's written recall after consultation, changing representatives' tenure and dependence on party leadership. | S29 |
| RC-GUY-26 | 2009 | Amendment | Act 5 inserts article 119D, creating the Parliamentary Oversight Committee on the Security Sector with policy/administration scrutiny powers and expert assistance. | S30 |
| RC-GUY-27 | 2015 | Amendment | Act 2 gives direct-charge financial autonomy to DPP, Judicial/Public/Police/Teaching Service Commissions, Public Service Appellate Tribunal, Public Procurement Commission, Ombudsman and GECOM. | S31 |
| RC-GUY-28 | 2016 | Amendment | Act 1 adds the Parliament Office to the article 222A schedule of independently financed constitutional entities. | S32 |

## 5. Complete CCP disposition

| CCP year/type | Disposition |
|---|---|
| 1966 new | Accepted as RC-GUY-08. |
| 1969 amendment | Accepted as RC-GUY-09. |
| 1970 new | Accepted as RC-GUY-10. |
| 1971 amendment | **Excluded.** Complete official act inventory has no constitutional amendment; no qualifying separate national act. The local-authority bill is local-only. No supported date correction is available. |
| 1973 amendment | Accepted as RC-GUY-11. |
| 1976 amendment | **Excluded.** Act 9 concerns school property, state education and religious/community education, not national political access or authority. |
| 1978 amendment | Accepted as RC-GUY-12. |
| 1980 new | Accepted as RC-GUY-13. |
| 1984 amendment | **Excluded.** Act 9 concerns labour/property; Act 17 establishes a public-service appellate tribunal, which concerns employment appeals and administration, not a new check on national rulers. |
| 1987 amendment | **Excluded.** Order 38 concerns citizenship under article 47 and does not establish a new national access/authority rule. |
| 1988 amendment | Accepted as RC-GUY-14. |
| 1990 amendment | **Act 23 excluded; year accepted through separate electoral statute as RC-GUY-15.** The constitutional amendment concerns compulsory acquisition and compensation only. |
| 1991 amendment | Accepted as RC-GUY-16; four Acts collapsed to one annual ID. |
| 1992 amendment | Accepted as RC-GUY-17. |
| 1995 amendment | Accepted as RC-GUY-18. |
| 2000 amendment | Accepted as RC-GUY-20; four Acts collapsed to one annual ID. |
| 2001 amendment | Accepted as RC-GUY-21; Act 4 is local-only. |
| 2003 amendment | **Acts 5 and 10 excluded; FMAA accepted as RC-GUY-22.** Act 10 is rights, criminal detention, education, environment and association content. Act 5 has no independent qualifying component established in this review. |
| 2004 amendment | Accepted as RC-GUY-23 through the CCJ Act; the Audit Act is included in the same annual ID. |
| 2006 amendment | Accepted as RC-GUY-24. |
| 2007 amendment | Accepted as RC-GUY-25. |
| 2009 amendment | Accepted as RC-GUY-26. |
| 2015 amendment | Accepted as RC-GUY-27. |
| 2016 amendment | Accepted as RC-GUY-28. |

This is a complete partition of all 24 supplied CCP event rows (three new and 21
amendments), including 1990 as accepted through a separate statute and 2003/2004 as
accepted with separate statutory anchors.

## 6. Additional non-CCP candidates and rejected formal acts

- **1949 remuneration/title amendment (No. 2200):** excluded as remuneration and office
  nomenclature; it does not change national access or authority (S3).
- **1957 Representation of the People Ordinance:** consolidates electoral procedure and
  offences without a demonstrated new general access or authority rule; elections under
  it are implementation only. Parliament's institutional sequence is in S7.
- **1965 No. 2161:** time-limited police recruitment ratio and Premier-to-Prime Minister
  retitling; excluded (S9).
- **1967 Constitution (Prescribed Matters) Act:** technical prescribed matters, not a
  new national political rule. Official act: https://www.parliament.gov.gy/documents/acts/11506-act_no_21_of_1967-_constitution_presubcribed_matters.pdf .
- **1970 Court of Appeal (Constitution) Act 24:** routine court organization; the
  republic and Privy Council changes are already collapsed into RC-GUY-10. Official act:
  https://www.parliament.gov.gy/documents/acts/11583-act_no_24_of_1970-_court_of_appeal_(constitution).pdf .
- **1971 local-authority election amendment:** local-only (S33).
- **1972 Local Authorities (Postponement of Elections) Act:** local-only:
  https://www.parliament.gov.gy/documents/acts/11631-act_no_13_of_1972-_local_authorities_(postponement_of_elections).pdf .
- **1976 education amendment:** excluded as education/property (S34).
- **1984 labour and public-service tribunal:** excluded as labour/property and public
  employment administration, not a new political check (S16).
- **1987 citizenship order:** excluded (S16).
- **1989 Police Complaints Authority Act:** independent complaints process but no new
  national executive/legislative checking capacity. Official act:
  https://www.parliament.gov.gy/documents/acts/8521-act_9_of_1989_police_complaints_authority.pdf .
- **1990 Constitution (Amendment) Act 23:** property/compensation only (S18).
- **1993 temporary local-election commission:** expressly confined to local elections;
  excluded despite ancillary references to national statutes (S21).
- **1998 Local Democratic Organs Act and local-election amendments:** subnational only.
  Validity of Elections Act is electoral-petition procedure, not a new general national
  authority. GECOM legal repository: https://gecom.org.gy/public/home/laws .
- **1999 Constitution Reform Commission Act:** establishes a review process rather than
  a new national rule. Report: https://parliament.gov.gy/documents/documents-laid/6168-report_of_the_constitution_reform_commission_to_the_na_of_guyana_1999.pdf .
- **2001 Act 4 local-government amendment:** excluded as local-only (S25).
- **2003 Act 5:** excluded from the accepted component; see §§3 and 5 (S26).
- **2003 Act 10:** general rights, criminal detention, property, education, environment,
  labour and association content; excluded on the national-content test (S26).
- **2005 CCJ commencement order:** commencement only, no new general rule (S27).
- **2013 FMAA amendment bill:** introduced in 2013 but enacted in 2015; no event in
  2013. Official account: https://demerarawaves.com/2015/07/30/several-constitutional-bodies-now-financially-independent/ .
- **2014 local-election postponement:** local-only.
- **2017 Constitutional Reform Consultative Commission Bill:** unenacted proposal;
  excluded. Parliament bill record: https://parliament.gov.gy/parliamentcorner/detail .
- **2018 no-confidence vote and subsequent litigation:** operation of existing
  confidence and judicial rules, not a new formal rule or a new dimension. Official
  judgment: https://ccj.org/wp-content/uploads/2023/03/2018_CCJ_17_AJ.pdf .
- **Party registration and finance:** the Representation of the People Act and GECOM's
  national list/registration rules govern ballot access; no durable rule-based mechanism
  for financing permanent ordinary party organizations was established by the reviewed
  instruments. Candidate/election-cost and campaign rules do not establish dimension (c).
  GECOM repository: https://gecom.org.gy/public/home/laws .

## 7. Accepted structural episodes

### PS-GUY-01 — 1952–1953: delayed electoral replacement followed by suspension and appointed interim government

- **Dimension (d), 1952 — control of rulers:** No. 2055 removes the requirement to
  dissolve the Legislative Council after five years until a fresh Council is appointed
  and elected. It immediately delays the existing electoral control over continuity.
  Direction: negative. Anchor: S4.
- **Dimension (a), 1953 — separation/concentration in practice:** Emergency and
  Temporary Provisions instruments suspend the elected House/ministerial order and
  concentrate authority in the Governor. The Governor dismisses the House and ministers
  and appoints an interim government. Direction: negative. Anchors: S5.
- **Dimension (b), 1953 — independence of representation:** the same suspension replaces
  the directly elected House with a nominated Legislative Council. This is appointed
  selection replacing general direct selection, not a seat-share inference. Direction:
  negative. Anchors/operative record: S5.
- **Effective pair:** 1952 (d) and 1953 (a+b), satisfying `1953-1952=1`. Principal year:
  **1953**. Process interval: 1952–1953. Only two dimensions are required; (a) and (b)
  are independently demonstrated, while (d) is also documented. Confidence: **high**.

### PS-GUY-02 — 1961: operative internal self-government and electoral control of the executive

- **Dimension (a), 1961:** the 1961 Constitution transfers ordinary internal authority
  from the Governor-centred temporary order to an elected Assembly, Premier and
  ministers, subject to defined reserved powers. Direction: positive/separation.
- **Dimension (d), 1961:** the Premier and ministers now depend on the elected Assembly,
  restoring an operative electoral/confidence control over executive continuity.
  Direction: positive. Anchors: S7.
- **Operative evidence:** the August 1961 election, first Legislative Assembly and
  Premier-led government, plus the official account that financial/administrative
  responsibility moved to the elected government. Confidence: **high**.

### PS-GUY-03 — 1964: unicameral legislature and proportional representation

- **Dimension (a), 1964:** the 1964 order abolishes the Senate and replaces the bicameral
  structure with a unicameral House of Assembly, eliminating the upper-house checking
  channel. Direction: concentration.
- **Dimension (b), 1964:** national proportional party-list selection replaces single-
  member first-past-the-post territorial constituencies, changing direct territorial
  representation into list representation. Direction: changed form, not seat arithmetic.
  Anchors: S8.
- **Operative evidence:** December 1964 election and constitution of the new House;
  No. 1970 completes the substitutions and No. 2040 removes the ministerial cap.
  Principal year: **1964**. Confidence: **high**.

### PS-GUY-04 — 1978: Constituent Assembly and parliamentary self-extension

- **Dimension (a), 1978:** the National Assembly resolves itself into a Constituent
  Assembly with constitution-preparation powers, a new national institutional authority.
  The 21 July resolution establishes it and assigns membership, staffing, evidence and
  delegation powers. Direction: institutional reallocation. Anchor: S14.
- **Dimension (d), 1978:** the separate No. 2 amendment changes article 82 and permits
  the incumbent Parliament to extend its life, weakening the existing electoral control
  over executive/legislative continuity. The extension operated through parliamentary
  resolutions rather than immediate new elections. Direction: negative. Anchor: S14.
- **Effective pair:** both dimensions effective in 1978, principal year **1978**.
  Confidence: **medium-high** because the extension and assembly require separation
  rather than relabelling one act; the distinct acts and operations are explicit.

### PS-GUY-05 — 1980: executive presidency and presidential electoral selection

- **Dimension (a), 1980:** the 1980 Constitution replaces the ceremonial President and
  parliamentary Prime Minister model with an executive President holding supreme
  executive authority, changing effective separation/concentration. Direction:
  concentration. Anchor: S15.
- **Dimension (d), 1980:** the presidential candidate on the list receiving the most
  votes is deemed elected, creating a direct electoral control over executive continuity
  distinct from the previous Assembly-based Prime Minister appointment. Direction:
  changed control, not an inference from the winner. Anchor: S15.
- **Operative evidence:** the executive presidency began on 6 October 1980 and the
  presidential/list election was administered on 15 December 1980. That administration
  corroborates implementation; electoral fairness or the winning party does not decide
  the coding. Confidence: **medium-high**. This is a new pair, not persistence of the
  1978 Constituent Assembly or extension.

### PS-GUY-06 — 1990–1992: electoral-administration transfer and delayed parliamentary replacement

- **Dimension (a), 1990:** the Election Law (Reform) Act transfers durable national
  election administration and personnel authority to the Elections Commission, reducing
  ministerial control. Direction: increased independent checking. Anchor: S18.
- **Dimension (d), 1991:** Act 1 extends the incumbent Parliament's life and Act 35
  recalls it with a regulated membership, delaying electoral replacement and weakening
  the existing electoral control over continuity. Direction: negative. Anchor: S19.
- **Operative evidence:** the reconstituted Commission and national voter-list process
  operated during the 1991 postponement and the 5 October 1992 election; IFES records
  consolidation under the Elections Commission chair (S18). Effective pair: **1990 and
  1991**, principal year **1991**. Process interval: 1990–1992. Confidence:
  **medium-high**. Alternative endpoint: **1992**, if effectiveness is measured only at
  the first national election administered under the new allocation; the legal transfer
  itself was already operative before the election.

### PS-GUY-07 — 2000: permanent independent GECOM and presidential term limit

- **Dimension (a), 2000:** Act 2 makes GECOM permanent, gives it bipartisan appointment,
  direct staff appointment/discipline and independence from direction/control. GECOM's
  official history states that it was established in May 2000 and that ministerial
  election powers were vested in the Commission. Direction: increased independent
  checking. Anchor/operation: S24.
- **Dimension (d), 2000:** Act 17 provides that a person elected President after 2000 is
  eligible for re-election only once. This is a self-executing capacity limit and needs
  no second election to prove its legal effect. Direction: increased control of rulers.
  Anchor: S24.
- **Effective pair:** both dimensions effective in 2000, principal year **2000**.
  Confidence: **high**. Act 14's party-defection vacancy supplies an additional (b)
  candidate but is not used as a separate episode or rolling principal year.

## 8. Rejected structural windows

- **1945–1949:** franchise expansion changes access but does not automatically establish
  independent representation. The 1949 remuneration amendment adds no second dimension.
- **1956–1957:** elected representation is restored, but the Governor's nominated
  executive and the Council's authority do not establish a different second dimension;
  elections corroborate only.
- **1965–1966:** 1965 restores responsible government, and 1966 removes residual UK
  authority. Each is dimension (a); there is no new (b), (c) or (d). The 1964 PR order
  and 1965 restoration are not recycled into a 1966 pair.
- **1969–1970:** the 1969 numerical membership change is composition, not independent
  representation. The 1970 republic changes selection of a largely ceremonial head of
  state without demonstrating a distinct second effective dimension.
- **1971–1976:** 1973 changes final adjudication (a), but there is no different second
  dimension. The 1971 discrepancy and 1976 education amendment cannot supply one.
- **1978–1980 relationship:** these are retained as two episodes because each has new
  legal/institutional changes: the 1978 assembly/extension pair and the 1980 executive
  presidency/presidential-selection pair. The 1980 code does not rely on persistence of
  1978. A narrower alternative would treat the whole 1978–1980 process as one episode;
  that is a review point, not a basis for deleting the independent 1980 changes.
- **1984–1990:** the public-service tribunal is administrative, the 1987 order is
  citizenship, and the 1988 constitutional-review restriction is dimension (a) only.
  The 1990 property amendment is excluded. No different pair is established.
- **1990–1992:** the 1990 election-administration transfer and 1991 parliamentary
  extension do form PS-GUY-06. The 1992 election is corroboration, not an additional
  dimension or alternation-based event.
- **1993–1997:** the 1993 local-election commission is outside national scope. The 1995
  GECOM amendment is repeated temporary checking (a), not a new different dimension.
  The 1997 Integrity Commission is also dimension (a) only.
- **2000–2001:** permanent GECOM and the term limit form PS-GUY-07. Act 14's anti-
  defection rule is not a second episode. The 2001 rights commissions, judicial autonomy
  and parliamentary scrutiny remain dimension (a), not a new episode.
- **2003–2006:** Act 10 supplies no qualifying dimension. The CCJ and Audit Act are (a).
  Act 24's one-off three-to-four-month election extension is formal but is not a durable
  new capacity to control rulers; there is no structural pair.
- **2007–2009:** Act 22 strengthens party leadership's control over list MPs (b), but the
  2009 security committee was not constituted and did not operate within the window.
  Parliamentary records in 2010 and 2014 show non-operation. No (a)+(b) episode results.
- **2013–2016:** the 2013 bill was enacted only in 2015. The 2015 and 2016 financial-
  autonomy amendments are repeated dimension (a), not separate dimensions. No episode.
- **2018–2019:** confidence votes and court decisions operate existing checks and cannot
  create a new dimension or principal year.

## 9. Annual-file construction and interpretation

The GUY rows in `data_clean/regime_structural.csv` use the exact schema
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.
It contains 75 ordered GUY rows for 1945–2019. The 28 formal-positive years carry the
sequential ledger IDs shown above. IDs are empty in corresponding zero rows. Structural
IDs appear only in the seven principal years: PS-GUY-01 in 1953, PS-GUY-02 in 1961,
PS-GUY-03 in 1964, PS-GUY-04 in 1978, PS-GUY-05 in 1980, PS-GUY-06 in 1991 and
PS-GUY-07 in 2000. The alternative 1992 endpoint for PS-GUY-06 does not create a second
annual flag. Repeated operation, elections, later amendments and persistence are not
coded as new episodes.

The annual rows are validated and merged into the canonical dataset.

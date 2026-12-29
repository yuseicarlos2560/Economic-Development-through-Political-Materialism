# Jamaica Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status:** calibration pending user review. The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel.
`StructuralChange` is the episode-level label for the panel's `power_structure`
variable. No economic outcomes, V-Dem, Polity or CHISOLS classifications were used
as coding evidence.

## 1. Continuity and result

JAM is one continuous country through the pre-independence constitutional orders,
the West Indies Federation, independence on 6 August 1962, and the
post-independence order through 2019. Independence and constitutional replacement
do not create new panel countries.

The **Jamaica (Constitution) Order in Council 1944**, in force before the panel,
supplies the 1 January 1945 baseline: a directly elected 32-member House of
Representatives elected by universal adult suffrage, a nominated Legislative
Council, and executive government under the Governor. The first election was held
in December 1944. Those pre-panel institutions are baseline and are not redated
into 1945. The 1949 residence amendment, 1953 ministerial order, 1955–1957
orders, the federal order effective in 1958, the 1959 full-internal-self-government
order, and the 1962 independence order are successive instruments in the same
country series.

- `RegimeChange = 1` in **32 country-years**: **1949, 1953, 1955–1959, 1962,
  1963, 1967, 1971–1973, 1975–1979, 1983, 1986, 1990, 1992, 1999–2002,
  2006, 2010, 2011, 2014, 2016 and 2017**.
- `StructuralChange = 1` in **3 principal years**: **1953, 1958 and 2018**:
  **PS-JAM-01 [1953,1953]**, **PS-JAM-02 [1958,1958]**, and
  **PS-JAM-03 [2017,2018]**.
- The supplied chronology has **14 CCP events** (one new constitution and 13
  amendments) and **44 non-event years**. The 1945–1961 period is outside CCP
  coverage and was screened directly, not treated as CCP non-event. All 14 CCP
  events are partitioned below. Seven CCP event years qualify on their own
  content; three qualify through separate statutes; four are excluded. Fifteen
  CCP non-event years and seven pre-coverage years also qualify.
- The 1958 federal episode is retained because the federal order directly changed
  legislative/executive authority and introduced direct federal representation for
  Jamaican electors. A domestic-only alternative that excludes the federation from
  JAM's national order would remove both RC-JAM-06 and PS-JAM-02; that is a
  review-sensitive scope judgment, not a hidden continuity split.

## 2. Named source register

### Candidate data and constitutional instruments

- **S1 — Comparative Constitutions Project, Chronology v6 and Content v3:** original
  raw paths `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv` and
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; project portal:
  https://comparativeconstitutionsproject.org/download-data/ . The supplied 75-year
  chronology with explicit `ccp_coverage` and all 14 content rows were used without
  reloading the full CCP files.
- **S2 — 1944 baseline:** Jamaica (Constitution) Order in Council 1944, primary-text
  reproduction: https://vlex.co.uk/vid/jamaica-constitution-order-in-861198350 ;
  ECJ's official 1944 election report:
  https://www.ecj.com.jm/wp-content/uploads/1944/12/19441214generaldetailed.pdf .
- **S3 — 1949 instruments:** No. 1436 (national candidacy residence):
  https://www.legislation.gov.uk/uksi/1949/1436/pdfs/uksi_19491436_en.pdf ;
  No. 2201 (title only): https://www.legislation.gov.uk/uksi/1949/2201/pdfs/uksi_19492201_en.pdf .
- **S4 — 1953 ministerial order:** No. 747:
  https://www.legislation.gov.uk/uksi/1953/747/pdfs/uksi_19530747_en.pdf ;
  National Library of Jamaica constitutional history:
  http://www.nlj.gov.jm/Ja50/1945-1962%20Jamaica%20Struggle%20for%20Independence.htm ;
  JIS independence timeline: https://jis.gov.jm/media/Jamaican-Independence-Timeline.pdf .
- **S5 — 1955–1957 orders:** No. 1214 (ten ministers):
  https://www.legislation.gov.uk/uksi/1955/1214/pdfs/uksi_19551214_en.pdf ;
  No. 1209 (legislative composition and tenure):
  https://www.legislation.gov.uk/uksi/1956/1209/pdfs/uksi_19561209_en.pdf ;
  No. 1744 (Council of Ministers and Legislative Council):
  https://www.legislation.gov.uk/uksi/1957/1744/pdfs/uksi_19571744_en.pdf .
- **S6 — West Indies Federation:** West Indies (Federation) Order in Council 1957,
  including commencement on 3 January 1958 and articles 7, 15, 43 and 55:
  https://www.legislation.gov.uk/uksi/1957/1364/pdfs/uksi_19571364_en.pdf ;
  UK Hansard on preparations for the first federal elections and institutions:
  https://api.parliament.uk/historic-hansard/commons/1957/may/06/colonial-territories-and-south-africa ;
  UK Hansard on inauguration in April 1958:
  https://api.parliament.uk/historic-hansard/commons/1962/mar/26/west-indies-bill-lords ;
  West India Committee's contemporaneous 1958 circular:
  https://westindiacommittee.org/historyheritageculture/wp-content/uploads/2024/08/Circular-1958.pdf .
- **S7 — 1959 full internal self-government:** No. 862:
  https://www.legislation.gov.uk/uksi/1959/862/pdfs/uksi_19590862_en.pdf ;
  No. 2202 (police delegation and consequential provisions):
  https://www.legislation.gov.uk/uksi/1959/2202/pdfs/uksi_19592202_en.pdf .
- **S8 — 1962 independence:** Jamaica (Constitution) Order in Council 1962,
  No. 1550: https://www.legislation.gov.uk/uksi/1962/1550/pdfs/uksi_19621550_en.pdf ;
  Jamaica Information Service consolidated order:
  https://jis.gov.jm/media/Ja-Constitution-Order-in-Council-1962-full.pdf ;
  Treasury's consolidated order: https://www.treasury.gov.jm/wp-content/uploads/2018/12/Constitution-of-Jamaica-1962.pdf .
- **S9 — 1961 financial-stock-only order:** No. 571:
  https://www.legislation.gov.uk/uksi/1961/571/pdfs/uksi_19610571_en.pdf .
- **S10 — Post-independence constitutional amendments, primary-text reproductions:**
  consolidated Constitution with amendment annotations:
  http://www.oas.org/juridico/spanish/jam_res21.pdf ;
  Oxford Constitutional Law consolidated text:
  https://oxcon.ouplaw.com/display/10.1093/law-ocw/law-ocw-cd978.regGroup.1/law-ocw-cd978 ;
  1971 Legal Professions Act:
  https://oxcon.ouplaw.com/display/10.1093/law:ocw/law-ocw-cd420.regGroup.1/law-ocw-cd420 ;
  1975 Ministers and Parliamentary Secretaries Act:
  https://oxcon.ouplaw.com/display/10.1093/law:ocw/law-ocw-cd424.regGroup.1/law-ocw-cd424 ;
  1986 Cabinet Act: https://oxcon.ouplaw.com/display/10.1093/law:ocw/law-ocw-cd422.regGroup.1/law-ocw-cd422 .
- **S11 — Charter and mercy-procedure amendments:** Act 12 of 2011:
  https://www.japarliament.gov.jm/attachments/341_The%20Charter%20of%20Fundamental%20Rights%20and%20Freedoms%20(Constitutional%20Amendment)%20Act,%202011.pdf ;
  Act 13 of 2011: http://japarliament.gov.jm/attachments/341_The%20Constitution%20(Amendment)%20Act,%202011.pdf .

### Electoral law, party finance and electoral institutions

- **S12 — Voter registration and constituency changes:** ECJ institutional history:
  https://www.ecj.com.jm/wp-content/uploads/2017/06/ECJ_History_Report.pdf ;
  ECJ's 1967 election report documenting Act 54 of 1963:
  https://www.ecj.com.jm/wp-content/uploads/2017/07/19670221generaldetailed.pdf ;
  ECJ's 2010 Boundary Delimitation Report:
  https://www.electionpassport.com/files/2010-Boundary-Delimitation-Report.pdf .
- **S13 — 1972 franchise reduction:** Registration of Electors (Prescribed Age)
  Special Act, Act 1 of 1972, described in ACE's electoral-law collection:
  https://aceproject.org/ero-en/search_materials_results/none/none/Laws%20and%20Regulations ;
  consolidated Representation of the People Act with the age-18 text and amendment
  annotations: https://natlex.ilo.org/dyn/natlex2/natlex2/files/download/104880/JAM104880.pdf .
- **S14 — 1979 independent electoral administration:** Representation of the People
  (Interim Electoral Reform) Act and history:
  https://www.ecj.com.jm/wp-content/uploads/2017/06/ECJ_History_Report.pdf ;
  subsidiary text: https://laws.moj.gov.jm/legislation/subsids/R/Representation%20of%20The%20People%20(Interim%20Electoral%20Reform)%20Act_0.pdf .
- **S15 — Electoral Commission (Interim) Act 2006:**
  https://www.ecj.com.jm/wp-content/uploads/2017/06/ECJ_Interim_Act.pdf ;
  ECJ history (Commission established on 1 December 2006):
  https://www.ecj.com.jm/about-the-ecj/history/ .
- **S16 — 2014 party registration and permanent party funding:** Representation of
  the People (Amendment) Act 2014, No. 21, especially sections 52C–52AL:
  https://japarliament.gov.jm/attachments/341_The%20Representation%20of%20the%20People%20(Amendment)%20Act,%202014.pdf .
- **S17 — 2016 campaign finance:** Representation of the People (Amendment) Act
  2016, No. 10: https://www.ecj.com.jm/wp-content/uploads/2017/07/2016-Ropa-The-Representation-of-the-People-Amendment-Act-2016-No_-10.pdf ;
  ECJ campaign-financing legislation and regulations:
  https://www.ecj.com.jm/wp-content/uploads/2017/12/Election-Campaign-Financing-Legislation-Regulations-Revised-July-2017.pdf .
- **S18 — Party registration in operation:** Prime Minister's launch on 15 January
  2018: https://opm.gov.jm/the-official-launch-of-political-parties-registration/ ;
  ECJ registration page (requirement, registrar and registered parties):
  https://ecj.com.jm/resources/political-party-registration/ ;
  ECJ's certification of the third party in 2019:
  https://www.ecj.com.jm/ecj-registers-third-political-party/ .

### Parliamentary checking, emergency and judicial/institutional records

- **S19 — Parliamentary Integrity Commission:** Act of 1973:
  https://laws.moj.gov.jm/library/statute/the-parliament-integrity-of-members-act/download ;
  Act 1 of 2001 (complaints, privilege referral and DPP/police reporting):
  https://laws.moj.gov.jm/library/act-of-parliament/the-parliament-integrity-of-members-amendment-act-1/download .
- **S20 — Ombudsman:** Ombudsman Act, Act 23 of 1978, with official Public Defender
  institutional history: https://opd.gov.jm/sites/default/files/2026-08/opd_annual_report_2016.pdf .
- **S21 — Contractor-General Act 1983:**
  http://www.oas.org/juridico/spanish/mesicic2_jam_the_contractor_general_act.pdf ;
  JIS institutional record (first appointment in November 1986):
  https://jis.gov.jm/government/contractor-general/ .
- **S22 — Police Public Complaints Act, operative 1 December 1992:**
  https://laws.moj.gov.jm/legislation/statutes/P/Police%20Public%20Complaints%20Act.pdf .
- **S23 — Public Defender (Interim) Act 1999, operational 16 April 2000:**
  https://natlex.ilo.org/dyn/natlex2/natlex2/files/download/98315/JAM98315.pdf ;
  JIS institutional history: https://jis.gov.jm/public-defender-office-closes-89-of-cases-for-200005/ .
- **S24 — Corruption Prevention Act 2000 and Political Ombudsman Act 2002:** CPA:
  https://www.fid.gov.jm/html/wp-content/uploads/2014/07/Corruption-Prevention-Act-2000.pdf ;
  Office of Political Ombudsman, governing Act:
  https://mail.opo.gov.jm/about .
- **S25 — 2004 Caribbean Court legislation rejected on review:** *Hinds v The Queen*
  (Privy Council, invalid replacement of entrenched appeal arrangements), *Independent
  Jamaica Council for Human Rights v Marshall-Burnett* [2005] UKPC 3:
  https://lival.co/images/Documents/unreported-cases/Independent_Jamaica_Council_for_Human_Rights_1998_Ltd__Others_Hon._Syringa_Marshall-Burnett__The_Attorney_General_of_Jamaica_PC_Appeal_No._41_of_2004_3rd_February_2005.pdf .
- **S26 — 2010 INDECOM and fiscal-checking legislation:** Independent Commission of
  Investigations Act: https://japarliament.gov.jm/attachments/341_The%20Independent%20Commission%20of%20Investigation%20Act,%202010,.pdf ;
  INDECOM operational record (16 August 2010): https://www.indecom.gov.jm/about-us/commission ;
  Financial Administration and Audit (Amendment) (No. 2) Act 2010:
  https://japarliament.gov.jm/attachments/341_The%20Financial%20Administration%20and%20Audit%20(Amendment)%20(No.2)%20Act,%202010.pdf .
- **S27 — 2015 local-government amendment and 2017 pension amendment:**
  Act 14 of 2015: https://japarliament.gov.jm/attachments/article/341/The%20Constitution%20(Amendment)%20(Local%20Government)%20Act,%202015%20No.14.pdf ;
  Act 23 of 2017: https://japarliament.gov.jm/attachments/article/341/The%20Constitution%20(Amendment)%20(Established%20Fund)%20(Payment%20of%20Pensions)%20Act,%202017%20No.%2023----.pdf .
- **S28 — 2017 emergency-zone and integrity legislation:** ZOSO Act, No. 15:
  https://www.japarliament.gov.jm/attachments/article/341/The%20Law%20Reform%20(Zones%20of%20Special%20Operations)%20(Special%20Security%20and%20Community%20Development%20Measures)%20Act,%202017%20No.%2015.pdf ;
  first declaration at Mount Salem on 1 September 2017:
  https://opm.gov.jm/zone-of-special-operations-mount-salem-statement-to-parliament/ ;
  Integrity Commission Act, No. 26:
  https://www.japarliament.gov.jm/attachments/article/341/The%20Integrity%20Commission%20Act,%202017%20No.%2026--.pdf ;
  Commission operational date, 22 February 2018:
  https://integrity.gov.jm/sites/default/files/2022-09/FINAL%20FAQ%20IC%20Sept%2028%202022.pdf .
- **S29 — Enacted-act inventories and other screened statutes:** Parliament's acts
  portal: https://www.japarliament.gov.jm/index.php?option=com_content&view=article&id=334&Itemid=45 ;
  2009 inventory: https://japarliament.gov.jm/index.php?option=com_content&view=article&id=777&Itemid=69 ;
  2010 inventory: https://japarliament.gov.jm/index.php?option=com_content&view=article&id=778&Itemid=70 ;
  2011 inventory: https://www.japarliament.gov.jm/index.php?option=com_content&view=article&id=779&Itemid=71 ;
  2014 inventory: https://japarliament.gov.jm/index.php?option=com_content&view=article&id=1281&Itemid=86 ;
  2015 inventory: https://www.japarliament.gov.jm/index.php?option=com_content&view=article&id=1368&Itemid=88 ;
  2016 inventory: https://japarliament.gov.jm/index.php?option=com_content&view=article&id=1621&Itemid=216 ;
  2017 inventory: https://www.japarliament.gov.jm/index.php?option=com_content&view=article&id=1722&Itemid=228 ;
  2018 inventory: https://www.japarliament.gov.jm/index.php?option=com_content&view=article&id=1889&Itemid=244 ;
  2019 inventory: https://japarliament.gov.jm/index.php?option=com_content&view=article&id=2129&Itemid=253 .
- **S30 — Major Organized Crime and Anti-Corruption Agency Act 2018:**
  https://japarliament.gov.jm/index.php?option=com_content&view=article&id=1889:acts-passed-in-2018&catid=5&Itemid=45 .

## 3. National-scope application and baseline reasoning

The formal test is a new general rule directly governing national access or
authority. Citizenship, rights, local government, pensions and fiscal settings are
excluded unless the same act directly changes national voting/candidacy, party
competition, officer selection/tenure, emergency authority, or national checking.
National parliamentary commissions with independent inquiry, audit and reporting
powers qualify. Routine court organization, police investigation and criminal
procedure alone do not qualify. Emergency proclamations operate existing powers;
a general emergency-zone statute can qualify.

Comprehensive voter registration and franchise rules qualify. Seat totals and
apportionment can qualify formally as composition, but do not by themselves show
structural dimension (b). Boundary maintenance without substantive composition
change is excluded. Party registration that determines the validity of party
nominations qualifies formally and can support dimension (b) when operative.
Candidate reimbursement does not establish dimension (c); the 2014 Act's annual
funding for headquarters, administrators, recruitment, research and other permanent
party activity is the relevant permanent-integration test instead.

## 4. Accepted formal-event ledger

| ID | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---|---|---|---|
| RC-JAM-01 | 1949 | Outside coverage | No. 1436 replaces parish-specific residence with residence anywhere in Jamaica for House candidacy. No. 2201 is title-only and excluded. | S3 |
| RC-JAM-02 | 1953 | Outside coverage | No. 747 substitutes a Chief Minister and seven other House ministers for elected Executive Council members, requires House approval of the Chief Minister, permits House-recommended removal, assigns portfolios, and lowers the imprisonment disqualification threshold from over 12 to six months. | S4 |
| RC-JAM-03 | 1955 | Outside coverage | No. 1214 raises the number of ministers from eight to ten, changing national executive composition. | S5 |
| RC-JAM-04 | 1956 | Outside coverage | No. 1209 recasts Legislative Council official/unofficial composition and membership tenure, temporary appointment and presiding rules, plus related House tenure/procedure. | S5 |
| RC-JAM-05 | 1957 | Outside coverage | No. 1744 creates a 12-member Council of Ministers as the principal policy instrument, with ten House and two Legislative Council ministers, confidence/removal rules and estimates responsibility; it also changes upper-house official/unofficial composition. | S5 |
| RC-JAM-06 | 1958 | Outside coverage | The federal order becomes effective on 3 January. It creates federal legislative and executive institutions, allocates exclusive/concurrent powers, and provides 17 directly elected Jamaican members of the 45-member federal House. | S6 |
| RC-JAM-07 | 1959 | Outside coverage | No. 862 replaces the order with full internal self-government: Cabinet/Premier, ministerial responsibility, bicameral legislature and judicial/service institutions. No. 2202 adjusts delegation of police appointment/disciplinary functions. One annual ID. | S7 |
| RC-JAM-08 | 1962 | New | Independence Act and No. 1550 establish sovereign Jamaica, Governor-General, Prime Minister/Cabinet, bicameral Parliament, electoral law, judicature, emergency and national checking institutions. | S8 |
| RC-JAM-09 | 1963 | CCP non-event | Act 54 establishes the general national voter-registration/enumeration system and official elector lists used for House elections. This is an access system, not a one-off validation. | S12 |
| RC-JAM-10 | 1967 | CCP non-event | Comprehensive redistribution increases the House from 45 to 53 single-member constituencies. The number change is composition; no structural inference is drawn from arithmetic. | S12 |
| RC-JAM-11 | 1971 | Amendment | Act 15, Legal Professions (Constitutional Amendment), changes Judicial Service Commission appointment/composition and its General Legal Council nomination arrangements. | S10 |
| RC-JAM-12 | 1972 | CCP non-event | Act 1 lowers the national elector-registration age from 21 to 18, a direct franchise expansion. | S13 |
| RC-JAM-13 | 1973 | CCP non-event | Parliament (Integrity of Members) Act creates the Integrity Commission, annual parliamentarian asset/income declarations, independent inquiries, summons and reports to parliamentary leaders. | S19 |
| RC-JAM-14 | 1975 | Amendment | Act 36 increases the permissible number of ministers and parliamentary secretaries appointed from the Senate and permits assignment of portfolios to senators. | S10 |
| RC-JAM-15 | 1976 | CCP non-event | Comprehensive redistribution increases the House from 53 to 60 constituencies. The separate extension of an enumeration period is technical and is not an anchor. | S12 |
| RC-JAM-16 | 1977 | Amendment | Act 1, Cabinet (Constitutional Amendment), removes the prior restriction on appointment of parliamentary secretaries from the Senate, changing national executive selection. | S10 |
| RC-JAM-17 | 1978 | CCP non-event | Act 23 establishes the national Ombudsman to investigate administrative injustice and report to Parliament. | S20 |
| RC-JAM-18 | 1979 | CCP non-event | Representation of the People (Interim Electoral Reform) Act creates the independent Electoral Advisory Committee and transfers national electoral administration and personnel authority away from ordinary ministerial control. | S14 |
| RC-JAM-19 | 1983 | CCP non-event | Contractor-General Act creates an independent Commission of Parliament to monitor and investigate government contracts and report to Parliament. | S21 |
| RC-JAM-20 | 1986 | Amendment | Act 16 requires a minimum of two and maximum of four Cabinet ministers from the Senate, replacing the former Senate-minister rule. | S10 |
| RC-JAM-21 | 1990 | Amendment | Act 15, Judiciary (Constitutional Amendment), changes judicial-service appointment/composition and related judicial qualifications. | S10 |
| RC-JAM-22 | 1992 | CCP non-event | Police Public Complaints Act creates an independent authority to supervise and directly investigate police complaints, compel information and report to the Minister/DPP and Parliament. | S22 |
| RC-JAM-23 | 1999 | Accepted through separate statute | Public Defender (Interim) Act creates an independent Commission of Parliament to investigate administrative injustice and constitutional-rights infringements and make special/annual reports. The citizenship amendment is excluded on its own content. | S23 |
| RC-JAM-24 | 2000 | CCP non-event | Corruption (Prevention) Act creates the Commission for Prevention of Corruption, public-servant declarations, independent inquiries and reporting to service bodies and the DPP. | S24 |
| RC-JAM-25 | 2001 | CCP non-event | Act 1 adds parliamentarian corruption complaints to the Integrity Commission's remit and permits referrals to Privileges Committees, the DPP and police. | S19 |
| RC-JAM-26 | 2002 | Accepted through separate statute | Political Ombudsman (Interim) Act establishes a Commission of Parliament to investigate political malpractice and enforce the political code. The oath-of-allegiance amendment is excluded as symbolic content without a new access/authority rule. | S24 |
| RC-JAM-27 | 2006 | CCP non-event | Electoral Commission (Interim) Act creates a nine-member Commission of Parliament, transfers national electoral administration, staff appointment, registration and election-conduct functions, and requires annual parliamentary reporting. | S15 |
| RC-JAM-28 | 2010 | CCP non-event | INDECOM Act creates an independent Commission of Parliament to investigate state-agent death, injury and rights abuses with compulsory investigative/reporting powers. FAA No. 2 requires an Auditor-General review of the Fiscal Policy Paper and PAAC review of supplementary estimates. The constituency process raises the House from 60 to 63 seats. One annual ID. | S12, S26 |
| RC-JAM-29 | 2011 | Amendment | Act 12 guarantees registration and voting in free and fair elections and creates public/civic-organization constitutional-redress standing. Act 13 recasts Privy Council capital-case information and representation procedure. One annual ID. | S11 |
| RC-JAM-30 | 2014 | CCP non-event | ROPA Act 21 makes party nomination invalid unless the candidate belongs to a registered party or is independent, creates registration/deregistration and annual reporting, and establishes annual state funding for qualifying permanent party organizations and their ordinary activities. | S16 |
| RC-JAM-31 | 2016 | CCP non-event | ROPA Act 10 creates campaign-finance, contribution/expenditure, disclosure, audit and selected-commissioner rules plus the National Election Campaign Fund and candidate reimbursement. | S17 |
| RC-JAM-32 | 2017 | Accepted through separate statutes | ZOSO Act creates Prime Minister-in-Council zone declarations, extensions by affirmative House resolution, joint command and special security powers. Integrity Commission Act consolidates national asset declarations, independent investigations and reporting. The established-fund pension amendment is excluded as fiscal/pension content only. | S27, S28 |

## 5. Complete CCP disposition

| CCP year/type | Disposition |
|---|---|
| 1962 new | Accepted as RC-JAM-08. |
| 1971 amendment | Accepted as RC-JAM-11 on Judicial Service Commission content. |
| 1975 amendment | Accepted as RC-JAM-14 on Senate minister/parliamentary-secretary selection. |
| 1977 amendment | Accepted as RC-JAM-16 on parliamentary-secretary selection. |
| 1986 amendment | Accepted as RC-JAM-20 on Cabinet composition. |
| 1990 amendment | Accepted as RC-JAM-21 on judicial governance. |
| 1993 amendment | **Excluded.** Act 6 expands citizenship by descent and removes a redundant interpretation provision; it does not directly change national electoral access or authority. |
| 1994 amendment | **Excluded.** Act 4 concerns citizenship acquisition and registration, not a direct national political rule. |
| 1999 amendment | **Citizenship content excluded; year accepted through Public Defender Act as RC-JAM-23.** |
| 2002 amendment | **Oath content excluded; year accepted through Political Ombudsman Act as RC-JAM-26.** |
| 2009 amendment | **Excluded.** Parliament's enacted-act inventory identifies no 2009 constitutional amendment and the review found no primary act supporting the row or a date correction. The content row merely restates emergency-rights coding and cannot prove an event. |
| 2011 amendment | Accepted as RC-JAM-29 on Charter voting/redress and Privy Council procedure. |
| 2015 amendment | **Excluded.** Act 14 constitutionalizes local democratic government, local functions and local elections, all outside national scope. The FAA amendments are reporting/accounting changes without a new general national political rule. |
| 2017 amendment | **Pension content excluded; year accepted through ZOSO and Integrity Commission Acts as RC-JAM-32.** |

This is a complete accepted/excluded partition of all 14 supplied content rows.
No unsupported attempt is made to infer content from CCP article labels or imputation.

## 6. Additional non-CCP candidates and rejected formal acts

- **1944 order and Representation of the People Law:** baseline only; no 1945 event
  is manufactured from the December 1944 constitution or election (S2).
- **1949 No. 2201:** changes Financial Secretary and Treasurer's title only; excluded (S3).
- **1961 No. 571:** trustee/public-debt stock safeguards only; excluded (S9).
- **1964 Representation of the People (Special Provisions) and local-election
  postponements:** transitional/special electoral administration and local-only
  measures; excluded. Local elections never qualify by themselves (S12, S29).
- **1965 and subsequent routine list corrections:** no new general access rule;
  excluded. One-off validations and indemnities are also excluded.
- **1976 enumeration-period extension:** technical electoral administration; excluded.
  The separate 60-seat composition change is accepted (S12).
- **1981 and 1983 official-list validity/special-provision acts:** one-off validations,
  not general new access/authority rules; excluded (S29).
- **1986 and 1998 boundary maintenance:** changes constituency boundaries without a
  demonstrated substantive selection/access change; excluded as maintenance/arithmetic,
  not used as structural evidence (S12).
- **1993–1994 citizenship amendments:** excluded for the reasons in §5.
- **1995 Interim Electoral Reform amendment:** permits retrospective employee-benefit
  regulations; excluded as personnel administration. Act 31 of 1996 principally
  changes electoral machinery, offences and party scrutineers and does not establish
  a new national selection/authority rule; excluded. The primary 1995 text is
  https://www.ecj.com.jm/wp-content/uploads/2017/06/REPRESENTATION-OF-THE-PEOPLE-INTERIM-ELECTORAL-REFORM-AMENDMENT-ACT-7-OF-1995.pdf
  and the 1996 text is
  https://www.ecj.com.jm/wp-content/uploads/2017/06/THE-ROPA-AMENDMENT-ACT-31-OF-1996.pdf .
- **1997 electoral validation and indemnity:** one-off validation; excluded.
- **2002 oath amendment:** changes allegiance wording without changing office
  selection, tenure, national access or institutional authority; excluded. Official
  record: https://laws.moj.gov.jm/library/act-of-parliament/no-36-the-oath-of-allegiance-and-judicial-oath-constitutional-amendment-act-2002 .
- **2004 Caribbean Court of Justice and Judicature (Appellate Jurisdiction) Acts:**
  ordinary statutes attempted to replace entrenched Privy Council appeals. The Privy
  Council held them unconstitutional; no valid operative replacement is coded and
  commencement cannot create an episode (S25).
- **2009 CCP row:** excluded as in §5. Parliament's inventory supplies no supporting
  constitutional act (S29).
- **2010 FAA (Amendment) Act:** deferred-financing/credit-agreement provisions are
  fiscal administration and are excluded; FAA No. 2 supplies the accepted national
  audit/checking component instead (S26).
- **2010 term-limit bill:** tabled proposal only; excluded. JIS record:
  https://jis.gov.jm/debate-on-term-limit-bill-suspended-to-facilitate-consultations/ .
- **2011 ROPA amendment:** voter-list formatting, ballot photography, polling-agent,
  notice and related procedure; excluded as technical administration (S29).
- **2012 and 2015 CCJ/republic bills:** failed or uncompleted proposals; excluded (S29).
- **2015 and 2016 FAA amendments:** timing, accounting standards and reporting changes;
  no new general checking capacity; excluded. Official 2015 text:
  https://japarliament.gov.jm/attachments/341_The%20Financial%20Administration%20and%20Audit%20Act,%202015%20No%204.pdf
  and 2016 text:
  https://japarliament.gov.jm/attachments/article/341/The%20Financial%20Administration%20and%20Audit%20(Amendment)%20Act,%202016%20No.%2015.pdf .
- **2017 established-fund pension amendment:** public-pension charging only; excluded (S27).
- **2018 MOCA Act:** independent criminal investigation and enforcement, but no new
  parliamentary/constitutional check on rulers; excluded on the national-content test (S30).
- **States of emergency in 1976 and 2010 and later emergency regulations:** application
  of the 1938 Act and existing constitutional emergency powers, not a new general
  rule; excluded. The 2017 ZOSO statute is evaluated separately and accepted (S28).
- **Public order, Gun Court and routine judicature/criminal-procedure amendments:**
  excluded as ordinary criminal law and court procedure, not political checking.
- **Elections, government formation, prime-ministerial succession and alternation:**
  routine operation of existing rules; excluded throughout.
- **No qualifying 2019 act was found in Parliament's inventory** (S29).

## 7. Accepted structural episodes

### PS-JAM-01 — 1953: operative ministerial government and House control of the Chief Minister

- **Dimension (a), 1953 — separation/checking in practice:** No. 747 replaces the
  elected members of the Governor's Executive Council with eight ministers selected
  from the elected House, makes the Chief Minister the House-approved leader and
  permits ministers to be charged with departments. This transfers ordinary executive
  responsibility toward the elected legislature. Direction: increased separation and
  responsible government. Anchor: S4.
- **Dimension (d), 1953 — control of rulers:** the House must approve the Chief
  Minister and can recommend revocation by a majority of all members. The Governor
  may dissolve the chambers instead, but the new House confidence/removal mechanism
  is a distinct operative capacity, not an election outcome. Direction: increased
  control. Anchor: S4.
- **Operative evidence:** Alexander Bustamante became the first Chief Minister after
  House approval and the first ministries were established; the official National
  Library and JIS sequences record the operative ministerial system (S4).
- **Effective pair:** both dimensions effective in **1953**, so `1953-1953=0`.
  Principal year: **1953**. Confidence: **high**. The 1955 numerical increase and
  1957 Council of Ministers are later same-dimension strengthening, not another episode.

### PS-JAM-02 — 1958: federal institutions and direct Jamaican federal representation

- **Dimension (a), 1958 — allocation and checking in practice:** the federal order
  establishes a federal legislature and executive with exclusive and concurrent
  legislative lists, a Federal Supreme Court and a Council of State. Territorial
  constitutions operate subject to that order. This is an operative reallocation of
  national authority within JAM's continuous federal-colonial order. Direction:
  shared/federal authority rather than simple centralization. Anchor: S6.
- **Dimension (b), 1958 — independence/form of representation:** article 15 creates
  a wholly elected 45-member federal House, including **17 members elected in Jamaica**.
  Direct federal representation is introduced, replacing no prior elected federal
  channel. This is not an inference from seats or party shares. Direction: new direct
  representation. Anchor: S6.
- **Operative evidence:** the order's principal provisions commenced on 3 January 1958;
  electors were registered and the March federal election selected Jamaican federal
  representatives. UK parliamentary records describe the planned election and the
  federation's April 1958 inauguration (S6).
- **Effective pair:** both dimensions effective in **1958**, satisfying `1958-1958=0`.
  Principal year: **1958**. Confidence: **medium-high**, because national scope includes
  the union order while JAM remains the panel country. Alternative: a domestic-only
  interpretation would reject the episode; it would not substitute 1957, which is the
  order's promulgation year rather than its principal effective year.

### PS-JAM-03 — 2017–2018: emergency-zone authority and operative party-registration threshold

- **Dimension (a), 2017 — separation/concentration/checking in practice:** the ZOSO
  Act empowers the Prime Minister in Council to declare geographically defined zones,
  creates a joint military-police command, permits warrantless searches, cordons and
  curfews, and requires parliamentary statements and affirmative-resolution extensions.
  The first zone was declared at Mount Salem on 1 September 2017 and the Social
  Intervention Committee met shortly afterward. Direction: increased special executive
  security authority with a new parliamentary-checking form. Anchors: S28.
- **Dimension (b), 2018 — independence/form of representation:** ROPA section 52C makes
  a party nomination invalid unless it is for a registered-party candidate or an
  independent. Registration therefore directly governs access of parties to national
  representative mandates; it is not seat arithmetic. The ECJ launched registration on
  15 January 2018 and issued provisional certificates to the JLP and PNP. The ECJ's
  registration page records the operating registrar and registered parties. Direction:
  formalized and regulated party access and accountability. Anchors: S16, S18.
- **Operative distinction:** the ZOSO security allocation and party-nomination exclusion
  are independently demonstrated; there is no relabelling of one effect.
- **Effective pair:** 2017 (a) and 2018 (b), satisfying `2018-2017=1`. Principal year:
  **2018**. Process interval: **2014–2018**, with the 2014 legal anchor and 2017–2018
  implementation. Confidence: **medium-high**. Alternative endpoint: **2019**, if one
  required the first admission of an additional party rather than operation by the two
  founding registrations. The principal year remains 2018 because registration and the
  nomination/access framework were already operating; 2019 only corroborates admission
  of the UIC and creates no rolling episode.
- **Party-finance dimension (c), not used:** sections 52AG–52AL create annual rule-based
  funding for permanent party development, headquarters, administrators, recruitment,
  research and logistical operations. This is precisely the continuing-organization
  category excluded from campaign reimbursement. The review did not locate an official
  first-payment/appropriation record sufficient to establish operation independently,
  so dimension (c) is not used to sustain the episode. The 2016 candidate-reimbursement
  mechanism is not permanent integration and cannot substitute for it.

## 8. Rejected structural windows

- **1945–1949:** the 1944 franchise is baseline. The 1949 residence relaxation changes
  candidacy access, but franchise/access expansion does not automatically establish
  independent representation; no second dimension.
- **1955–1957:** numerical ministerial change and the Council of Ministers strengthen
  responsible government and confidence, but do not establish a new different dimension.
- **1959–1962:** full internal self-government and independence change effective
  executive/institutional authority (a), but direct territorial representation and
  electoral/confidence control already exist. No new (b), (c) or (d); the 1958 federal
  representation is not recycled into a rolling episode.
- **1963–1967:** voter-registration implementation and House-seat increases do not show
  independent representation. The 1967 election corroborates only.
- **1971–1973:** judicial-service and parliamentary-integrity changes both concern
  checking (a). There is no distinct representation, party-state or ruler-control change.
- **1975–1979:** Senate executive-selection changes, Ombudsman and independent electoral
  administration remain dimension (a). No new (b), (c) or (d).
- **1981–1986:** list validations are excluded; Contractor-General and Cabinet changes
  do not supply different dimensions. The first Contractor-General's appointment in
  1986 does not turn Cabinet composition into another dimension.
- **1990–1992:** judicial governance and police complaints are repeated dimension (a).
- **1993–1996:** citizenship and routine electoral administration supply no structural
  dimension. Party scrutineering is not independent national representation.
- **1999–2002:** Public Defender, Corruption Prevention, parliamentary-integrity and
  Political Ombudsman institutions all strengthen checking (a), not three different
  dimensions. The oath and citizenship changes are excluded.
- **2004–2006:** the CCJ statutes were invalid and never supplied an operative judicial
  dimension. The Electoral Commission supplies dimension (a) only; the 2007 election
  corroborates operation and cannot supply another dimension.
- **2009–2011:** INDECOM, fiscal review and Charter redress are repeated checking (a).
  Constituency arithmetic is not dimension (b), and the 2009 CCP row supplies no act.
- **2014–2016:** the 2014 Act's legal anchors cannot be paired retroactively with a
  2014 FAA amendment or with 2016 candidate reimbursement before party registration
  actually operated in 2018. Campaign reimbursement is not permanent party integration.
- **2017–2019:** PS-JAM-03 is accepted on (a)+(b). The 2018 Integrity Commission is
  additional checking (a), not a second episode. MOCA is criminal enforcement, and
  the 2019 UIC registration merely corroborates continuing party access.

## 9. Annual-file construction and interpretation

The JAM rows in `data_clean/regime_structural.csv` use exactly
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.
It contains **75 ordered JAM rows for 1945–2019**, with no duplicate country-year.
The 32 formal-positive years carry sequential RC-JAM-01 through RC-JAM-32. IDs are
empty in corresponding zero rows. Structural IDs appear only in principal years:
PS-JAM-01 in 1953, PS-JAM-02 in 1958 and PS-JAM-03 in 2018. Alternative endpoints
do not create additional flags. Repeated operation, elections, later appointments
and persistence are not new episodes.

The annual IDs link back to the sourced ledger and episodes above. Formal and
structural counts, effective-window arithmetic and source coverage were checked
against the note before staging.

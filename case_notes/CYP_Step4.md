# Cyprus Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated 75 annual rows are
merged into `data_clean/regime_structural.csv`, the canonical panel. No economic
outcome, V-Dem, Polity, or CHISOLS evidence was used. CCP supplies candidates only;
the legal instruments decide inclusion.

## Result

- `RegimeChange = 1` in **27 country-years**: **1955, 1959, 1960, 1963–1970,
  1972, 1979, 1985, 1989, 1991, 1995, 1996, 2000, 2004, 2006, 2011, 2012,
  2014, 2015, 2017, and 2019**.
- `StructuralChange = 1` in **six principal years**: **1960, 1965, 1998, 2012,
  2016, and 2019**, corresponding to **PS-CYP-01 [1959,1960]**,
  **PS-CYP-02 [1964,1965]**, **PS-CYP-03 [1995,1998]**,
  **PS-CYP-04 [2011,2012]**, **PS-CYP-05 [2015,2016]**, and
  **PS-CYP-06 [2017,2019]**.
- All **nine CCP event rows** are dispositioned below. CCP has explicit coverage
  for the 60 years from 1960 through 2019; 1945–1959 are explicitly uncovered and
  were researched independently, not treated as non-events. CCP 1989, 2002,
  2010, 2013 and 2016 are excluded on legal content. The other four CCP-event
  years are positive: 1960, 1996, 2006 and 2015. The excluded 1989 civil-marriage
  amendment nevertheless leaves that year positive through the separate general
  referendum statute.
- CCP does not record the four constitutional amendments enacted in **2019**.
  That year is positive through the official text, including a presidential and
  vice-presidential term limit and the House's financial autonomy.
- The 1998 and 2016 structural principal years have `regime_change = 0`: their
  operative legal anchors were enacted earlier. Formal enactment and effective
  implementation are deliberately separated.

## Named source register

S1 and S2 were screened for every chronology year and every event row. Official
Greek gazette texts control where the English consolidation is only a translation.
Elections, appointments, payments and judgments are used as operative evidence,
not as independent proof of a new formal rule.

- **S1 — Comparative Constitutions Project, Chronology v6, Cyprus rows:** original
  raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  COW code 352; the chronology retains all 75 years and an explicit coverage flag.
- **S2 — Comparative Constitutions Project, Content v3, all nine Cyprus event
  rows:** original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  Coded fields were used only as navigation.
- **S3 — Colonial emergency regime:** [UK Hansard, 28 November 1955, recording the
  26 November proclamation under the Emergency Powers Orders in Council 1939 and
  1952 and the Governor's new regulations](https://api.parliament.uk/historic-hansard/commons/1955/nov/28/cyprus-situation);
  [official Republic consolidation of the 1955 Emergency Powers regulations,
  including their colonial legal basis](https://www.gov.cy/media/sites/25/2024/05/Notification-PI-740-1955-EN-Small-Vessels-Emergency-Powers.pdf);
  [Cyprus Gazette example of the operative Public Safety and Order orders](http://www.cylaw.org/KDP/data/1955_1_807.pdf).
- **S4 — 1959 national electoral instruments and first elections:**
  [Elections (President and Vice-President of the Republic) Law 37/1959](https://www.cylaw.org/nomoi/enop/non-ind/1959_1_37/full.html);
  [Law 42/1959, supplementary provisions and judicial election review](http://www.cylaw.org/nomoi/enop/non-ind/1959_1_42/full.html);
  [Cyprus Gazette contents identifying Law 47/1959 on the first House and Communal
  Chamber elections](http://cypruslibrary.moec.gov.cy/ebooks/The_Cyprus_Gazette_1960/files/assets/basic-html/page56.html);
  [House of Representatives, official historical review](https://www.parliament.cy/en/general-information/historical-review).
- **S5 — Independence and the 1960 constitutional order:**
  [Cyprus Act 1960, section 1](https://www.legislation.gov.uk/ukpga/Eliz2/8-9/52/body);
  [Republic of Cyprus Order in Council 1960, SI 1960/1368](https://www.legislation.gov.uk/id/uksi/1960/1368);
  [Office of the Law Commissioner, consolidated Constitution and amendment
  dates](https://www.gov.cy/media/sites/287/2026/06/CONSTITUTION.pdf);
  [House, historical review](https://www.parliament.cy/en/general-information/historical-review).
- **S6 — 1963 electoral act and rejected constitutional proposal:**
  [primary Official Gazette reproduction, Electoral (Temporary Provisions)
  Law 71/1963, especially sections 3–4 on candidates and registers](https://cyprights.org/en/news/archive/source-electoral-temporary-provisions-law-1963-fffe48d9ad0f20d7);
  [official text of President Makarios's thirteen points, which remained a
  proposal](https://www.gov.cy/media/sites/16/2024/07/13-points.pdf).
- **S7 — 1964 judicial consolidation and actual operation:**
  [Administration of Justice (Miscellaneous Provisions) Law 33/1964](https://www.cylaw.org/nomoi/enop/non-ind/1964_1_33/index.html);
  [*Attorney-General v Mustafa Ibrahim* (1964), judgment of the unified Supreme
  Court upholding and exercising its jurisdiction](https://www.uniset.ca/other/cs2/1964CLR195.html);
  [Supreme Constitutional Court, institutional account](https://supremeconstitutionalcourt.gov.cy/Judicial/sc/scc.nsf/DMLmessage_en/DMLmessage_en?opendocument).
- **S8 — 1965 institutional and electoral changes:**
  [primary Official Gazette reproduction, Electoral (Transitional Provisions)
  Law 39/1965, replacing separate communal rolls with a single roll](https://cyprights.org/en/news/archive/source-electoral-transitional-provisions-law-1965-33843882038121e7);
  [Law 12/1965, transfer of Greek Communal Chamber competences and creation of
  the Ministry of Education, as discussed in *Cleanthis Georghiades v Republic*](https://cylii.org/cy/cases/ad/aad/meros_3/1966/rep/1966_3_0252.htm);
  [House, historical review, including annual term-extension legislation and the
  1968 and 1970 elections](https://www.parliament.cy/en/general-information/historical-review).
- **S9 — 1966–1969 term extensions and 1970 religious-group representation:**
  official law records [49/1966](https://www.cylaw.org/nomoi/indexes/1966_1_49.html),
  [50/1967](https://www.cylaw.org/nomoi/indexes/1967_1_50.html),
  [87/1968](https://www.cylaw.org/nomoi/indexes/1968_1_87.html), and
  [58/1969](https://www.cylaw.org/nomoi/indexes/1969_1_58.html);
  [House, election, composition and dissolution, including Law 58/1970 and actual
  religious-group representatives](https://www.parliament.cy/en/general-information/election-composition-and-dissolution-of-the-house-of-representatives).
- **S10 — 1972 and 1991 Ombudsman legislation and implementation:**
  [Commissioner for Administration Laws 1991–2022, consolidated text, including
  the repeal of Law 107/1972](https://www.ombudsman.gov.cy/ombudsman/ombudsman.nsf/All/945F146D0F24A892C22586BD004379DB/$file/The%20Commissioner%20for%20Administration%20Laws%201991-2022.pdf?OpenElement);
  [EU Fundamental Rights Agency, *Access to Justice in Europe: Cyprus*, noting the
  1972 origin and delayed operation](https://fra.europa.eu/sites/default/files/fra_uploads/1524-access-to-justice-2011-country-CY.pdf);
  [Ombudsman, official institutional history and first complaint in 1991](https://www.ombudsman.gov.cy/ombudsman/ombudsman.nsf/page05_en/page05_en?opendocument).
- **S11 — 1979 electoral replacement:** [Election of Members of the House of
  Representatives Law 72/1979, consolidated official text](https://www.cylaw.org/nomoi/enop/non-ind/1979_1_72/full.html);
  [House, majoritarian system replaced by qualified proportional representation
  and the subsequent near-simple system](https://www.parliament.cy/en/general-information/election-composition-and-dissolution-of-the-house-of-representatives).
- **S12 — 1985 composition and parliamentary checking:**
  [Election of Members of the House of Representatives (Amendment) Law 124/1985,
  reproduced in the OSCE legal framework](https://cdn.osce.org/sites/default/files/f/documents/6/e/188981.pdf);
  [House, historical review of the 50-to-80 seat change](https://www.parliament.cy/en/general-information/historical-review);
  [Republic's official CCPR report describing Law 21/1985 on information to the
  House and standing committees](https://www.bayefsky.com/reports/cyprus_ccpr_c_94_add.1_1994.php).
- **S13 — Ombudsman appointment and expanded checking:** S10;
  [IOI, consolidated 1991–2004 text showing House consent added by Law
  101(I)/1995](https://www.theioi.org/downloads/8b1b4/Europe_Cyprus_Commissioner%20for%20Administration_The%20Commissioner%20for%20Administration%20Laws%201991-2004.pdf);
  [Ombudsman roster recording Eliana Nikolaou's appointment on 18 December 1998](https://www.gov.cy/ombudsman/en/ombudsman/who-we-are/).
- **S14 — 1995–1996 electoral changes and operation:** S5 and S11;
  [Venice Commission, comparative review identifying Law 71(I)/1995 as the
  significant second-distribution reform](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL(2015)015-bil);
  [*Georgios Papadopoulos v Cyprus* (2025), explaining the 1995 proportional
  system, the 1996 Article 66 amendment and actual seat allocation](https://lawdb.eu/en_COE/case-law/hudoc/001-245104);
  [House, near-simple proportional replacement under Law 11(I)/1996](https://www.parliament.cy/en/general-information/election-composition-and-dissolution-of-the-house-of-representatives).
- **S15 — 2004 asset audit and European election:**
  [President, Ministers and Representatives (Declaration and Audit of Assets)
  Law 49(I)/2004, consolidated text](https://www.gov.cy/media/sites/287/2026/03/the-president-ministers-and-representatives-of-the-republic-of-cyprus.pdf);
  [Election of Members of the European Parliament Law 10(I)/2004](https://www.cylaw.org/nomoi/enop/non-ind/2004_1_10/full.html);
  [GRECO, Fourth Round Second Addendum, recording actual online publication of
  MPs' asset declarations](https://rm.coe.int/grecorc4-2023-15-final-eng-2nd-add-to-the-2nd-compliance-report-cyprus/1680ae19a2).
- **S16 — 2006 EU-law and national electoral-access changes:** S5;
  [House, official account of the fifth constitutional amendment and Article 1A](https://www.parliament.cy/en/general-information/the-political-role-and-the-responsibilities-of-the-house-);
  [*Aziz v Cyprus* (2004), followed by Law 2(I)/2006 on voting and candidacy by
  Turkish Cypriots habitually resident in the free areas](https://hudoc.echr.coe.int/fre?i=001-81511);
  [*Erel and Damdelen v Cyprus* (2010), explaining Law 2(I)/2006 and its
  commencement on 10 February 2006](https://www.temidy.lt/byla/echr-001-103290).
- **S17 — Party registration and durable public finance:**
  [Political Parties Law 20(I)/2011, official index](https://www.cylaw.org/nomoi/indexes/2011_1_20.html);
  [Political Parties Law 175(I)/2012, consolidated text, especially annual January
  payments and operating/electoral expenses](https://www.cylaw.org/nomoi/enop/non-ind/2012_1_175/full.html);
  [GRECO, Third Round Evaluation announcement identifying the 10 February 2011
  party law and Auditor-General supervision](https://www.coe.int/en/web/greco/-/greco-report-on-cyprus-need-for-uniform-anti-corruption-legislation-and-greater-transparency-of-financing-of-political-parties);
  [GRECO, Second Compliance Report, recording enactment on 17 December 2012 and
  actual accounting/audit requirements](https://rm.coe.int/16806c2f56);
  [Ministry of Interior, operative registration requirements](https://www.gov.cy/moi/en/ministry/departments/civil-registry-section/central-electoral-service/register-of-political-parties/).
- **S18 — 2011 and 2014 Ombudsman expansion:** S10;
  [Republic's UN common core document describing Laws 158(I)/2011 and 45(I)/2014
  on human-rights investigation and reporting](https://digitallibrary.un.org/record/1316546/files/HRI_CORE_CYP_2014_Add-1-EN.pdf).
- **S19 — 2015 Administrative Court and electoral exclusion:**
  [House, eighth constitutional amendment and Administrative Court jurisdiction](https://www.parliament.cy/en/general-information/the-political-role-and-the-responsibilities-of-the-house-);
  [ACA-Europe, Administrative Court commencing operation in January 2016 and
  assuming Article 146 jurisdiction](https://www.aca-europe.eu/eng/eurtour/i/countries/cyprus/cyprus_en.pdf);
  S11 (official consolidated Law 72/1979, showing the 3.6% threshold);
  [OSCE/ODIHR, 2016 Needs Assessment Mission Report, recording the increase from
  1.8% to 3.6% before the May election](https://odihr.osce.org/sites/default/files/f/documents/2/b/230496_0.pdf);
  [EU Fundamental Rights Agency, Electoral Court Case 1/2016 on the raised
  threshold](https://fra.europa.eu/en/caselaw-reference/cyprus-electoral-court-12016).
- **S20 — 2017 access and accountability reforms:**
  [Right of Access to Information of the Public Sector Laws 2017–2018](https://www.gov.cy/media/sites/197/2026/08/The-Right-of-Access-to-Information-of-the-Public-Sector-Laws-of-2017-to-2018-English.pdf);
  S15 (Law 68(I)/2017 in the consolidated asset-audit text and GRECO's evidence of
  actual online declarations).
- **S21 — 2019 constitutional amendments and operation:**
  [Law 100(I)/2019, House financial autonomy](https://www.gov.cy/app/uploads/sites/287/2026/06/The-eleventh-amendment-of-the-Constitution-Law-of-2019.pdf);
  [Law 128(I)/2019, filling renounced, unoccupied and vacant seats](https://www.olc.gov.cy/olc/olc.nsf/A014F9E39D9C40BBC2258BE80034025C/$file/User_galexandrou_0004.pdf);
  [Law 160(I)/2019, two-consecutive-term eligibility bar for President and
  Vice-President](https://www.olc.gov.cy/olc/olc.nsf/82097ECC2E104BF3C2258BE800341664/$file/User_galexandrou_0005.pdf);
  [Law 161(I)/2019, reducing the minimum House candidacy age from 25 to 21](https://www.gov.cy/app/uploads/sites/287/2026/06/The-fourteenth-amendment-of-the-Constitution-Law-of-2019.pdf);
  [2020 Budget reporting identifying the Speaker-prepared House budget under the
  new rule](https://www.philenews.com/oikonomia/article/403294/proipologismos-2020-sto-27-provlepete-to-pleonasma/).
- **S22 — CCP amendment content and exclusions:**
  [House, authoritative summary of all amendments through 2016](https://www.parliament.cy/en/general-information/the-political-role-and-the-responsibilities-of-the-house-);
  S5 (all four 2019 amendments).
- **S23 — Separate northern administration and continuity:**
  [UN Security Council Resolution 541 (1983), invalidating the purported TRNC and
  calling on states to respect the Republic of Cyprus](https://www.refworld.org/legal/resolution/unsc/1983/8954);
  [Republic's official copy of Resolution 541](https://www.gov.cy/pio/en/documents/important-security-council-resolutions/resolution-541-1983/).
- **S24 — Non-CCP statutory screen and technical electoral amendments:** S4 and
  S11, whose consolidated texts identify the 1959–2017 presidential and
  1979–2017 parliamentary amendments;
  [Law 206/1989 providing a general national referendum mechanism](https://www.cylaw.org/nomoi/enop/non-ind/1989_1_206/full.html);
  [ACE legal-framework survey confirming referendums on important public-interest
  matters by House decision](https://aceproject.org/epic-en/CDCountry?country=CY&set_language=en&topic=DD).
- **S25 — Colonial proposals and administration:**
  [Cyprus Gazette 1946 index of Emergency Laws and Supplies and Services
  transitional instruments](https://www.cylaw.org/KDP/1946.html);
  [UK Hansard, 28 July 1954, describing the 1948 constitution as an unaccepted
  offer rather than an operating order](https://api.parliament.uk/historic-hansard/commons/1954/jul/28/cyprus-constitutional-arrangements);
  [UK Hansard, 19 June 1958, Macmillan plan](https://api.parliament.uk/historic-hansard/commons/1958/jun/19/cyprus);
  [Cyprus Orders in Council (Revocation) Order 1949, administrative consolidation](https://www.legislation.gov.uk/uksi/1949/132/pdfs/uksi_19490132_en.pdf).

## 1. Continuity and national-scope application

CYP is a continuous country series, but its governing national legal order changes.
From 1945 through 15 August 1960 it is the **British colonial government of Cyprus**,
including the Governor's instruments and applicable Orders in Council. On 16 August
1960 it becomes the **Republic of Cyprus**, established by the Cyprus Act and Order
in Council and governed by the 1960 Constitution. Pre-1960 colonial acts are not
redated to CCP's first coverage year. Conversely, the 1959 electoral statutes are
coded in their own promulgation year even though they prepared institutions of the
forthcoming Republic.

The 1963–1964 breakdown and Turkish Cypriot withdrawal do not create another CYP
entity. The panel codes the Republic's own statutes and documented institutional
operation, including the doctrine-of-necessity controversy where relevant; it does
not infer a formal constitutional replacement merely from withdrawal, violence,
or changed practice. The temporary 1974 Sampson coup and later presidential
successions are individual succession questions under existing rules.

The Provisional Cyprus Turkish Administration, the Autonomous Turkish Cypriot
Administration, the 1975 Turkish Federated State of Cyprus, and the 1983 Turkish
Republic of Northern Cyprus and 1985 constitution are **separate legal orders**.
Their acts are not coded as amendments to the Republic of Cyprus, and their
institutions are not merged into CYP. Limited effective territorial control does
not substitute those instruments for the Republic's own national rules. Resolution
541 confirms why this distinction matters. The UK Sovereign Base Areas are also
outside the Republic's legislative order and are not independently screened as
part of CYP.

RegimeChange requires a new general national rule on political access or authority.
It includes national electoral and party mechanisms, national tenure, judicial
review and judicial-governance transfers, ombudsman/inquiry/checking authority,
national emergency allocations and substantive parliamentary checking. Local
offices and suffrage, rights/policy alone, routine procedure/administration,
individual succession and failed proposals are excluded. A mixed act qualifies
only through a qualifying national component.

For StructuralChange, franchise expansion alone does not establish dimension (b),
and seat totals or resulting party shares are not enough. PR replacement and
mandate-exclusion thresholds qualify only when they change representation or party
access and actually operate. Party finance contributes to (c) only when permanent
party organizations receive durable rule-based support with an operative payment
or audit cycle. Every pair uses different dimensions and satisfies
`effective_end_year - effective_start_year <= 2`; persistence is never reused to
manufacture a later episode.

## 2. Accepted formal-event ledger

“Uncovered” means no CCP coverage, not a CCP non-event. “Non-event” means that CCP
records no constitutional event in a covered year; the official statute controls.
Multiple qualifying acts in one year collapse into one annual ID.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-CYP-01 | 1955 | Uncovered | Emergency Powers (Public Safety and Order) Regulations: new general colonial emergency rulemaking and coercive authority under the 1939/1952 Orders, actually used through subsequent orders | S3 |
| RC-CYP-02 | 1959 | Uncovered | Laws 37 and 42 on direct selection and judicial review of the President and Vice-President; Law 47 on first House and Communal Chamber elections, constituencies and selection | S4 |
| RC-CYP-03 | 1960 | New, evntid 1152 | Cyprus Act/Order and Constitution: independent national executive, legislature, judiciary, national electoral access, checks and emergency allocation | S1, S2, S4, S5 |
| RC-CYP-04 | 1963 | Non-event | Law 71/1963: direct national candidate and electoral-register rules; the thirteen-point proposal is excluded separately | S1, S6 |
| RC-CYP-05 | 1964 | Non-event | Law 33/1964: unified Supreme Court and transferred Supreme Constitutional Court/High Court authority and judicial review | S1, S7 |
| RC-CYP-06 | 1965 | Non-event | Law 39/1965: single national electoral roll replacing communal rolls; Law 12/1965: transfer of Greek Communal Chamber legislative/administrative authority to House and ministries; Law 45/1965: legislative term | S1, S8, S9 |
| RC-CYP-07 | 1966 | Non-event | Law 49/1966 renewing the national legislative term | S1, S9 |
| RC-CYP-08 | 1967 | Non-event | Law 50/1967 renewing the national legislative term | S1, S9 |
| RC-CYP-09 | 1968 | Non-event | Law 87/1968 renewing the national legislative term | S1, S9 |
| RC-CYP-10 | 1969 | Non-event | Law 58/1969 renewing the national legislative term | S1, S9 |
| RC-CYP-11 | 1970 | Non-event | Law 58/1970 creating directly elected religious-group representatives in the House, their selection and institutional participation | S1, S9 |
| RC-CYP-12 | 1972 | Non-event | Law 107/1972 creating the Commissioner for Administration as a national administrative check; formal commencement occurred, but operation was delayed | S1, S10 |
| RC-CYP-13 | 1979 | Non-event | Law 72/1979 replacing the national majoritarian electoral system with qualified proportional representation, including national list/candidate and allocation rules | S1, S11 |
| RC-CYP-14 | 1985 | Non-event | Law 124/1985 altering the House's composition to 80 with community allocation; Law 21/1985 strengthening information and document submission to the House and standing committees | S1, S12 |
| RC-CYP-15 | 1989 | CCP amendment excluded; separate statute accepted | Law 206/1989 creating a general national mechanism for declaring and conducting referendums on important public-interest questions | S1, S24 |
| RC-CYP-16 | 1991 | Non-event | Law 3/1991 replacing and consolidating the Commissioner for Administration's appointment, tenure, investigations, evidence and reporting powers | S1, S10 |
| RC-CYP-17 | 1995 | Non-event | Law 71(I)/1995 changing the proportional second-allocation framework; Law 101(I)/1995 adding prior House majority consent to Ombudsman appointment | S1, S10, S13, S14 |
| RC-CYP-18 | 1996 | Amendment, evntid 2200 | Law 106(I)/1996 lowering the national voting age from 21 to 18; Law 115(I)/1996 replacing mandatory by-elections with party-list succession; Law 11(I)/1996 completing the near-simple PR framework | S1, S2, S5, S14 |
| RC-CYP-19 | 2000 | Non-event | Law 1(I)/2000 adding ex proprio motu investigations of general issues and related Ombudsman reporting/checking | S1, S10 |
| RC-CYP-20 | 2004 | Non-event | Law 49(I)/2004 creating recurring declaration, register, investigation and audit of the President, ministers and representatives; Law 10(I)/2004 establishing Cyprus's direct European Parliament selection | S1, S15 |
| RC-CYP-21 | 2006 | Amendment, evntid 3940 | Article 1A and related changes giving binding EU law effect notwithstanding the Constitution and changing national legal authority; Law 2(I)/2006 separately creates national voting and candidacy rights for Turkish Cypriots resident in the free areas | S1, S2, S5, S16 |
| RC-CYP-22 | 2011 | Non-event | Law 20(I)/2011 creating general party registration, legal status, public finance and Auditor-General supervision; Law 158(I)/2011 expanding the Ombudsman's human-rights, ex officio and reporting powers | S1, S10, S17, S18 |
| RC-CYP-23 | 2012 | Non-event | Law 175(I)/2012 replacing the general party-registration and finance regime, including annual rule-based support for permanent parliamentary parties' operating and electoral expenses | S1, S17 |
| RC-CYP-24 | 2014 | Non-event | Law 45(I)/2014 adding Ombudsman human-rights assistance, reporting and criminal-referral/checking duties | S1, S10, S18 |
| RC-CYP-25 | 2015 | Amendment, evntid 10044 | Law 130(I)/2015 and Law 131(I)/2015 creating an Administrative Court with exclusive first-instance Article 146 review and enhanced tax/international-protection jurisdiction; Law 181(I)/2015 raising national single-party exclusion thresholds for mandate allocation | S1, S2, S11, S19 |
| RC-CYP-26 | 2017 | Non-event | Law 184(I)/2017 creating public-sector information access and administrative review; Law 68(I)/2017 strengthening publication, independent audit and investigative powers over high officials' assets | S1, S15, S20 |
| RC-CYP-27 | 2019 | CCP non-event despite four official amendments | Law 100(I)/2019 establishing a distinct Speaker-prepared House budget and implementation/audit autonomy; Law 128(I)/2019 changing vacancy and renunciation succession; Law 160(I)/2019 introducing a two-consecutive-term eligibility bar for President and Vice-President; Law 161(I)/2019 reducing House candidacy age to 21 | S1, S21 |

All other years have `regime_change = 0`.

## 3. Complete CCP-event disposition

| CCP year and event | Disposition and actual legal reason |
|---|---|
| 1960 new, evntid 1152 | **Accepted — RC-CYP-03:** replacement of the colonial order by an independent national constitutional order |
| 1989 amendment, evntid 3938 | **CCP amendment excluded; separate statute accepted — RC-CYP-15:** Law 95/1989 concerns civil marriage and spousal relations. Law 206/1989 independently creates a general national referendum mechanism |
| 1996 amendment, evntid 2200 | **Accepted — RC-CYP-18:** two actual constitutional amendments cover national voting age and legislative succession; Law 11(I)/1996 independently completes the electoral-system replacement |
| 2002 amendment, evntid 3939 | **Excluded:** Articles 47, 118 and 119 centralize central-bank independence; monetary/economic administration is outside the national political-content test |
| 2006 amendment, evntid 3940 | **Accepted — RC-CYP-21:** Article 1A changes the effect of binding EU law within the national legal order; Law 2(I)/2006 independently qualifies through national voting and candidacy |
| 2010 amendment, evntid 3941 | **Excluded:** Article 17 permits communications surveillance on specified grounds; this is rights/criminal-investigation content, not a new national political access or checking rule |
| 2013 amendment, evntid 4013 | **Excluded:** Article 11 changes European arrest-warrant and extradition rules, a criminal/judicial-procedure change without the required national political component |
| 2015 amendment, evntid 10044 | **Accepted — RC-CYP-25:** Administrative Court judicial review; separate Law 181(I)/2015 independently qualifies through national party/list exclusion |
| 2016 amendment, evntid 10045 | **Excluded:** the official record has Law 69(I)/2016 on privacy/anti-corruption justifications and Law 93(I)/2016 abolishing the death penalty; neither alone changes national political access or checking |

The nine event rows therefore comprise one new Constitution and eight amendments.
The 2015 and 2016 content rows flag imputation from 2013; that imputation is not
used as evidence of content.

## 4. Additional non-CCP candidates and rejected formal acts

- **1945 baseline and 1946 transitional instruments.** The Governor-in-Council
  order is the colonial baseline, not an artificial 1945 event. The 1946 Supplies
  and Services and Emergency Laws transitional instruments continue existing
  wartime/economic administration; they create no new general national political
  rule and are excluded (S25).
- **1947 Consultative/Constitutional Assembly and 1948 constitution offer.** The
  proposed elected-majority Legislative Council was not accepted and did not become
  an operating national constitution. The 1949 Orders in Council consolidation
  concerns currency, courts, criminal law, pensions and administration, not a new
  national access or checking mechanism. Both are rejected (S25).
- **1954 self-government proposal and 1958 Macmillan partnership plan.** These
  were proposals, not an operative replacement legal order. Their content cannot
  generate RegimeChange or StructuralChange (S25).
- **1963 thirteen points and Law 71/1963.** The proposal to eliminate entrenched
  bicommunal safeguards was rejected and is excluded. Law 71/1963 independently
  qualifies only through its direct national candidate and register provisions.
- **1965–1969 annual extensions.** These are accepted because each changes the
  legislature's formal term. They are not relabelled as new term limits or as a
  rolling structural transformation (S9).
- **1974–1976 coup, invasion, postponement and northern instruments.** Individual
  rulers and the Republic's return to its prior constitutional succession are not
  new general rules. The Turkish Cypriot administrations and the 1975 and 1983/85
  constitutions belong to separate orders (S23). No Republic-wide constitutional
  replacement is inferred. Electoral-register and term-extension administration in
  1976 does not independently establish a further event without a new general
  selection mechanism (S11).
- **1987 Law 297/1987.** The amendment concerns the manner of voting rather than a
  new substantive selection/access mechanism and is excluded from the formal
  series and from dimension (b) (S11, S24).
- **1989 civil marriage and party-property legislation.** Law 95/1989 is rights
  and family-law content. The separate political-party property rules govern
  acquisition and disposal of property, not party registration, competition or a
  public-finance mechanism (S17, S22). Law 206/1989 independently qualifies
  through national referendum access (S24).
- **1994 Ombudsman amendment.** Law 98(I)/1994 changes complaint timing/procedure
  without a new general national checking mechanism and is excluded (S10).
- **2001–2002 electoral amendments and CCP central-bank amendment.** Laws
  45(I)/2001, 209(I)/2002 and related changes adjust allocation mechanics rather
  than create a new representative relationship; they are excluded as arithmetic
  administration. The central-bank amendment is excluded independently (S11, S22).
- **2004 Annan Plan referendum.** The proposed United Cyprus Republic was rejected
  in the referendum and never became a national constitution. It supplies no event
  (S23). Laws 49(I)/2004 and 10(I)/2004 independently make the year positive.
- **2001–2011 campaign-finance amount revisions.** Spending ceilings and reporting
  adjustments do not independently create permanent party–state integration or a
  new selection rule. Law 20(I)/2011 supplies the new general mechanism instead
  (S17).
- **2010, 2013 and 2016 constitutional rights amendments.** Communications
  surveillance, European arrest warrants, privacy justifications and death-penalty
  abolition are excluded unless accompanied by a direct national political
  checking/access component, which the texts do not supply (S5, S22).
- **2015 party-finance amendments.** Amendments to the 2012 law improve donor
  disclosure, audit and sanctions. They do not establish a second, new permanent
  financing relationship and are not used to create another structural episode
  (S17).
- **2017–2018 ordinary electoral, registry and administrative amendments.** No
  further general national selection mechanism beyond RC-CYP-25 is inferred from
  technical amendments (S11, S24).

## 5. Accepted structural episodes

### PS-CYP-01 — independent national representation and separation, principal year 1960

- **Process/effective pair:** 1959–1960 (`1960-1959 = 1`).
- **Dimension (b), effective 1959–1960:** Laws 37, 42 and 47 established direct
  communal national elections for President/Vice-President, the House and Communal
  Chambers. The December 1959 presidential election and July/August 1960
  parliamentary elections actually implemented direct national representation.
  **Direction:** positive independent representation. **Sources:** S4.
- **Dimension (a), effective 16 August 1960:** the Cyprus Act/Order and 1960
  Constitution created an independent national executive, legislature and
  judiciary with constitutionally allocated checking authority. These institutions
  began operating after independence, including the new House. **Direction:**
  positive national separation and checking. **Sources:** S4, S5.
- **Confidence:** high. This is a replacement of colonial executive rule by
  operative national institutions, not an inference from independence alone. The
  second dimension is the operative independent national order in 1960.

### PS-CYP-02 — unified apex court and replacement of communal representation, principal year 1965

- **Process/effective pair:** 1964–1965 (`1965-1964 = 1`).
- **Dimension (a), effective 1964:** Law 33/1964 unified the Supreme Constitutional
  Court and High Court and transferred their authority to the new Supreme Court.
  In *Mustafa Ibrahim*, that Court actually heard constitutional challenges and
  exercised its new appellate/constitutional jurisdiction in October–November 1964.
  **Direction:** continuity of judicial checking under a unified apex institution,
  with contested bicommunal legality. **Sources:** S7.
- **Dimension (b), effective 1965:** Law 39/1965 substituted a single national
  electoral roll for the separate Greek and Turkish rolls, directly replacing the
  communal representative relationship. Electoral administration operated the new
  framework in the 1968 presidential election; that election corroborates
  implementation and does not move the rule's effective year. **Direction:** end
  of separate communal representation and practical exclusion of Turkish Cypriot
  participation under the doctrine of necessity. **Sources:** S8, S4.
- **Confidence:** medium-high. The judicial operation is directly documented. The
  electoral dimension rests on the 1965 rule, not on vacant seats or arithmetic.
  Law 12/1965 independently transfers Greek Communal Chamber authority to the
  House/ministries, but remains dimension (a), not a third dimension.
- **Alternative/review-sensitive judgment:** if the unified roll is treated as
  having no operative implementation until the 1968 election, the pair fails
  because `1968-1964 = 4`. The retained reading follows the protocol's distinction
  between an operative electoral rule in 1965 and later corroborating election,
  and records the contested legality rather than concealing it.

### PS-CYP-03 — near-simple PR and House-consent Ombudsman appointment, principal year 1998

- **Process interval/effective pair:** 1995–1998 (`1998-1996 = 2`).
- **Dimension (b), effective 1996:** Laws 71(I)/1995 and 11(I)/1996 replaced
  qualified PR with near-simple PR and changed party-list access and representation.
  The May 1996 national election actually operated under that framework. **Direction:**
  changed party-list proportional representation. **Sources:** S11, S14.
- **Dimension (a), effective 1998:** Law 101(I)/1995 required prior majority House
  consent to Ombudsman appointment, transferring part of appointment/checking
  authority from the executive to the legislature. Eliana Nikolaou was actually
  appointed on 18 December 1998 under the amended rule and served through 2011.
  **Direction:** stronger legislative checking. **Sources:** S10, S13.
- **Confidence:** medium-high. The two effects are substantively different: party-list
  representation and appointment/checking authority. No seat total or electoral
  winner supplies the code.
- **Alternative:** 1996 is defensible only if House-consent capacity is treated as
  self-executing before an appointment occurred. The retained principal year is
  the first documented appointment under the amended rule, 1998.

### PS-CYP-04 — expanded Ombudsman checking and permanent party finance, principal year 2012

- **Process/effective pair:** 2011–2012 (`2012-2011 = 1`).
- **Dimension (a), effective 2011:** Law 158(I)/2011 expanded the Ombudsman's ex
  officio human-rights investigations and reporting to the executive and House.
  The institution continued actual complaint and reporting work under that amended
  mandate. **Direction:** positive administrative/human-rights checking. **Sources:**
  S10, S18.
- **Dimension (c), effective 2012:** Law 20(I)/2011 created general registration
  and permanent public finance for continuing parties; Law 175(I)/2012 replaced
  and continued that framework, requiring an annual budget line and January
  payments for parliamentary parties' operating and electoral expenses. Actual
  registration, annual accounting and Auditor-General review operated. **Direction:**
  mixed multiparty integration and accountability. **Sources:** S17.
- **Confidence:** high. The beneficiaries are continuing organizations, support is
  recurring and rule-based, and payment/audit machinery exists. This is not a
  one-off candidate reimbursement. The 2012 replacement does not create another
  dimension by itself.

### PS-CYP-05 — Administrative Court and higher party exclusion, principal year 2016

- **Process/effective pair:** 2015–2016 (`2016-2015 = 1`).
- **Dimension (a), effective January 2016:** Law 130(I)/2015 and Law 131(I)/2015
  established the Administrative Court and assigned it first-instance Article 146
  review, with Supreme Court appellate review. ACA-Europe records its actual
  commencement and assumption of jurisdiction in January 2016. **Direction:**
  positive specialized judicial checking. **Sources:** S19.
- **Dimension (b), effective May 2016:** Law 181(I)/2015 increased the single-party
  threshold for second national mandate allocation from 1.8% to 3.6% and the third
  threshold from 3.6% to 7.2%, directly governing party/list access to mandates.
  The May 2016 election and subsequent Electoral Court litigation applied the new
  rule. **Direction:** greater electoral exclusion. **Sources:** S11, S19.
- **Confidence:** high. The threshold is not treated as seat arithmetic: it changes
  access to representative mandates and actually operated. The two reforms are
  independent judicial-checking and representation changes.

### PS-CYP-06 — stronger accountability and new presidential term limit, principal year 2019

- **Process/effective pair:** 2017–2019 (`2019-2017 = 2`).
- **Dimension (a), effective 2017:** Law 184(I)/2017 created public-sector
  information access and administrative review; Law 68(I)/2017 strengthened asset
  publication, independent statutory audit and investigation of the President,
  ministers and representatives. GRECO records actual online asset declarations.
  **Direction:** positive transparency/checking. **Sources:** S15, S20.
- **Dimension (d), effective 16 December 2019:** Law 160(I)/2019 amended Article
  40 to make anyone who served consecutively as President or Vice-President in the
  two immediately preceding terms ineligible. This is a self-executing new limit on
  executive continuity and immediately changed legal capacity. **Direction:**
  stronger control of rulers. **Sources:** S21.
- **Confidence:** high. Law 100(I)/2019 independently makes the House budget a
  distinct Speaker-prepared item and supplies audit/autonomy, also dimension (a).
  The 2020 budget prepared in 2019 corroborates that institutional operation.
- **Alternative:** the House budget could be used as a second (a) anchor in 2019
  instead of the 2017 reforms, with the same principal year. The 2015 court reform
  cannot be paired with the 2019 term limit because `2019-2015 = 4`.

## 6. Rejected structural windows

- **1945–1959 colonial candidates.** The 1948 and 1954 offers and 1958 plan were
  not operative. The 1955 emergency regime supplies only concentration/checking
  dimension (a), with no different second dimension. The 1959 direct-representation
  change instead completes PS-CYP-01 in 1960.
- **1963–1964 breakdown and proposed thirteen points.** The failed proposal and
  withdrawal are not independent dimensions. Law 33/1964 supplies (a), but a 1968
  electoral implementation date would place any communal-roll pair outside the
  permitted window. PS-CYP-02 uses 1965 and records that alternative.
- **1965–1969 extensions and communal transfer.** Annual term extensions change
  tenure formally but do not create a term limit or a new (d). Law 12/1965 and the
  unified court both remain (a); persistence of PS-CYP-02 is not a new episode.
- **1970–1972 religious-group representation and Ombudsman.** Law 58/1970 supplies
  (b) through new directly elected institutional representation. Law 107/1972 had
  commenced but was not yet operating, so it provides only formal text without the
  operative checking dimension required for a pair.
- **1974–1981 coup, territorial separation and PR.** Individual succession and the
  1974 coup do not create a dimension. Northern administration is outside CYP.
  Law 72/1979 supplies (b), operating in the 1981 election, but no different new
  dimension is documented in that window.
- **1981–1985 PR persistence and seat expansion.** The 1985 increase from 50 to
  80 is seat arithmetic, not a new independent representative relationship. Law
  21/1985 supplies parliamentary checking (a), but `1985-1981 = 4`, so it cannot
  be paired with the 1979/1981 representation change.
- **1987–1994 voting procedure, referendum and Ombudsman.** The 1987 voting-manner
  amendment and 1994 complaint-timing change do not establish (b). The general
  1989 referendum mechanism creates access to national decision-making but not a
  new independent representation or a different structural dimension. The
  operative 1991 Ombudsman supplies only (a), with no different effective
  dimension by 1994.
- **1995–1996 electoral access and succession.** Lowering the voting age changes
  access but not independence of representation. The vacancy rule changes party
  succession, while near-simple PR supplies the (b) component completed by the
  1998 appointment episode; no additional episode is generated from persistence.
- **2000–2002 Ombudsman and electoral formulas.** Ex officio Ombudsman powers
  supply (a). Allocation mechanics and central-bank independence do not establish
  a different dimension.
- **2004–2006 assets, EU law and voting access.** The asset-audit regime supplies
  (a). The first Cypriot European Parliament election is not used to infer a change
  in the independence of the existing national legislature's representation. EU
  supremacy and Turkish Cypriot franchise expansion do not independently supply
  another dimension. No two-dimension episode is accepted.
- **2011–2014 party-finance replacement and rights amendments.** PS-CYP-04 already
  captures permanent party integration. The 2012 replacement and later audit
  changes are not rolling new (c); 2013 extradition and 2014 Ombudsman reporting
  remain at most (a).
- **2015–2018 court reform, electoral access and information.** PS-CYP-05 captures
  the Administrative Court and threshold. Privacy/death-penalty amendments provide
  no new dimension. The 2017 accountability reforms supply (a), but cannot be
  paired with the 2015 court reform as if different dimensions; their role is in
  PS-CYP-06.
- **Routine elections, appointments, court judgments and alternation throughout.**
  These are used only as operative evidence. They are not independently new
  dimensions, and earlier dimensions are never reused to create rolling episodes.

## 7. Annual-file construction and interpretation

The CYP rows in `data_clean/regime_structural.csv` contain exactly the six columns
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`,
75 ordered rows from 1945 through 2019, and one `CYP` identifier throughout.
Formal IDs RC-CYP-01 through RC-CYP-27 appear only in their corresponding
positive years. Structural IDs PS-CYP-01 through PS-CYP-06 appear only in the six
principal years; IDs are empty on corresponding zeros. A formal one marks a new
qualifying national rule, while a structural one marks the year the second
qualifying dimension became effective, which need not be the enactment year.

The series does not treat absent pre-1960 CCP rows as non-events, and it does not
merge separate northern institutions into CYP. It records legal changes in the
colonial government and Republic of Cyprus and separately identifies each effective
structural transformation.

### Review-sensitive judgments

1. **PS-CYP-02** depends on treating Law 39/1965 as operative in 1965, with the
   1968 election as corroboration. Requiring an election in 1968 defeats the pair.
   The judgment and its alternative are explicit.
2. **PS-CYP-03** uses the first documented appointment under the 1995 House-consent
   rule, rather than assuming that the text alone changed power. A reviewer using
   immediate capacity would choose 1996.
3. **PS-CYP-04** treats recurring operating support and audit of parliamentary
   parties as durable party–state integration. Amount revisions and candidate
   reimbursements are not reused.
4. **PS-CYP-05** uses an exclusion threshold as dimension (b), expressly permitted
   by the protocol, and an operating Administrative Court as dimension (a). It is
   not based on seat totals or party shares.
5. **PS-CYP-06** uses actual 2017 accountability mechanisms plus the 2019
   self-executing term limit. The distinct House budget reform is an alternative
   dimension-(a) anchor in the same principal year, not a second structural episode.

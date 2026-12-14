# United Kingdom Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** Annual rows are merged into
`data_clean/regime_structural.csv`. No economic outcome, V-Dem, Polity, or CHISOLS
evidence was used.

## Result

- `RegimeChange = 1` in **42 country-years**: 1947–1949, 1953, 1957, 1958,
  1963, 1964, 1967, 1969, 1972, 1975, 1976, 1979–1981, 1983, 1985, 1989,
  1990, 1992–1996, 1998–2002, 2004–2006, 2008–2011, 2013–2016, and 2018.
- `StructuralChange = 1` in **1950, 1975, 1996, 2002, 2011, and 2016 only**:
  **PS-GBR-01 [1948,1950]**, **PS-GBR-02 [1972,1975]**,
  **PS-GBR-03 [1994,1996]**, **PS-GBR-04 [2000,2002]**,
  **PS-GBR-05 [2010,2011]**, and **PS-GBR-06 [2015,2016]**.
- CCP records **53 amendment years and 22 non-events**, with no new-constitution
  event in the window. Thirty-five CCP amendment years have positive annual codes
  (including years qualifying through a separate parliamentary instrument); 18
  CCP amendment years are excluded. Seven CCP non-event years have positive codes
  through national statutes: 1957, 1964, 1992, 2014, 2015, 2016, and 2018.
- The uncodified Westminster order is the baseline. CCP non-events are not treated
  as proof of continuity. Statutes, parliamentary resolutions and standing orders,
  succession arrangements, and conventions were separately screened.
- Elections and alternation corroborate operation only. No seat total, vote share,
  government change, court decision under an existing power, or election result
  supplies a structural dimension by itself.

## Source register

S1 and S2 were screened for all 75 years. S2 was read with
`read_stata(..., convert_categoricals=False)`. Its rows reproduce the composite
constitutional order at successive events; they do not supply the amending legal
text. CCP's UK `source`, `doctit`, and `model` fields are coded missing/uncodified,
and content coding is unavailable and imputed after 1972. The official instruments
below therefore decide content. S3 was used as a year-by-year statutory title
screen, followed by the cited legal text and parliamentary record.

- **S1 — Comparative Constitutions Project, Chronology v6, United Kingdom rows:**
  local `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`, COW code 200, `systid` 1006;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — Comparative Constitutions Project, Content v3:** local
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, all 75 UK rows;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — UK National Archives, official annual UK Public General Act catalogues and
  as-enacted texts:** every year 1945–2019 was screened through the official feed,
  for example [1945](https://www.legislation.gov.uk/ukpga/1945/data.feed),
  [1975](https://www.legislation.gov.uk/ukpga/1975/data.feed), and
  [2019](https://www.legislation.gov.uk/ukpga/2019/data.feed). Individual official
  texts are cited below. The catalogue is the candidate screen, not the substantive
  coding decision.
- **S4 — UK Parliament, general constitutional and electoral chronologies:**
  [Constitutional change: timeline from 1911](https://researchbriefings.files.parliament.uk/documents/SN06256/SN06256.pdf);
  [Parliament, key dates in the franchise](https://www.parliament.uk/about/living-heritage/transformingsociety/electionsvoting/chartists/keydates/).
- **S5 — 1947 constituency rules and the Representation of the People Act 1948:**
  [Commons Library, rules for redistribution of seats](https://researchbriefings.files.parliament.uk/documents/SN05628/SN05628.pdf);
  [official 1947 Act](https://www.legislation.gov.uk/ukpga/Geo6/10-11/10/enacted);
  [official 1948 Act](https://www.legislation.gov.uk/ukpga/Geo6/11-12/65/enacted);
  [Hansard, 1948 Representation of the People Bill](https://api.parliament.uk/historic-hansard/commons/1948/jun/23/representation-of-the-people-bill).
- **S6 — Parliament Act 1949 and inter-cameral authority:**
  [official Act](https://www.legislation.gov.uk/ukpga/Geo6/12-13-14/103/enacted);
  [UK Parliament, Parliament Acts and Lords reform](https://www.parliament.uk/about/living-heritage/evolutionofparliament/houseoflords/parliamentacts/keydates/).
- **S7 — Regency Act 1953:** [official Act](https://www.legislation.gov.uk/ukpga/Eliz2/1-2/1/enacted);
  [Commons Library, Regency and Counsellors of State](https://researchbriefings.files.parliament.uk/documents/CBP-9374/CBP-9374.pdf).
- **S8 — House of Commons Disqualification Act 1957:**
  [official as-enacted PDF](https://www.legislation.gov.uk/ukpga/Eliz2/5-6/20/pdfs/ukpga_19570020_en.pdf);
  [Commons Library, disqualifications for membership](https://researchbriefings.files.parliament.uk/documents/SN03221/SN03221.pdf).
- **S9 — Lords membership and peerage reform:**
  [Life Peerages Act 1958](https://www.legislation.gov.uk/ukpga/Eliz2/6-7/21/enacted);
  [Peerage Act 1963](https://www.legislation.gov.uk/ukpga/1963/48/enacted);
  [UK Parliament, Lords reform](https://www.parliament.uk/about/living-heritage/evolutionofparliament/houseoflords/house-of-lords-reform/overview/).
- **S10 — Emergency Powers Act 1964:** [official as-enacted text](https://www.legislation.gov.uk/ukpga/1964/38/enacted).
- **S11 — Parliamentary Commissioner Act 1967:**
  [official Act](https://www.legislation.gov.uk/ukpga/1967/13/enacted);
  [Parliamentary and Health Service Ombudsman, governing legislation](https://www.ombudsman.org.uk/about-us/who-we-are-and-what-we-do/legislation/legislation-parliamentary-commissioner).
- **S12 — Representation of the People Act 1969:** the official repealed Act is not
  reproduced in the current annual web catalogue; [UK Parliament's franchise chronology](https://www.parliament.uk/about/living-heritage/transformingsociety/electionsvoting/chartists/keydates/)
  records the reduction of the national voting age to 18. See also
  [Hansard's Act index](https://api.parliament.uk/historic-hansard/acts/representation-of-the-people-act-1969).
- **S13 — European Communities Act 1972 and effective entry:**
  [official Act](https://www.legislation.gov.uk/ukpga/1972/68/enacted);
  [Institute for Government, the Act's domestic legal effect and 1 January 1973 commencement](https://www.instituteforgovernment.org.uk/article/explainer/european-communities-act-1972);
  [UK Parliament historical record](https://www.parliament.uk/about/living-heritage/evolutionofparliament/legislativescrutiny/parliament-and-europe/collections/parliament-and-europe/european-act-1972/).
- **S14 — Short Money and national party finance:**
  [Hansard, Financial Assistance to Opposition Parties, 20 March 1975](https://api.parliament.uk/historic-hansard/commons/1975/mar/20/financial-assistance-to-opposition);
  [Commons Constitutional Affairs Committee, Party Funding](https://publications.parliament.uk/pa/cm200607/cmselect/cmconst/163/16305.htm).
- **S15 — Service voting and electoral-register access:**
  [Representation of the People (Armed Forces) Act 1976, official PDF](https://www.legislation.gov.uk/ukpga/1976/29/pdfs/ukpga_19760029_en.pdf);
  [Hansard, 1976 Bill](https://api.parliament.uk/historic-hansard/commons/1976/feb/06/representation-of-the-people-armed);
  [Representation of the People Act 1980, official PDF](https://www.legislation.gov.uk/ukpga/1980/3/pdfs/ukpga_19800003_en.pdf);
  [Hansard, service spouses and register corrections](https://api.parliament.uk/historic-hansard/lords/1979/dec/11/representation-of-the-people-bill).
- **S16 — Departmental select committees:**
  [UK Parliament, 25 June 1979 resolution and implementation](https://www.parliament.uk/business/news/news-by-year/2009/06/30-years-of-departmental-select-committees/);
  [Hansard, Select Committees, 25 June 1979](https://api.parliament.uk/historic-hansard/commons/1979/jun/25/select-committees).
- **S17 — Representation of the People Act 1981:**
  [official Act](https://www.legislation.gov.uk/ukpga/1981/34/enacted), especially
  sections 1–3 on Commons candidacy, vacancy, and election timetables.
- **S18 — National Audit Act 1983:**
  [official Act](https://www.legislation.gov.uk/ukpga/1983/44/contents/enacted);
  [Commons Library, the National Audit Office and parliamentary financial scrutiny](https://commonslibrary.parliament.uk/research-briefings/sn04910/).
- **S19 — Overseas and absent voting:**
  [Representation of the People Act 1985](https://www.legislation.gov.uk/ukpga/1985/50/enacted);
  [Representation of the People Act 1989](https://www.legislation.gov.uk/ukpga/1989/28/enacted);
  [Representation of the People Act 1990](https://www.legislation.gov.uk/ukpga/1990/32/1991-08-07?view=plain);
  [Commons Library, overseas voters](https://researchbriefings.files.parliament.uk/documents/SN05923/SN05923.pdf).
- **S20 — Boundary Commissions Act 1992:**
  [official Act](https://www.legislation.gov.uk/ukpga/1992/55/enacted);
  [Commons Library redistribution history](https://researchbriefings.files.parliament.uk/documents/SN05628/SN05628.pdf).
- **S21 — European Communities (Amendment) Act 1993:**
  [official Act](https://www.legislation.gov.uk/ukpga/1993/32/enacted), especially
  sections 2, 3, and 5 requiring Acts, reports, and parliamentary approval.
- **S22 — 1994 parliamentary checking institutions:**
  [Parliamentary Commissioner Act 1994](https://www.legislation.gov.uk/ukpga/1994/14/enacted);
  [Intelligence Services Act 1994](https://www.legislation.gov.uk/ukpga/1994/13/enacted);
  [Commons Home Affairs Committee, ISC first meeting on 15 December 1994](https://publications.parliament.uk/pa/cm199899/cmselect/cmhaff/291/29105.htm);
  [official ISC history and powers](https://isc.independent.gov.uk/).
- **S23 — 1995 Commons standards machinery:**
  [Commons resolutions, including 6 November 1995](https://publications.parliament.uk/pa/cm201719/cmcode/1882/188208.htm);
  [Commons Standards Committee, history and operation of the standards system](https://publications.parliament.uk/pa/cm5804/cmselect/cmstandards/247/report.html).
- **S24 — Cranborne Money:**
  [Hansard, Financial Assistance to Opposition Parties, 27 November 1996](https://api.parliament.uk/historic-hansard/lords/1996/nov/27/financial-assistance-to-opposition);
  [House of Lords Library, Opposition Parties: Financial Assistance](https://lordslibrary.parliament.uk/research-briefings/lln-2016-0026/).
- **S25 — 1998 national political rules:**
  [Human Rights Act 1998](https://www.legislation.gov.uk/ukpga/1998/42/enacted),
  especially sections 3, 4, 6, and 10; [Registration of Political Parties Act 1998](https://www.legislation.gov.uk/ukpga/1998/48/enacted);
  [Scotland Act 1998, section 86](https://www.legislation.gov.uk/ukpga/1998/46/section/86/enacted).
- **S26 — House of Lords Act 1999:**
  [official Act](https://www.legislation.gov.uk/ukpga/1999/34/enacted);
  [UK Parliament, removal of hereditary peers](https://www.parliament.uk/about/living-heritage/evolutionofparliament/houseoflords/house-of-lords-reform/overview/hereditarypeersremoved/).
- **S27 — 2000 electoral and party legislation:**
  [Political Parties, Elections and Referendums Act 2000](https://www.legislation.gov.uk/ukpga/2000/41/enacted);
  [PPERA explanatory notes](https://www.legislation.gov.uk/ukpga/2000/41/notes);
  [Representation of the People Act 2000](https://www.legislation.gov.uk/ukpga/2000/2/enacted);
  [RPA 2000 explanatory notes](https://www.legislation.gov.uk/ukpga/2000/2/notes).
- **S28 — Electoral Commission and policy-development grants in operation:**
  [PPERA section 12](https://www.legislation.gov.uk/ukpga/2000/41/section/12/enacted);
  [Elections (Policy Development Grants Scheme) Order 2002](https://www.legislation.gov.uk/uksi/2002/224/made);
  [Speaker's Committee, HC 140, including the C&AG's 2001–02 operational review](https://publications.parliament.uk/pa/cm200304/cmselect/cmspeak/140/140.pdf);
  [Electoral Commission, party-finance regulatory review](https://www.electoralcommission.org.uk/sites/default/files/pdf_file/PEF-Regulatory-Review-2013.pdf).
- **S29 — House of Commons (Removal of Clergy Disqualification) Act 2001:**
  [official Act](https://www.legislation.gov.uk/ukpga/2001/13/enacted).
- **S30 — 2002 candidacy and parliamentary controls:**
  [Sex Discrimination (Election Candidates) Act 2002](https://www.legislation.gov.uk/ukpga/2002/2/enacted);
  [European Communities (Amendment) Act 2002](https://www.legislation.gov.uk/ukpga/2002/3/enacted);
  [European Parliamentary Elections Act 2002, section 12](https://www.legislation.gov.uk/ukpga/2002/24/section/12/enacted).
- **S31 — Civil Contingencies Act 2004:**
  [official Act](https://www.legislation.gov.uk/ukpga/2004/36/contents/enacted),
  including emergency regulations, their duration, and parliamentary controls.
- **S32 — Constitutional Reform Act 2005 and implementation:**
  [official explanatory notes](https://www.legislation.gov.uk/ukpga/2005/4/notes/division/2);
  [Judicial Appointments Commission, established 3 April 2006](https://www.judiciary.uk/judicial-appointments-commission/).
- **S33 — Electoral Administration Act 2006:**
  [official explanatory notes](https://www.legislation.gov.uk/ukpga/2006/22/notes),
  including national registration, candidacy age, election offences, and party-loan
  transparency. The devolution-only Government of Wales Act 2006 is not an anchor.
- **S34 — European Union (Amendment) Act 2008:**
  [official Act](https://www.legislation.gov.uk/ukpga/2008/7/enacted), especially
  sections 5 and 6 on Acts of Parliament and parliamentary approval.
- **S35 — 2009 party regulation and parliamentary standards:**
  [Political Parties and Elections Act 2009 explanatory notes](https://www.legislation.gov.uk/ukpga/2009/12/notes);
  [Parliamentary Standards Act 2009](https://www.legislation.gov.uk/ukpga/2009/13/enacted).
- **S36 — Constitutional Reform and Governance Act 2010:**
  [Part 2 statutory treaty controls](https://www.legislation.gov.uk/ukpga/2010/25/part/2/enacted);
  [official explanatory notes](https://www.legislation.gov.uk/ukpga/2010/25/notes/division/4);
  [Hansard, 11 November 2010 commencement and legal effect of resolutions](https://hansard.parliament.uk/Commons/2010-11-11/debates/10111150000010/ConstitutionalReformAndGovernanceAct2010(RatificationOfTreaties));
  [Parliament's operating CRAG treaty register](https://api.parliament.uk/view/treaty);
  [Hansard, Backbench Business Committee standing order, 15 June 2010](https://hansard.parliament.uk/Commons/2010-06-15/debates/10061550000001/BackbenchBusinessCommittee);
  [Commons Procedure Committee, review of the 2010 backbench standing order](https://publications.parliament.uk/pa/cm201213/cmselect/cmproced/168/16805.htm).
- **S37 — 2011 national institutional legislation:**
  [Fixed-term Parliaments Act 2011 explanatory notes](https://www.legislation.gov.uk/ukpga/2011/14/notes);
  [European Union Act 2011](https://www.legislation.gov.uk/ukpga/2011/12/enacted);
  [Parliamentary Voting System and Constituencies Act 2011](https://www.legislation.gov.uk/ukpga/2011/1/enacted);
  [Budget Responsibility and National Audit Act 2011](https://www.legislation.gov.uk/ukpga/2011/4/contents/enacted).
- **S38 — 2013 national rules:**
  [Electoral Registration and Administration Act 2013 notes](https://www.legislation.gov.uk/ukpga/2013/6/notes);
  [Succession to the Crown Act 2013](https://www.legislation.gov.uk/ukpga/2013/20/enacted);
  [Justice and Security Act 2013, Part 1](https://www.legislation.gov.uk/ukpga/2013/18/part/1/enacted).
- **S39 — 2014–16 tenure, recall, and Commons legislative procedure:**
  [House of Lords Reform Act 2014](https://www.legislation.gov.uk/ukpga/2014/24/enacted);
  [House of Lords (Expulsion and Suspension) Act 2015](https://www.legislation.gov.uk/ukpga/2015/14/enacted);
  [Recall of MPs Act 2015 notes](https://www.legislation.gov.uk/ukpga/2015/25/notes);
  [Recall Petition Regulations 2016](https://www.legislation.gov.uk/uksi/2016/295/made);
  [Electoral Commission, Recall Act commencement on 4 March 2016](https://www.electoralcommission.org.uk/sites/default/files/2023-09/Recall%20Act%20-%20initial%20factsheet%20-%20amended%20Sept%2023.pdf);
  [UK Parliament, EVEL procedure from 22 October 2015](https://www.parliament.uk/about/how/laws/bills/public/english-votes-for-english-laws/);
  [Speaker's statement and standing-order vote](https://www.parliament.uk/business/news/news-by-year/2015/october/english-votes-for-english-laws-motion-to-approve-standing-orders/);
  [first Legislative Grand Committee, 12 January 2016](https://www.parliament.uk/business/news/news-by-year/2016/january/housing-and-planning-bill-commons-remaining-stages/).
- **S40 — Investigatory Powers Act 2016:**
  [official Act and oversight contents](https://www.legislation.gov.uk/ukpga/2016/25/contents/enacted);
  [section 227, Judicial Commissioners](https://www.legislation.gov.uk/ukpga/2016/25/section/227/enacted);
  [IPCO, operation of the judicial double lock](https://www.ipco.org.uk/what-we-do/the-double-lock/).
- **S41 — European Union (Withdrawal) Act 2018:**
  [official Act](https://www.legislation.gov.uk/ukpga/2018/16/contents/enacted),
  sections 1–9, 13, 22, and Schedule 7 on repeal, retained law, delegated powers,
  parliamentary approval, and scrutiny.
- **S42 — Conventions and official restatements:**
  [Commons Library, Constitutional conventions](https://researchbriefings.files.parliament.uk/documents/CBP-9881/CBP-9881.pdf);
  [House of Lords Constitution Committee, Salisbury-Addison evidence](https://publications.parliament.uk/pa/ld201719/ldselect/ldconst/28/2804.htm);
  [House of Lords Library, evolution of the Salisbury convention](https://lordslibrary.parliament.uk/the-evolution-of-the-salisbury-convention/);
  [Hansard, 16 August 1945](https://api.parliament.uk/historic-hansard/lords/1945/aug/16/address-in-reply-to-his-majestys-most);
  [Cabinet Manual, 2011](https://www.gov.uk/government/publications/cabinet-manual).
- **S43 — One-off referendum legislation screened but not used as a general rule:**
  [Referendum Act 1975](https://www.legislation.gov.uk/ukpga/1975/33/enacted);
  [European Union Referendum Act 2015](https://www.legislation.gov.uk/ukpga/2015/36/enacted).

## 1. Revised national-scope rule applied to the UK

A formal event requires a new general rule directly governing national political
access or authority. Constitutional statutes and authoritative parliamentary rules
can qualify in an uncodified order. National voting/candidacy, party registration
and finance, selection/composition/tenure of the Commons, Lords, ministers or
monarch, emergency/decree powers, and national judicial, audit, intelligence, or
legislative checks are included.

Devolution, local offices, territorial boundaries, rights, nationality, economic or
social policy, ordinary criminal/civil procedure, labour relations, routine court
organization, departmental administration, and regulatory policy do not qualify by
themselves. A mixed act can qualify through a national component. Consolidation,
renaming, amount-only changes, one-off validations, and transitional implementation
without a new general rule do not qualify.

This produces two important UK distinctions. First, Scotland Act 1998 section 86
qualifies because it changes Westminster redistribution rules; the creation of the
Scottish Parliament does not. Second, European treaty lists, accessions, and finance
acts are not automatically national political events. The 1972 domestic legal order,
and later provisions that themselves create parliamentary approval or legal-control
rules, qualify on their own text.

## 2. Accepted formal-event ledger

For CCP years, S1+S2 supply the candidate and the cited instrument supplies content.
For non-CCP additions, S1+S2 record the non-event and the official legal or
parliamentary source supplies the new rule. Multiple instruments collapse into one
annual event.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-GBR-01 | 1947 | Amendment 4031 | Commons Redistribution of Seats Act: general Boundary Commission review, quota, and constituency-report rules governing national legislative selection | S1, S2, S5 |
| RC-GBR-02 | 1948 | Amendment 4032 | RPA 1948: single-member territorial constituencies; abolition of university seats, remaining plural voting, and double-member seats; national franchise and registration | S1, S2, S4, S5 |
| RC-GBR-03 | 1949 | Amendment 3850 | Parliament Act reduced the Lords' delaying power and changed enactment without Lords consent; the consolidating RPA and redistribution acts need no separate code | S1, S2, S6 |
| RC-GBR-04 | 1953 | Amendment 4041 | Regency Act changed the rules identifying a regent and Counsellors of State and the conditional exercise of royal functions | S1, S2, S7 |
| RC-GBR-05 | 1957 | **Non-event** | House of Commons Disqualification Act recast general national candidacy/membership eligibility for office-holders and related categories | S1, S2, S8 |
| RC-GBR-06 | 1958 | Amendment 4036 | Life Peerages Act created life membership of the Lords, including women's eligibility; national legislature composition and tenure | S1, S2, S9 |
| RC-GBR-07 | 1963 | Amendment 4044 | Peerage Act regulated disclaimer, hereditary peeresses, Scottish peers, and resulting eligibility for the Commons and Lords | S1, S2, S9 |
| RC-GBR-08 | 1964 | **Non-event** | Emergency Powers Act broadened the 1920 proclamation trigger from specified human action to qualifying events and made armed-forces emergency-work regulations permanent | S1, S2, S10 |
| RC-GBR-09 | 1967 | Amendment 4045 | Parliamentary Commissioner Act created a national officer with investigative and reporting authority over central-government administration | S1, S2, S11 |
| RC-GBR-10 | 1969 | Amendment 3851 | RPA 1969 reduced the national parliamentary voting age from 21 to 18 and changed service-registration rules | S1, S2, S4, S12 |
| RC-GBR-11 | 1972 | Amendment 3852 | European Communities Act supplied domestic legal effect, delegated implementation, and a new relationship between national legislation/courts and Community law | S1, S2, S13 |
| RC-GBR-12 | 1975 | Amendment 4049; statutes excluded | **Commons resolution created Short Money:** recurring formula-based public finance for qualifying opposition parties' parliamentary business, with quarterly claims and certification | S1, S2, S14 |
| RC-GBR-13 | 1976 | Amendment 4050 | RPA (Armed Forces) made durable service-declaration and registration rules and extended service qualification to forces spouses resident in the UK | S1, S2, S15 |
| RC-GBR-14 | 1979 | Amendment 4053; statutes excluded | **Commons resolution/standing orders created the departmental select-committee system**, institutionalizing scrutiny of departmental expenditure, administration, and policy | S1, S2, S16 |
| RC-GBR-15 | 1980 | Amendment 4054 | RPA restored a civilian/service registration choice to UK-resident forces spouses and created general powers and appeals for correcting national electoral registers | S1, S2, S15 |
| RC-GBR-16 | 1981 | Amendment 3853 | RPA disqualified persons detained under sentences over one year from Commons nomination/membership, vacated seats, and changed national election timetables | S1, S2, S17 |
| RC-GBR-17 | 1983 | Amendment 3854 | National Audit Act replaced the audit framework, made the C&AG a Commons officer, and created the National Audit Office/Public Accounts Commission; RPA consolidation adds no separate rule | S1, S2, S18 |
| RC-GBR-18 | 1985 | Amendment 4057 | RPA extended the parliamentary franchise to British citizens overseas and altered national candidacy deposits and absent/service voting | S1, S2, S19 |
| RC-GBR-19 | 1989 | Amendment 4061 | RPA changed the duration and registration rules of the overseas parliamentary franchise and service voting | S1, S2, S19 |
| RC-GBR-20 | 1990 | Amendment 4062 | RPA created an additional general ground for an indefinite parliamentary absent vote after leaving the qualifying address | S1, S2, S19 |
| RC-GBR-21 | 1992 | **Non-event** | Boundary Commissions Act changed general membership/remuneration, mandatory national review intervals, and the boundaries used in Commons constituency reports | S1, S2, S20 |
| RC-GBR-22 | 1993 | Amendment 4064 | Maastricht implementing Act required an Act before stage-three EMU notification and parliamentary approval/reporting for specified executive submissions; RPA service-category change is not needed | S1, S2, S21 |
| RC-GBR-23 | 1994 | Amendment 4065 | Parliamentary Commissioner jurisdiction extended to tribunal administrative staff; Intelligence Services Act created the parliamentary ISC and commissioners' oversight machinery | S1, S2, S22 |
| RC-GBR-24 | 1995 | Amendment 4066; statutes excluded | **Commons resolutions created the Parliamentary Commissioner for Standards and the new standards/committee machinery**, with continuing investigation and reporting functions | S1, S2, S23 |
| RC-GBR-25 | 1996 | Amendment 4067; statutes excluded | **Lords resolution created Cranborne Money:** annual indexed public payments to opposition parties for parliamentary business, with claims, certification, and audit | S1, S2, S24 |
| RC-GBR-26 | 1998 | Amendment 3858 | HRA created national rights-interpretation, declaration, public-authority, and remedial-order mechanisms; party registration changed ballot/broadcast competition; Scotland Act s.86 changed Westminster redistribution | S1, S2, S25 |
| RC-GBR-27 | 1999 | Amendment 4037 | House of Lords Act removed the general hereditary-peer entitlement to sit and vote and defined exceptions and resulting Commons franchise/candidacy | S1, S2, S26 |
| RC-GBR-28 | 2000 | Amendment 3860 | PPERA created the Electoral Commission, comprehensive party registration/accounts/donations/campaign rules, and standing referendum controls; RPA changed rolling registration and absent voting | S1, S2, S27 |
| RC-GBR-29 | 2001 | Amendment 4069 | Removal of Clergy Disqualification Act opened Commons candidacy to ordained persons/ministers while retaining the Lords Spiritual exception | S1, S2, S29 |
| RC-GBR-30 | 2002 | Amendment 4070 | Election Candidates Act directly regulated parties' parliamentary candidate selection; Nice Act and European Parliamentary Elections Act imposed parliamentary approval on specified executive/treaty action | S1, S2, S28, S30 |
| RC-GBR-31 | 2004 | Amendment 4072 | Civil Contingencies Act replaced the national emergency-regulation framework and defined emergency powers, duration, and parliamentary safeguards | S1, S2, S31 |
| RC-GBR-32 | 2005 | Amendment 3861 | Constitutional Reform Act changed the Lord Chancellor's role, judicial appointments/independence, Lords judicial functions, and provided for a separate Supreme Court | S1, S2, S32 |
| RC-GBR-33 | 2006 | Amendment 3862 | Electoral Administration Act changed national registration, candidacy age/eligibility, electoral offences, and party-loan reporting; Wales devolution is excluded | S1, S2, S33 |
| RC-GBR-34 | 2008 | Amendment 4074 | Lisbon Act sections 5–6 required an Act for founding-treaty amendments and prior parliamentary approval for specified ministerial decisions | S1, S2, S34 |
| RC-GBR-35 | 2009 | Amendment 4075 | Political Parties and Elections Act changed national party/candidate finance and Electoral Commission powers; Parliamentary Standards Act created IPSA and an investigative commissioner | S1, S2, S35 |
| RC-GBR-36 | 2010 | Amendment 3865 | CRAG placed civil-service and treaty-ratification authority on a statutory basis and gave Commons resolutions legal blocking effect; Wright standing-order reforms changed backbench agenda and committee selection | S1, S2, S36, S37 |
| RC-GBR-37 | 2011 | Amendment 3866 | FTPA removed prerogative dissolution and fixed national parliamentary tenure/election triggers; EU Act created referendum/parliamentary locks; PVSC Act changed Commons selection/constituency rules | S1, S2, S37 |
| RC-GBR-38 | 2013 | Amendment 4077 | Individual electoral registration and national election rules changed; succession no longer depends on gender and royal-marriage disqualification changed; ISC oversight was recast | S1, S2, S38 |
| RC-GBR-39 | 2014 | **Non-event** | House of Lords Reform Act created resignation, non-attendance removal, serious-offence expulsion, and resulting tenure/eligibility rules | S1, S2, S39 |
| RC-GBR-40 | 2015 | **Non-event** | Recall Act created constituency-petition removal of MPs; Lords Expulsion Act created a new tenure sanction; EVEL standing orders created territorial legislative consent stages in the Commons | S1, S2, S39, S43 |
| RC-GBR-41 | 2016 | **Non-event** | Investigatory Powers Act created Judicial Commissioners and required judicial approval of ministerial warrants/notices, alongside new executive powers and oversight | S1, S2, S40 |
| RC-GBR-42 | 2018 | **Non-event** | EU (Withdrawal) Act repealed the ECA, retained/reclassified domestic law, created broad delegated correction/implementation powers, and imposed parliamentary approval/scrutiny | S1, S2, S41 |

All other years have `regime_change = 0`. Formal dating follows Royal Assent,
promulgation, or the parliamentary resolution. Later commencement is used only for
StructuralChange and does not move these formal years.

## 3. Complete CCP-event disposition

| CCP year, event ID | Disposition and legal reason |
|---|---|
| 1947, 4031 | **Accepted — RC-GBR-01:** general national constituency-review and selection rules |
| 1948, 4032 | **Accepted — RC-GBR-02:** national franchise and territorial representation |
| 1949, 3850 | **Accepted — RC-GBR-03:** Parliament Act inter-cameral authority |
| 1950, 4033 | **Excluded:** no new general national rule; statute-law revision, audit consolidation, and implementation/ordinary court provisions do not qualify. The 1950 election supplies only PS-GBR-01's effective date |
| 1953, 4041 | **Accepted — RC-GBR-04:** Regency Act succession/incapacity arrangements; Royal Titles Act alone would not qualify |
| 1955, 4042 | **Excluded:** annual military discipline, local-election validations, Northern Ireland/subnational provisions, and external-treaty implementation; no new national political rule |
| 1958, 4036 | **Accepted — RC-GBR-06:** life peerages and Lords composition |
| 1962, 4043 | **Excluded:** Commonwealth immigration, independence/territorial provisions, Northern Ireland, and ordinary justice; no direct UK national political-access/authority rule |
| 1963, 4044 | **Accepted — RC-GBR-07:** peerage disclaimer and national legislative eligibility/composition |
| 1967, 4045 | **Accepted — RC-GBR-09:** national parliamentary ombudsman/checking authority |
| 1968, 4046 | **Excluded:** race relations, immigration, criminal/civil procedure, and local/routine judicial organization |
| 1969, 3851 | **Accepted — RC-GBR-10:** national voting age and service voting |
| 1971, 4047 | **Excluded:** immigration, labour relations, criminal law, and routine court/tribunal organization |
| 1972, 3852 | **Accepted — RC-GBR-11:** ECA domestic legal and institutional authority |
| 1973, 4048 | **Excluded:** Northern Ireland constitution/devolution and regional emergency/criminal provisions; no general UK national rule |
| 1975, 4049 | **CCP statutes excluded; separate Commons resolution accepted — RC-GBR-12.** The Referendum Act was a one-off EC vote; the Disqualification Act re-enacted the 1957 rules unchanged in substance. Short Money supplies the qualifying general rule |
| 1976, 4050 | **Accepted — RC-GBR-13:** durable national service-voting access/registration |
| 1977, 4051 | **Excluded:** RPA increased local-election expense limits; remaining candidates were ordinary civil/criminal/administrative law |
| 1978, 4052 | **Excluded:** candidate-expense amounts, devolution-only Scotland/Wales Acts, parliamentary pensions, and European Assembly arrangements; no qualifying Westminster rule |
| 1979, 4053 | **CCP statutes excluded; separate Commons resolution accepted — RC-GBR-14.** One-off combined polls, Greek accession, pay/pensions, and redistribution implementation do not qualify; departmental select committees do |
| 1980, 4054 | **Accepted — RC-GBR-15:** substantive national registration/access and correction rights |
| 1981, 3853 | **Accepted — RC-GBR-16:** national Commons candidacy/membership disqualification |
| 1982, 4055 | **Excluded:** Northern Ireland devolution, Canada/external territory, and ordinary criminal/civil/local legislation |
| 1983, 3854 | **Accepted — RC-GBR-17:** National Audit Act's new national legislative-audit authority; RPA 1983 is a consolidation, not the qualifying basis |
| 1984, 4056 | **Excluded:** police/criminal procedure, local government, pensions, and trade-union internal/labour rules; no general national party-registration or institutional-authority rule |
| 1985, 4057 | **Accepted — RC-GBR-18:** overseas parliamentary franchise and national election/candidacy rules |
| 1986, 4058 | **Excluded:** Parliamentary Constituencies Act consolidated prior rules; Single European Act legislation added treaty definitions, attached-court references, and renaming without a new national selection/check |
| 1987, 4059 | **Excluded:** acting ombudsman appointments, health-complaint timing, pensions, armed-forces civil liability, and ordinary justice; no new general national political check demonstrated |
| 1988, 4060 | **Excluded:** European finance, local government, immigration, Court of Session consolidation, and ordinary civil/criminal law |
| 1989, 4061 | **Accepted — RC-GBR-19:** overseas/service national franchise rules |
| 1990, 4062 | **Accepted — RC-GBR-20:** national absent-voting eligibility |
| 1991, 4063 | **Excluded:** RPA concerned returning-officer charges/administration; other candidates were ordinary criminal, security, or public-administration rules |
| 1993, 4064 | **Accepted — RC-GBR-22:** express Acts/reports/parliamentary-approval requirements in the Maastricht implementing Act |
| 1994, 4065 | **Accepted — RC-GBR-23:** ombudsman jurisdiction and national intelligence oversight |
| 1995, 4066 | **CCP statutes excluded; separate Commons resolutions accepted — RC-GBR-24.** Finance, criminal, merchant-shipping, and other ordinary statutes do not qualify; the new standards investigatory office does |
| 1996, 4067 | **CCP statutes excluded; separate Lords resolution accepted — RC-GBR-25.** Criminal, immigration, security, and Northern Ireland statutes do not supply the code; Cranborne Money does |
| 1997, 4068 | **Excluded:** devolution referendums, ministerial salaries, immigration appeals, and ordinary justice/public administration |
| 1998, 3858 | **Accepted — RC-GBR-26:** HRA, national party registration, and Scotland Act s.86; devolution-only components are not needed |
| 1999, 4037 | **Accepted — RC-GBR-27:** Lords membership/tenure; European elections and ordinary justice/immigration are not needed |
| 2000, 3860 | **Accepted — RC-GBR-28:** PPERA and RPA national party/electoral rules |
| 2001, 4069 | **Accepted — RC-GBR-29:** national clergy candidacy; one-off/local election postponement and ordinary security legislation are not needed |
| 2002, 4070 | **Accepted — RC-GBR-30:** parliamentary candidate selection and statutory approval controls |
| 2003, 4071 | **Excluded:** EU accession/Gibraltar European-election provisions, devolved/local elections and assemblies, and routine court/criminal legislation; the general treaty-approval provision cited here is in the **2002** Act, not this year |
| 2004, 4072 | **Accepted — RC-GBR-31:** national emergency/decree authority and parliamentary controls |
| 2005, 3861 | **Accepted — RC-GBR-32:** national executive–judicial organization and adjudication |
| 2006, 3862 | **Accepted — RC-GBR-33:** national voting/candidacy and party-finance rules |
| 2007, 4073 | **Excluded:** parliamentary joint-department administration, routine tribunals/courts/legal services, and local government; Ministry of Justice machinery is apparatus-relevant only |
| 2008, 4074 | **Accepted — RC-GBR-34:** statutory Acts and parliamentary-approval controls; EU finance alone would not qualify |
| 2009, 4075 | **Accepted — RC-GBR-35:** national party/election regulation and parliamentary standards institutions |
| 2010, 3865 | **Accepted — RC-GBR-36:** CRAG statutory executive–parliament authority and Commons procedural reforms |
| 2011, 3866 | **Accepted — RC-GBR-37:** parliamentary tenure/dissolution, referendum locks, and constituency selection |
| 2012, 4076 | **Excluded:** Scotland/devolution, localism/local referendums, EU fiscal-decision approval, and ordinary justice/rights provisions; no qualifying general national political rule |
| 2013, 4077 | **Accepted — RC-GBR-38:** national electoral registration, Crown succession, and intelligence oversight |

This accounts for all **53 CCP amendment years**. There is no UK new-constitution
row to import. The 22 CCP non-events were separately screened; seven become positive
through RC-GBR-05, 08, 21, 39, 40, 41, and 42.

## 4. Comprehensive non-CCP candidate screen and rejected formal candidates

Accepted non-CCP additions are in the ledger. The following records the remaining
candidate families, including candidates in CCP years where a different instrument
supplies the accepted code.

| Candidate/act or window | Determination |
|---|---|
| RPA 1945; Elections and Jurors Act 1945; Emergency Powers (Defence) Act 1945 | Wartime/temporary service registration, local-franchise arrangements, election timing, and extension of existing emergency authority; no durable new general national rule demonstrated. Local-election validation acts are excluded throughout |
| Salisbury–Addison understanding, 1945 | Cranborne's statement and subsequent practice are constitutionally important, but the original understanding was between two parties and its House-wide scope was contested. It is not coded as a new authoritative general parliamentary rule; later restatements/evolution are not additional events (S42) |
| Lascelles Principles, 1950 | Private articulation of existing reserve-prerogative conditions, not an enacted or authoritatively adopted new dissolution rule; 1950 remains formal zero (S42) |
| Crown Proceedings Act 1947; Ministers of the Crown transfer/salary acts; Members' Fund and parliamentary pension acts | Civil liability, departmental allocation, remuneration, pensions, and administration without a direct national selection or interbranch checking rule |
| RPA 1949; Electoral Registers Acts 1949/1953; Parliamentary Constituencies Act 1986 | Consolidation and technical restatement. The substantive 1949 Parliament Act and other substantive amendments are coded separately |
| Exchequer and Audit Departments Act 1950 | Consolidation/technical adjustment of existing audit arrangements; contrast the new institutional authority in the National Audit Act 1983 |
| House of Commons Redistribution Acts 1949, 1958, 1979 | 1949 consolidation and later implementation/review adjustments do not create additional annual events beyond the substantive 1947, 1992, and 2011 rules; 1958 collapses into the Life Peerages year if relevant |
| Local elections, municipal/devolved institutions, London government, and regional assemblies throughout | Subnational/local authority only. This includes Northern Ireland Acts, Scotland/Wales Acts, and devolved electoral and emergency provisions unless a distinct Westminster rule is identified |
| Scotland Act 1998 except s.86 | Devolution is excluded. Section 86 is the sole necessary national component and directly changes Westminster redistribution; it does not establish structural dimension (b) because quota/seat arithmetic alone is insufficient |
| Commonwealth independence/territory acts, British Nationality Acts, immigration and asylum acts | External territory, nationality, migration, or rights. Any indirect effect on voting through later residence/registration is insufficient without a direct national franchise/candidacy rule |
| Courts, judicature, legal services, tribunals, judicial salaries/pensions, and ordinary criminal/civil justice acts | Routine organization and procedure are excluded. CRA 2005, JSA 2013, and IPA 2016 qualify only through demonstrated national judicial independence/executive-checking provisions |
| RPA 1974, 1977, and 1978 | Candidate/local election expense limits and amount/indexation powers; no new general franchise, selection, party-organization, or institutional checking rule |
| Referendum Act 1975; European Union Referendum Act 2015; Scotland/Wales and other issue-specific referendum acts | A particular vote and its temporary machinery do not create a standing general rule governing access to national political power. PPERA's standing referendum regime and EU Act 2011's general future referendum locks are different |
| Recess Elections Act 1975; RPA 1979; Elections Act 2001; Early Parliamentary General Election Act 2019 | Specific vacancies, combined polls, postponement, or one early election: transitional/technical implementation, not a new general rule |
| House of Commons Disqualification Act 1975 | Re-enacted the 1957 Act unchanged in substance; 1957 and 1981 are the substantive events |
| Register of Members' Interests resolution, 22 May 1974 | New disclosure/transparency duty recorded, but no separate new investigatory or decision authority. The 1995 Commissioner/standards system and 2009 IPSA are substantively different |
| Trade Union Act 1984 and trade-union political-fund rules | Union internal governance/labour law and private levy arrangements; no general national party registration, public-finance, or institutional authority rule |
| Party election-cost reimbursement, candidate free postage/rooms/broadcasts, one-off PPERA start-up assistance | Candidate-specific or election-specific assistance and one-off implementation grants do not meet the durable permanent-organization integration test and add no separate formal event |
| Short Money/Cranborne Money later formula and amount revisions | Persistence/indexation of an already created scheme. Only initial general schemes in 1975 and 1996 are formal events; the 2002 policy-development scheme is substantively distinct |
| European Communities/European Union accession, finance, and approval acts (1979, 1985, 1994, 2001, 2003, 2006, 2008 finance, 2012–2015, 2017) | Membership changes for other states, finance, external policy, or particular treaty approval without a new national selection/checking rule. Specific parliamentary controls in 1993, 2002, 2008, and 2011 qualify on their text |
| European Assembly/Parliament election acts and seat/pay/pension changes | Transnational representation and administration, not Westminster national political power. No structural dimension is inferred from seat totals or party-list arithmetic |
| Parliamentary Commissioner (Consular Complaints) Act 1981; Parliamentary and Health Service Commissioners Act 1987 | Incremental administrative jurisdiction/acting appointments and health-service complaint procedure; no demonstrated new general national political checking authority. The initial 1967 office and the specified 1994 extension are separately recorded |
| Committee on Standards in Public Life, 1994; Ministerial Code from 1997; Cabinet Manual 2011 | Advisory machinery or official descriptive restatement of existing conventions. They are sources for the baseline, not standalone new national political rules |
| Claimed parliamentary military-action convention, 2003 onward | Inconsistent practice and contested status do not establish a settled new authoritative general rule within the window (S42) |
| Government Resources and Accounts Act 2000; Budget Responsibility and National Audit Act 2011 | Financial-reporting and audit candidates screened. They collapse into already positive years; no extra annual event or second structural dimension is inferred from fiscal machinery alone |
| Ministry of Justice/Secretary of State for Justice Order 2007 | State-apparatus reorganization, not a national political-access or checking rule; no RegimeChange event |
| European Union (Notification of Withdrawal) Act 2017; EU withdrawal acts of 2019 | Specific external notification/withdrawal duties and deadlines. The 2018 Act qualifies through its own general domestic legal, delegated-power, and parliamentary-control rules; the 2019 acts add no general rule |
| Elections, confidence votes, parliamentary resistance, successions, and alternation throughout | Operation of existing institutions. They corroborate effectiveness where specified but are not independent formal events or structural dimensions |

## 5. Accepted StructuralChange episodes

The threshold requires two **distinct effective dimensions** with
`effective_end_year - effective_start_year <= 2`. Formal promulgation alone is
insufficient. A dimension already used at an episode's threshold is not recycled as
a persistent dimension to manufacture a later rolling episode.

### PS-GBR-01 — interval [1948,1950], principal panel year 1950

**Confidence: medium-high.** Direction is mixed: more equal territorial Commons
representation and greater Commons legislative concentration.

- **Dimension (b), independence of representation — legal anchor:** RPA 1948
  abolished non-territorial university constituencies, remaining plural voting, and
  remaining double-member seats, leaving territorial single-member representation
  (S5). This is elimination of a distinct non-territorial representative channel,
  not a seat-count calculation.
- **Effective date and operative evidence:** the new constituencies and franchise
  were actually used in the **1950 general election** (S4, S5). The election supplies
  implementation, not a separate event.
- **Dimension (a), separation/concentration — legal anchor:** the Parliament Act
  1949 reduced the Lords' delaying period and shortened the route to enactment
  without Lords consent (S6).
- **Effective date and operative evidence:** the Act itself was enacted under the
  1911 Parliament Act procedure without Lords consent on **16 December 1949**, and
  the reduced legal capacity of the Lords took effect then (S6). This is effective
  concentration in the Commons, not an assertion of improved separation.

The effective pair is 1949 (a) and 1950 (b): `1950 - 1949 = 1`. The formal/effective
process remains [1948,1950], and **1950** is the threshold year. This reconciles to
the existing calibration without using 1950 as a new formal statute year.

### PS-GBR-02 — interval [1972,1975], principal panel year 1975

**Confidence: medium-high.** Direction is mixed: transfer/concentration of legal
authority in the Community order plus durable multiparty/opposition integration into
public finance.

- **Dimension (a), separation/concentration — legal anchor:** ECA 1972 sections 2–4
  gave directly effective Community rights domestic force and supplied delegated
  implementation, changing the effective allocation of national legal authority
  (S13).
- **Effective date and operative evidence:** the Act and membership became operative
  on **1 January 1973**; post-1973 national legislation operated subject to this new
  legal order (S13). Later judgments are corroboration, not the effective date.
- **Dimension (c), party–state relationship — legal anchor:** the Commons resolution
  of **20 March 1975** created Short Money, payable to qualifying opposition parties
  for continuing parliamentary business under a seat/vote formula, with quarterly
  claims and certification (S14).
- **Effective date and operative evidence:** the resolution expressly applied from
  **1 January 1975** and established recurring claims, not one candidate's election
  reimbursement. The official party-funding record documents its continuing annual
  operation (S14).
- **Durable-integration finding:** payments went to continuing party organizations
  for research, front-bench, leader, and Whips' Office parliamentary work. This is
  rule-based support for permanent ordinary party activity. Its direction is mixed:
  opposition capacity was strengthened while parties became durably integrated into
  state finance. That strengthening is not relabelled as a second dimension (a).

The effective pair is 1973 (a) and 1975 (c): `1975 - 1973 = 2`; **1975** is the
principal year. The one-off 1975 referendum is not used for dimension (d).

### PS-GBR-03 — interval [1994,1996], principal panel year 1996

**Confidence: medium-high.** Effective parliamentary checking was extended while
Lords opposition parties acquired their own durable public-finance relationship.

- **Dimension (a), separation/checking — legal anchors:** the Intelligence Services
  Act 1994 created the ISC to examine intelligence policy, administration, and
  expenditure; the Parliamentary Commissioner Act 1994 extended ombudsman
  jurisdiction. The 1995 Commons standards resolutions then created a standing
  investigatory Commissioner for Standards (S22, S23).
- **Effective dates and operative evidence:** the ISC first met on **15 December
  1994** and began exercising its statutory oversight (S22). The first standards
  commissioner was appointed in **November 1995** and the investigatory machinery
  began operating (S23). These are repeated dimension-(a) evidence, not separate
  dimensions (a) and (d).
- **Dimension (c), party–state relationship — legal anchor:** the Lords resolution
  of **27 November 1996** created Cranborne Money for the two largest opposition
  parties' parliamentary business, with annual indexation, claims, certification,
  and independent audit (S24).
- **Effective date and operative evidence:** the scheme was backdated to **1 October
  1996**, provided an initial six-month allocation, and continuing annual payments
  thereafter; the official record documents its operation (S14, S24).
- **Durable-integration finding:** payments were to parties, not individual peers,
  for continuing research/front-bench parliamentary work. The scheme satisfies the
  permanent-organization test. Direction is mixed: more effective opposition and
  durable state integration coexist.

Using 1994 (a) and 1996 (c), `1996 - 1994 = 2`; **1996** is the principal year. The
1995 standards implementation offers an alternative (a) date within the same
interval and does not move the threshold.

### PS-GBR-04 — interval [2000,2002], principal panel year 2002

**Confidence: high.** Two substantively distinct parts of PPERA became effective at
different times: independent electoral governance and continuing party finance.

- **Dimension (a), effective separation/checking — legal anchors:** PPERA Part I and
  Schedule 1 created an Electoral Commission that was not a Crown servant/agent,
  with Commons-address appointment/removal, Speaker's Committee oversight, and
  independent regulatory functions. Part II transferred party registration from
  Companies House (S27, S28).
- **Effective date and operative evidence:** the Commission took over the register
  on **16 February 2001**. The C&AG documented actual party/third-party registration,
  donation-return processing, and finance regulation in 2001–02 (S28). This was
  operative transfer of electoral governance from executive/ordinary departmental
  machinery, not merely formal autonomy.
- **Dimension (c), party–state relationship — legal anchors:** PPERA section 12 and
  the Elections (Policy Development Grants Scheme) Order 2002 created mandatory,
  formula-based annual grants by the Commission to represented registered parties
  for manifesto-policy development (S28).
- **Effective date and operative evidence:** the Order came into force on **5 March
  2002**, applied to the year ending 31 March 2002 and subsequent years, and made
  £2 million available annually. The C&AG recorded **£2.0 million of policy-development
  and start-up grants paid in 2001–02**, and later official reviews document recurring
  annual policy-development allocations (S28). One-off start-up assistance is not
  relied upon for the dimension.
- **Durable-integration finding:** beneficiaries were continuing parties and the
  funded activity was ongoing policy development, not a candidate's reimbursement or
  a single campaign. The exclusion of internal administration and campaigning limits
  but does not erase that continuing organizational relationship. Direction is mixed:
  transparency/regulation increased while eligible parliamentary parties became
  durably state-financed; the two-MP eligibility rule is recorded rather than treated
  as independent representation.

The effective pair is 2001 (a) and 2002 (c): `2002 - 2001 = 1`; **2002** is the
principal year. HRA effectiveness in 2000 is additional (a) context, not needed.

### PS-GBR-05 — interval [2010,2011], principal panel year 2011

**Confidence: medium-high.** A new statutory Commons check on executive treaty power
was followed by a new parliamentary-tenure/dissolution capacity.

- **Dimension (a), separation/checking — legal anchor:** CRAG 2010 sections 20–25
  require treaties to be laid for 21 sitting days and give Commons resolutions legal
  effect preventing ratification, repeatedly if necessary (S36). This goes beyond the
  pre-existing Ponsonby convention's political laying practice.
- **Effective date and operative evidence:** Part 2 came into force on **11 November
  2010**; the commencement statement explains the new legal effect, and Parliament's
  treaty register documents treaties actually processed under CRAG (S36). No adverse
  resolution is required to prove that the instituted legal capacity was available
  and operating.
- **Dimension (d), control of rulers — legal anchor:** FTPA 2011 abolished prerogative
  dissolution, fixed five-year polling intervals, and supplied automatic dissolution
  plus two-thirds early-election and confidence/fourteen-day triggers (S37).
- **Effective date and operative evidence:** the Act came into force on Royal Assent,
  **15 September 2011**, immediately removing the prime ministerially initiated
  prerogative route and replacing it with the statutory parliamentary mechanism
  (S37). The 2015 scheduled election and 2017 early-election use are corroboration
  only and do not set the date.

The effective pair is 2010 (a) and 2011 (d): `2011 - 2010 = 1`; **2011** is the
principal year. The EU Act and PVSC Act add national formal rules but are not needed
to double-count another dimension.

### PS-GBR-06 — interval [2015,2016], principal panel year 2016

**Confidence: medium-high.** A new territorial veto within the national Commons
legislative process and a new constituency capacity to remove an MP are distinct
changes. Devolution itself is not used.

- **Dimension (a), separation/concentration/checking — legal anchor:** Commons
  standing orders adopted on **22 October 2015** created English, England-and-Wales,
  and England-Wales-Northern Ireland Legislative Grand Committees and consent stages
  for certified provisions (S39). This directly changed the national legislature's
  decision rules and gave a territorial subset a new veto/check.
- **Effective date and operative evidence:** the standing orders operated from
  adoption and were actually used for the Housing and Planning Bill's Legislative
  Grand Committee on **12 January 2016** (S39). This is a national parliamentary-rule
  change, not a devolved/local act.
- **Dimension (d), control of rulers — legal anchors:** Recall of MPs Act 2015
  sections 1–18 created three petition triggers, a six-week constituency signing
  process, a 10% threshold, seat vacancy, and a by-election. The 2016 Recall Petition
  Regulations supplied the nationwide operating procedure (S39).
- **Effective date and operative evidence:** the Act came into force on **4 March
  2016**, with the Regulations made on 3 March and effective the next day. Petition
  officers, signing, absent signing, finance, adjudication, and vacancy procedures
  were thereby instituted (S39). The first petition in 2018 and first successful
  removal in 2019 are corroboration only.

Using standing-order adoption, the pair is 2015 (a) and 2016 (d):
`2016 - 2015 = 1`. Using the first actual EVEL committee in January 2016 makes both
dimensions effective in 2016. Either dating yields **2016** as principal year. The
Investigatory Powers Act's later judicial checking is additional (a), not needed.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1947 | Wartime service voting; Salisbury–Addison restraint; 1947 redistribution | Temporary/contested or checking evidence at most. Constituency/seat arithmetic alone is not (b); no effective second dimension |
| 1948–1950 extension | RPA, Parliament Act, 1953 Regency | PS-GBR-01 is complete in 1950. Formal regency/succession rules are not relabelled as a new popular capacity to control rulers |
| 1953–1958 | Regency, Commons disqualification, life peerages | Candidacy eligibility is access, not automatically (b); appointed/life Lords membership does not create direct independent electoral representation; no second effective dimension |
| 1963–1969 | Peerage Act, emergency powers, ombudsman, voting age | Emergency and ombudsman remain (a); peerage/candidacy and voting-age changes are access, not (b); no (c) or new (d) |
| 1972–1975 alternative | ECA, one-off EC referendum, Short Money | Accepted pair is effective 1973 (a)+1975 (c). The referendum is not a durable new (d); it neither moves nor duplicates PS-GBR-02 |
| 1976–1981 | Service voting, departmental committees, register access, prisoner disqualification | 1979 supplies (a). Franchise/registration and criminal-disqualification access do not establish (b); no new party–state integration or ruler-control dimension |
| 1982–1986 | National Audit Act, overseas franchise, constituency consolidation, Single European Act | 1983 supplies (a); franchise expansion is not automatically (b); consolidation and seat arithmetic do not establish (b); no second dimension |
| 1987–1994 | Ombudsman changes, overseas/absent voting, boundaries, Maastricht controls, ISC | Repeated (a) checking and access/constituency administration. No (b) from seat arithmetic or franchise expansion; no new (c)/(d) until Cranborne Money |
| 1994–1996 early endpoint | ISC/ombudsman/standards checking | (a) alone before Cranborne Money. PS-GBR-03 becomes complete only with effective (c) in 1996 |
| 1997 | Devolution referendums and subnational institutions | Vertical authority allocation is excluded; no change in the independence of existing Westminster representation |
| **1998–2000** | HRA, devolution, Lords reform, PPERA promulgation | **Rejected as a separate episode, as in calibration.** HRA supplies (a), fully operative in 2000. Devolution is not (b); Lords membership is not direct independent representation; PPERA's (c) was not yet operative. No two effective dimensions by 2000 |
| 2000–2002 | HRA, Electoral Commission, policy-development grants | Accepted as PS-GBR-04 only when distinct (a) and (c) were operative in 2001–02. This does not reverse the 1998–2000 rejection |
| 2002–2004 | Existing party finance and Civil Contingencies Act | 2004 is a new emergency/concentration (a), but 2002 party finance already completed PS-GBR-04; its persistence is not recycled to create another episode |
| 2004–2006 | Civil Contingencies Act, judicial redesign, Electoral Administration Act | Emergency and judicial changes remain (a); voting/candidacy access is not (b); party-loan disclosure is regulation, not new durable public integration |
| 2005–2009 | Judicial Appointments Commission, Supreme Court, Lisbon controls, PPE Act, IPSA | Repeated (a). PPE Act strengthens an existing finance regime without creating a new permanent financing relationship; IPSA is not relabelled as both (a) and (d) |
| 2010–2011 early endpoint | CRAG treaty check and FTPA promulgation | Accepted PS-GBR-05 uses effective 2010 (a)+2011 (d). No earlier threshold is inferred from the Ponsonby convention alone |
| 2012–2014 | Devolution, Crown succession, strengthened ISC, Lords resignation/removal | Devolution excluded; formal succession is not new (d); ISC remains (a); internal Lords discipline is not shown to be a new external capacity to control rulers. No new two-dimension episode |
| 2015–2016 | EVEL, recall, one-off EU referendum | Accepted PS-GBR-06 uses national Commons checking (a) and operative constituency recall (d). The one-off EU referendum is not needed or coded as another (d) |
| 2016–2018 | Recall persistence, Investigatory Powers Act, EU (Withdrawal) Act | 2016 and 2018 supply further (a) judicial/delegated-power changes. Recall already supplied (d) in PS-GBR-06 and is not recycled; no new second dimension |
| 2019 | Early election and issue-specific withdrawal legislation | Transitional/one-off duties under existing institutional arrangements; no new effective dimension |
| Elections and alternation throughout | 1950 election, later elections, changes of government, Commons resistance | Corroborate operative institutions only. They do not independently supply a dimension or move any principal year |

All remaining candidate windows have at most one newly supported dimension, lack
operative implementation, or fail the exact effective-year rule. In particular,
`1975 - 1972 = 3` would fail if ECA promulgation were improperly substituted for its
effective 1973 date; PS-GBR-02 passes only because the effective interval is
1973–1975.

## 7. Annual construction and interpretation

`data_clean/regime_structural.csv` contains exactly 75 rows, 1945–2019 inclusive:

- `regime_change = 1` for RC-GBR-01 through RC-GBR-42, otherwise 0;
- `structural_change = 1` only in 1950, 1975, 1996, 2002, 2011, and 2016;
- `regime_event_id` carries the sequential annual RC-GBR ID, empty in zero years;
- `structural_episode_id` appears only in the six principal threshold years.

These are partial, sometimes direction-mixed changes in effective authority. They do
not assert democratic completion, complete judicial/executive separation, or complete
party–state separation. Formal amendment frequency, effective structural change,
apparatus restructuring, and later electoral operation remain separate measurements.

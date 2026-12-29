# Ireland Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel.
`StructuralChange` is the episode-level label for the panel's `power_structure`
variable. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **40 country-years**: 1945, 1947, 1949, 1954, 1960,
  1961, 1963, 1966, 1970, 1972, 1973, 1974, 1976, 1979, 1980, 1984–1987,
  1992–1998, 2001–2004, 2006, 2007, 2009, 2011–2015, 2017, and 2019.
- `StructuralChange = 1` in **1998, 2012, and 2016 only**:
  **PS-IRL-01 [1997,1998]**, **PS-IRL-02 [2011,2012]**, and
  **PS-IRL-03 [2013,2016]**.
- CCP records **21 amendment years and 54 non-events**, with no new constitution
  in the window. Eighteen amendment years are positive, including years accepted
  through separate statutes; the 1983, 1999, and 2018 amendment years are excluded.
  Twenty-two CCP non-event years are positive through national statutes.
- Elections and alternation corroborate operation only. Seat totals, party shares,
  referendum results, and government formation do not themselves supply a dimension.

## Named source register

S1 and S2 were screened for every Ireland year. S2 was read with
`pandas.read_stata(..., convert_categoricals=False)`. Its coded fields reproduce the
composite constitutional order and do not replace the amending legal text. S4 was
used as an all-year statutory title screen; the individual official texts below decide
content and dates.

- **S1 — Comparative Constitutions Project, Chronology v6, Ireland rows:** local
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`, COW 205, `systid` 316;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — Comparative Constitutions Project, Content v3:** local
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, all 75 Ireland rows;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — Official Constitution and amending Acts:** [January 2020 consolidated
  Constitution and amendment register](https://www.irishstatutebook.ie/en/constitution/index.html);
  [Third Amendment 1972](https://www.irishstatutebook.ie/eli/1972/ca/3/enacted/en/print.html);
  [Fourth Amendment, signed 1973](https://www.irishstatutebook.ie/eli/1972/ca/4/enacted/en/print);
  [Seventeenth Amendment 1997](https://www.irishstatutebook.ie/eli/1997/ca/17/enacted/en/html);
  [Twenty-Ninth Amendment 2011](https://www.irishstatutebook.ie/eli/2011/ca/29/enacted/en/print.html);
  [Thirty-Third Amendment 2013](https://www.irishstatutebook.ie/eli/2013/ca/33/enacted/en/html).
- **S4 — electronic Irish Statute Book, official annual public-Act catalogues:**
  [catalogue index](https://www.irishstatutebook.ie/acts.html) and, for example,
  [1945](https://www.irishstatutebook.ie/1945/1945.html),
  [1972](https://www.irishstatutebook.ie/1972/1972.html),
  [1997](https://www.irishstatutebook.ie/1997/1997.html), and
  [2019](https://www.irishstatutebook.ie/2019/2019.html). Every year 1945–2019 was
  screened at the corresponding `https://www.irishstatutebook.ie/YYYY/YYYY.html` page.
- **S5 — 1945–46 candidates:** [Emergency Powers (Continuance and Amendment) Act
  1945](https://www.irishstatutebook.ie/eli/1945/act/26/enacted/en/print.html);
  [Electoral (Dáil Éireann and Local Authorities) Act 1945](https://www.irishstatutebook.ie/eli/1945/act/6/enacted/en/print.html);
  [Presidential and Local Elections Act 1945](https://www.irishstatutebook.ie/eli/1945/act/15/enacted/en/print.html);
  [Presidential Elections (Amendment) Act 1946](https://www.irishstatutebook.ie/eli/1946/act/29/enacted/en/print.html);
  [Referendum (Amendment) Act 1946](https://www.irishstatutebook.ie/eli/1946/act/30/enacted/en/print.html);
  [Electoral (Amendment) Act 1946](https://www.irishstatutebook.ie/eli/1946/act/31/enacted/en/print.html).
- **S6 — 1947 and 1954 national legislative selection:** [Electoral (Amendment)
  Act 1947](https://www.irishstatutebook.ie/eli/1947/act/31/enacted/en/print.html);
  [Seanad Electoral (Panel Members) Act 1947](https://www.irishstatutebook.ie/eli/1947/act/42/enacted/en/print.html);
  [Seanad Electoral (Panel Members) Act 1954](https://www.irishstatutebook.ie/eli/1954/act/1/enacted/en/print.html).
- **S7 — Republic legislation:** [Republic of Ireland Act 1948](https://www.irishstatutebook.ie/eli/1948/act/22/enacted/en/print.html),
  sections 1–4; [Oireachtas, History of Parliament, recording commencement on
  18 April 1949](https://www.oireachtas.ie/en/visit-and-learn/history-and-buildings/history-of-parliament-in-ireland/).
- **S8 — 1960–63 electoral legislation:** [Electoral Act 1960](https://www.irishstatutebook.ie/eli/1960/act/43/enacted/en/print.html);
  [Electoral (Amendment) Act 1961](https://www.irishstatutebook.ie/eli/1961/act/19/enacted/en/print.html);
  [Electoral Act 1963](https://www.irishstatutebook.ie/eli/1963/act/19/enacted/en/print.html).
- **S9 — 1966 electoral access and delegated-legislation scrutiny:** [Electoral
  (Amendment) Act 1966](https://www.irishstatutebook.ie/eli/1966/act/1/enacted/en/print.html);
  [Houses of the Oireachtas (Laying of Documents) Act 1966](https://www.irishstatutebook.ie/eli/1966/act/10/enacted/en/print.html).
- **S10 — Public Accounts Committee checking authority:** [Committee of Public
  Accounts of Dáil Éireann (Privilege and Procedure) Act 1970](https://www.irishstatutebook.ie/eli/1970/act/22/enacted/en/print.html).
- **S11 — 1974 Dáil composition:** [Electoral (Amendment) Act 1974](https://www.irishstatutebook.ie/eli/1974/act/7/enacted/en/print.html).
- **S12 — 1976 parliamentary privilege and emergency authority:** [Committees of
  the Houses of the Oireachtas (Privilege and Procedure) Act 1976](https://www.irishstatutebook.ie/eli/1976/act/10/enacted/en/print.html);
  [Emergency Powers Act 1976](https://www.irishstatutebook.ie/eli/1976/act/33/enacted/en/print.html).
- **S13 — 1980 Dáil and Ombudsman legislation:** [Electoral (Amendment) Act 1980](https://www.irishstatutebook.ie/eli/1980/act/17/enacted/en/print.html);
  [Ombudsman Act 1980](https://www.irishstatutebook.ie/eli/1980/act/26/enacted/en/print.html);
  [Office of the Ombudsman, first Ombudsman taking office in 1984](https://ombudsman.ie/en/organisation-information/482e0-history-of-the-office-of-the-ombudsman/).
- **S14 — 1985–86 voting access:** [Electoral (Amendment) Act 1985](https://www.irishstatutebook.ie/eli/1985/act/12/enacted/en/print.html);
  [Electoral (Amendment) (No. 2) Act 1986](https://www.irishstatutebook.ie/eli/1986/act/35/enacted/en/print.html).
- **S15 — Electoral Act 1992:** [official text](https://www.irishstatutebook.ie/eli/1992/act/23/enacted/en/print.html),
  including registration, party registration, Dáil duration, candidacy, and voting.
- **S16 — 1993 audit and presidential selection:** [Comptroller and Auditor General
  (Amendment) Act 1993](https://www.irishstatutebook.ie/eli/1993/act/8/enacted/en/print.html);
  [Presidential Elections Act 1993](https://www.irishstatutebook.ie/eli/1993/act/28/enacted/en/print.html).
- **S17 — 1994 referendum and committee rules:** [Referendum Act 1994](https://www.irishstatutebook.ie/eli/1994/act/12/enacted/en/print.html);
  [Select Committee on Legislation and Security of Dáil Éireann (Privilege and
  Immunity) Act 1994](https://www.irishstatutebook.ie/eli/1994/act/32/enacted/en/print.html).
- **S18 — 1995 ethics and judicial appointments:** [Ethics in Public Office Act
  1995](https://www.irishstatutebook.ie/eli/1995/act/22/enacted/en/print.html);
  [Courts and Court Officers Act 1995](https://www.irishstatutebook.ie/eli/1995/act/31/enacted/en/print.html),
  Part IV; [1995 commencement order](https://www.irishstatutebook.ie/eli/1995/si/282/made/en/print);
  [first Dáil register of interests, published 1996](https://data.oireachtas.ie/ie/oireachtas/members/registerOfMembersInterests/dail/1996/1996-04-04_register-of-members-interests-dail-eireann_en.pdf).
- **S19 — Disabled voters:** [Electoral (Amendment) Act 1996](https://www.irishstatutebook.ie/eli/1996/act/43/enacted/en/print.html).
- **S20 — 1997 constituency review and permanent party funding:** [Electoral Act
  1997](https://www.irishstatutebook.ie/eli/1997/act/25/enacted/en/print.html),
  Parts II–V; [section 17, annual Central Fund payments to qualified parties](https://www.irishstatutebook.ie/eli/1997/act/25/section/17/enacted/en/html);
  [section 19, quarterly payments and first payment after at least three months](https://www.irishstatutebook.ie/eli/1997/act/25/section/19/enacted/en/html);
  [official commencement table, sections 16–21 commencing 1 January 1998](https://www.irishstatutebook.ie/eli/isbc/1997_25.html);
  [Seanad debate explaining continuing party funding and its 1998 start](https://www.oireachtas.ie/en/debates/debate/seanad/1997-05-14/3/).
- **S21 — 1997 information and committee checks:** [Freedom of Information Act
  1997](https://www.irishstatutebook.ie/eli/1997/act/13/enacted/en/print.html);
  [Committees of the Houses of the Oireachtas (Compellability, Privileges and
  Immunities of Witnesses) Act 1997](https://www.irishstatutebook.ie/eli/1997/act/17/enacted/en/print.html).
- **S22 — 1998 referendum, electoral-finance, and audit rules:** [Referendum Act
  1998](https://www.irishstatutebook.ie/eli/1998/act/1/enacted/en/html);
  [Electoral (Amendment) Act 1998](https://www.irishstatutebook.ie/eli/1998/act/4/enacted/en/print.html);
  [Comptroller and Auditor General and Committees of the Houses of the Oireachtas
  (Special Provisions) Act 1998](https://www.irishstatutebook.ie/eli/1998/act/47/enacted/en/print.html).
- **S23 — 2001 parliamentary-party support, standards, and electoral rules:**
  [Oireachtas (Ministerial and Parliamentary Offices) (Amendment) Act 2001](https://www.irishstatutebook.ie/eli/2001/act/30/enacted/en/print.html);
  [Standards in Public Office Act 2001](https://www.irishstatutebook.ie/eli/2001/act/31/enacted/en/print.html);
  [Electoral (Amendment) Act 2001](https://www.irishstatutebook.ie/eli/2001/act/38/enacted/en/print.html);
  [Dáil debate recording the existing annual party-funding mechanism and proposed
  amount changes](https://www.oireachtas.ie/en/debates/debate/dail/2001-06-22/4/).
- **S24 — 2002 ombudsman and party-finance rules:** [Ombudsman for Children Act
  2002](https://www.irishstatutebook.ie/eli/2002/act/22/enacted/en/print.html);
  [Electoral (Amendment) Act 2002](https://www.irishstatutebook.ie/eli/2002/act/4/enacted/en/print.html);
  [Electoral (Amendment) (No. 2) Act 2002, a filing-period-only amendment](https://www.irishstatutebook.ie/eli/2002/act/23/enacted/en/print.html).
- **S25 — Freedom of Information (Amendment) Act 2003:** [official text](https://www.irishstatutebook.ie/eli/2003/act/9/enacted/en/print.html).
- **S26 — 2004 committee and ombudsman checks:** [Committees of the Houses of the
  Oireachtas (Compellability, Privileges and Immunities of Witnesses) (Amendment)
  Act 2004](https://www.irishstatutebook.ie/eli/2004/act/16/enacted/en/print.html);
  [Ombudsman (Defence Forces) Act 2004](https://www.irishstatutebook.ie/eli/2004/act/36/enacted/en/print.html).
- **S27 — Postal voting by eligible prisoners:** [Electoral (Amendment) Act 2006](https://www.irishstatutebook.ie/eli/2006/act/33/enacted/en/print.html).
- **S28 — Dáil candidacy:** [Electoral (Amendment) Act 2007](https://www.irishstatutebook.ie/eli/2007/act/14/enacted/en/print.html),
  especially the alternative of 30 assents or a deposit for non-party candidates.
- **S29 — 2009 party and candidate expenditure:** [Electoral (Amendment) (No. 2)
  Act 2009](https://www.irishstatutebook.ie/eli/2009/act/9/enacted/en/print.html).
- **S30 — 2011 by-election and judicial-remuneration operation:** [Electoral
  (Amendment) Act 2011](https://www.irishstatutebook.ie/eli/2011/act/14/enacted/en/print.html),
  section 2; [Seanad explanation of the six-month backstop](https://www.oireachtas.ie/en/debates/debate/seanad/2011-07-20/9/);
  [Financial Emergency Measures in the Public Interest (Amendment) Act 2011](https://www.irishstatutebook.ie/eli/2011/act/39/enacted/en/print.html),
  especially sections 4 and 6 providing judicial deductions/reductions from 2012;
  [official 2014 by-election writ under the revised section 39](https://www.oireachtas.ie/en/debates/debate/dail/2014-05-01/21/).
- **S31 — 2012 political funding and Ombudsman:** [Electoral (Amendment)
  (Political Funding) Act 2012](https://www.irishstatutebook.ie/eli/2012/act/36/enacted/en/print.html);
  [section 42, the gender-balance condition and its deferred general-election start](https://www.irishstatutebook.ie/eli/2012/act/36/section/42/enacted/en/html);
  [Ombudsman (Amendment) Act 2012](https://www.irishstatutebook.ie/eli/2012/act/38/enacted/en/print.html).
- **S32 — 2013 Dáil composition and inquiry framework:** [Electoral (Amendment)
  (Dáil Constituencies) Act 2013](https://www.irishstatutebook.ie/eli/2013/act/7/enacted/en/print.html);
  [Houses of the Oireachtas (Inquiries, Privileges and Procedures) Act 2013](https://www.irishstatutebook.ie/eli/2013/act/33/enacted/en/print.html).
- **S33 — 2014 judicial, information, and parliamentary-activity rules:** [Court
  of Appeal Act 2014](https://www.irishstatutebook.ie/eli/2014/act/18/enacted/en/print.html);
  [Freedom of Information Act 2014](https://www.irishstatutebook.ie/eli/2014/act/30/enacted/en/print.html);
  [Oireachtas (Ministerial and Parliamentary Offices) (Amendment) Act 2014](https://www.irishstatutebook.ie/eli/2014/act/6/enacted/en/print.html).
- **S34 — 2015 lobbying and Seanad electoral rules:** [Regulation of Lobbying Act
  2015](https://www.irishstatutebook.ie/eli/2015/act/5/enacted/en/print.html);
  [Electoral (Amendment) Act 2015](https://www.irishstatutebook.ie/eli/2015/act/62/enacted/en/print.html);
  [Houses of the Oireachtas (Appointments to Certain Offices) Act 2015, screened
  as staffing administration](https://www.irishstatutebook.ie/eli/2015/act/34/enacted/en/print.html).
- **S35 — 2017 Dáil composition:** [Electoral (Amendment) (Dáil Constituencies)
  Act 2017](https://www.irishstatutebook.ie/eli/2017/act/39/enacted/en/print.html).
- **S36 — Judicial Council Act 2019:** [official text](https://www.irishstatutebook.ie/eli/2019/act/33/enacted/en/print.html);
  [Judicial Council Annual Report 2021, recording establishment on 17 December
  2019](https://judicialcouncil.ie/assets/uploads/documents/Annual%20Report%202021.pdf).
- **S37 — Constituency Commission in operation:** [Constituency Commission
  (Establishment) Order 1997, S.I. 393](https://www.irishstatutebook.ie/eli/1997/si/393/made/en/print);
  [Seanad record of establishment on 30 September 1997 and report on 26 March
  1998](https://www.oireachtas.ie/en/debates/debate/seanad/1998-06-05/5/).
- **S38 — Banking Inquiry, official legal and operative history:** [Chapter 4,
  Constitutional and Statutory Framework for Oireachtas Inquiries](https://inquiries.oireachtas.ie/banking/volume-2-inquiry-framework/chapter-4/),
  recording the rejected 2011 proposal, 2013 Act, early-2014 standing orders, and
  first post-Abbeylara inquiry under the Act.
- **S39 — Gender-balance funding in operation:** [SIPO, Exchequer Funding of
  Political Parties in 2016](https://assets.sipo.ie/media/283145/5f6b2c98-03b2-4f3e-a2f0-e665108fa567.pdf);
  [official Dáil answer confirming first effect at the February 2016 election](https://www.oireachtas.ie/en/debates/question/2021-06-24/72/).
- **S40 — Parliamentary Activities Allowance continuity:** [SIPO guidance and
  report framework](https://assets.sipo.ie/media/283277/d4d325d5-41f5-41c8-a953-69f05101b6f0.pdf),
  describing the pre-existing party-leader allowance, 2014 rate reductions, and
  first-time extension to independent members.
- **S41 — Official referendum results:** [Department of Housing, 1937–2024
  Referendum Results](https://assets.gov.ie/static/documents/referendum-results-1937-2024.pdf);
  [official Referendum Commission archive](https://www.referendum.ie/archive/referendum-on-houses-of-the-oireachtas-inquiries-thirtieth-amendment-of-the-constitution-bill-2011/index.html).
- **S42 — Remuneration-only audit amendments screened:** [1947](https://www.irishstatutebook.ie/eli/1947/act/19/enacted/en/print.html),
  [1953](https://www.irishstatutebook.ie/eli/1953/act/24/enacted/en/print.html),
  [1959](https://www.irishstatutebook.ie/eli/1959/act/41/enacted/en/print.html), and
  [1964](https://www.irishstatutebook.ie/eli/1964/act/22/enacted/en/print.html)
  Comptroller and Auditor General amendment Acts.

## 1. Continuity and national-scope application

Ireland is one continuous country under the **1937 Constitution**, which supplied the
baseline before 1945: an elected President, a Government responsible to Dáil Éireann,
the Dáil and Seanad forming the Oireachtas, PR-STV Dáil elections, constitutional
adjudication, and amendment by referendum. The Republic of Ireland Act was signed in
1948 and commenced in 1949; it repealed the remaining Crown external-relations
mechanism, declared the description of the State, and enabled the President, on
Government advice, to exercise executive authority in external relations (S7). It
changed national executive authority within the existing constitutional order; it did
not create a new country or constitution. Every later amendment is an amendment of
that same 1937 order.

RegimeChange requires a new general rule directly governing national voting or
candidacy, national party competition or public finance, selection/composition/tenure
of national officers, national emergency powers, or checks among national
institutions. Constitutional statutes, statutes, and authoritative parliamentary
rules are candidates. Local government, nationality alone, rights/policy-only
changes, routine criminal/civil procedure, departmental administration, routine court
organization, technical electoral administration, constituency maintenance, failed
proposals, and individual alternation or succession are excluded.

EU amendments are accepted only where the constitutional text itself authorizes a new
Community/EU legal-authority relationship, not simply because Ireland ratified an
external treaty. Constitutional judicial-pay and appellate-jurisdiction changes are
distinguished from remuneration-only statutes and routine Courts Acts. Party-finance
formal inclusion does not automatically establish StructuralChange dimension (c).
Seat totals may establish formal national legislative composition but are only
arithmetic for structural dimension (b).

The formal year is the year an ordinary Act was signed, except where the entire act
operates only on a later appointed date. Thus the Republic Act is coded at its formal
1949 commencement rather than dormant signature in 1948. Constitutional amendments
use their official signature year: the Fourth and Fifth Amendments are 1973 although
their short titles say 1972, and the Fifteenth is 1996 although its short title says
1995 (S3). Formal years remain distinct from implementation years used below.

## 2. Accepted formal-event ledger

For amendment years, S1+S2 supply the CCP candidate and S3 supplies the official
constitutional content. For non-event additions, S1+S2 record the non-event and the
cited official Act supplies the new rule. Multiple qualifying Acts in one year collapse
to one annual ID.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-IRL-01 | 1945 | Non-event | Emergency Powers (Continuance and Amendment) Act narrowed and reshaped Government emergency-order authority, including restrictions on censorship, movement, detention, arrest, and amendment by order | S1, S2, S5 |
| RC-IRL-02 | 1947 | Non-event | Dáil membership/apportionment increased to 147 and constituencies revised; first general statutory system for vocational-panel Seanad nominations, electors, general elections, and bye-elections | S1, S2, S6 |
| RC-IRL-03 | 1949 | Non-event | Republic Act commenced: Crown external-relations mechanism repealed and national external executive authority enabled for the President on Government advice | S1, S2, S7 |
| RC-IRL-04 | 1954 | Non-event | Seanad panel nomination and bye-election rules recast, including nominating-body candidacies and death/disqualification rules | S1, S2, S6 |
| RC-IRL-05 | 1960 | Non-event | Postal voting extended to Garda and whole-time Defence Force voters and assisted voting rules extended at Dáil, presidential, and referendum polls | S1, S2, S8 |
| RC-IRL-06 | 1961 | Non-event | Dáil membership/apportionment changed to 144 and constituencies revised | S1, S2, S8 |
| RC-IRL-07 | 1963 | Non-event | General national electoral code changed franchise/registration, Dáil duration, political-party registration, nominations, deposits, and presidential/referendum voting | S1, S2, S8 |
| RC-IRL-08 | 1966 | Non-event | Residence/registration rules for patients in mental-disability institutions changed national voting access; statutory minimum sitting-week periods strengthened Oireachtas scrutiny of laid delegated instruments | S1, S2, S9 |
| RC-IRL-09 | 1970 | Non-event | Public Accounts Committee obtained witness/document summons powers backed by High Court enforcement and associated privilege | S1, S2, S10 |
| RC-IRL-10 | 1972 | Amendment 1170 | Third Amendment authorized EC membership and gave Community measures a constitutionally recognized domestic legal role, changing national legal authority | S1, S2, S3 |
| RC-IRL-11 | 1973 | Amendment 1171 | Fourth Amendment reduced national Dáil/presidential/referendum voting age from 21 to 18; implementing Electoral Act changed the statutory age | S1, S2, S3, S4 |
| RC-IRL-12 | 1974 | Non-event | Dáil membership/apportionment increased to 148 and constituencies revised | S1, S2, S11 |
| RC-IRL-13 | 1976 | Non-event | Emergency Powers Act authorized extended arrest/custody following the Article 28 emergency resolutions; general committee privilege/immunity rules changed parliamentary checking capacity | S1, S2, S12 |
| RC-IRL-14 | 1979 | Amendment 1172 | Seventh Amendment permitted extension of higher-education electors for Seanad membership; Sixth Amendment (adoption) is excluded | S1, S2, S3 |
| RC-IRL-15 | 1980 | Non-event | Dáil membership/apportionment increased to 166; Ombudsman created with independent examination, investigation, reporting, and evidence powers over national public administration | S1, S2, S13 |
| RC-IRL-16 | 1984 | Amendment 1174 | Ninth Amendment empowered legislation extending the Dáil franchise to specified non-Irish nationals | S1, S2, S3 |
| RC-IRL-17 | 1985 | Non-event | Electoral Act conferred Dáil voting rights on qualifying non-Irish nationals under Article 16 and made associated presidential/referendum registration rules | S1, S2, S14 |
| RC-IRL-18 | 1986 | Non-event | Special-voter and overseas/diplomatic voting arrangements expanded effective access to national elections and referendums | S1, S2, S14 |
| RC-IRL-19 | 1987 | Amendment 1175 | Tenth Amendment authorized the Single European Act and its revised supranational/national legal-authority relationship | S1, S2, S3 |
| RC-IRL-20 | 1992 | Amendment 1165 | Eleventh Amendment authorized Maastricht/EU membership; Electoral Act recast national voter/party registration, Dáil duration, membership, candidacy, and voting. Travel/information abortion amendments are excluded | S1, S2, S3, S15 |
| RC-IRL-21 | 1993 | Non-event | Comptroller and Auditor General received expanded audit, inspection, economy/efficiency/effectiveness, information-access, and reporting authority; presidential nomination and selection rules recast | S1, S2, S16 |
| RC-IRL-22 | 1994 | Non-event | Standing general referendum voting, information, petition, and adjudication rules recast; select-committee witness privilege and fair-procedure protections changed checking capacity | S1, S2, S17 |
| RC-IRL-23 | 1995 | Non-event | Ethics Act created interest-disclosure, Oireachtas-committee, and independent Public Offices Commission investigation/reporting machinery; Courts and Court Officers Act created the Judicial Appointments Advisory Board | S1, S2, S18 |
| RC-IRL-24 | 1996 | Amendment 1169; separate statute accepted | Sixteenth Amendment (bail) is excluded. Electoral Act substantively extended accessible polling and postal voting to disabled national electors | S1, S2, S3, S19 |
| RC-IRL-25 | 1997 | Amendment 1448 | Seventeenth Amendment defined cabinet confidentiality and judicial/tribunal exceptions. Electoral Act created statutory constituency review, recurring party finance, donation and expenditure rules; FOI Act created access and Information Commissioner review; committee compellability expanded | S1, S2, S3, S20, S21 |
| RC-IRL-26 | 1998 | Amendment 1167 | Eighteenth Amendment authorized Amsterdam; Nineteenth is excluded. Referendum Act created an information commission; electoral donation/expenditure rules changed; special C&AG/committee evidence and inquiry powers expanded | S1, S2, S3, S22 |
| RC-IRL-27 | 2001 | Amendment 3192; separate statutes accepted | Death-penalty and ICC amendments are excluded. SIPO Act replaced/strengthened independent ethics investigation; Electoral Act changed party registration, donation limits, public funding, candidacy and registration; parliamentary-leader allowance rules recast | S1, S2, S3, S23 |
| RC-IRL-28 | 2002 | Amendment 561 | Twenty-Sixth Amendment authorized Nice. Ombudsman for Children created independent public-body investigation and Oireachtas-reporting functions; Electoral Act changed donation and party rules | S1, S2, S3, S24 |
| RC-IRL-29 | 2003 | Non-event | FOI amendment materially changed access, exemptions, review, and Information Commissioner machinery for national public bodies | S1, S2, S25 |
| RC-IRL-30 | 2004 | Amendment 3193; separate statutes accepted | Citizenship amendment is excluded. Committee compellability/privilege rules changed parliamentary checking; Ombudsman (Defence Forces) created independent investigation and Oireachtas-reporting functions | S1, S2, S3, S26 |
| RC-IRL-31 | 2006 | Non-event | Postal voting extended to otherwise eligible prisoners at national elections and referendums | S1, S2, S27 |
| RC-IRL-32 | 2007 | Non-event | Dáil nomination rules changed: non-party candidates could use 30 elector assents instead of a deposit, with party-authentication rules | S1, S2, S28 |
| RC-IRL-33 | 2009 | Amendment 3873 | Twenty-Eighth Amendment authorized Lisbon; Electoral (No. 2) Act changed national party/candidate expenditure regulation | S1, S2, S3, S29 |
| RC-IRL-34 | 2011 | Amendment 3874 | Twenty-Ninth Amendment changed constitutional judicial-remuneration protection. Electoral Act imposed a six-month statutory backstop for issuing Dáil by-election writs and changed presidential expenditure/reimbursement | S1, S2, S3, S30 |
| RC-IRL-35 | 2012 | Amendment 3871; separate statutes accepted | Fiscal Compact and children amendments are excluded. Political Funding Act changed corporate donations, party registration/accounts, and permanent-party funding conditions; Ombudsman Act substantially expanded reviewable bodies and investigation/reporting functions | S1, S2, S3, S31 |
| RC-IRL-36 | 2013 | Amendment 4143 | Thirty-Third Amendment created a constitutional Court of Appeal and revised appellate jurisdiction. Dáil membership/apportionment reduced to 158; comprehensive statutory Oireachtas inquiry, evidence, report, compellability, and cost rules enacted | S1, S2, S3, S32 |
| RC-IRL-37 | 2014 | Non-event | Court of Appeal Act established the court and assigned general jurisdiction; FOI Act recast national access/Commissioner review; Parliamentary Activities Allowance and independent-member support/audit rules recast | S1, S2, S33 |
| RC-IRL-38 | 2015 | Amendment 4394; separate statutes accepted | Marriage-equality amendment is excluded. Lobbying Act created registration, post-term restrictions, SIPO investigation and enforcement; Seanad university candidate postage and related electoral rules changed | S1, S2, S3, S34 |
| RC-IRL-39 | 2017 | Non-event | Dáil membership/apportionment increased to 160 and constituencies revised | S1, S2, S35 |
| RC-IRL-40 | 2019 | Amendment 10203; separate statute accepted | Divorce amendment is excluded. Judicial Council Act created judicial governance, training/support, sentencing-information, accountability, and judicial-conduct investigation machinery | S1, S2, S3, S36 |

All other years have `regime_change = 0`.

## 3. Complete CCP-event disposition

| CCP year, event ID | Disposition and legal reason |
|---|---|
| 1972, 1170 | **Accepted — RC-IRL-10:** Third Amendment's express EC legal-authority change (S3) |
| 1973, 1171 | **Fourth accepted, Fifth excluded — RC-IRL-11:** voting age qualifies; removal of special religious recognition is a general-rights provision without a national access/authority change (S3) |
| 1979, 1172 | **Seventh accepted, Sixth excluded — RC-IRL-14:** higher-education Seanad electorate qualifies; adoption validity does not (S3) |
| 1983, 1173 | **Excluded:** Eighth Amendment concerned the right to life of the unborn, not national political access/authority (S3) |
| 1984, 1174 | **Accepted — RC-IRL-16:** Ninth Amendment directly enabled non-citizen Dáil franchise (S3) |
| 1987, 1175 | **Accepted — RC-IRL-19:** Single European Act constitutional legal authority (S3) |
| 1992, 1165 | **Eleventh accepted, Thirteenth/Fourteenth excluded — RC-IRL-20:** Maastricht qualifies; travel and information rights do not. The rejected Twelfth proposal is no event (S3, S41) |
| 1996, 1169 | **CCP amendment excluded; separate Electoral Act accepted — RC-IRL-24:** bail is ordinary criminal procedure; the Fifteenth (divorce, signed 1996) is family law. Disabled voting supplies the qualifying rule (S3, S19) |
| 1997, 1448 | **Accepted — RC-IRL-25:** cabinet confidentiality and court/tribunal exceptions qualify, alongside the cited national statutes (S3, S20, S21) |
| 1998, 1167 | **Eighteenth accepted, Nineteenth excluded — RC-IRL-26:** Amsterdam qualifies; Articles 2–3/Belfast Agreement territorial and cross-border arrangements do not change the selection or checking of Irish national officers (S3, S22) |
| 1999, 1168 | **Excluded:** Twentieth Amendment constitutionally recognized local government and local election timing only; no national political-access/authority rule (S3) |
| 2001, 3192 | **CCP amendments excluded; separate statutes accepted — RC-IRL-27:** death penalty is criminal/rights content; ICC accession is external criminal jurisdiction without a new domestic national selection/check. SIPO, electoral, and parliamentary-party statutes qualify (S3, S23) |
| 2002, 561 | **Accepted — RC-IRL-28:** Nice constitutional authority plus cited national statutes (S3, S24) |
| 2004, 3193 | **CCP amendment excluded; separate statutes accepted — RC-IRL-30:** citizenship-by-birth is nationality, not a direct national franchise/candidacy or institutional-authority rule. Committee and Defence Forces Ombudsman Acts qualify (S3, S26) |
| 2009, 3873 | **Accepted — RC-IRL-33:** Lisbon constitutional authority and party/candidate expenditure statute (S3, S29) |
| 2011, 3874 | **Twenty-Ninth accepted; rejected Oireachtas-inquiries proposal excluded — RC-IRL-34:** judicial-remuneration rule qualifies. The separate Thirtieth Bill was rejected by referendum and never became an amendment (S3, S30, S41) |
| 2012, 3871 | **CCP amendments excluded; separate statutes accepted — RC-IRL-35:** Fiscal Compact is fiscal/economic policy without a new general political selection/check; children provisions are general rights. Political-funding and Ombudsman Acts qualify (S3, S31) |
| 2013, 4143 | **Accepted — RC-IRL-36:** Court of Appeal and cited Dáil/inquiry statutes qualify; rejected Seanad-abolition proposal is no event (S3, S32, S41) |
| 2015, 4394 | **CCP amendment excluded; separate statutes accepted — RC-IRL-38:** marriage equality is a general-rights change. Lobbying and Seanad electoral statutes qualify (S3, S34) |
| 2018, 10182 | **Excluded:** Thirty-Sixth concerned abortion and Thirty-Seventh removed the blasphemy offence; neither directly changes national political access/authority. No separate qualifying 2018 Act was identified (S3, S4) |
| 2019, 10203 | **CCP amendment excluded; separate Judicial Council Act accepted — RC-IRL-40:** divorce rules are family law; judicial-governance legislation qualifies (S3, S36) |

This accounts for all **21 CCP amendment years**. All 54 non-events were separately
screened against S4 and the official legal texts. The 22 positive non-event additions
are 1945, 1947, 1949, 1954, 1960, 1961, 1963, 1966, 1970, 1974, 1976, 1980, 1985,
1986, 1993, 1994, 1995, 2003, 2006, 2007, 2014, and 2017.

## 4. Additional candidates and rejected formal Acts

The accepted non-CCP additions appear in the ledger. This table records the remaining
candidate families and the reason for exclusion; it also prevents a CCP non-event from
being treated as evidence of no statutory change.

| Candidate/act or window | Determination and sources |
|---|---|
| Electoral date/registration administration in 1945; one-off combined presidential/local poll in 1945; 1946 presidential, referendum, and Dáil polling hours, cards, count locations, deputy officers, and island arrangements | Technical electoral administration and one-election implementation; no new general franchise, candidacy, selection, or checking rule. The 1945 emergency Act is separately accepted (S5) |
| Comptroller and Auditor General amendments of 1947, 1953, 1959, and 1964 | Salary/remuneration and superannuation only, not new audit or checking authority (S42). The 1993 Act is substantively different (S16) |
| Presidential Establishment, ministerial/parliamentary allowances, judicial salaries and pensions throughout | Individual remuneration, pension, and administrative benefits; no general national political rule. The constitutional judicial-pay rule in 2011 is separately assessed (S3, S4) |
| Presidential Elections (Temporary Provisions) Act 1959; Referendum (Amendment) Acts 1946, 1959, 1968, 1972, 1979, 1983, 1984, 1986, 1987, 1992 | Temporary or technical poll administration, statements, ballot forms, and dates. Failed electoral-system proposals in 1959 and 1968 create no rule (S4, S41) |
| Dáil constituency Acts of 1959, 1969, 1983, 1990, 1995, 1998 (No. 2), 2005, and 2009 (No. 4) | Boundary/apportionment maintenance without a demonstrated new general selection relationship. These retained respectively 147, 144, 166, 166, 166, 166, 166, and 166 members. They are distinguished from total-composition changes accepted in 1947, 1961, 1974, 1980, 2013, and 2017 (S4, S6, S8, S11, S13, S22, S32, S35) |
| Courts (Establishment and Constitution) Act 1961, Courts (Supplemental Provisions) Acts, Court Officers Acts, and routine Courts Acts throughout | Constitutional-court implementation, judge numbers, routine jurisdiction, procedure, and administration do not by themselves establish a new national check. Part IV of the 1995 Act, the 2013/2014 appellate redesign, and the 2019 Judicial Council are separately accepted (S4, S18, S32, S33, S36) |
| Houses of the Oireachtas Commission Acts 2003–2015 and Appointments to Certain Offices Act 2015 | Parliamentary staffing, corporate services, appointments administration, and routine office management rather than a new checking or selection rule (S4, S34) |
| European Assembly/Parliament election Acts of 1977, 1984, 1993, 1997, 2004, 2009, 2014, and 2019 | Transnational representation and administration, not selection or authority of Ireland's national legislature or executive (S4). EU constitutional authority changes are assessed separately under S3 |
| Prevention of Electoral Abuses Act 1982; Electoral Act 1989; electronic-voting Acts 2001 and 2004; Electoral (No. 2) Act 2002; Electoral Acts 2012, 2014 (No. 2), and 2016 | Criminal/technical election administration, combined polls, voting machinery, one-off filing extension, clerk succession, and registration mechanics. The substantive party/candidacy components of the 2001 Act are accepted; the others add no qualifying rule (S4, S23, S24) |
| Tribunals of Inquiry (Evidence) amendment Acts of 1979, 1997, 1998, 2002, and 2004 | Tribunal membership, evidence use, costs, and ordinary procedure. No new general national checking mechanism was demonstrated from these amendments alone (S4) |
| Select committee privilege Acts of 1976 and 1994 | Accepted within RC-IRL-13 and RC-IRL-22, but not inferred to create an effective structural transformation merely from legal immunity (S12, S17) |
| Courts Service Act 1998 and Commission on Electronic Voting Act 2004 | Courts administration and advisory assessment of voting technology; no demonstrated transfer of judicial-governance or electoral-administration authority (S4) |
| Local Government Acts, local-election donation/expenditure rules, municipal institutions, and local electoral administration throughout | Subnational only. Local recognition in the Twentieth Amendment is excluded on the same basis (S3, S4) |
| Legal Services Ombudsman Act 2009 and Financial Services and Pensions Ombudsman Act 2017 | Sectoral professional/financial complaint mechanisms, not national political checking. The general Ombudsman, Ombudsman for Children, and Defence Forces Ombudsman are assessed separately (S4, S13, S24, S26) |
| Financial Emergency Measures Acts 2009–2015, except the judicial provisions used as operative evidence in PS-IRL-02 | Fiscal/remuneration policy and temporary economic emergency administration. The constitutional judicial-remuneration rule and actual judicial reduction are assessed separately (S30) |
| Regulation of Lobbying Act 2015 | **Accepted — RC-IRL-38:** its SIPO investigation/enforcement and restrictions on former designated national officials establish a general accountability mechanism. It is not counted as a structural second dimension merely because more transparency exists (S34) |
| Government formation and alternation in 1948, 1973, 1977, 1981–82, 1997, 2011, and 2016; individual presidential successions | Operation of existing constitutional rules. No formal event or structural dimension (S3) |
| Failed constitutional proposals in 1959, 1968, 1986, 1992 (Twelfth), 2001 (Nice and tribunal), 2002 (abortion), 2008 (first Lisbon), 2011 (Oireachtas inquiries), and 2013 (Seanad abolition) | Rejected proposals never changed the formal order and are not events (S41) |
| Abbeylara (2002), McKenna and other judgments operating existing authority | Court judgments may clarify operative capacity but are not new formal rules. Abbeylara supplies context for the distinct 2013 statutory inquiry framework (S38) |

## 5. Accepted StructuralChange episodes

Every pair below uses different dimensions with `effective_end_year -
effective_start_year <= 2`. Formal enactment alone is not used as proof of operation.
Repeated electoral access, audit, ombudsman, FOI, and committee changes remain
same-dimension strengthening and do not create rolling episodes.

### PS-IRL-01 — interval [1997,1998], principal panel year 1998

**Confidence: medium-high.** Direction is mixed: constituency-review administration
became more independent of executive-defined ad hoc review while permanent national
parties became durably integrated into rule-based public finance. This is not a claim
of democratic completion.

- **Dimension (a), separation/checking — legal anchor:** Electoral Act 1997 Part II
  placed constituency review on a statutory independent basis, with judicial chairing,
  fixed functions, public submissions, reporting, and a prohibition on attempts to
  influence the commission (S20). The establishment order of 30 September 1997 created
  the first commission under that authority (S37).
- **Effective date and operative evidence:** **1997**, when the statutory commission
  was established. It actually reported to the Ceann Comhairle on 26 March 1998,
  confirming performance of its new statutory function (S37). If operation is dated
  conservatively to the 1998 report, the principal year remains 1998.
- **Dimension (c), party–state relationship — legal anchor:** Electoral Act 1997
  sections 16–20 created annual Central Fund payments to continuing registered
  parties based on first-preference votes, for general administration rather than
  direct election expenses, with quarterly payments, tax treatment, audited statements,
  and suspension for non-compliance (S20).
- **Effective date and operative evidence:** **1998**. Sections 16–21 commenced on
  1 January 1998; the Seanad record confirms that payments were to run from that date
  and continue between general elections (S20). Section 19 required the first payment
  after at least three months and established the operative quarterly cycle. The 2001
  Dáil record confirms an existing annual funding level and actual administrative
  experience under the scheme (S23).
- **Durable-integration finding:** beneficiaries are continuing party organizations;
  support concerns ordinary administration; the rule is durable and formula-based; and
  an operative payment/audit cycle began in 1998. Candidate reimbursement in section
  21 is not used for this dimension.
- **Threshold:** `(c) 1998 - (a) 1997 = 1`. The independent review function and the
  permanent-party finance mechanism are independent substantive effects, even though
  enacted in one Act. The principal year is the second dimension, **1998**.

### PS-IRL-02 — interval [2011,2012], principal panel year 2012

**Confidence: medium.** Direction is mixed: constituency voters gained a statutory
backstop against indefinite parliamentary delay of a by-election, while judicial
remuneration protection was weakened in operation. The classification of the
by-election rule as dimension (d) is review-sensitive because later writs were issued
before the backstop had to be used.

- **Dimension (d), capacity to control rulers — legal anchor:** Electoral (Amendment)
  Act 2011 section 2 inserted section 39(2A): if Dáil had not directed the Chairman
  within six months of a vacancy, the Chairman **shall** direct the Clerk to issue the
  by-election writ. This replaced potentially indefinite Dáil control over timing with
  a self-executing early-election backstop (S30).
- **Effective date and operative evidence:** **2011**. The rule immediately changed
  legal capacity and did not require an actual six-month default to become effective.
  The 2014 writs under the revised section 39 corroborate the operating election
  framework and occurred within six months; they are not used to move the threshold
  date or to pretend that the automatic backstop itself was triggered (S30).
- **Dimension (a), separation/checking — legal anchors:** Twenty-Ninth Amendment
  replaced the constitutional bar on reducing judicial remuneration with a rule
  permitting proportionate statutory reductions; the Financial Emergency Measures
  (Amendment) Act then included judges in deductions and reduced remuneration by law
  (S3, S30).
- **Effective date and operative evidence:** **2012**, when the statutory provisions
  expressly made judicial deductions/remuneration reductions effective on and from
  1 January. This is actual operation, rather than merely the 2011 constitutional
  capacity (S30).
- **Threshold:** `(a) 2012 - (d) 2011 = 1`, so the principal year is **2012**. An
  alternative **2011** endpoint is defensible only if the constitutional capacity is
  treated as immediately self-executing; the retained coding uses the more conservative
  actual-reduction year. The rejected 2011 Oireachtas-inquiries referendum supplies
  no anchor or dimension.

### PS-IRL-03 — interval [2013,2016], principal panel year 2016

**Confidence: medium.** Direction is mixed: a new parliamentary inquiry framework
became operative, and the State's durable financing relationship with permanent
parties acquired a new organizational condition. The second dimension is not the
number of women elected or any seat share.

- **Dimension (a), separation/checking — legal anchors:** Houses of the Oireachtas
  (Inquiries, Privileges and Procedures) Act 2013 created a comprehensive statutory
  framework for committee inquiries, evidence, reports, fair procedures,
  compellability, and costs. Both Houses adopted the necessary standing orders by
  early February 2014 (S32, S38).
- **Effective date and operative evidence:** **2014**, when those rules cleared the
  way for the first post-Abbeylara inquiry under the Act. The Banking Inquiry was
  established and operated under section 7, recorded evidence, held proceedings, and
  issued a final report; the official inquiry history documents the statutory pathway
  and its limits (S38).
- **Dimension (c), party–state relationship — legal anchor:** Electoral (Amendment)
  (Political Funding) Act 2012 section 42 inserted section 17(4B): annual payments to
  a qualified permanent party are reduced by 50% unless its authenticated general
  election candidates include at least 30% women and 30% men. This is a qualitative
  condition on continuing general party funding, not candidate reimbursement or a
  one-off campaign grant (S31).
- **Effective date and operative evidence:** **2016**, the polling day of the first
  general election to which the condition applied by its own text. SIPO's report
  records funding received by qualified parties in 2016 and the associated statements
  of expenditure; the official Dáil record confirms first effect at that election
  (S39). Enactment in 2012 is not substituted for this operative date.
- **Durable-integration finding:** the beneficiaries remain continuing parties; the
  affected support is recurring ordinary funding; the condition is rule-based for the
  statutory period; and payments/audits actually operated. The direction includes both
  candidate-access incentives and increased State leverage over party organization.
- **Threshold:** `(c) 2016 - (a) 2014 = 2`, so the principal year is **2016**. The
  episode rests on the new 2016 condition, not persistence of the 1998 scheme. A 2012
  structural endpoint is rejected because the condition had not yet operated; a later
  audit-only endpoint would exceed the two-year interval from 2014 and is unnecessary.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence and determination |
|---|---|
| 1945–1949 | Emergency authority and the republic's external-executive transfer are dimension (a) candidates. The 1947 Seanad Act implemented the panel structure already present in the 1937 baseline and did not newly replace direct representation; no distinct second effective dimension (S3, S5–S7) |
| 1954–1963 | Seanad nomination procedure, voting access, Dáil seat totals, and party registration do not establish a second dimension. Seat changes are arithmetic; registration did not legalize previously banned opposition; the 1963 Dáil-duration rule has no separate effective dimension within two years (S6, S8) |
| 1966–1973 | Laying-document scrutiny, Public Accounts powers, and EC legal authority are all (a). Franchise expansion is access, not independence of representation; no second dimension (S3, S9, S10) |
| 1974–1980 | Dáil apportionment is arithmetic, emergency authority is (a), and Seanad higher-education franchise is access. The Ombudsman was a formal (a) anchor in 1980 but first took office in 1984, so it cannot be paired within this window (S11–S13) |
| 1984–1987 | Non-citizen, special, overseas, and diplomatic voting access do not establish (b). Ombudsman operation and the Single European Act remain (a); no second effective dimension (S3, S13, S14) |
| 1992–1994 | Electoral/party registration did not legalize a previously excluded opposition, presidential selection did not create a new control mechanism, and audit/referendum checking remains (a). No (b)+(a) pair (S15–S17) |
| 1995–1998 | The Judicial Appointments Advisory Board advises and submits names but leaves constitutional appointment with Government; no demonstrated transfer of final appointment authority. Ethics disclosure began in 1995/96 and committees acquired powers, but these are same-dimension (a) evidence. Only the statutory constituency commission (a) and new permanent party finance (c) satisfy the retained pair (S18, S20, S37) |
| 1998–2004 | Referendum Commission, SIPO, ombudsman, FOI, and committee changes repeat (a). The 2001 public-funding increase and 2001/2002 finance-rule amendments alter existing mechanisms; amount revisions and campaign regulation do not create a fresh (c) episode. No qualifying pair (S21–S26) |
| 2004 electronic voting | The advisory Commission on Electronic Voting reviewed technology; it did not administer elections or receive durable adjudicative authority. No (a), and no pair with other changes (S4) |
| 2006–2009 | Prisoner voting and non-party nomination expand access but do not establish (b). Lisbon and related institutional changes are (a); party/candidate expenditure regulation is not new durable permanent-party integration (S3, S27–S29) |
| 2011–2012 | The accepted pair is by-election control (d) and actual judicial-remuneration change (a). The rejected Oireachtas-inquiries referendum is no event. The 2012 gender-funding condition did not operate until 2016 and cannot supply a contemporaneous third dimension or another episode (S30, S31, S41) |
| 2013–2015 | Oireachtas inquiries, Court of Appeal, FOI, lobbying investigation, and allowance audit are checking/accountability within (a). The 2014 allowance Act reduced existing party payments and added independent-member support; it did not create new permanent-party integration. Party-leader allowance persistence cannot create a rolling episode (S32–S34, S40) |
| 2014–2016 | The accepted pair is the new inquiry framework (a) and first-operation of the gender-funding condition (c). Gender candidate ratios and resulting Dáil composition are not themselves (b); elections corroborate operation only (S38, S39) |
| 2017–2019 | Dáil seat arithmetic is not (b). The Judicial Council is an (a) candidate established on 17 December 2019, with no distinct second effective dimension by the end of the coding window (S35, S36) |
| All later persistence and elections | Continuing party finance, constituency review, inquiry activity, judicial governance, elections, and government alternation do not manufacture new annual episodes (S20, S23, S37–S40) |

## 7. Annual-file construction and interpretation

The IRL rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows, 1945–2019, with columns
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`:

- `regime_change = 1` in the 40 ledger years and `regime_event_id` is RC-IRL-01
  through RC-IRL-40 sequentially; formal zero rows have empty formal IDs.
- `structural_change = 1` only in 1998, 2012, and 2016, respectively carrying
  PS-IRL-01, PS-IRL-02, and PS-IRL-03. Every other structural ID is empty.
- PS-IRL-02 has a structural one in a formal-positive year through separate statutes;
  PS-IRL-03 has a structural one in a formal-zero year because its legal anchor was
  enacted in 2012 but first operated in 2016.

The series records formal national rule changes and three specific effective
thresholds, not democracy scores or a count of all legal/political activity.

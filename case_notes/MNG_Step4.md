# Mongolia (MNG): Step 4 coding, 1945–2019

**Status:** calibration pending user review

## 1. Status, coverage, and continuity

Mongolia is coded as one continuous panel country for 1945–2019. The 1924 and 1940 constitutional baselines, the 1960 replacement, the 1990 reforms, and the 1992 Constitution do not create a new panel country. The 1940 Constitution was adopted on 30 June 1940; the 1960 Constitution was adopted on 6 July 1960. The 1992 Constitution was adopted on 13 January 1992 and entered into force on 12 February 1992 at 12:00 (S3–S7).

CCP covers all 75 panel years (`ccp_coverage=True`). Its event chronology is a screening input, not a complete census of national rules. CCP content rows for 1949–1959 are imputed restatements of the 1940 order and therefore cannot establish the content of those amendments; the legal texts and historical analyses control the content coding (S1, S3, S5, S6).

Early amendments that remained operative are retained in the legal record even where the historical literature identifies incomplete or contradictory official publication records for 1949 or disputed amendment procedures under the 1940 and 1960 constitutions. Those disputes are disclosed rather than treated as automatic exclusions. Formal adoption dates are kept separate from operative implementation dates throughout.

The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel.

## 2. Counts and controlling years

- `RegimeChange`: **36** annual events, assigned `RC-MNG-01` through `RC-MNG-36` in chronological order.
- `StructuralChange`: **2** principal years: `PS-MNG-01` in 1990 and `PS-MNG-02` in 1992.
- All other years have zero flags and blank corresponding event IDs.

The controlling `RegimeChange` year list is:

```text
1949, 1953, 1956, 1957, 1959, 1960, 1969, 1970, 1971, 1972,
1978, 1980, 1981, 1983, 1990, 1992, 1993, 1995, 1996, 1997,
2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2010, 2011,
2012, 2013, 2015, 2016, 2017, 2019
```

## 3. Source register

The raw CCP citations are reproduced exactly where used. LegalInfo, institutional, and historical sources below supply the operative texts and implementation evidence.

- **S1 — CCP chronology and chronology metadata:** raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; project downloads at https://comparativeconstitutionsproject.org/download-data/ .
- **S2 — CCP new-constitution chronology:** raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; project downloads at https://comparativeconstitutionsproject.org/download-data/ .
- **S3 — 1940 Constitution primary-text compilation:** catalogue https://e-nom.mn/book?bid=MTY0OQ==enomMTY0OQ== and EPUB `https://e-nom.mn/content/book/epub/1940_ONY_UNDSEN_KhUUL'_-_Khuul'_toghtookh_baighuullagha.epub`. The compilation includes the primary-text chapters for the 1953, 1956, 1957, and 1959 acts.
- **S4 — official 1960 constitutional text:** https://legalinfo.mn/api/front/cons-detail-1960.html .
- **S5 — primary-text compilation for the 1960 Constitution and 1990 reforms:** https://fliphtml5.com/ixfpp/ztop/1960_%D0%BE%D0%BD%D1%8B_%D2%AF%D0%BD%D0%B4%D1%81%D1%8D%D0%BD_%D1%85%D1%83%D1%83%D0%BB%D1%8C/ . It includes the 1963, 1966, 1969, 1970, 1971, 1972, 1973, 1978, 1980, 1981, 1983, 1989, and 1990 texts.
- **S6 — archival and legal analyses of the early constitutional record:** https://www.trends.mn/n/8996 and https://www.trends.mn/n/8999 .
- **S7 — original 1992 Constitution and commencement:** official text https://legalinfo.mn/mn/detail?lawId=16960303421141 ; corroborating ratification and effective dates https://pcwcr.princeton.edu/reports/mongolia1992.html .
- **S8 — 1990 party law and electoral operation:** Political Parties Law https://legalinfo.mn/mn/detail?lawId=7145 ; account of party registration and the 1990 elections https://itoim.mn/article/%D3%A9%D0%BC%D0%BD%D3%A9%D1%85-%D1%81%D0%BE%D0%BD%D0%B3%D1%83%D1%83%D0%BB%D0%B8%D1%83%D0%B4%D0%B0%D0%B0%D1%81-%D1%82%D1%8D%D1%81-%D3%A9%D3%A9%D1%80-%D1%81%D0%BE%D0%BD%D0%B3%D1%83%D1%83%D0%BB%D1%8C/1249 .
- **S9 — Parliament operation and institutional history:** https://www.parliament.mn/nn/3929/ (first permanent Baga Hural session on 13 September 1990; the search record was available although direct fetching was JavaScript-blocked), https://www.parliament.mn/en/nn/9421/ , and https://www.parliament.mn/nn/18423/ .
- **S10 — Constitutional Court:** 1992 statute https://legalinfo.mn/mn/detail?lawId=365 ; procedure statute https://legalinfo.mn/mn/detail?lawId=19 ; official history https://constitutionalcourt.mn/%D1%82%D2%AF%D2%AF%D1%85%D1%8D%D0%BD-%D1%82%D0%BE%D0%B2%D1%87%D0%BE%D0%BE%D0%BD/ ; official appointment and operation note https://constitutionalcourt.mn/2026/07/%D0%BC%D0%BE%D0%BD%D0%B3%D0%BE%D0%BB-%D1%83%D0%BB%D1%81%D0%B0%D0%B4-%D2%AF%D0%BD%D0%B4%D1%81%D1%8D%D0%BD-%D1%85%D1%83%D1%83%D0%BB%D0%B8%D0%B9%D0%BD-%D1%85%D1%8F%D0%BD%D0%B0%D0%BB%D1%82%D1%8B%D0%BD/ .
- **S11 — election, party, and electoral-administration statutes:** 1992 Parliamentary Election Law https://legalinfo.mn/mn/detail?lawId=7117 ; election decree https://legalinfo.mn/mn/detail?lawId=6241 ; 2005 Parliamentary Election Law https://legalinfo.mn/mn/detail?lawId=7112 ; 2011 law https://legalinfo.mn/mn/detail?lawId=351 ; 2015 consolidated Election Law https://legalinfo.mn/mn/detail/12178 ; 2019 Parliamentary Election Law https://legalinfo.mn/mn/detail/14869 ; Presidential Election Laws https://legalinfo.mn/mn/detail?lawId=337 and https://legalinfo.mn/mn/detail?lawId=8910 ; Central Electoral Body Law https://legalinfo.mn/mn/detail?lawId=459 ; rejected 2009 amendment https://legalinfo.mn/mn/detail?lawId=101535 . The 1996 and 2005 party-finance texts and the 2007 election amendment were reviewed through official LegalInfo text/search records; no unstable individual URL is asserted for those records here.
- **S12 — President and Government statutes:** President Law https://legalinfo.mn/mn/detail/338 and Government Law https://legalinfo.mn/mn/detail/344 .
- **S13 — referendum and emergency statutes:** 1995 Referendum Law https://legalinfo.mn/mn/detail?lawId=52 ; 2016 replacement Referendum Law https://legalinfo.mn/mn/detail/11704 ; State of Emergency Law https://legalinfo.mn/mn/detail?lawId=433 .
- **S14 — judiciary and judicial governance:** 1993 Courts Law https://legalinfo.mn/mn/detail?lawId=7167 ; 2002 Courts Law https://legalinfo.mn/mn/detail?lawId=90 ; 2012 Courts Law https://legalinfo.mn/mn/detail?lawId=8659 .
- **S15 — Parliament statutes:** https://legalinfo.mn/mn/detail?lawId=11439 , https://legalinfo.mn/mn/detail?lawId=355 , https://legalinfo.mn/mn/detail?lawId=7114 , and the 2004 amendment https://legalinfo.mn/mn/detail?lawId=101282 .
- **S16 — National Human Rights Commission and state audit:** NHRC Law https://legalinfo.mn/mn/detail/360 ; State Audit Law https://legalinfo.mn/mn/detail/491 ; 2013 amendments https://legalinfo.mn/mn/detail?lawId=101883 ; official National Audit Office history https://www.audit.mn/content/detail/45015 .
- **S17 — constitutional amendments and amendment procedure:** invalidated 1999 act https://legalinfo.mn/mn/detail?lawId=100664 ; Constitutional Court record https://legalinfo.mn/mn/detail?lawId=17944812929152 ; 2000/2001 act https://legalinfo.mn/mn/detail?lawId=100663 ; contemporary confirmation of the 2001 completion https://2009-2017.state.gov/j/drl/rls/hrrpt/2002/18255.htm ; 2010 procedure statute https://legalinfo.mn/mn/detail/368 ; 2019 transition provisions https://legalinfo.mn/mn/detail?lawId=14776 ; full amendment reproduction and effective clause https://www.trends.mn/n/9469 .
- **S18 — historical background and direct-presidential-election corroboration:** https://2009-2017.state.gov/outofdate/bgn/mongolia/35753.htm .

## 4. National scope and coding rules

A formal positive requires a generally applicable national rule governing at least one protocol dimension: **(a)** checking institutions, **(b)** selection/representation, **(c)** party–state organization and access, or **(d)** executive selection and continuity. Local quotas, local executives, routine appointments, ministry inventories, annual budgets, technical election administration, and judgments applying pre-existing authority do not independently qualify.

CCP amendments, new constitutions, and interim events are individually dispositioned. Non-CCP statutes are admitted only when their own text supplies qualifying national content. Multiple acts in the same calendar year collapse into one annual event. A ratification that merely completes an earlier act does not create another annual rule. For `RegimeChange`, the year is the formal act year; for `StructuralChange`, the principal year is the year in which a qualifying pair of dimensions became effective, supported by self-executing text or operative evidence.

## 5. Annual formal-event ledger

Each positive year has exactly one annual ID. “Non-event” in the CCP column means that the qualifying legal act is outside CCP's constitutional-event chronology, not that the year lacks a qualifying rule.

| ID | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-MNG-01 | 1949 | Accepted amendment | The Ninth Great Hural act of 19 February introduced universal, equal, direct, and secret elections in place of indirect/open arrangements. It also reorganized national institutions, abolishing the Baga Hural layer and reallocating authority to the Great Hural Presidium. Incomplete and contradictory publication records are disclosed and do not erase the operative act. | S1, S6 |
| RC-MNG-02 | 1953 | Non-CCP | The 3 March act changed the composition and appointment of the national Council of Ministers. Local and administrative inventory components are not the qualifying basis. The primary-text chapter also records later ratification on 3 March 1955; that ratification created no new general rule and no separate 1955 event. | S3, S6 |
| RC-MNG-03 | 1956 | Accepted amendment | The 6 April act changed national executive composition and the Presidium's appointment and removal of ministers on the Council chair's proposal. The separate 14 August amendment to Article 45 concerns local representation only and is not a basis for this positive. | S1, S3, S6 |
| RC-MNG-04 | 1957 | Accepted amendment | The 27 February act changed apportionment; the 3 April act changed national executive composition; and the 6 July decree changed the Great Hural term to four years and related institutions. The 8 July ratifying act collapses into the same annual event. | S1, S3, S6 |
| RC-MNG-05 | 1959 | Accepted amendment | The 1 April and 21 December acts changed the composition of the national Council of Ministers and executive organization. The separate 21 August Article 45 act concerns local representation and is excluded. | S1, S3, S6 |
| RC-MNG-06 | 1960 | Accepted new constitution | The 6 July replacement Constitution directly governed national elections, the legislature, the Presidium, the executive, the judiciary, and the procuratorate. | S1, S4, S5 |
| RC-MNG-07 | 1969 | Non-CCP | The 3/5 July acts extended the national Great Hural term from three to four years. | S5 |
| RC-MNG-08 | 1970 | Non-CCP | The 20 April decrees changed Supreme Court and Prosecutor tenure to four years. | S5 |
| RC-MNG-09 | 1971 | Non-CCP | The 27/30 November act changed the composition rule for the national Presidium. | S5 |
| RC-MNG-10 | 1972 | Accepted amendment | The 28 June act changed the Presidium's chair and vice-chair composition rule. | S1, S5 |
| RC-MNG-11 | 1978 | Non-CCP | The 26 December act extended legislative initiative to the central trade-union and revolutionary-youth bodies and added the Prosecutor. | S5 |
| RC-MNG-12 | 1980 | Non-CCP | The 21 November act fixed the Great Hural at 370 deputies, extended its term to five years, altered executive composition, and created the People's Control Committee system. | S5 |
| RC-MNG-13 | 1981 | Non-CCP | The 29 June act changed Supreme Court and Prosecutor tenure from four to five years. | S5 |
| RC-MNG-14 | 1983 | Non-CCP | The 7 December act created a standing Presidium of the Council of Ministers with national executive authority. | S5 |
| RC-MNG-15 | 1990 | Accepted interim event | The 23 March amendments removed the MPRP's constitutionally leading role, permitted party registration and competition, and altered apportionment, candidacy, recall, and party membership of specified officials. The 10 May amendments and Political Parties Law created the Great Hural/permanent Baga Hural/president system, checking powers, a five-year presidency renewable once, veto, and removal rules. The 11 September adjustments changed appointment and reporting rules. These acts collapse into one annual event. | S1, S5, S8, S9 |
| RC-MNG-16 | 1992 | Accepted new constitution | The Constitution adopted 13 January and effective 12 February established a unicameral, directly elected 76-member legislature; direct presidential election with two consecutive four-year terms; confidence and oversight; emergency checks; judicial governance; and a nine-member Constitutional Court. The 4/8 April Parliamentary Election Law, 8 May Constitutional Court Law, and 1992 Parliament Law supplied implementing national rules. | S2, S7, S10, S11, S15 |
| RC-MNG-17 | 1993 | Non-CCP | The 15 February Presidential Election Law regulated direct presidential selection. The 4 February Courts Law regulated national judicial appointment and governance. The 6 May Government Law and 5/10 June President Law supplied national executive and checking rules. | S11, S12, S14 |
| RC-MNG-18 | 1995 | Non-CCP | The 19 October Referendum Law established national access to policy and constitutional decisions. The 14 November State of Emergency Law allocated declaration, extension, implementation, suspension, and election authority among the president, parliament, and National Security Council. | S13 |
| RC-MNG-19 | 1996 | Non-CCP | The 16 January parliamentary-election amendments changed constituency, selection, campaign, and seat-based public-support rules. The 26 April Political Parties Law amendment added parliamentary-party recall-initiation and recurring quarterly financing of MNT 1 million per parliamentary seat through the parliamentary term. The 26 August Parliament amendment regulated dual parliamentary/executive office and national executive composition. Constitutional Court judgments are operative evidence, not independent formal acts. | S10, S11, S15, S17 |
| RC-MNG-20 | 1997 | Non-CCP | The 6 February Parliament Law and related member/procedure legislation regulated national legislative organization and checking. The 1 May Constitutional Court procedure statute supplied panels, standing, decisions, suspension, and implementation rules. | S10, S15 |
| RC-MNG-21 | 2000 | Non-CCP | The 7 December National Human Rights Commission Law created a national ombudsman-like complaint, investigation, litigation, and reporting institution with distributed nomination and six-year terms. The constitutional text adopted on 14 December is not independently dated to 2000 in this ledger because its veto/signature sequence was completed in 2001. | S16, S17 |
| RC-MNG-22 | 2001 | Accepted amendment | Constitutional amendments adopted 14 December 2000 and published in `Төрийн мэдээлэл` 2000 No. 47 were vetoed and overridden, then completed after presidential signature on 28 May 2001. They regulated parliamentary dissolution and prime-minister selection, open votes, quorum and session length, and dual parliamentary/executive office. The 21 June replacement Parliament Act also qualifies through national checking, dissolution, and internal allocation rules. | S1, S15, S17 |
| RC-MNG-23 | 2002 | Non-CCP | The 4 July Courts Law, effective 1 September, regulated national judicial appointment, General Council governance, and discipline. | S14 |
| RC-MNG-24 | 2003 | Non-CCP | The 3 January State Audit Law established the National Audit Office and independent national public-finance and budget oversight. The official institutional history confirms its creation and operation. | S16 |
| RC-MNG-25 | 2004 | Non-CCP | The 13 May and 21 October Parliament amendments altered national checking, sessions, committees, and suspension of acts during veto review. | S15 |
| RC-MNG-26 | 2005 | Non-CCP | The 28 January Political Parties Law comprehensively regulated registration, competition, party–state separation, and finance. Article 19.1 provided a one-off post-election vote-based payment; Article 19.2 provided MNT 10 million per seat each quarter through the parliamentary term. The 29 December revised Parliamentary Election Law changed national selection to multi-member districts. | S11 |
| RC-MNG-27 | 2006 | Non-CCP | The 12 January Central Electoral Body Law established durable appointment, tenure, independence, and authority over national elections and referendums. The 26 January replacement Parliament Act changed national legislative organization and checking. | S11, S15 |
| RC-MNG-28 | 2007 | Non-CCP | The 26 December parliamentary-election amendment changed national voting access, including removal of the prior provision for citizens abroad. This is substantive access rather than mere administration. | S11 |
| RC-MNG-29 | 2010 | Non-CCP | The 23 December constitutional-amendment procedure statute regulated initiative, public participation, mandatory considerations, voting, and constitutional referendums. | S17 |
| RC-MNG-30 | 2011 | Non-CCP | The 15 December revised Parliamentary Election Law supplied 48 territorial and 28 party-list seats and a five-percent rule for list allocation. Related audit provisions regulated party and candidate financial scrutiny. Direct territorial representation remains part of the selection structure for dimension (b). | S11, S16 |
| RC-MNG-31 | 2012 | Non-CCP | The 7 March Courts Law changed judicial governance, appointment, and independence. The 7 September judicial-governance amendment and 21 December revised Presidential Election Law also qualify through national checking and executive-selection rules. | S11, S14 |
| RC-MNG-32 | 2013 | Non-CCP | The 7 November State Audit amendments altered national audit organization, appointment, and scope. They took effect on 1 January 2014, but the formal-event year remains 2013. | S16 |
| RC-MNG-33 | 2015 | Non-CCP | The 25 December consolidated Election Law directly changed national presidential selection and access. The 9 April referendum amendment and audit amendments may be recorded within this same annual event, but are not needed for the positive. | S11, S13, S16 |
| RC-MNG-34 | 2016 | Non-CCP | The 5 February replacement Referendum Law changed national initiative, franchise, validity, and constitutional-decision procedures. | S13 |
| RC-MNG-35 | 2017 | Non-CCP | The 9 February amendment to the constitutional-amendment procedure added mandatory consultative referendums for specified national political provisions. | S17 |
| RC-MNG-36 | 2019 | Accepted amendment | The 14 November constitutional amendment changed executive, legislative, and judicial powers; party rules; presidential tenure; confidence; audit; and judicial governance. The 20/23 December Parliamentary Election Law changed eligibility, nomination, and mixed selection. The amendment's principal general implementation date is 25 May 2020 and is not backdated for structural coding. | S1, S11, S17 |

## 6. Complete CCP disposition

CCP contains 12 events for Mongolia in the panel. Ten are accepted and two are excluded. Acceptance depends on national qualifying content, not on CCP's event label alone.

| CCP year and type | Disposition | Reason |
|---|---|---|
| 1949 amendment | Accepted; RC-MNG-01 | National direct/secret/equal electoral rules and national institutional reorganization qualify. Publication and procedural disputes are disclosed. |
| 1952 amendment | Excluded | The 29 February changes to Articles 45, 46, and 50 concern local quotas, sessions, and executives only. |
| 1956 amendment | Accepted; RC-MNG-03 | National executive appointment and composition qualify; the local August act is separately excluded. |
| 1957 amendment | Accepted; RC-MNG-04 | Apportionment, national executive composition, and the national legislative term qualify. February, April, and July acts collapse annually. |
| 1959 amendment | Accepted; RC-MNG-05 | National Council of Ministers composition and executive organization qualify; the local August act is separately excluded. |
| 1960 new constitution | Accepted; RC-MNG-06 | The replacement directly governs national selection, executive, legislative, judicial, and prosecutorial institutions. |
| 1972 amendment | Accepted; RC-MNG-10 | The national Presidium chair and vice-chair composition rule qualifies. |
| 1973 amendment | Excluded | District/local administration and local court selection only. |
| 1990 interim event | Accepted; RC-MNG-15 | Party–state separation, political access, selection, executive continuity, and checking rules qualify. |
| 1992 new constitution | Accepted; RC-MNG-16 | The replacement comprehensively governs national selection, checking, executive continuity, and judicial institutions. |
| 2001 amendment | Accepted; RC-MNG-22 | The completed amendment regulates national allocation and checking. Although adopted and published in 2000, the veto/override and 28 May 2001 signature sequence controls the annual formal coding here. |
| 2019 amendment | Accepted; RC-MNG-36 | National executive, legislative, judicial, party, confidence, audit, and presidential-tenure rules qualify. General implementation in 2020 is treated separately. |

## 7. Non-CCP screen

### Accepted non-CCP years

The 26 accepted years outside CCP's constitutional-event chronology are:

```text
1953, 1969, 1970, 1971, 1978, 1980, 1981, 1983, 1993, 1995,
1996, 1997, 2000, 2002, 2003, 2004, 2005, 2006, 2007, 2010,
2011, 2012, 2013, 2015, 2016, 2017
```

Their acts and national qualifying content are specified in the annual ledger. Together with the ten accepted CCP years, they produce 36 formal positives.

### Rejected candidates

| Candidate | Disposition and reason | Sources |
|---|---|---|
| 1955 ratification of the 1953 act | Excluded as a separate annual event: it created no new general rule and collapses into the earlier act's legal history. | S3, S6 |
| 1963 judicial-selection change | Excluded: open election of local judges is local/routine judicial selection, not a qualifying national rule. | S5 |
| 1966 standing-committee legislation | Excluded: organization and parliamentary procedure were not shown to create new checking authority. | S5 |
| 1989 institutional amendments | Excluded: local presidiums, local executives, and local tenure only. | S5 |
| 1997 general Audit Law | Excluded: private/professional audit regulation, not the later national legislative-audit institution. | S16 |
| 1999 constitutional amendments | Excluded because the Constitutional Court invalidated the 24 December act. The 2000 Court proceedings and decision are operative evidence, not a new annual rule. | S10, S17 |
| 2009 parliamentary-election amendment | Excluded: by-election deadlines and technical administration only. | S11 |
| 2015 party-law amendment | Excluded: it added a cross-reference to development-planning legislation without a substantive access or finance change. This does not affect acceptance of the separate 2015 Election Law. | S11 |
| Ministry inventories, annual budgets, appointments, court judgments, and elections under existing rules | Excluded as independent annual acts unless a separate generally applicable national rule is demonstrated. Operative occurrences may still corroborate implementation. | S3–S17 as applicable |

## 8. Structural episodes

### PS-MNG-01 — 1990: de-concentration, high confidence

**Counted pair: (c) party–state organization + (d) executive continuity.**

- **Dimension (c), effective 1990.** The 23 March amendments removed the MPRP's constitutionally leading role and separated specified state personnel from mandatory party affiliation; the 10 May Political Parties Law supplemented this change. Six parties were registered in May 1990, and organizations operated in the July/August national elections. This changed party–state organization independently of the admission of additional representatives (S5, S8).
- **Dimension (d), effective 1990.** On 10 May, the new presidency was to be selected indirectly by the Great Hural for five years with only one renewal. The self-executing tenure limit immediately changed executive continuity. Punsalmaagiin Ochirbat's selection on 3 September corroborates operation but does not supply the effective date (S5, S18).

The process interval is March–September 1990. Both counted dimensions became effective in 1990, so the pair interval is 1990–1990 and the principal year is **1990**. The direction is de-concentration. Confidence is **high** because the legal changes and contemporary operation are both documented.

Two further changes are recorded but are not used to inflate the counted pair. For dimension (a), the permanent Baga Hural actually operated from 13 September 1990, adding a checking institution. For dimension (b), opposition admission and the mixed territorial Great Hural/party-based Baga Hural structure were used in July/August. These additional dimensions reinforce the episode description but do not change its annual coding (S5, S8, S9).

### PS-MNG-02 — 1992: de-concentration, medium-high confidence

**Counted pair: (b) selection/representation + (d) executive continuity.**

- **Dimension (b), effective 1992.** The Constitution and 4 April Parliamentary Election Law replaced the 1990 mixed/two-tier representative arrangement with an all-territorial, directly selected, 76-member unicameral legislature. The 28 June election and Parliament's official history demonstrate implementation in 1992 (S7, S9, S11).
- **Dimension (d), effective 12 February 1992.** Direct presidential selection replaced indirect Great Hural selection, with a limit of two consecutive four-year terms. This rule was self-executing on constitutional commencement. The first direct presidential election in 1993 corroborates operation; it does not move the effective or principal year to 1993 (S7, S11, S18).

The counted process interval is January–June 1992. Both dimensions became effective in 1992, so the pair interval is 1992–1992 and the principal year is **1992**. The direction is de-concentration. Confidence is **medium-high**: the operative interpretation is documented, while the 1993 presidential contest is later corroboration rather than the legal commencement.

The Constitutional Court supplies an additional dimension (a), not needed for the threshold. Its anchors are the 1992 Constitution and 8 May statute; the first members were appointed on 1 July and the final member on 6 July, and the Court's official history confirms operation from 1 July. This additional institution does not create another episode or shift the counted pair (S7, S10).

No artificial alternative endpoint is introduced for either structural episode. In particular, 1993 is corroboration for the direct presidency only.

## 9. Rejected structural windows

| Window | Reason for rejection |
|---|---|
| 1949–1951 | Direct representation and institutional concentration are candidates, but the 1949 publication/procedure records are contradictory and continued Baga Hural activity prevents a clean finding of two independently implemented changes. Rejection is conservative; archival review could revisit it (S6). |
| 1960 | No two new effective dimensions are demonstrated. One-party party–state rule and direct territorial elections predated the replacement Constitution (S4–S6). |
| 1978–1983 | The changes were piecemeal modifications to the same institutions, principally dimension (a), without two new effective dimensions (S5). |
| 1996–1997 | Durable recurring party financing is a possible dimension (c), but evidence of actual payment or appropriation was not found. Court decisions and the 1997 procedure statute operate existing checking authority. No second new dimension is demonstrated (S10, S11, S15). |
| 2001–2003 | Constitutional allocation and audit development remain within one checking/allocation dimension; no second new dimension is demonstrated (S15–S17). |
| 2005–2007 | Multi-member majoritarianism remains direct territorial representation; arithmetic alone does not establish dimension (b). Party finance again lacks actual-payment evidence, and no second new dimension is established (S11, S15). |
| 2011–2012 | Party-list seats and the five-percent threshold require dimension-(b) analysis, but their 2012 implementation is not paired with a second new dimension. Existing party finance is persistence, and actual executive loss of electoral control is not proven (S11, S14). |
| 2015–2016 | Electoral reversion/consolidation lacks a second new effective dimension (S11, S13). |
| 2019 | Principal general implementation occurs on 25 May 2020, outside the panel. No 2019 structural episode may be created by backdating the amendment (S17). |

Party-finance legal mechanisms are sufficient for annual formal coding when their text qualifies. They do not establish a structural dimension without evidence of actual payments or appropriations. More generally, a structural event is not inferred from formal text alone unless the relevant rule is self-executing or operative evidence establishes implementation.

## 10. Annual CSV construction

The MNG rows in `data_clean/regime_structural.csv` use exactly this schema:

```text
iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id
```

It contains exactly 75 ordered rows, one for each year 1945–2019, with `iso3=MNG`. The 36 controlling formal years receive `regime_change=1` and sequential IDs from `RC-MNG-01` to `RC-MNG-36`. All other years receive `regime_change=0` and a blank `regime_event_id`. Only 1990 receives `structural_change=1, structural_episode_id=PS-MNG-01`, and only 1992 receives `structural_change=1, structural_episode_id=PS-MNG-02`; every other structural ID is blank.

Formal act years govern `RegimeChange`, while documented operative years govern `StructuralChange`. The 2001 completion, 2013 act with 2014 commencement, and 2019 amendment with 2020 general implementation therefore remain distinct formal/structural dating decisions.

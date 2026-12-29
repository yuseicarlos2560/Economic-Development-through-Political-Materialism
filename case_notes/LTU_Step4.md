# Lithuania Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. No economic outcome,
V-Dem, Polity, or CHISOLS evidence was used. Elections and alternation are used only
to corroborate that legal rules actually operated.

## 1. Result and continuity

- `RegimeChange = 1` in **26 country-years**: **1978, 1989–2000, 2002–2005,
  2008, 2010–2015, 2018, and 2019**.
- `StructuralChange = 1` in **1990, 1993, 1997, and 2000**, for **PS-LTU-01
  [1989,1990]**, **PS-LTU-02 [1992,1993]**, **PS-LTU-03 [1996,1997]**, and
  **PS-LTU-04 [1998,2000]**. Every effective pair has two different dimensions and
  satisfies `end-start <= 2`.
- CCP covers only **1991–2019**. The chronology has seven events: 1992 new and
  amendments in 1996, 2002, 2003, 2004, 2006, and 2019. The content extract has an
  additional 1990 event, `evntid 3287`, although 1990 is explicitly outside
  chronology coverage. That discrepancy is preserved below and resolved from the
  official restoration instruments; it is neither discarded nor converted into a
  CCP non-event.
- **Continuity.** LTU is one continuous country. The Republic's interwar legal
  continuity is represented by the **1938 Constitution**. Occupation and unlawful
  annexation did not extinguish the Republic de jure, while the Lithuanian SSR's
  1940 and 1978 constitutions supplied the operative order on the territory. The
  11 March 1990 instruments restored the Republic, briefly reinstated the 1938
  Constitution, immediately replaced it with the Provisional Basic Law, and declared
  Soviet constitutions inapplicable. The 1992 Constitution then replaced the
  Provisional Basic Law. These are successive orders within the same LTU series, not
  new panel countries (S3, S6, S8).
- **Union/republic boundary.** All-Union acts are not mechanically copied from USSR
  or RUS. The 1977 USSR Constitution and all-Union reforms are assessed through
  nationally operative Lithuanian instruments. The **20 April 1978 Lithuanian SSR
  Constitution** directly replaced republic rules on the Communist Party's leading
  role, the Supreme Soviet, Presidium, Council of Ministers, courts, candidacy and
  elections, and therefore qualifies (S4). The nationally relevant 1989 sovereignty
  and electoral acts and the 1990–1992 restoration instruments, rather than a
  duplicated all-Union chronology, determine the later events. Pre-1991 CCP absence
  is missing coverage, not evidence that no formal event occurred.

## 2. Named source register

S1 and S2 supply candidates only. Official legal texts decide inclusion and formal
year; institutional records decide operation. Consolidated official texts are used
for amendment histories, while contemporary or version-specific texts determine the
content of the act being coded.

- **S1 — CCP Chronology v6, Lithuania:** local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; coverage begins in 1991, so earlier
  years are outside coverage rather than CCP non-events;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — CCP Content v3, all eight Lithuanian event rows:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with
  `pandas.read_stata(..., convert_categoricals=False)`;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  Carried-forward and imputed fields are not legal proof.
- **S3 — Seimas, official legal construction of restoration:** the 1938 baseline,
  unlawful occupation and annexation, the five 11 March 1990 instruments, and the
  1989–1990 electoral history, [official archive](https://www.lrs.lt/sip/portal.show?p_r=37675&p_t=270397).
- **S4 — Lithuanian SSR Constitution of 20 April 1978:** [official e-Seimas text](https://e-seimas.lrs.lt/rs/legalact/TAD/00ca15b024e611e58a4198cd62929b7a/format/ISO_PDF/);
  [Presidential Library publication record](https://www.prlib.ru/en/item/1418057).
- **S5 — 1989 sovereignty, party and electoral instruments:** Constitutional Court's
  historical collection identifying the 18 May sovereignty act and 7 December Law
  XI-3453 amending Articles 6–7, [official publication](https://lrkt.lt/data/public/uploads/2018/11/konstitucionalizmas-lietuvoje.pdf);
  Seimas's official account of the 29 September 1989 Supreme Soviet Election Law and
  its operation in February–March 1990, [official history](https://www.lrs.lt/sip/portal.show?p_r=38196&p_k=1).
- **S6 — 1990 restoration and national statutes:** Provisional Basic Law, I-14,
  [official text and amendment history](https://e-seimas.lrs.lt/portal/legalActPrint/lt?jfwid=qwqypcyik&actualEditionId=xZMzFpRcGr&documentId=TAIS.45&category=TAD);
  Political Parties and Political Organisations Act, I-606 of 25 September,
  [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.604/NIMlGoVYwy);
  Government Act, I-61 of 22 March, [official amendment record](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.1874).
- **S7 — 1991 constitutional and citizenship instruments:** Constitutional Law on
  the State of Lithuania, I-1051 of 11 February, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.673);
  Citizenship Act, I-2072, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.2348/kPBHDasiSH).
- **S8 — 1992 Constitution and electoral operation:** Constitution adopted by
  referendum 25 October and effective 2 November, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.1890),
  [official English text](https://www.lrs.lt/home/Konstitucija/Constitution.htm);
  Seimas Election Act, I-2721 of 9 July, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.1536);
  Central Electoral Commission's [official 1992 election record](https://www.vrk.lt/lt/1992-m-lietuvos-respublikos-seimo-rinkimai/1992-m-lietuvos-respublikos-seimo-rinkimai);
  Presidential Election Act, I-28 of 22 December 1992, effective 30 December,
  [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.5602).
- **S9 — 1993 constitutional adjudication:** Law on the Constitutional Court, I-67
  of 3 February, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.6034);
  the Court's [17 September 1993 decision](https://www.lrkt.lt/en/court-acts/search/170/ta950/content)
  and [official collections of acts](https://lrkt.lt/en/publications/other-publications/collections-of-acts-of-the-constitutional-court/248).
- **S10 — 1994 institutional and party statutes:** Seimas Statute, I-399 of
  17 February, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.5734);
  Government Act, I-464 of 19 May, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.5807);
  Courts Act, I-480 of 31 May, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.5825);
  Political Parties Act replacement and I-499 amendment, [official text/history](https://e-seimas.lrs.lt/rs/actualedition/TAIS.604/QLqKQKLquO/format/ISO_PDF/).
- **S11 — 1995 State Control Act:** I-907 of 30 May, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.18295);
  [INTOSAI institutional history](https://www.intosaijournal.org/journal-entry/sai-lithuania-celebrates-100-years/),
  which also records Supreme Council accountability from 1990 and is therefore used
  to limit the structural claim.
- **S12 — 1996 national-security and electoral statutes:** Law on the Basics of
  National Security, VIII-49 of 19 December, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.34169),
  [official English text](https://e-seimas.lrs.lt/portal/legalActPrint/lt?jfwid=-1a8e0hzfvo&documentId=TAIS.120108&category=TAD);
  replacement Seimas Election Act, I-1408 of 27 June, [official English text](https://e-seimas.lrs.lt/rs/legalact/TAD/TAIS.31282/);
  [official 1996 election record](https://www.vrk.lt/statiniai/puslapiai/n/rinkimai/seim96/index.html).
- **S13 — 1997 State Defence Council:** Law VIII-209 of 30 April, effective
  14 May, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.38353);
  Government Resolution implementing the Council's 23 May recommendation through a
  Mobilization Commission, [primary-text reproduction](https://www.temidy.lt/teises-aktas/23683);
  President's [official archive](https://archyvas.lrp.lt/adamkus2/files/Prezidentas_LT_preview.pdf),
  documenting a Council meeting on 16 May.
- **S14 — Seimas Ombudsmen:** Law VIII-950 of 2 December 1998, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.69069);
  [official institutional history](https://www.lrski.lt/en/administrative-information/trumpa-istaigos-istorija/),
  recording the Seimas appointment of Ombudsmen on 11 February 1999.
- **S15 — 1999 judicial review and permanent-party financing:** Administrative
  Proceedings Act, VIII-1029 of 14 January, [official text](https://e-seimas.lrs.lt/portal/legalActPrint/lt?jfwid=-bz572937e&actualEditionId=SrNYweCMnX&documentId=TAIS.72290&category=TAD);
  Political Parties and Political Organisations Financing Act, VIII-1020 of
  12 January, [official record](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.75261),
  [official text](https://www.e-tar.lt/portal/li/legalAct/TAR.34A534E125F8);
  Central Electoral Commission Decision 201 of 27 July 2000 distributing subsidies
  for votes to parties and political organizations, [official record](https://www.e-tar.lt/portal/lt/legalAct/TAR.6D8F08B52DC4).
- **S16 — 2000 electoral and party statutes:** replacement Seimas Election Act,
  VIII-1870 of 18 July, [official text/history](https://e-seimas.lrs.lt/rs/actualedition/TAIS.1536/JQWRwzeYWm/);
  Political Parties Act amendment, VIII-1869, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.106103).
- **S17 — 2002 national statutes:** Referendum Act, IX-929 of 4 June,
  [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.169554);
  State of Emergency Act, IX-938, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.169562);
  replacement Citizenship Act, IX-1078, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.187139);
  State Control replacement effective 1 March, [official text/history](https://e-seimas.lrs.lt/portal/legalActPrint/lt?jfwid=o8ivc3slf&actualEditionId=XVjLBqsyOw&documentId=TAIS.18295&category=TAD).
- **S18 — Official constitutional-amendment record:** Central Electoral Commission's
  [complete amendment register](https://lrk.lt/lietuvos-respublikos-konstitucija/pakeitimai-papildymai);
  [1996 Article 47 property amendment](https://lrk.lt/lietuvos-respublikos-konstitucija/pakeitimai-papildymai/47-straipsnio-pakeitimas-nr-i-1390-1996-06-20),
  [1996 Article 119 local-tenure amendment](https://lrk.lt/lietuvos-respublikos-konstitucija/pakeitimai-papildymai/119-straipsnio-pakeitimas-nr-viii-32-1996-12-12),
  [2002 Article 119 local-election amendment](https://lrk.lt/lietuvos-respublikos-konstitucija/pakeitimai-papildymai/119-straipsnio-pakeitimas-nr-ix-959-2002-06-20),
  [2003 Article 84 amendment](https://lrk.lt/lietuvos-respublikos-konstitucija/pakeitimai-papildymai/84-straipsnio-pakeitimas-nr-ix-1378-2003-03-20),
  [2004 Article 57 amendment](https://lrk.lt/lietuvos-respublikos-konstitucija/pakeitimai-papildymai/57-straipsnio-pakeitimas-nr-ix-2344-2004-07-13), and
  [2006 Article 125 central-bank amendment](https://e-seimas.lrs.lt/portal/legalActEditions/lt/TAD/TAIS.274806).
- **S19 — 2004 EU constitutional and party-finance instruments:** Constitutional Act
  on EU Membership and Article 150 amendment, IX-2343, [official English text](https://www.lrs.lt/home/Konstitucija/Constitution.htm);
  Political Parties Act replacement, IX-2072, [official text/history](https://e-seimas.lrs.lt/rs/actualedition/TAIS.604/QLqKQKLquO/format/ISO_PDF/);
  Political Parties and Political Campaigns Funding and Funding Control Act,
  IX-2428, and its subsequent amendment history, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.240788).
- **S20 — 2005 national electoral amendment:** X-397 of 17 November, changing
  candidacy, voting, electoral access and administration, [official text](https://www.e-tar.lt/portal/li/legalAct/TAR.F515B9DC993E).
- **S21 — 2008 electoral and political-competition amendments:** X-1490 of
  15 April, [official text](https://www.e-tar.lt/portal/li/legalAct/TAR.461CF5CFDED9);
  X-1595 of 10 June, changing political-advertising and competition rules,
  [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.322634).
- **S22 — 2010 national electoral, party and finance amendments:** XI-815 of
  18 May, [official text](https://www.e-tar.lt/portal/li/legalAct/TAR.8F5AE6C86B11);
  XI-818 on political parties, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.373024);
  XI-1071 on finance sources and liability, [official text](https://www.e-tar.lt/acc/legalAct.html?documentId=TAR.FB9120ED3DEB&lang=lt).
- **S23 — 2011 party-finance replacement:** XI-1777 of 6 December, revising
  definitions, sources, accounts, expenditure, reporting and control,
  [official text](https://www.e-tar.lt/acc/legalAct.html?documentId=TAR.476DDE36AEBD&lang=lt).
- **S24 — 2012 national electoral and finance amendments:** XI-1939 of 22 March,
  [official record](http://www3.lrs.lt/cgi-bin/preps2?a=420742&b=);
  XI-2099 of 21 June on donation, spending and reporting rules,
  [official text](https://www.e-tar.lt/portal/legalAct.html?documentId=TAR.33BADD3B904B).
- **S25 — 2013 presidential-election and party-finance replacements:** XII-586,
  [official text/history](https://e-tar.lt/portal/lt/legalActPrint?actualEditionId=EhUVPBZFRZ&documentId=TAR.E39827DBDE34);
  XII-615 of 26 November, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.461182).
- **S26 — 2014 electoral and finance amendments:** XII-1069 and XII-1211,
  [official election and finance histories](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.5602),
  [official finance history](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.240788);
  XII-1251, [official finance history](https://e-seimasx.lrs.lt/portal/legalAct/lt/TAD/TAIS.240788/tKyyRySXmr).
- **S27 — 2015 Seimas election amendments:** XII-2052 of 19 November, changing
  constituencies, candidacy, electoral rolls, observers and access,
  [official text](https://www.e-tar.lt/portal/li/legalAct/d1af4e2094d511e5a6f4e928c954d72b);
  XII-1795 on observers only, screened separately, [official text](https://e-seimas.lrs.lt/portal/legalActPrint/lt?jfwid=-14egh2bb8k&documentId=be34c2a0159411e5a3b4e978a14c356f&category=TAD).
- **S28 — 2016 election-cost amendment:** XII-2265 on election expenditure and
  commission remuneration, [official text](https://www.e-tar.lt/portal/li/legalAct/fa2d0ae0f28b11e5989ee743dd0efbb0).
- **S29 — 2018 electoral, party and finance amendments:** XIII-1581 on candidacy,
  [official text](https://www.e-tar.lt/portal/ru/legalAct/6be4f1a0e42111e89acab3ff12d77081);
  XIII-1775 on national electoral rules, [official text](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/f74a0ff102d011e9a017f05dde6559c6);
  XIII-1528, XIII-1579 and XIII-1585 on political-finance rules, and the party-law
  amendment defining parliamentary parties, [official finance history](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.240788),
  [official party-law record](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/2043ea30e99911e89d4ad92e8434e309).
- **S30 — 2019 individual constitutional complaint:** Articles 106–107 amendment,
  XIII-2004 of 21 March, effective 1 September, [official text](https://www.e-tar.lt/portal/legalAct.html?documentId=4a18f140553f11e9975f9c35aedfe438);
  implementing Constitutional Court Act amendment, XIII-2328,
  [official text/history](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.6034);
  the Court's [official decisions register](https://lrkt.lt/en/court-acts/rulings-conclusions-decisions/171),
  which records later adjudication of individual constitutional complaints.

## 3. National scope and special continuity application

Only direct national political access, party competition or continuing-party
finance, national officer selection and tenure, national emergency/decree power,
constitutional adjudication, national electoral administration, and national
parliamentary, audit, ombudsman or judicial checking qualify. Local elections and
mayoral or council tenure, territorial administration, property and monetary rules,
rights without a direct national access/checking component, ordinary procedure,
technical electoral administration, individual appointments, government formation,
annual appropriations implementing existing mechanisms, and failed proposals do not
qualify by themselves.

The 1938 and 1940 constitutions are pre-window baselines and are not redated into
1945. Periodic SSR elections, administrative-district reorganizations, criminal
codes, and all-Union institutional amendments do not create annual LTU events. The
1978 republic replacement is nationally relevant and accepted. In 1989, Lithuania's
own sovereignty, electoral and party amendments supply the national rules. In 1990,
the content-only CCP event is consistent with a restoration, but the official I-12,
I-13 and I-14 instruments establish the actual formal content and year.

## 4. Accepted formal-event ledger

“Outside coverage” is not a CCP non-event. For covered non-event years, S1 records
no CCP constitutional event and the cited national statute supplies the independent
basis. Multiple qualifying acts in one year collapse to one annual ID.

| Event | Year | CCP status | Qualifying national act and direct national content | Sources |
|---|---:|---|---|---|
| RC-LTU-01 | 1978 | Outside coverage | Lithuanian SSR Constitution replaced republic rules on party leadership, Supreme Soviet/Presidium and government authority, courts, candidacy and elections | S1, S4 |
| RC-LTU-02 | 1989 | Outside coverage | Sovereignty constitutional amendments; replacement Supreme Soviet election rules; 7 December Articles 6–7 amendment ended the Communist Party's exclusive constitutional position | S1, S3, S5 |
| RC-LTU-03 | 1990 | Content-only event, outside chronology | Restoration Act, brief 1938 reinstatement and Provisional Basic Law replaced national authority and party rules; Government Act and general party registration/competition statute | S1, S2, S3, S6 |
| RC-LTU-04 | 1991 | Non-event | Constitutional Law on the State supplied republican and electoral fundamentals; replacement Citizenship Act defined the national citizen body relevant to national voting and candidacy | S1, S7 |
| RC-LTU-05 | 1992 | New, evntid 624 | New Constitution and implementation order replaced national access, mixed parliamentary selection, presidency, executive-legislative relations, emergency powers and constitutional adjudication; Seimas and Presidential Election Acts supplied general selection rules | S1, S2, S8 |
| RC-LTU-06 | 1993 | Non-event | Constitutional Court Act implemented composition, standing, jurisdiction and binding review | S1, S9 |
| RC-LTU-07 | 1994 | Non-event | Seimas Statute supplied parliamentary organization and checking; Government Act recast formation, confidence and executive authority; Courts Act recast national judicial appointment and independence; party-registration/governance amendment | S1, S10 |
| RC-LTU-08 | 1995 | Non-event | State Control Act recast the supreme audit institution's status, Seimas accountability, independence and audit/checking functions | S1, S11 |
| RC-LTU-09 | 1996 | CCP amendments excluded; statutes accepted | National Security Act allocated Seimas, President, Government and State Defence Council authority and parliamentary control; replacement Seimas Election Act changed candidacy, list access, administration and 5%/7% exclusion thresholds | S1, S2, S12, S18 |
| RC-LTU-10 | 1997 | Non-event | State Defence Council Act supplied composition, procedure and durable national defence/checking authority | S1, S13 |
| RC-LTU-11 | 1998 | Non-event | Seimas Ombudsmen Act created an independent parliamentary complaint, investigation and reporting check | S1, S14 |
| RC-LTU-12 | 1999 | Non-event | Administrative Proceedings Act created general judicial review of executive administrative acts; financing Act created recurring state-budget subsidies for continuing parties/organizations, disclosure and enforcement | S1, S15 |
| RC-LTU-13 | 2000 | Non-event | Replacement national Seimas election rules and substantive Political Parties Act amendment | S1, S16 |
| RC-LTU-14 | 2002 | CCP local amendment excluded; statutes accepted | Referendum Act recast initiative, calling and administration; State of Emergency Act allocated declaration, command, parliamentary review and temporary special powers; replacement Citizenship Act and supreme-audit status | S1, S2, S17, S18 |
| RC-LTU-15 | 2003 | Amendment accepted | Article 84 required Seimas consent for appointment and removal of the Prosecutor General and recast judicial appointments; Article 118 addressed prosecutorial independence. Article 47 property content is not the basis | S1, S2, S18 |
| RC-LTU-16 | 2004 | Amendments plus statutes | EU Constitutional Act allocated constitutional authority between national institutions and EU law; Article 57 fixed ordinary Seimas election timing and succession after early elections; party-registration and replacement party-finance regimes | S1, S2, S18, S19 |
| RC-LTU-17 | 2005 | Non-event | X-397 broadly changed national candidacy, voting, electoral access and administration | S1, S20 |
| RC-LTU-18 | 2008 | Non-event | X-1490 broadly changed national suffrage/candidacy and electoral administration; X-1595 changed general political-advertising and competition rules | S1, S21 |
| RC-LTU-19 | 2010 | Non-event | XI-815 changed national candidacy and electoral administration; XI-818 changed party organization; XI-1071 changed finance sources and liability | S1, S22 |
| RC-LTU-20 | 2011 | Non-event | XI-1777 recast party/campaign finance sources, accounts, expenditure, reporting and control | S1, S23 |
| RC-LTU-21 | 2012 | Non-event | XI-1939 changed national electoral eligibility; XI-2099 changed donation, expenditure and reporting rules | S1, S24 |
| RC-LTU-22 | 2013 | Non-event | Replacement Presidential Election Act; replacement party/campaign finance and control regime | S1, S25 |
| RC-LTU-23 | 2014 | Non-event | Presidential-election and general party/campaign-finance amendments XII-1069, XII-1211 and XII-1251 | S1, S26 |
| RC-LTU-24 | 2015 | Non-event | XII-2052 changed national constituency, candidacy, electoral-roll, observer and access rules | S1, S27 |
| RC-LTU-25 | 2018 | Non-event | XIII-1581 and XIII-1775 changed national candidacy and electoral rules; party-law and political-finance amendments changed continuing-party definitions, sources, reporting and control | S1, S29 |
| RC-LTU-26 | 2019 | Amendment accepted | Articles 106–107 created individual constitutional complaint and strengthened the effect of review; implementing Court Act and party-finance amendments collapse into the same annual event | S1, S2, S19, S30 |

All other years are formal zero, including **2001, 2006, 2007, 2009, 2016 and
2017** in the covered period.

## 5. Complete CCP-event disposition

| CCP year/event ID | Disposition and official legal reason |
|---|---|
| 1990 / 3287, content-only and outside chronology | **Accepted — RC-LTU-03.** The content event is preserved despite missing chronology coverage. Official I-12, I-13 and I-14 establish restoration, brief 1938 reinstatement and the Provisional Basic Law, which directly replaced national authority (S2, S3, S6). No date correction is needed. |
| 1992 / 624, new | **Accepted — RC-LTU-05.** The referendum Constitution and implementation order replace national access and institutional authority (S8). |
| 1996 / 2529, amendment | **CCP amendments excluded; annual positive through separate statutes — RC-LTU-09.** I-1390 concerns property acquisition; VIII-32 extends municipal-council tenure. Neither is national political access or authority. VIII-49 and I-1408 independently qualify (S12, S18). |
| 2002 / 2530, amendment | **CCP amendment excluded; annual positive through separate statutes — RC-LTU-14.** IX-959 changes municipal-council eligibility and tenure only. Referendum, emergency, citizenship and audit statutes independently qualify (S17, S18). |
| 2003 / 2531, amendment | **Accepted — RC-LTU-15.** Article 84 adds Seimas consent to Prosecutor General appointment/removal and recasts national judicial appointments. The property amendment is not the qualifying component (S18). |
| 2004 / 2532, amendment | **Accepted — RC-LTU-16.** The EU Constitutional Act allocates national institutional authority; Article 57 fixes ordinary Seimas election timing and the sequence after early elections (S18, S19). |
| 2006 / 2533, amendment | **Excluded.** X-572 concerns Bank of Lithuania monetary powers and board terminology, not national political access or authority. The year's screened electoral-procedure amendment supplies no substantive replacement selection/access rule (S18 and rejected-candidate table). |
| 2019 / 10206, amendment | **Accepted — RC-LTU-26.** XIII-2004 creates individual constitutional complaint and strengthens the legal effect of Constitutional Court review (S30). |

Thus all eight content-file rows and all seven chronology events are adjudicated.
Six chronology event years are positive through the CCP act itself or separate
statutes; 2006 is zero.

## 6. Additional pre-1991 and non-CCP candidates/rejections

| Candidate/window | Determination |
|---|---|
| 1938 Constitution; 1940 Lithuanian SSR Constitution | Pre-window legal-continuity and operative baselines, not redated into 1945 (S3, S4) |
| 1945–1977 all-Union amendments, SSR elections, administrative-district and ministry changes | No verified new national political rule beyond the operative 1940 baseline. Territorial administration, ordinary procedure and implementation under existing institutions are excluded; the 1978 republic replacement is assessed separately (S4) |
| 1977 USSR and later all-Union reforms | Not mechanically assigned to LTU. Nationally relevant republic acts in 1978 and 1989–1992 determine the annual series (S4–S8) |
| 1988 language and public-life legislation | Language/cultural policy without direct national access or checking content; no annual event |
| 1990 state name, coat of arms and flag | Renaming/symbols alone excluded; restoration, provisional, government and party acts supply RC-LTU-03 (S3, S6) |
| 1991 January Soviet aggression and individual leadership changes | Operative context and succession under existing rules, not new formal acts. The Constitutional Law and Citizenship Act supply RC-LTU-04 (S7) |
| 1992 Constitutional Act on Non-Alignment | External alignment alone is not the basis for the annual event; Constitution and Seimas Election Act qualify (S8) |
| 1993–1994 local-government and routine judicial/administrative measures | Subnational and routine content excluded; Constitutional Court, Seimas Statute, Government, Courts and party acts qualify (S9, S10) |
| 1995–1996 State Control as a structural transformation | Accepted formally, but accountability to the Supreme Council already existed from 1990. It is not used as an independent new structural capacity without a demonstrated effective transfer (S11) |
| 1996 CCP Article 47 and Article 119 | Property and local-council tenure only, expressly excluded (S18) |
| 1997 VIII-438 electoral-administration amendment | Narrow commission/administration adjustment, not a new general selection/access rule. VIII-209 supplies the positive year (S13) |
| 1998 routine electoral-technical amendments | Not an independent basis; the Ombudsmen Act supplies RC-LTU-11 (S14) |
| 1999 annual party-subsidy appropriation | Implementation of the financing Act, not a second formal event; the 2000 VRK distribution is operative evidence (S15) |
| 2000 annual budgets and government alternation | Appropriation and alternation under existing rules, not a new formal event (S15, S16) |
| 2001 commencement of administrative courts | Operative implementation of the 1999 Act, not another formal event. It is considered only as dimension (a) for structure (S15) |
| 2002 Article 119 and European Parliament election rules | Local and supranational selection are outside the national test; national referendum/emergency/citizenship/audit statutes qualify (S17, S18) |
| 2003 Article 47 property amendment | Property/economic content excluded; Article 84 supplies the qualifying component (S18) |
| 2004 European Parliament election rules | Supranational office selection excluded; the EU Constitutional Act, Article 57 and national party statutes qualify (S18, S19) |
| 2006 Article 125 and X-826 electoral-procedure amendment | Central-bank/monetary content is excluded. X-826's appellate/procedural consolidation does not establish a substantive new national selection rule; 2006 is zero (S18) |
| 2007–2009 narrow definition, observer and technical election amendments | Technical administration and definitions are not accepted independently. The broad 2008 electoral and political-advertising changes qualify; 2007 and 2009 remain zero after screening |
| 2010–2014 European Parliament election provisions | Supranational selection excluded; national Seimas, presidential, party and finance provisions qualify separately (S22–S26) |
| 2015 XII-1795 observer-only amendment | Narrow observer administration excluded; XII-2052 supplies the year's substantive electoral event (S27) |
| 2016 XII-2265 | Election expenditure and commission remuneration are technical administration, not substantive selection/access; zero year (S28) |
| 2017 routine electoral, judicial and party administration | No qualifying new general national political rule identified after screening; zero year |
| 2018–2019 failed constitutional referendums and proposals | Failed citizenship and other proposals are excluded. The enacted 2018 statutes and XIII-2004 supply the positive years (S29, S30) |
| All later elections, court judgments, appointments, party-subsidy amounts and annual budgets | Operation under existing rules only. They are used as operative corroboration where expressly identified, not new annual formal events |

## 7. Accepted StructuralChange episodes

Each episode has independently demonstrated legal anchors and operative evidence.
Election results corroborate rules but do not supply a dimension by themselves.

### PS-LTU-01 — process [1989,1990], effective pair 1989–1990, principal year **1990**

**Direction:** party-state separation and independent, competitive territorial
representation. **Confidence:** high.

- **(c) End of ruling-party monopoly — legal anchor:** 7 December 1989 Law XI-3453
  amended Articles 6–7 and removed the Communist Party's constitutionally exclusive
  leading role (S5).
- **Effective date and operative evidence:** **December 1989**, when plural party
  activity was legally possible. Competing Communist, Sąjūdis-backed, social-democratic,
  Christian-democratic and other candidates subsequently participated; that operation
  corroborates, rather than creates, the party-state change (S3, S5).
- **(b) Direct competitive territorial representation — legal anchor:** the
  29 September 1989 Supreme Soviet Election Law introduced 141 single-member
  constituencies, universal direct secret selection and real candidate competition
  in place of the prior Soviet selection arrangements (S5).
- **Effective date and operative evidence:** **24 February–10 March 1990**, when the
  law was administered and competing candidates and movements actually sought and won
  mandates. The Seimas archive records the new Supreme Council's composition and its
  subsequent restoration authority (S3, S5).
- **Threshold:** `1990-1989 = 1`; the principal year is **1990**. The March
  restoration supplies additional dimension (a) evidence, but the same transition is
  not counted again in 1991.

### PS-LTU-02 — process [1992,1993], effective pair 1992–1993, principal year **1993**

**Direction:** mixed—party-list exclusion and changed representative dependence
alongside a new constitutional check. **Confidence:** high.

- **(b) Mixed representation and party-list exclusion — legal anchors:** the 1992
  Constitution and I-2721 replaced the 1990 single-member model with single-member
  territorial mandates plus a multi-member party-list constituency, candidate
  preferences and a nationwide list-exclusion threshold (S8).
- **Effective date and operative evidence:** **25 October and 8 November 1992**, when
  the mixed rules and list access rules operated and the new Seimas was selected
  (S8). This concerns representative selection and party access, not seat shares.
- **(a) Constitutional adjudication operating — legal anchors:** Constitution
  Articles 102–107 and I-67 created the Constitutional Court, standing and binding
  review of national legal acts (S8, S9).
- **Effective date and operative evidence:** **17 September 1993**, when the Court
  issued its decision on the dissolution of Vilnius City Council. The official act
  and the Court's collections establish actual exercise of the new jurisdiction
  (S9).
- **Threshold:** `1993-1992 = 1`; principal year **1993**. A 1992 endpoint based only
  on promulgation is rejected because the Court had not yet operated. Using the first
  judicial working session rather than the 17 September decision leaves the year
  unchanged.

### PS-LTU-03 — process [1996,1997], effective pair 1996–1997, principal year **1997**

**Direction:** mixed—stronger national-security checking alongside tightened party
access to representative mandates. **Confidence:** medium-high.

- **(b) Party-list exclusion — legal anchor:** I-1408 increased the national party
  threshold from 4% to 5% and introduced a 7% coalition threshold for participation
  in multi-member mandate allocation, while retaining territorial single-member
  selection and candidate preferences (S12).
- **Effective date and operative evidence:** **20 October and 10 November 1996**,
  when the Central Electoral Commission administered these rules in the Seimas
  election (S12). The dimension rests on direct legal exclusion from mandates, not
  arithmetic seat totals.
- **(a) National-security allocation and checking — legal anchors:** VIII-49 assigned
  Seimas, President, Government and State Defence Council authority, including
  parliamentary control of armed forces and security institutions; VIII-209 supplied
  the Council's composition, procedure and functions (S12, S13).
- **Effective date and operative evidence:** **May 1997**. The specific Council Act
  entered into force on 14 May; the President's archive records a meeting on 16 May,
  and a Government Resolution implemented the Council's 23 May recommendation by
  creating a Mobilization Commission (S13). This demonstrates operation of the new
  institutional framework, not a routine appointment.
- **Threshold:** `1997-1996 = 1`; principal year **1997**. Treating VIII-49 alone as
  fully operative in December 1996 would yield a **1996 alternative**, but the coding
  uses the specific Council statute and documented decisions to avoid relying on
  formal text without operation.

### PS-LTU-04 — process [1998,2000], effective pair 1999–2000, principal year **2000**

**Direction:** stronger parliamentary administrative checking and mixed durable
multiparty public-finance integration. **Confidence:** medium-high.

- **(a) Seimas Ombudsmen operating — legal anchor:** VIII-950 created independent
  Ombudsmen appointed by the Seimas with complaint investigation, recommendations,
  institutional reporting and follow-up powers (S14).
- **Effective date and operative evidence:** **11 February 1999**, when the Seimas
  appointed the Ombudsmen under the Act. The institution's official history records
  the appointment and subsequent complaint-handling work (S14).
- **(c) Durable permanent-party public financing — legal anchor:** VIII-1020 created
  recurring state-budget subsidies allocated under legal rules to continuing parties
  and political organizations, with financing, reporting and control requirements
  (S15).
- **Effective date and operative evidence:** **27 July 2000**, when Central Electoral
  Commission Decision 201 actually determined and distributed the subsidy amounts
  for votes to the continuing organizations (S15). This was rule-based organizational
  support, not a one-off candidate reimbursement. Direction is mixed: multiparty
  integration into public finance alongside reduced discretionary private capture.
- **Threshold:** `2000-1999 = 1`; principal year **2000**. A **1999 alternative**
  using the financing Act's entry into force is possible, but the principal coding
  conservatively uses the documented distribution. Continuing subsidies after 2000
  are persistence and cannot create rolling episodes.

## 8. Rejected structural windows

| Window | Determination |
|---|---|
| 1945–1977 | Pre-window and Soviet baselines plus administration do not demonstrate two new effective dimensions (S4) |
| 1978–1988 | The replacement constitution restates party-state arrangements and formal institutions; no independent representation transformation or second effective dimension is shown (S4) |
| 1990–1992 restoration after the competitive election | PS-LTU-01 captures the party-state/representation threshold. Restoration and independence consolidate dimension (a), not another rolling episode (S3, S6) |
| 1994–1996 audit and institutional reforms | Government, judicial and audit reforms are dimension (a) at most. Existing Supreme Council audit accountability from 1990 prevents treating the 1995 Act alone as a new effective structural transfer; no second dimension is established (S10, S11) |
| 1997–1998 post-Council reforms | Council and Ombudsmen operation is dimension (a); no new (b), (c) or (d) pair until the separately documented party-finance episode (S13–S15) |
| 1999–2001 administrative courts and party finance | Administrative review is dimension (a), but the Ombudsman + permanent-finance threshold had already been reached in 2000. Existing subsidies and earlier checking cannot be recycled into another episode (S14, S15) |
| 2002–2004 emergency, referendum, prosecutorial and EU reforms | Emergency and interbranch checking remain dimension (a). Citizenship access and a fixed election date are not automatically independent representation or a new capacity to control rulers; no different second dimension (S17–S19) |
| 2005–2008 electoral and campaign reforms | Candidacy, voting, bribery and advertising regulation do not establish a changed representative relationship or opposition exclusion. No new permanent-party integration or operative second dimension (S20, S21) |
| 2009–2012 electoral and finance amendments | Formal access/administration changes are not automatically dimension (b); adjustments to an existing permanent-finance regime are not a new (c). No supported pair (S22–S24) |
| 2013–2015 presidential, party-finance and constituency reforms | Repeated checking remains (a), existing finance remains (c) only as persistence, and constituency arithmetic alone is not (b). No episode (S25–S27) |
| 2016–2018 technical electoral and finance changes | Cost/remuneration and administration do not establish representation. Continuing party subsidies are persistence, not a new episode (S28, S29) |
| 2019 individual constitutional complaint | A materially expanded constitutional check supplies dimension (a) only. The same amendment's legal-effect provision is not relabelled as a second dimension; no other effective dimension is demonstrated (S30) |
| All routine elections, alternation, court decisions and party-finance amounts | Operation under existing rules corroborates capacity only; it does not create a new dimension or move a threshold |

## 9. Annual-file construction and validation

The LTU rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows, 1945–2019, with schema
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.

- Formal positives carry sequential IDs **RC-LTU-01 … RC-LTU-26**; formal zeros have
  empty `regime_event_id`.
- Structural IDs appear only in principal years: **PS-LTU-01 in 1990**, **PS-LTU-02
  in 1993**, **PS-LTU-03 in 1997**, and **PS-LTU-04 in 2000**. All other structural
  cells and IDs are zero/empty.
- Formal years use promulgation or formal entry into force. Structural years use
  operative implementation. The 1992 constitutional event is not moved to the 1993
  Court decision; the 1998 Ombudsman and 1999 financing Acts are formally dated
  separately from their operative evidence.
- A formal one records a new national political rule; a structural one records the
  second effective dimension of the specified episode. Persistence is not coded
  annually, and neither variable is a democracy score.
- Validation on the deliverable checks the six-column schema, row order, one ISO3,
  unique country-years, binary flags, sequential IDs, zero-row empty IDs, reported
  counts, all eight CCP dispositions, named sources on every accepted row and
  dimension, and all four effective pairs satisfying `end-start <= 2`.

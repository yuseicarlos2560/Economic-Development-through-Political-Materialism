# Albania (ALB) Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status:** calibration pending user review. The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel.

## 1. Continuity and result counts

ALB is one continuous country throughout 1945–2019. The postwar Anti-Fascist National Liberation Council and provisional government supply the starting baseline. The 14 March 1946 Statute of the People's Republic, the substantially revised 1950 text, the 28 December 1976 socialist constitution, the 29 April 1991 Law on Major Constitutional Provisions (an interim order, not a new panel country), and the 28 November 1998 Constitution are successive legal orders within that same series. The 1990–91 transition and the 1991 provisional order changed the legal baseline without changing the country.

**Counts:** 75 annual rows; **32 RegimeChange years** (13 accepted CCP event years and 19 additional qualifying years); **5 StructuralChange episodes**, with principal years **1946, 1991, 1992, 2009, and 2017**. Formal IDs are RC-ALB-01 through RC-ALB-32. Structural IDs are PS-ALB-01 through PS-ALB-05.

The four early CCP rows 1953, 1954, 1955 and 1983 are not accepted: their content is imputed and the available primary legal record did not establish a qualifying national rule. This is an evidence limitation for user review, not an inference from a CCP non-event.

## 2. Named source register

- **CCP:** `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`. The supplied 75-year chronology and all 17 content rows were used; full CCP files were not reloaded.
- **PARL:** Kuvendi, [official parliamentary history](https://parlament.al/kuvendi/historiku).
- **C1946:** [Statute of the People's Republic, 14 March 1946, primary-text reproduction](https://www.crteducazione.org/wp-content/uploads/2025/02/STATUTI-I-ASAMBLESE-KUSHTETONJE%C2%A6eSE-1946.pdf).
- **C1950:** [1950 revised constitution, GLOBALCIT primary-text reproduction](https://data.globalcit.eu/NationalDB/docs/ALB%20Constitution%20of%20the%20People's%20Republic%201946_ORIGINAL%20LANGUAGE.pdf).
- **E1958:** [Law 2624, 17 March 1958, identified in the official-law literature review](https://www.academia.edu/78702166/BAZA_DHE_KONCEPTET_KUSHTETUESE_N%C3%8B_VENDIMMARRJET_MBI_SISTEMIN_QEVERIS%C3%8BS).
- **E1966:** [Law 4121, 17 March 1966, legal reference](https://academicus.edu.al/nr9/references/Academicus-MMXIV-9-235-247.html); [IRI 1991 report reproducing Law 7423 and its repeal of Law 4121](https://www.electionpassport.com/files/1991-IRI-Report.pdf).
- **C1976:** [Law 5506, 28 December 1976, GLOBALCIT primary-text reproduction](https://data.globalcit.eu/NationalDB/docs/ALB%20Kushtetuta%20e%20Republikes%20Socialiste%20Popullore%20e%20Shqiperise%201976.pdf).
- **L1990A:** [Law 7423, 13 November 1990, QBZ](https://qbz.gov.al/pdf/28fcc9325735e24ebc5c1e27d2ab58a6960f1aeb42ea3ffebe8c1f667e399116.pdf).
- **L1990B:** [Decree 7442, 17 December 1990, QBZ](https://qbz.gov.al/pdf/67b2916ae968b27812932560951bd5fb3b442fb30b1433363df58a93e96783a9.pdf).
- **L1991A:** [Law 7491, 29 April 1991, QBZ](https://qbz.gov.al/pdf/a6547879086dda2f1e15a1854a271b15f0e50e56f3e07ca85c131bd574cffa78.pdf).
- **L1991B:** [Law 7502, 25 July 1991, QBZ](https://qbz.gov.al/pdf/f311c0d7024d155399cb016b4e6956ec8cdcedf0123a952da1549733b6a3db97.pdf).
- **L1992:** QBZ acts [7555](https://qbz.gov.al/pdf/90028541b6d3e70a56781d031f642f4bd3fbd705947969ba5ad50e331e66a2a6.pdf), [7556](https://qbz.gov.al/pdf/823def8369a26d362499c3a14194b6a9614e5cd7fb82922d567f6e5a086736fe.pdf), [7558](https://qbz.gov.al/pdf/f4bd6e0015053b3cd78c6e2cf5af718d9ffdfa5f21a96c5c7de6f6f5a16851b1.pdf), [7561](https://qbz.gov.al/pdf/5c1d77f1a00b1677c67a905e2a047e64ba8697a570df042f2eae5be8040763b9.pdf), [7591](https://qbz.gov.al/pdf/11f3b3fade7c16ec6bdcff647adbe52d5c6c0edc30ceb83973bed5ffd79f2466.pdf), [7596](https://qbz.gov.al/pdf/aae58c5cf31b69636ae04929f868310e06d4ba0ba526b0b8cf6da4283f6fd9fd.pdf), and [7597](https://qbz.gov.al/pdf/95e0013618f7216f7cbd7bee5619117157b866e3fe3e7587d5714ad85d1e8edf.pdf).
- **L1993:** [Law 7692, 31 March 1993, QBZ](https://qbz.gov.al/pdf/81dc7577f0d191a9df9a272af3f3fb3d672927a056ece0afa3ef47b55a762149.pdf).
- **L1994:** [Law 7818, 21 April 1994, QBZ](https://qbz.gov.al/pdf/459c388477d29e03e0830b3809cb2da167ff383e30bf1259df5e2e43f3982ed1.pdf).
- **L1995:** [Law 7949, 14 June 1995, QBZ](https://qbz.gov.al/pdf/7b058afc4045156a4fff09602b8ca7d6e26875c7f37077c81a6ad58234322cb5.pdf).
- **L1996:** QBZ acts [8055](https://qbz.gov.al/eli/ligj/1996/02/01/8055), [8119](https://qbz.gov.al/eli/ligj/1996/07/09/8119), and [8144](https://qbz.gov.al/eli/ligj/1996/09/11/8144).
- **L1997:** QBZ acts [8194](https://qbz.gov.al/pdf/15e130b1dc36d5baf32cba0b2fc65aa2c0fab5c40df46da48505a9fedbabd998.pdf), [8199](https://qbz.gov.al/pdf/cc78c6cb69d395e7bbd703d0a3f80934692b26d129498bc3bc508586f23e0d6c.pdf), [8234](https://qbz.gov.al/pdf/084398a8a0b3f4eb150f12be95a4606cfe883c78a2525d13be8800dd4246d041.pdf), [8235](https://qbz.gov.al/pdf/5abeb6e85bd31af6fea83aa0ce8e5e4291762879a3e00e99ebfecacf9692a60a.pdf), [8236](https://qbz.gov.al/pdf/ced900b2db701b87c07dee07c0c396b9c486d4e1a479425c2d9d9e3e8ace96a8.pdf), [8257](https://qbz.gov.al/pdf/0a5659140de1795f5af74fd10d53b8685f434c8bb26c321a89f4f3bfa9a2c672.pdf), [8266](https://qbz.gov.al/pdf/9172fd84eafc14112c34b04e79ea0089cf2e8d629f41055bee4a086175e86ae2.pdf), and [8270](https://qbz.gov.al/pdf/b1938242c2213b450ba93c50300e766792ed142f9d8f2a0b2433464d1902826b.pdf).
- **L1998:** QBZ acts [8324](https://qbz.gov.al/pdf/48515db5f170dbc822d48c568d1c96932220b8ea5c647d8fef31ef1ceb8a0707.pdf), [8373](https://qbz.gov.al/pdf/87c07feabd87cfa5e411fa03169708fa8929fb6cc6f2312b2c69640af21500d4.pdf), and [8417](https://qbz.gov.al/pdf/44be78b1889be89557d35998a26368986ad723e7fa3531a895d73dccefe00db9.pdf).
- **L1999:** [Law 8454, 4 February 1999, QBZ](https://qbz.gov.al/pdf/2bd128892d6e60f231304c6e15b55fd70027edab9c1935645e3d343e5c05068a.pdf).
- **L2000:** QBZ acts [8577](https://qbz.gov.al/pdf/d869b3397e3700a6fe02c4379574b8ab2a7b20d5ee2274121fe140dc279ea9fc.pdf), [8580](https://qbz.gov.al/pdf/47db37939a9d865770e319bad7beb0cc95c434de3bba73fcdad8503eba9ea048.pdf), [8588](https://qbz.gov.al/pdf/fa13670293c6571e8e33fac5ec56a13a020c0631e58cefa2aaf803c312a10dd7.pdf), [8599](https://qbz.gov.al/pdf/0c0aadc13d04a3c7e4beb034f8dce87336441cbf86dbf6735f7b92b6d1fe64b7.pdf), and [8609](https://qbz.gov.al/pdf/aca4044197a9f6d1b2e91b751404c09835e1dfc641e397d859929239fb84147d.pdf).
- **L2001:** [Law 8811, 17 May 2001, QBZ](https://qbz.gov.al/pdf/8cce57c3f7258791d0c6bf7002a98f4fce635237ab905f09a241377fda95495c.pdf).
- **L2003:** [Law 9087, 19 June 2003, QBZ](https://qbz.gov.al/pdf/5179057d1fec7beba4d59a4cfbc9f11f77cb4b19ba5e91b17ada3729627bc343.pdf).
- **L2004:** [Law 9297, 21 October 2004, QBZ](https://qbz.gov.al/pdf/1840021886f44b03c5ef98006d0866b926aacd68ec73c337d01b6fd46c77736f.pdf).
- **L2005:** QBZ acts [9341](https://qbz.gov.al/pdf/0fd5861d006d34e6c7b8d2868c57f03badba3de8e788205fc49d9e408ac5af45.pdf), [9371](https://qbz.gov.al/pdf/e7da33d9b0df2b48c8233d33f27591c0c40ce6452381ea035c4fb72bd4a7f9b5.pdf), and [9448](https://qbz.gov.al/pdf/618a182895a9488398a3539ac7461e70a13e84aaf4a0e25d0ad771594fa6f498.pdf).
- **L2006:** [Law 9452, 2 February 2006, QBZ](https://qbz.gov.al/pdf/b624f4d2073c9005cd351416829d54e58ed58cda3e0340d9aed27a7fbc180906.pdf).
- **L2007:** QBZ acts [9675](https://qbz.gov.al/pdf/3a823cd1151a42b5853911396b0dfafde3cc45d31284627c196c6d44b776468f.pdf) and [9676](https://qbz.gov.al/pdf/9a214387b4a3cd5f8b55eeeaf50dd0cdca5df51d6adf12b1bec926c2dd304a69.pdf).
- **L2008:** QBZ acts [9904](https://qbz.gov.al/pdf/09db00f6bfad2e974136dd224e5795670a02296905ff7e935548310baf2679b2.pdf) and [10019](https://qbz.gov.al/pdf/1d28e5f3a51929e0ebccb8c2806d49f170c519ed19ca60858d1242bfd5f8947b.pdf).
- **L2011:** [Law 10374, 10 February 2011, QBZ](https://qbz.gov.al/pdf/9d0e46a740ec85c4a8d8d12b857e8a6a289a19cb5066e7bb8ee1b351b4ce1a6c.pdf).
- **L2012:** QBZ acts [88/2012](https://qbz.gov.al/pdf/705cbe73425242b210a006ba25b1047e9a8a6739d893edd3fabda9c55de4f31a.pdf) and [74/2012](https://qbz.gov.al/pdf/c24a46ebf2f6a9f90889a90235571c3ec3e9f45a2b5672bd2874a627bf98bc3d.pdf).
- **L2013:** [Law 151/2013, 30 May 2013, QBZ](https://qbz.gov.al/pdf/dec2e7452f0cd4081f3ab2b371410c7d6300870f825842d7609a45ab80b99daa.pdf).
- **L2014:** QBZ acts [17/2014](https://qbz.gov.al/pdf/6131a5c5e48a978b61364aac5d023a6f7f15869a33d328e2ae16832def60738b.pdf), [125/2014](https://qbz.gov.al/eli/ligj/2014/09/25/125), [101/2014](https://qbz.gov.al/pdf/cce3868e377b91aaf8e3beb7d8058d3616f822532526de425c1e7f96f7a5fd48.pdf), [155/2014](https://qbz.gov.al/pdf/e31338e7dc2b1cea43c2eb0e084962e7912de5d870c7602130aaffabbab6d3ad.pdf), and [177/2014](https://qbz.gov.al/pdf/5b9341789d781c075b8d2f5eaba62705fb8256ac0c4f07bdb03fc475ebf2a089.pdf).
- **L2015:** [Law 137/2015, 17 December 2015, QBZ](https://qbz.gov.al/pdf/11ddd967694d62290cfd059f50196006bea6b791b31298dab3ac5d1bcedb84e6.pdf).
- **L2016:** QBZ acts [76/2016](https://qbz.gov.al/pdf/df5c2e70d43285263ea30bbe1c34f303bab7584c2d799e59dfd7ef395d301431.pdf), [84/2016](https://qbz.gov.al/pdf/68b26873f06d8f80ec9072e8427757e83457980e8bb58abb9cdef93cceaa1a68.pdf), [95/2016](https://qbz.gov.al/pdf/86cec7100f05b3415c8ceff85ee4c717e0e3f5d3a084f11be2beaf6f168b32a2.pdf), [96/2016](https://qbz.gov.al/eli/ligj/2016/10/06/96-2016), [97/2016](https://qbz.gov.al/eli/ligj/2016/10/06/97-2016), [98/2016](https://qbz.gov.al/eli/ligj/2016/10/06/98-2016), [99/2016](https://qbz.gov.al/pdf/01178289395090bee7fececd9e293f3431d73696ce53afebc7e1c85e397b9e34.pdf), and [115/2016](https://qbz.gov.al/pdf/c6b45146df77f4e545ffb9ef3fc5baf40d0875333466646f8abae1b63f836d8d.pdf).
- **L2017:** [Law 90/2017, 22 May 2017, QBZ](https://qbz.gov.al/pdf/bae1c243c64b2655999132931c928ef44c86d9aec7b35678664c1e0ec676851c.pdf).
- **L2019:** [Law 47/2019, 18 July 2019, QBZ](https://qbz.gov.al/pdf/ed243b640604f62d50d1de9c8671fb78f9ae19b3bac635a0514748876e655aed.pdf).
- **INST1992:** Constitutional Court, [official history](https://gjykatakushtetuese.gov.al/historiku-i-gjykates-kushtetuese/) and [Decision 3, 13 July 1992, QBZ](https://qbz.gov.al/pdf/5400c4dc99abe75a23486f889d86c5f60433d06c49d16561cb13b2cae07a712c.pdf).
- **INST2000:** People's Advocate, [official institutional history](https://www.avokatipopullit.gov.al/en/about-us/about-us-details) and [2001 annual report](https://www.avokatipopullit.gov.al/media/manager/website/reports/RAPORTI%202001.pdf).
- **INST2009:** Central Election Commission, [Decision 602, 1 August 2009, final election results, QBZ](https://qbz.gov.al/pdf/075da909cebafcc8c9229c15a39bf54d349dafea5dd8b7099a06e2e66cfad92e.pdf).
- **INST2017:** Special Appellate College, [official role and jurisdiction](https://kpa.al/rreth-nesh/roli-dhe-pergjegjesite/); State Advocate/ECHR record, [creation and staffing of both vetting bodies in June 2017 and first case in 2018](https://www.avokaturashtetit.gov.al/wp-content/uploads/2024/07/CESHTJA-VALBONA-BALA-KUNDER-SHQIPERISE.docx).
- **FIN1997:** [Council of Ministers Decision 59, 3 February 1997, allocation to political parties for January–March, QBZ](https://qbz.gov.al/pdf/d5500e2902399af1bb7e776024ee16a924659253e76bff37caa02296634a8664.pdf).
- **HIST1970:** Keefe et al., [Area Handbook for Albania, Library of Congress](https://www.gutenberg.org/cache/epub/32129/pg32129-images.html), used only as secondary corroboration of the exclusive 1945 Democratic Front candidate slate and the operation of the pre-1990 order.

No economic outcome, V-Dem, Polity or CHISOLS evidence was used.

## 3. National-scope application

Accepted acts directly change national voting or candidacy, national parties and party finance, national executive/legislative selection and authority, national electoral administration, emergency powers, constitutional adjudication, judicial governance, or parliamentary checking. Local-government-only provisions, rights and economic policies, routine court organization and procedure, individual appointments and successions, technical election administration, annual appropriations, and failed proposals are excluded. A mixed act is accepted only for an independently qualifying national component. Election results, government turnover and political labels are not coding evidence.

Party finance is treated as a formal national mechanism whenever a general public-finance rule changes. For StructuralChange, however, later formula revisions are not automatically new effective integration: the 1991 law already established annual support for continuing parties. The 1997 appropriation confirms operation. The 2000, 2006, 2011, 2014 and 2017 replacements were screened against the same permanent-organization test rather than treated as new episodes automatically.

## 4. Accepted formal-event ledger

One annual ID is assigned even where several acts qualify in the same year.

| ID | Year | CCP status | Qualifying act(s) and national content | Source keys |
|---|---|---|---|---|
| RC-ALB-01 | 1945 | non-event | 29 September Law on election of people's representatives to the Constituent Assembly: national direct election and candidate selection. | PARL; HIST1970 |
| RC-ALB-02 | 1946 | new | 14 March Statute: national republican legislature, Presidium, government, courts and direct national voting rules. | C1946; PARL |
| RC-ALB-03 | 1950 | amendment | 4 July revised constitution: added the Party of Labour's constitutional vanguard role; altered Presidium, ministries, courts and amendment rules. | C1950 |
| RC-ALB-04 | 1958 | amendment | Law 2624 on People's Assembly elections: national constituency and candidate-selection rules. | E1958 |
| RC-ALB-05 | 1966 | non-event | Law 4121 on People's Assembly elections: national selection rules; repealed only in 1990. | E1966; L1990A |
| RC-ALB-06 | 1976 | new | Law 5506: replacement constitution; Party of Labour as sole leading political force; national legislature, executive, defence and emergency organization. | C1976 |
| RC-ALB-07 | 1990 | non-event | Law 7423: at least two candidates per district, secret ballot and multi-candidate selection; Decree 7442: formation and registration of independent political organizations. | L1990A; L1990B |
| RC-ALB-08 | 1991 | interim | Law 7491: parliamentary republic, separation of powers, political pluralism and party–state separation, president, confidence and emergency rules; Law 7502: national party registration, competition and annual public finance. | L1991A; L1991B |
| RC-ALB-09 | 1992 | amendment | 7555: number and electoral system delegated to statute; 7556: 100 territorial deputies plus party-list mandates; 7558: presidential selection and executive powers; 7561: Constitutional Court and judicial governance; 7591: party activity and prohibition; 7596: independent supreme financial audit reporting to parliament; 7597: audit powers. | L1992; INST1992 |
| RC-ALB-10 | 1993 | amendment | Law 7692: although principally a rights charter, Article 19 expressly regulates voting and candidacy, including prisoners' voting-only status, and Article 41 emergency restrictions. | L1993 |
| RC-ALB-11 | 1994 | non-event | Law 7818: annual funding for continuing parties and allocation among membership, parliamentary groups and vote shares. | L1994; FIN1997 |
| RC-ALB-12 | 1995 | non-event | Law 7949: state audit procurement review, suspension, fines and litigation powers. | L1995 |
| RC-ALB-13 | 1996 | non-event | Law 8055: replacement national electoral system and administration; 8119: amendment; 8144: Central Election Commission and related election-law changes. | L1996 |
| RC-ALB-14 | 1997 | non-event | 8194/8199: national emergency declaration, armed response and right restrictions; 8234/8235: High Council of Justice composition and selection; 8236: opposition role in supreme audit; 8257: Constitutional Court rotation and continuity; 8266/8270: independent supreme audit, leadership, tenure and reporting. | L1997 |
| RC-ALB-15 | 1998 | amendment/new | 8324: party prohibition grounds; 8373: Constitutional Court organization and jurisdiction; 8417: replacement Constitution, national representation, executive, checks, emergency and judicial governance. | L1998; INST1992 |
| RC-ALB-16 | 1999 | non-event | Law 8454: national People's Advocate selection, independence, investigation, recommendation and parliamentary reporting. | L1999; INST2000 |
| RC-ALB-17 | 2000 | non-event | 8577: Constitutional Court organization and access; 8580: judicial party registration and annual permanent party finance; 8588: High Court composition and selection; 8599: supreme audit powers and party-finance audit; 8609: electoral system and independent electoral administration. | L2000; INST2000 |
| RC-ALB-18 | 2001 | non-event | Law 8811: High Council of Justice appointment, discipline and administration. | L2001 |
| RC-ALB-19 | 2003 | non-event | Law 9087: national electoral system, party-list mandates, voter/candidate access and CEC authority. | L2003 |
| RC-ALB-20 | 2004 | non-event | Law 9297: phased renewal and tenure of the CEC. | L2004 |
| RC-ALB-21 | 2005 | non-event | 9341: coalition rules, CEC authority, administration and appeals; 9371: related amendment; 9448: High Council of Justice tenure and incompatibilities. | L2005 |
| RC-ALB-22 | 2006 | non-event | Law 9452: permanent annual party-finance allocation formula. | L2006 |
| RC-ALB-23 | 2007 | amendment | 9675: CEC composition and seven-year tenure; 9676: CEC selection, decision rules and electoral administration. | L2007 |
| RC-ALB-24 | 2008 | amendment | 9904: regional multi-member proportional representation, fixed list order, presidential selection, confidence and early-election rules; 10019: closed regional lists, voter/candidate rules and CEC administration. | L2008; INST2009 |
| RC-ALB-25 | 2011 | non-event | Law 10374: 3,000-member party-registration threshold, annual non-decreasing public party fund, CEC monitoring, reporting, audit and sanctions. | L2011 |
| RC-ALB-26 | 2012 | amendment | 88/2012: parliamentary and judicial immunity and authorization rules; 74/2012: CEC tenure and electoral technology/administration. | L2012 |
| RC-ALB-27 | 2013 | non-event | Law 151/2013: High Court complement, judge selection and creation of the Administrative College. | L2013 |
| RC-ALB-28 | 2014 | non-event | 17/2014 and 125/2014: permanent finance extended to parties above 10,000 votes; 101/2014: High Council of Justice incompatibilities, removal and court-chair selection; 155/2014: National Preventive Mechanism and expanded ombudsman functions; 177/2014: High Court selection advisory council and integrity criteria. | L2014 |
| RC-ALB-29 | 2015 | amendment | Law 137/2015: constitutional exclusion from election, appointment and public functions on integrity grounds and corresponding Constitutional Court jurisdiction. | L2015 |
| RC-ALB-30 | 2016 | amendment | 76/2016: justice-governance architecture, vetting and new appointment/discipline rules; 84/2016: transitional judicial/prosecutorial re-evaluation; 95/2016: special anti-corruption institutions; 96/2016: magistrate status; 97/2016: prosecution organization; 98/2016: judicial power organization; 99/2016: Constitutional Court selection, complaints and discipline; 115/2016: justice-governing bodies. | L2016; INST2017 |
| RC-ALB-31 | 2017 | non-event | Law 90/2017: party-finance rules, public support, reporting, campaign oversight and CEC authority. | L2017 |
| RC-ALB-32 | 2019 | non-event | Law 47/2019: disciplinary functions of the High Judicial and High Prosecutorial Councils and their plenary powers. | L2019 |

## 5. Complete CCP disposition

All 17 supplied rows are accounted for. “Accepted through a separate statute” means the annual positive code rests on independent official legal content even though CCP's own content row is imputed.

| CCP year/event | Disposition and substantive reason |
|---|---|
| 1946, new, evntid 10 | **Accepted**, RC-ALB-02: replacement national political order. |
| 1950, amendment, evntid 11 | **Accepted**, RC-ALB-03: revised text expressly adds the Party of Labour's vanguard role and changes national institutions. |
| 1953, amendment, evntid 12 | **Not accepted:** CCP imputes the 1946 content; the accessible primary record does not independently establish a qualifying national rule. Law 1764 is retained for user review rather than coded by label. |
| 1954, amendment, evntid 13 | **Not accepted:** imputed 1946 content; no independently verified qualifying national-content change. |
| 1955, amendment, evntid 1942 | **Not accepted:** imputed 1946 content; no independently verified qualifying national-content change. |
| 1958, amendment, evntid 14 | **Accepted through separate statute**, RC-ALB-04: Law 2624 directly supplies national electoral-selection content. |
| 1976, new, evntid 15 | **Accepted**, RC-ALB-06: replacement constitution. |
| 1983, amendment, evntid 1943 | **Not accepted:** imputed 1976 content; no independently verified qualifying national-content change. |
| 1991, interim, evntid 16 | **Accepted**, RC-ALB-08: provisional order replaces the 1976 order and establishes pluralism and party–state separation. |
| 1992, amendment, evntid 1271 | **Accepted**, RC-ALB-09: official texts establish representation, executive, judicial and audit changes. |
| 1993, amendment, evntid 1272 | **Accepted**, RC-ALB-10: Law 7692 contains national voting/candidacy rules, not merely general rights. |
| 1998, new, evntid 17 | **Accepted**, RC-ALB-15: replacement Constitution. |
| 2007, amendment, evntid 4113 | **Accepted through separate statute**, RC-ALB-23: CEC composition, tenure and administration. |
| 2008, amendment, evntid 3734 | **Accepted**, RC-ALB-24: electoral representation, presidential/confidence rules and CEC repeal. |
| 2012, amendment, evntid 4114 | **Accepted**, RC-ALB-26: parliamentary and judicial immunity plus separate electoral-code amendments. |
| 2015, amendment, evntid 10019 | **Accepted**, RC-ALB-29: integrity-based candidacy and office exclusions. |
| 2016, amendment, evntid 10020 | **Accepted**, RC-ALB-30: judicial governance, vetting and Constitutional Court reform. |

## 6. Additional non-CCP candidates and rejected formal acts

The non-event screen covered national electoral, party and party-finance laws, constitutional adjudication, judicial governance, emergency and parliamentary-checking instruments, using QBZ, Kuvendi, Constitutional Court, CEC, High Judicial Council and institutional records. The following candidates were rejected; exclusion of one act does not imply that the whole year is zero when another qualifying act exists.

| Candidate(s) | Disposition |
|---|---|
| 1990 Law 7384 and 1991 Law 7535 on judicial organization | Routine court organization/procedure; no independent national checking change demonstrated. |
| 1992 Law 7570 on local-government organization | Local autonomy and offices only; outside national scope. |
| 1997 Law 8255 on private economic entities and specialized administration | Economic/financial regulation, not a national political rule. |
| 1997 Laws 8184 and other individual party-debt or annual funding decisions | Individual/annual implementation of an existing mechanism; not a new general rule. |
| 1998 Laws 8316 and 8327 on inspectorate and Council of Ministers structure | Routine administration and ministry inventory. |
| 2000 Law 8600 on the People's Advocate | Internal institutional structure only; Law 8454 supplies the qualifying act in 1999. |
| 2002 parliamentary-rule amendment 46 | Procedural amendment without demonstrated new substantive checking capacity. |
| 2004 parliamentary decisions on ODIHR/Venice recommendations | Committee process, not a new national rule; Law 9297 supplies the qualifying electoral act. |
| 2005 parliamentary-rule amendment 15 | Routine parliamentary procedure without demonstrated substantive new checking authority. |
| 2012 Law 37 rejecting a constitutional-reform proposal | Failed proposal, not an enacted national rule. |
| 2015 Law 31/2015 on local electoral zones, gender data and local lists | Predominantly local administration; no additional national-content event. |
| 2010 Constitutional Court decision 32 and 2012 decision 28 on closed lists | Application of existing authority; not a new formal act. They do not create RegimeChange. |
| 2018 Assembly decisions 18/2018 and 19/2018 appointing High Judicial/Prosecutorial Council members | Individual appointments implementing Law 115/2016, not new general rules; used only as implementation evidence. |

## 7. Accepted structural episodes

### PS-ALB-01 — 1946: exclusive representation plus a new concentrated national order

- **Dimension (b), effective 1945:** the September electoral framework governed Constituent Assembly selection; in operation only Democratic Front candidates competed. The exclusive candidate slate changed effective independent/opposition representation. PARL and HIST1970 corroborate the election and exclusion. **Sources:** PARL; HIST1970.
- **Dimension (a), effective 1946:** the 14 March Statute created the People's Assembly, Presidium, government, courts and their authority relations, replacing the provisional order. The Constituent Assembly converted itself into the People's Assembly on 16 March. **Sources:** C1946; PARL.
- **Effective pair:** 1945 → 1946 (`1 year`). **Principal year:** 1946. **Direction:** concentration and reduced independent representation. **Confidence:** medium, because the exclusive slate is documented historically but the legal package is less accessible than the modern QBZ record. **Alternative:** no endpoint change; excluding this episode would require treating the exclusive-slate evidence as insufficient to establish dimension (b).

### PS-ALB-02 — 1991: opposition admission and party–state separation

- **Dimension (b), effective 1990–March 1991:** Decree 7442 legalized independent political organizations and Law 7423 required at least two candidates per district with a secret ballot. Opposition parties registered and competed in the 31 March 1991 election. **Sources:** L1990A; L1990B; PARL.
- **Dimension (c), effective 29 April 1991:** Law 7491, Article 6 declared parties fully separate from the state and prohibited party activity in the military, interior, foreign service, prosecution, investigation and courts. This changed the ruling-party/state organizational relationship. Law 7502 subsequently established a durable annual public-finance mechanism for continuing parties; the 1997 appropriation confirms durability but is not used to move the principal year. **Sources:** L1991A; L1991B; FIN1997.
- **Effective pair:** 1990 → 1991 (`1 year`). **Principal year:** 1991. **Direction:** pluralization and party–state separation, mixed with permanent multiparty public financing. **Confidence:** high. **Alternative:** the 1992 Constitutional Court supplies dimension (a) but is not needed for the threshold and does not postpone this episode.

### PS-ALB-03 — 1992: operative constitutional adjudication and party-list representation

- **Dimension (a), effective 1992:** Law 7561 created the Constitutional Court and judicial governance. The Court's nine members were selected and it issued Decision 3 on 13 July 1992, demonstrating actual exercise of final constitutional interpretation. **Sources:** L1992; INST1992.
- **Dimension (b), effective 1992:** Law 7556 replaced exclusive territorial selection with 100 single-member territorial deputies plus additional mandates filled from party lists. This introduced a distinct representative relationship and party dependence, not merely 40 extra seats. The rule operated in the March 1992 election. **Sources:** L1992; INST1992.
- **Effective pair:** both dimensions in 1992 (`0 years`). **Principal year:** 1992. **Direction:** new constitutional checks alongside mixed territorial/party representation. **Confidence:** high. **Alternative:** if the list component were treated as arithmetic alone, the episode would fail; it is retained because list selection changes representative dependence.

### PS-ALB-04 — 2009: new parliamentary/executive rules and closed regional representation

- **Dimension (a), effective 2008:** Law 9904 changed presidential selection, confidence/no-confidence and early-election rules and repealed the constitutional CEC. These changes immediately altered legal capacity among parliament, president and government; later presidential selection corroborates operation. **Source:** L2008.
- **Dimension (b), effective 2009:** Law 9904 required 140 deputies through regional multi-member proportional representation and immutable submitted list order; Law 10019 implemented closed regional lists. The 28 June 2009 election administered under these rules, with final results issued in CEC Decision 602, shows implementation. **Sources:** L2008; INST2009.
- **Effective pair:** 2008 → 2009 (`1 year`). **Principal year:** 2009. **Direction:** altered executive-legislative checking and increased dependence of representatives on regional party lists. **Confidence:** medium-high. **Alternative:** using the 2012 presidential election as the operative date for dimension (a) would make the pair exceed two years (2009 → 2012 = 3) and is therefore rejected.

### PS-ALB-05 — 2017: integrity exclusions and operative judicial vetting

- **Dimension (b), effective 2016:** Law 137/2015 excluded specified offenders from election, appointment and public functions and required implementing legislation. The new self-declaration and verification process restricted candidacy, a direct change in access/representation. **Source:** L2015.
- **Dimension (a), effective 2017:** Law 76/2016 and Law 84/2016 created the Independent Qualification Commission and Special Appellate College and altered judicial appointment, review and discipline. Both bodies were created and staffed in June 2017; the Special Appellate College identifies Assembly Decision 82/2017 as its constitutive act. The first vetting case followed in 2018. **Sources:** L2016; INST2017.
- **Effective pair:** 2016 → 2017 (`1 year`). **Principal year:** 2017. **Direction:** integrity-based exclusion with new independent judicial checking. **Confidence:** high. **Alternative:** 2018, the first vetting case, is a defensible corroborating endpoint (`2016 → 2018 = 2`), but the bodies' actual constitution in 2017 supplies the earlier and better-supported principal year.

## 8. Rejected structural windows

- **1950 and 1976:** the vanguard role and one-party monopoly were formalized, but the party already controlled the state apparatus. Formal consolidation without a second new effective dimension does not create an episode.
- **1953–1958 and 1983:** no independently established two-dimensional operative pair; electoral or institutional amendments alone are insufficient.
- **1990–1992 as one episode only:** the 1992 Court is an additional dimension in PS-ALB-03, not evidence that the 1990–91 opposition/party–state process had not already crossed its own threshold.
- **1994–1997 party finance:** annual support already existed. New allocation formulas and appropriations implement permanent integration; they do not reset it. Emergency and audit changes supply dimension (a) only.
- **1998–2000:** the new Constitution, Constitutional Court changes, CEC independence and the People's Advocate all fall within checking dimension (a). The 1991 permanent party-finance mechanism persisted rather than creating a new dimension (c). Seat arithmetic is not dimension (b).
- **2000–2003:** judicial party registration and CEC development remain dimension (a); permanent party integration was not newly established. No qualifying second dimension.
- **2004–2007:** CEC tenure and administration changes remain dimension (a); party-finance formula revision does not create a new durable integration.
- **2008–2012:** the 2008 constitutional changes support dimension (a) and closed regional representation dimension (b), consummated in 2009. Using the 2012 presidential election would fail the window; 2012 immunity is a separate same-dimension formal change only.
- **2011 and 2014–2017 party finance:** a non-decreasing annual fund, broader eligibility and CEC audit deepen existing permanent integration and checking. They are formal events but are not treated as an independent new episode; persistence and amount revisions cannot roll episodes forward.
- **2015–2018:** the 2016 constitutional reform alone cannot supply two dimensions. The accepted pair uses 2016 integrity exclusions and the 2017 constituted vetting institutions. High Judicial/Prosecutorial Council operation in 2018 is corroboration, not a rolling new episode.

## 9. Annual-file construction and validation

The ALB rows in `data_clean/regime_structural.csv` have exactly `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`. They contain 75 ordered rows from 1945 through 2019, one ALB row per year, binary flags, empty IDs on corresponding zeros, formal IDs only in the 32 positive years, and structural IDs only in the five principal years. No economic or expert-index evidence was used.

**Validation completed:** exact six-column schema; 75 rows; unique ordered years; one ISO3; no duplicates; binary flags; sequential formal IDs matching this ledger; structural IDs matching PS-ALB-01–05; zero-row IDs empty; all 17 CCP events dispositioned; every effective pair `end-start <= 2`; and every accepted formal row and structural dimension has named sources. All checks passed.

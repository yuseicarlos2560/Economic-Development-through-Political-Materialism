# Switzerland (CHE): Step 4 RegimeChange and StructuralChange, 1945–2019

## 1. Calibration status, continuity and result

**Calibration pending user review.** The annual rows are merged into `data_clean/regime_structural.csv`. CCP supplies candidates only. Inclusion rests on official legal texts, official parliamentary instruments, primary-text reproductions and operative institutional evidence. Economic outcomes and other regime indices were not used.

CHE is one continuous country under the 1874 federal constitutional order through 1999 and the Constitution approved on 18 April 1999, effective 1 January 2000. Cantonal and municipal rules are outside the national series except where a federal act directly governs national political access or authority. The annual presidency within the collective Federal Council is an existing selection arrangement, not an individual regime event or a new capacity to control rulers.

- **75 annual rows; 32 RegimeChange years and 1 StructuralChange episode.** Formal IDs are `RC-CHE-01`–`RC-CHE-32`; the structural ID is `PS-CHE-01`.
- `regime_change = 1` in **1946, 1949, 1950, 1958, 1959, 1962, 1965, 1967, 1971, 1972, 1974, 1975, 1976, 1977, 1986, 1987, 1988, 1990, 1991, 1995, 1999, 2000, 2002, 2003, 2005, 2007, 2008, 2011, 2014, 2015, 2018 and 2019**.
- `structural_change = 1` only in **1974**, pairing permanent parliamentary-group finance effective in 1972 with new National Council checking capacities effective in 1974.
- All 75 chronology rows have `ccp_coverage = True`. Chronology records **62 amendments, one new constitution and 12 non-events**. Content has **66 rows: 65 amendments and one new constitution**. The content-only years are **2007, 2008, 2016 and 2018**; **2019 is chronology-only**. These discrepancies are retained, not repaired.
- Thirteen CCP event years qualify directly: 1949, 1950, 1959, 1962, 1971, 1975, 1977, 1987, 1991, 1995, 1999, 2000 and 2003. Eleven other CCP event years qualify through separate official instruments: 1958, 1972, 1976, 1986, 1990, 2002, 2005, 2011, 2014, 2015 and 2019. Eight chronology non-event years qualify through separate instruments: 1946, 1965, 1967, 1974, 1988, 2007, 2008 and 2018. The other **39 chronology-event years and four non-event years (1948, 1955, 1989 and 2016) remain zero**, giving 43 formal-zero years.

## 2. Named source register

S1–S2 are the original CCP inputs. S3 is the official national referendum screen. S4–S5 establish constitutional and parliamentary baselines. Later institutional records establish operation rather than independent formal events.

- **S1 — CCP Chronology v6:** original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). COW 225, all 75 covered years.
- **S2 — CCP Content v3:** original raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). All 66 rows were retained. Pre-1999 content is unavailable; most post-1999 rows are imputed from event 1205 (2002), so topic fields are navigation aids only.
- **S3 — Federal Chancellery, referendum and legal chronologies:** [accepted national proposals](https://www.bk.admin.ch/bk/de/home/politische-rechte/volksabstimmungen/chronologie-der-angenommenen-vorlagen.html) and [rejected national proposals](https://www.bk.admin.ch/bk/de/home/politische-rechte/volksabstimmungen/chronologie-der-abgelehnten-vorlagen.html), supplemented by the detailed [1961–1991 legal chronology](https://www.bk.admin.ch/ch/d/pore/vr/vor_2_2_6_2_1961.html) and [2001 onward legal chronology](https://www.bk.admin.ch/ch/d/pore/vr/vor_2_2_6_1_2001.html). These screen every CCP event year and every non-event year for adopted constitutional content and failed proposals and separately record parliamentary passage, referendum and commencement of statutes.
- **S4 — Constitutional baseline and replacement:** [1874 Constitution and amendment notes, primary-text reproduction](https://www.verfassungen.ch/verf74-1.htm); [1999 Constitution, official Fedlex text](https://www.fedlex.admin.ch/eli/cc/1999/404/de); [Parliament's official account of material innovations in the 1999 replacement](https://www.parlament.ch/de/%C3%BCber-das-parlament/wie-funktioniert-das-parlament/parlamentsrecht/bundesverfassung/bundesverfassung-reform-zusammenfassung).
- **S5 — Parliamentary legal history:** [National Council standing-order revision table](https://www.parlament.ch/centers/documents/de/Revisionstabelle%20Gesch%C3%A4ftsreglement%20des%20Nationalrates%201848%20bis%20heute.pdf); [historical parliamentary-administration instruments](https://www.parlament.ch/centers/documents/de/Historische%20Erlasse%20Parlamentsverwaltung.pdf); [official parliamentary-law commentary identifying the 1946, 1962, 1974, 1975, 1986, 1990 and 2003 rules](https://www.parlament.ch/centers/documents/de/Kommentar_Parlamentsrecht_de.pdf); [historical parliamentary-resource instruments](https://www.parlament.ch/centers/documents/de/Historische%20Erlasse%20Bez%C3%BCge%20der%20Ratsmitglieder.pdf).
- **S6 — 1946 parliamentary texts:** [Official *Handbuch der schweizerischen Bundesversammlung 1948*, reproducing the National Council rules of 4 April 1946 and Council of States rules of 17 October 1946](https://www.parlament.ch/centers/documents/de/Handbuch%201948.pdf).
- **S7 — 1949–1950 direct-democracy and National Council amendments:** [Federal decree of 8 February 1949, BBl 1949 I 326](https://www.fedlex.admin.ch/eli/fga/1949/1_326_337_151/de); [Federal decree of 15 September 1950 on Article 72, BBl 1950 II 837](https://www.fedlex.admin.ch/eli/fga/1950/2_837_848_657/de); [Federal Council result of 16 December 1950, BBl 1950 III 730](https://www.fedlex.admin.ch/eli/fga/1950/3_730__/de).
- **S8 — 1958 accountability and 1959 civil defence:** [Federal Responsibility Act of 14 March 1958, SR 170.32](https://www.fedlex.admin.ch/eli/cc/1958/1413_1483_1489/de); [Federal Council result on Article 22bis civil defence, BBl 1959 II 45](https://www.fedlex.admin.ch/eli/fga/1959/2_45_41_593/de); [1958 civil-defence decree, primary-text reproduction](https://swissvotes.ch/vote/192.00/abstimmungstext-de.pdf).
- **S9 — 1962, 1965 and 1967:** [Article 72 decree of 15 June 1962, BBl 1962 I 1471](https://www.fedlex.admin.ch/eli/fga/1962/1_1471_1518_951/de); [Facilitated Voting Act of 25 June 1965, BBl 1965 II 350](https://www.fedlex.admin.ch/eli/fga/1965/2_350_370_367/de); [Federal Audit Act of 28 June 1967, BBl 1967 I 1146](https://www.fedlex.admin.ch/eli/fga/1967/1_1146_1162_748/de) and [current official text, SR 614.0](https://www.fedlex.admin.ch/eli/cc/1967/1505_1553_1547/de). S5 supplies the 1962 standing-order replacements.
- **S10 — 1971 suffrage and 1972 parliamentary-group finance:** [Federal Council result on women's national voting and candidacy rights, BBl 1971 I 482](https://www.fedlex.admin.ch/eli/fga/1971/1_482__/de); [Parliamentary Resources (Taggelder) Act of 17 March 1972, BBl 1972 I 946](https://www.fedlex.admin.ch/eli/fga/1972/1_946_945_734/de); [Parliament, history of annual group secretariat grants beginning in 1972](https://www.parlament.ch/de/%C3%BCber-das-parlament/parlamentsportraet/organisation-der-bundesversammlung/fraktionen); [Historical Dictionary of Switzerland, parties and payments since 1972](https://hls-dhs-dss.ch/de/articles/017363/).
- **S11 — 1974–1975:** [1974 National Council revision table, including additional sessions, the new small-question procedure and 1 November 1974 commencement](https://www.parlament.ch/centers/documents/de/Revisionstabelle%20Gesch%C3%A4ftsreglement%20des%20Nationalrates%201848%20bis%20heute.pdf); [official *Handbuch 1975* recording the operating 1974 National Council and 1975 Council of States rules](https://www.parlament.ch/centers/documents/de/Handbuch%201975.pdf); [1975 expenditure-brake result and text, primary-text reproduction](https://swissvotes.ch/vote/251.00/erwahrung-de.pdf); [Federal Finance Administration, official expenditure-brake commentary](https://www.efv.admin.ch/dam/de/sd-web/z8ExUCvu2wmD/Ausgabenbremse-Kommentar-d.pdf); [Swiss Abroad Political Rights Act of 19 December 1975, BBl 1975 II 2280](https://www.fedlex.admin.ch/eli/fga/1975/2_2280_2289_2230/de); [1974 first expenditure decree, BBl 1974 II 882](https://www.fedlex.admin.ch/eli/fga/1974/2_882_884_782/de), which could not commence because its linked fiscal measure failed; S5 supplies the 1975 Council of States text history.
- **S12 — 1976–1977 political and treaty rights:** [Political Rights Act of 17 December 1976, BBl 1976 III 1450](https://www.fedlex.admin.ch/eli/fga/1976/3_1450_1476_1445/de) and [current official text, SR 161.1](https://www.fedlex.admin.ch/eli/cc/1978/688_688_688/de); [treaty-referendum decree of 17 December 1976, BBl 1976 III 1529](https://www.fedlex.admin.ch/eli/fga/1976/3_1529_1551_1521/de); [referendum-signature decree, BBl 1977 I 1372](https://www.fedlex.admin.ch/eli/fga/1977/1_1372_1372_1268/de) and [initiative-signature decree, BBl 1977 I 1374](https://www.fedlex.admin.ch/eli/fga/1977/1_1374_1374_1270/de). The Political Rights Act was adopted in 1976, approved by referendum in 1977 and effective in 1978; only the constitutional amendments use the 1977 popular-adoption year.
- **S13 — 1986–1988:** [1987 counterproposal-procedure decree of 19 December 1986, BBl 1987 I 16](https://www.fedlex.admin.ch/eli/fga/1987/1_16_15_15/de); [1988 Parliamentary Resources Act, SR 171.21](https://www.fedlex.admin.ch/eli/cc/1988/1162_1162_1162/de), especially Article 12's annual group grants; [1986 Council of States rules carried in the 2003 replacement history](https://www.fedlex.admin.ch/eli/cc/2003/515/de); S5 supplies their 1986 text history.
- **S14 — 1990–1995:** [1990 National Council rules carried in the 2003 replacement history](https://www.fedlex.admin.ch/eli/cc/2003/514/de) and S5; [voting-age decree of 5 October 1990, BBl 1990 III 557](https://www.fedlex.admin.ch/eli/fga/1990/3_557_537_477/de); [expenditure-brake decree of 7 October 1994, BBl 1994 III 1803](https://www.fedlex.admin.ch/eli/fga/1994/3_1803_1783_1603/de) and [1995 popular-adoption result, BBl 1995 II 1362](https://www.fedlex.admin.ch/eli/fga/1995/2_1362_1313_1156/de).
- **S15 — 1999–2000:** [Federal Council eligibility decree of 9 October 1998, BBl 1998 V 4800](https://www.fedlex.admin.ch/eli/fga/1998/5_4800__/de); [justice-reform decree, BBl 1999 8633](https://www.fedlex.admin.ch/eli/fga/1999/1_8633_7831_7454/de); S3 and S4 supply popular adoption and operation.
- **S16 — 2002–2005:** [Parliament Act of 13 December 2002, SR 171.10](https://www.fedlex.admin.ch/eli/cc/2003/510/de); [popular-rights decree, BBl 2002 6485](https://www.fedlex.admin.ch/eli/fga/2002/1020/de); [2003 National Council rules, SR 171.13](https://www.fedlex.admin.ch/eli/cc/2003/514/de) and [Council of States rules, SR 171.14](https://www.fedlex.admin.ch/eli/cc/2003/515/de); [Federal Supreme Court Act of 17 June 2005, SR 173.110](https://www.fedlex.admin.ch/eli/cc/2006/218/de).
- **S17 — 2007–2008:** [Political Rights Act amendment of 5 October 2007, AS 2009 1](https://www.fedlex.admin.ch/eli/oc/2009/1/de); [Parliament Act amendment of 3 October 2008, BBl 2008 8233](https://www.fedlex.admin.ch/eli/fga/2008/1402/de); [official 2008 reform report, BBl 2008 1869](https://www.parlament.ch/centers/documents/de/spk-07-400-bericht-2008-02-21-d.pdf). The 2008 package includes general incapacity determination and substantive parliamentary rules; the Political Rights amendment implements national initiative/referendum access and government information rules.
- **S18 — 2011 oversight:** [Parliament Act amendment of 17 June 2011 on oversight-committee information rights, AS 2011 4537](https://www.fedlex.admin.ch/eli/oc/2011/633/de); [Parliamentary affair 10.404](https://www.parlament.ch/de/ratsbetrieb/suche-curia-vista/geschaeft?AffairId=20100404); [official oversight-committee mandate](https://www.parlament.ch/de/organe/kommissionen/aufsichtskommissionen).
- **S19 — 2014–2016:** [Swiss Abroad Act of 26 September 2014, SR 195.1](https://www.fedlex.admin.ch/eli/cc/2015/653/de), replacing the 1975 political-rights framework; [Intelligence Service Act of 25 September 2015, SR 121](https://www.fedlex.admin.ch/eli/cc/2017/494/de), including independent and parliamentary oversight; [AB-ND, creation of the independent intelligence oversight body in 2017](https://www.ab-nd.admin.ch/de/organisation); [Parliament, implementation oversight for the 2015 Act](https://www.parlament.ch/press-releases/Pages/mm-gpdel-2016-11-25.aspx); S3 supplies the 2016 referendum.
- **S20 — 2018–2019:** [Parliament Act amendment of 15 June 2018, AS 2018 3461](https://www.fedlex.admin.ch/eli/oc/2018/562/de); [official summary of the 2018 parliamentary reforms](https://www.parlament.ch/centers/documents/de/neuerungen-parlg-nr-sr-2018-11-26-d.pdf); [Treaty Competence Act of 21 June 2019, AS 2019 3119](https://www.fedlex.admin.ch/eli/oc/2019/575/de); [Parliamentary affair 16.456 on allocation of treaty amendment and termination authority](https://www.parlament.ch/de/ratsbetrieb/suche-curia-vista/geschaeft?AffairId=20160456); [current Government and Administration Organisation Act, SR 172.010](https://www.fedlex.admin.ch/eli/cc/1997/2022_2022_2022/de).
- **S21 — Structural operation:** S10 establishes actual annual group payments from 1972 and their purpose; S11 establishes commencement and operation of the 1974 checking rules. [Parliament's session history confirms that additional sessions became available in 1974](https://www.parlament.ch/de/%C3%BCber-das-parlament/parlamentsportraet/parlamentsbetrieb/sessionen). The official 1972 payment history substitutes for an unavailable itemized 1972 appropriation ledger and is therefore expressly treated as a confidence limitation.

## 3. National scope, dating and formal-content application

A formal one requires a new general rule directly changing national voting/candidacy or initiative/referendum access, party or parliamentary-group competition/finance, national selection or tenure, or national institutional authority/checking. The accepted parliamentary instruments contain questioning, oversight, information, committee, incapacity, treaty or other substantive authority. Civil defence and intelligence are included only through their general national emergency/checking allocations, not as security policy by itself.

All 12 chronology non-event years were screened for national electoral, party/finance, judicial/checking, emergency and parliamentary instruments. Cantonal boundaries, local suffrage and offices, general rights or socioeconomic policy alone, nationality/status rules without a direct national electoral rule, ordinary criminal or judicial procedure, technical electoral maintenance, routine administration, individual succession and failed proposals are excluded. Apportionment qualifies formally but is arithmetic for StructuralChange. Popular-franchise expansion alone is not dimension (b). Recast or increased parliamentary-group grants are not a new structural dimension (c) after the relationship began in 1972.

Constitutional amendments use popular-adoption year because that is when the revision is constitutionally adopted. Statutes and parliamentary instruments use their formal adoption year; commencement is retained separately. Thus the Political Rights Act is formal in 1976 although approved in 1977 and effective in 1978; the Parliament Act is formal in 2002 although effective in 2003; the Federal Supreme Court Act is formal in 2005 although effective in 2007; and the Intelligence Service Act is formal in 2015 although approved in 2016 and effective in 2017. Structural pairing instead uses effective years and requires different dimensions with `end-start <= 2`.

## 4. Accepted formal-event ledger

“Non-event” means CCP chronology records no constitutional event; the listed official instrument independently qualifies. Multiple acts in a year collapse into one annual ID.

| ID | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-CHE-01 | 1946 | Non-event | Replacement National Council and Council of States standing orders supply general committee, questioning, deliberation and parliamentary checking rules. | S1, S5, S6 |
| RC-CHE-02 | 1949 | Amendment, evntid 3007 | “Return to direct democracy” restores optional referendum review of urgent general federal decrees and adds Article 89a, including popular/cantonal review and mandatory popular/cantonal approval for unconstitutional urgent decrees. | S1, S2, S3, S7 |
| RC-CHE-03 | 1950 | Amendment, evntid 3008 | Article 72 changes National Council apportionment from one seat per 22,000 to one per 24,000 inhabitants with the corresponding rounding rule. This is formal composition, not a structural dimension. | S1, S2, S3, S4, S7 |
| RC-CHE-04 | 1958 | CCP fiscal/cultural/gambling amendments excluded; separate statute accepted | Federal Responsibility Act replaces general accountability of the Confederation, authority members and officials, including immunity/accountability rules for Federal Council statements in Parliament. | S1, S2, S3, S8 |
| RC-CHE-05 | 1959 | Amendment, evntid 3016 | Article 22bis assigns general federal civil-defence legislative authority and its federal/cantonal implementation framework. | S1, S2, S3, S8 |
| RC-CHE-06 | 1962 | Amendment, evntid 3018 | Article 72 fixes the National Council at 200 members and prescribes population-based cantonal apportionment with one-seat minima. Replacement standing orders of both councils independently supply general parliamentary checking rules. | S1, S2, S3, S4, S5, S9 |
| RC-CHE-07 | 1965 | Non-event | Facilitated Voting Act creates general facilitated voting access in national elections and referendums. | S1, S9 |
| RC-CHE-08 | 1967 | Non-event | Federal Audit Act establishes the Federal Finance Control as the Confederation's highest independent financial-audit institution with general inspection, information and reporting powers. | S1, S9 |
| RC-CHE-09 | 1971 | Amendment, evntid 3024 | Article 74 gives women equal national voting and candidacy rights and removes cantonal control over exclusion from the federal franchise. | S1, S2, S3, S4, S10 |
| RC-CHE-10 | 1972 | CCP socioeconomic amendments excluded; separate statute accepted | Taggeldergesetz and its implementing decree create annual, rule-based base and per-member grants for continuing parliamentary groups' secretariats. | S1, S2, S3, S10, S21 |
| RC-CHE-11 | 1974 | Non-event | Fifth total replacement of National Council standing orders adds additional sessions, the small-question checking procedure and revised quorum/committee rules. The separate first expenditure amendment is excluded because it could not commence. | S1, S3, S5, S11, S21 |
| RC-CHE-12 | 1975 | Amendment, evntid 3026 | Revised transitional Article 13 requires special majorities for specified new/supplementary expenditures. Swiss Abroad Political Rights Act creates national voting/candidacy access for citizens abroad; replacement Council of States rules also qualify. | S1, S2, S3, S5, S11 |
| RC-CHE-13 | 1976 | CCP socioeconomic amendments excluded; separate statute accepted | Political Rights Act replaces the national framework for franchise, candidate/list selection, initiatives, referendums and electoral review. Formal adoption is 1976; referendum approval is 1977 and commencement 1978. | S1, S2, S3, S12 |
| RC-CHE-14 | 1977 | Amendment, evntid 1732 | Treaty-referendum revision extends optional referendum access to specified treaties and requires popular/cantonal approval for collective-security or supranational accession. Separate amendments raise referendum and constitutional-initiative signature thresholds. | S1, S2, S3, S12 |
| RC-CHE-15 | 1986 | CCP tenancy amendment excluded; separate instrument accepted | Replacement Council of States standing orders supply general deliberation, committee, questioning and checking rules. | S1, S2, S3, S5, S13 |
| RC-CHE-16 | 1987 | Amendment, evntid 1739 | Article 121a creates the three-question initiative/counterproposal ballot and the tie-breaking rule, changing access to constitutional decisions. | S1, S2, S3, S4, S13 |
| RC-CHE-17 | 1988 | Non-event | Parliamentary Resources Act replaces general member support and Article 12 continues annual base/per-member grants for parliamentary-group secretariats with implementing/reporting rules. | S1, S13, S21 |
| RC-CHE-18 | 1990 | CCP energy amendments excluded; separate instrument accepted | Replacement National Council standing orders supply general committee, questioning and parliamentary checking rules. | S1, S2, S3, S5, S14 |
| RC-CHE-19 | 1991 | Amendment, evntid 1741 | Article 74 lowers national voting and candidacy age from 20 to 18. | S1, S2, S3, S4, S14 |
| RC-CHE-20 | 1995 | Amendment, evntid 3032 | Expenditure brake requires both councils to approve designated significant new or recurring expenditures and strengthens their general budget-decision rule. | S1, S2, S3, S14 |
| RC-CHE-21 | 1999 | New, evntid 954 | February amendment removes the restriction on eligibility for Federal Council selection to persons eligible for the National Council. The April 1999 Constitution replaces the order, including national selection/eligibility, committee information/investigation, parliamentary-service and emergency-decree rules. | S1, S2, S3, S4, S15 |
| RC-CHE-22 | 2000 | Amendment, evntid 955 | Justice reform reconstitutes federal judicial organization, judicial appointment/tenure and public-law/constitutional-rights review. | S1, S2, S3, S15, S16 |
| RC-CHE-23 | 2002 | CCP UN amendment excluded; separate statute accepted | Parliament Act replaces general rules for parliamentary organization, commissions, oversight, information, initiatives, treaty consideration and relations with the Federal Council. | S1, S2, S3, S16 |
| RC-CHE-24 | 2003 | Amendment, evntid 3204 | Popular-rights reform changes general initiative/referendum access and treatment of federal popular initiatives. Replacement National Council and Council of States rules implement general parliamentary checking. | S1, S2, S3, S5, S16 |
| RC-CHE-25 | 2005 | CCP agricultural amendment excluded; separate statute accepted | Federal Supreme Court Act replaces general federal public-law, constitutional-rights and electoral-review authority and the Court's organization/appointment framework. | S1, S2, S3, S16 |
| RC-CHE-26 | 2007 | Chronology non-event; content-only evntid 4105 | Political Rights amendment changes national initiative/referendum access, conditional withdrawal and governmental information/recommendation rules. No adopted 2007 constitutional amendment is claimed. | S1, S2, S3, S17 |
| RC-CHE-27 | 2008 | Chronology non-event; content-only evntid 4106 | Parliament Act amendment supplies general rules for determining incapacity of Federal Council members and revises substantive parliamentary procedure and checking. No adopted 2008 constitutional amendment is claimed. | S1, S2, S3, S17 |
| RC-CHE-28 | 2011 | Chronology evntid 10434; content evntid 4109 | Parliament Act amendment expands and specifies oversight committees' and delegations' access to information and protection against secrecy objections. The CCP constitutional event is unsupported; the separate statute controls. | S1, S2, S3, S18 |
| RC-CHE-29 | 2014 | CCP transport/migration/health/criminal amendments excluded; separate statute accepted | Swiss Abroad Act replaces general rules for political rights of Swiss citizens abroad, including registration and exercise of national voting rights. | S1, S2, S3, S19 |
| RC-CHE-30 | 2015 | CCP reproductive-medicine amendment excluded; separate statute accepted | Intelligence Service Act replaces general intelligence authority and creates independent AB-ND oversight with inspection/information powers and parliamentary oversight. | S1, S2, S3, S19 |
| RC-CHE-31 | 2018 | Chronology non-event; content-only evntid 10175 | Parliament Act and implementing revisions change disclosure of interests/lobbying, public access to important committee documents and substantive parliamentary initiative/consultation rules. No adopted 2018 constitutional amendment is claimed. | S1, S2, S3, S20 |
| RC-CHE-32 | 2019 | Chronology-only amendment, evntid 10175 | Treaty Competence Act allocates Federal Council/Federal Assembly authority for concluding, amending, provisionally applying and terminating treaties and replaces the prior incomplete framework. No adopted 2019 constitutional amendment is claimed. | S1, S2, S3, S20 |

All other years have `regime_change = 0`: **1945, 1947, 1948, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1960, 1961, 1963, 1964, 1966, 1968, 1969, 1970, 1973, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1989, 1992, 1993, 1994, 1996, 1997, 1998, 2001, 2004, 2006, 2009, 2010, 2012, 2013, 2016 and 2017**.

## 5. Complete CCP-event disposition

| CCP event | Disposition |
|---|---|
| 1945 amendment, 3005 | **Excluded:** family/health policy, no national political rule. |
| 1947 amendment, 3006 | **Excluded:** economic articles and labour/economic authority, not political access or institutional checking. |
| 1949 amendment, 3007 | **Accepted — RC-CHE-02:** urgent-decree referendum and popular/cantonal approval. |
| 1950 amendment, 3008 | **Accepted — RC-CHE-03:** Article 72 apportionment; arithmetic excluded structurally. |
| 1951 amendment, 3009 | **Excluded:** monetary/National Bank counterproposal. |
| 1952 amendment, 3010 | **Excluded:** temporary price control and bread supply. |
| 1953 amendment, 3011 | **Excluded:** water pollution competence. |
| 1954 amendment, 3012 | **Excluded:** fiscal order. |
| 1956 amendment, 3013 | **Excluded:** extension of temporary price control. |
| 1957 amendment, 3014 | **Excluded:** atomic energy/radiation and temporary bread supply. |
| 1958 amendment, 3015 | **CCP content excluded; separate Act accepted — RC-CHE-04.** Fiscal order, film, roads and gambling do not qualify; the Responsibility Act independently supplies accountability. |
| 1959 amendment, 3016 | **Accepted — RC-CHE-05:** general civil-defence authority. The rejected 1957 civil-defence proposal has no effect. |
| 1960 amendment, 952 | **Excluded:** temporary price control and dairy policy. |
| 1961 amendment, 3017 | **Excluded:** pipelines and watch-industry regulation. |
| 1962 amendment, 3018 | **Accepted — RC-CHE-06:** National Council composition and separate replacement standing orders. |
| 1963 amendment, 3019 | **Excluded:** fiscal continuation and education grants. |
| 1964 amendment, 953 | **Excluded:** temporary price control. |
| 1966 amendment, 3020 | **Excluded:** Article 45bis concerns general legal relations/status of Swiss abroad without itself creating a national electoral rule. |
| 1968 amendment, 3021 | **Excluded:** one-off tax amnesty. |
| 1969 amendment, 3022 | **Excluded:** land/property law. |
| 1970 amendment, 3023 | **Excluded:** sugar and sport policy. |
| 1971 amendment, 3024 | **Accepted — RC-CHE-09:** equal national female franchise/candidacy. |
| 1972 amendment, 3025 | **CCP content excluded; separate Act accepted — RC-CHE-10.** Housing, rent, construction, currency, pensions and EEC agreements are excluded; Taggeldergesetz supplies recurring parliamentary-group finance. |
| 1973 amendment, 1731 | **Excluded:** research, removal of confessional exceptions, price/credit/construction/tax measures and animal protection. Rights/policy alone is insufficient. |
| 1975 amendment, 3026 | **Accepted — RC-CHE-12:** expenditure decision rule; separate Swiss-abroad voting and Council of States rules also qualify. Other fiscal/currency/road/water/residence components are not needed. |
| 1976 amendment, 3027 | **CCP content excluded; separate Act accepted — RC-CHE-13.** Unemployment, monetary/credit and price rules are excluded; the Political Rights Act independently qualifies. |
| 1977 amendment, 1732 | **Accepted — RC-CHE-14:** treaty referendum and signature thresholds. |
| 1978 amendment, 3028 | **Excluded:** economic policy, creation of Canton Jura and the corresponding 44-to-46 Council of States seat change, and other policy. Territorial/seat arithmetic supplies no structural dimension. |
| 1979 amendment, 3029 | **Excluded:** footpaths and atomic-energy regulation; voting age 18 was rejected. |
| 1980 amendment, 3030 | **Excluded:** national supply and fiscal distribution. |
| 1981 amendment, 1733 | **Excluded:** equal rights, consumer policy and fiscal order without a direct national access/checking change. |
| 1982 amendment, 1734 | **Excluded:** price-control initiative. |
| 1983 amendment, 1735 | **Excluded:** fuel duties and general citizenship/status rules without a direct national electoral component. |
| 1984 amendment, 1736 | **Excluded:** traffic charges, broadcasting and crime-victim policy. |
| 1985 amendment, 1737 | **Excluded:** education, health, stamp/alcohol/grain fiscal rules and school-year policy. |
| 1986 amendment, 1738 | **CCP tenancy content excluded; separate rules accepted — RC-CHE-15.** |
| 1987 amendment, 1739 | **Accepted — RC-CHE-16:** counterproposal ballot procedure. |
| 1990 amendment, 1740 | **CCP energy content excluded; separate rules accepted — RC-CHE-18.** |
| 1991 amendment, 1741 | **Accepted — RC-CHE-19:** voting/candidacy age 18. |
| 1992 amendment, 1742 | **Excluded:** Bretton Woods, reproduction/genetics, civilian service, Alpine transit and routine legislative-form amendments. The two parliamentary-resource bills were rejected at referendum and have no effect. |
| 1993 amendment, 1743 | **Excluded:** casinos, weapons, Laufental territorial transfer, national holiday, health/unemployment and fiscal measures. |
| 1994 amendment, 3031 | **Excluded:** road charges, Alpine transit and related fiscal policy. |
| 1995 amendment, 3032 | **Accepted — RC-CHE-20:** parliamentary expenditure brake. |
| 1996 amendment, 3033 | **Excluded:** languages, Vellerat transfer, military equipment, alcohol/parking and agriculture. |
| 1997 amendment, 3034 | **Excluded:** repeal of the gunpowder monopoly. |
| 1998 amendment, 3035 | **Excluded:** budget-balancing, public-transport infrastructure and temporary grain rules. |
| 1999 new, 954 | **Accepted — RC-CHE-21:** Federal Council eligibility and replacement Constitution. |
| 2000 amendment, 955 | **Accepted — RC-CHE-22:** federal justice reform. |
| 2001 amendment, 1203 | **Excluded:** diocesan approval and debt brake as ecclesiastical/fiscal policy without a new national political allocation. |
| 2002 amendment, 1205 | **CCP UN accession excluded; separate Act accepted — RC-CHE-23.** The Parliament Act independently qualifies. |
| 2003 amendment, 3204 | **Accepted — RC-CHE-24:** popular-rights reform and replacement standing orders. |
| 2004 amendment, 4102 | **Excluded:** life custody, fiscal equalization and fiscal order. |
| 2005 amendment, 4103 | **CCP genetically modified agriculture excluded; separate Act accepted — RC-CHE-25.** |
| 2006 amendment, 4104 | **Excluded:** education provisions. |
| 2007 content-only amendment, 4105; chronology non-event | **Constitutional event unsupported; separate Act accepted — RC-CHE-26.** No adopted constitutional amendment appears in S3; the Political Rights amendment independently qualifies. |
| 2008 content-only amendment, 4106; chronology non-event | **Constitutional criminal-law content excluded; separate Act accepted — RC-CHE-27.** The child-sex-offence initiative does not create a national political rule; the Parliament Act independently qualifies. |
| 2009 amendment, 4107 | **Excluded:** complementary medicine, temporary VAT financing, waiver of a general popular initiative, aviation finance and the minaret ban. The waiver does not enact a new general initiative mechanism. |
| 2010 amendment, 4108 | **Excluded:** human research and deportation/criminal-immigration policy. |
| 2011 chronology 10434/content 4109 | **CCP event unsupported and ID discrepancy preserved; separate Act accepted — RC-CHE-28.** S3 records no adopted 2011 constitutional amendment; oversight-information legislation independently qualifies. |
| 2012 amendment, 4110 | **Excluded:** second homes, gambling and youth-music policy. |
| 2013 amendment, 4111 | **Excluded:** executive remuneration. The direct-election-of-Federal-Council initiative failed and cannot supply dimension (d). |
| 2014 amendment, 4273 | **CCP content excluded; separate Act accepted — RC-CHE-29.** Railway finance, immigration, medical care and occupational criminal exclusions do not qualify; the Swiss Abroad Act independently qualifies. |
| 2015 amendment, 10054 | **CCP reproductive-medicine content excluded; separate Act accepted — RC-CHE-30.** |
| 2016 content-only amendment, 10055; chronology non-event | **Excluded and zero:** every constitutional initiative was rejected. The Intelligence Service Act's referendum operates the 2015 statute and creates no new 2016 formal rule; surveillance/criminal-procedure amendments do not establish the required national checking allocation. |
| 2017 amendment, 10056 | **Excluded:** third-generation naturalization, road/agglomeration fund and food security. |
| 2018 content-only amendment, 10175; chronology non-event | **CCP fiscal/cycling content excluded; separate Act accepted — RC-CHE-31.** Parliament's disclosure, document-access and initiative-rule reforms independently qualify. |
| 2019 chronology-only amendment, 10175 | **Constitutional event unsupported; separate Act accepted — RC-CHE-32.** S3 records only tax and Schengen statutes, not a constitutional amendment. The Treaty Competence Act independently qualifies. The reused `evntid 10175` in 2018 and 2019 is retained as a CCP identifier discrepancy, not collapsed into one legal event. |

## 6. Additional non-CCP candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1945–1948 postwar administration and 1948 electoral maintenance | Restoration and routine operation of existing rules; 1948 constituency/register changes do not demonstrate a new general access or authority rule. The 1946 standing orders qualify instead. |
| 1950–1955 constituency, judicial and administrative amendments | Technical electoral maintenance, ordinary procedure and routine administration; 1955 has no demonstrated new general national rule. The 1950 Article 72 rule qualifies formally but only as apportionment. |
| 1958–1962 ordinary judicial/parliamentary measures | Ordinary court organization and routine procedure are excluded; the 1958 Responsibility Act, 1959 civil-defence article and 1962 electoral/standing-order reforms qualify independently. |
| 1965–1967 political-rights and audit instruments | The 1965 facilitated-access and 1967 general audit acts qualify. Register administration and routine agency measures are excluded. |
| 1974 first expenditure amendment | **Excluded as ineffective:** the December 1974 text was linked to fiscal measures that failed and could not be brought into force. The replacement June 1975 text qualifies. The 1974 National Council rules independently make the year positive. |
| 1975–1978 political-rights implementation | The 1975 Swiss Abroad Act and 1976 Political Rights Act are formal in their adoption years. Referendum approval and the 1977/1978 commencement cycles do not create additional events. |
| 1972–2009 parliamentary-group grant revisions | The 1972 mechanism and 1988 replacement Act qualify formally. Subsequent amount/indexation changes in 1974, 1981, 1983, 1990, 1994, 2000, 2001, 2005, 2008 and 2009 are excluded where no new general mechanism is shown. They are persistence of dimension (c), not rolling structural episodes. |
| 1988–1989 parliamentary services and judicial-organization proposals | Routine parliamentary administration is excluded. The 1989 Federal Judicial Organisation bill was rejected in the 1990 referendum and has no effect; 1989 remains zero. |
| 1991–1992 parliamentary-resource and legislative-form bills | The 1991 compensation amendment and 1991 Infrastructure Act were rejected in 1992. The 1991 legislative-form amendment is routine form/publication/procedure, not a new substantive checking capacity. |
| 1996–2004 ordinary judicial and agency organization | Federal criminal/administrative court organization and ordinary jurisdiction/procedure do not independently establish constitutional adjudication or a new checking transfer. The 2000 constitutional reform and 2005 Supreme Court Act supply the accepted judicial anchors. |
| 2007–2008 political-rights, intelligence and parliamentary measures | The 2007 Political Rights and 2008 Parliament Act amendments qualify through the identified general rules. Formal legal cleanup, technical election administration and security administration alone do not qualify. |
| 2011 Swiss-abroad registration amendment | Simplified renewal of registration is technical administration; the separate oversight-information amendment supplies RC-CHE-28. |
| 2014 National Council election amendment | Apportionment/seat administration alone is not needed; the Swiss Abroad Act supplies the qualifying access rule. |
| 2015–2016 intelligence and surveillance measures | The 2015 NDG qualifies through independent and parliamentary checking. The 2016 referendum is operative evidence only. The 2016 surveillance/post-and-telecommunications revisions concern security/criminal procedure and do not independently establish a national political checking allocation. |
| 2018–2019 financial-order, cycling, tax and Schengen instruments | Fiscal, infrastructure, tax and treaty-policy content alone is excluded. The 2018 parliamentary reforms and 2019 treaty-competence allocation independently qualify. |
| Ordinary elections, court judgments, appointments, government formation, referendums on existing rules and failed initiatives throughout | These operate existing authority or fail to enact a rule. They are used only as expressly identified operative evidence and never as independent formal events. |

## 7. Accepted StructuralChange episode

Dimension labels are **(a)** separation/concentration/checking in practice, **(b)** independence/form of representation, **(c)** party–state relationship, and **(d)** capacity to control rulers. Dimension (d) is not media control.

### PS-CHE-01 — process [1972,1974], principal year 1974

**Effective pair: (c) 1972 + (a) 1974. Window: `1974-1972 = 2`. Confidence: medium-high. Direction: durable integration of parliamentary groups into public finance alongside new parliamentary checking capacity.**

- **(c) Permanent parliamentary-group finance — legal anchor:** Taggeldergesetz of 17 March 1972 and the Federal Assembly's implementing decree of 28 June 1972 establish annual grants for parliamentary groups' secretariats, with a base amount and a per-member amount (S10).
- **(c) Effective evidence:** the 1972 rules commenced on **1 July 1972**. Parliament's institutional history records that from 1972 groups received an annual CHF 5,000 base grant plus CHF 1,000 per member for secretariat costs; HLS independently records payments since 1972. Beneficiaries were continuing parliamentary groups, support concerned recurring institutional work, the relationship was rule-based and durable, and annual payment began in 1972 (S10, S21). This is parliamentary-party support, not a one-off candidate reimbursement.
- **(a) Parliamentary checking — legal anchor:** the fifth total replacement of National Council standing orders, adopted 4 October 1974 and effective **1 November 1974**, authorizes additional sessions beyond the four ordinary sessions, introduces the small-question procedure and changes quorum/committee rules (S5, S11).
- **(a) Effective evidence:** the official 1975 handbook reproduces the operating rules; Parliament's session history confirms that additional sessions became available in 1974, and the revision table identifies the new small-question channel. These were new operative checking capacities rather than editorial consolidation (S11, S21).
- **Alternative coding:** if the 1974 standing-order replacement is treated as routine consolidation without a new substantive check, dimension (a) and the episode fail. The first 1974 expenditure amendment cannot substitute because it never commenced; the 1975 replacement is also dimension (a) and cannot pair with itself. No later grant increase restarts dimension (c).

## 8. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1950 | Replacement standing orders, urgent-decree referendum, Article 72 | Parliamentary and popular checking is at most repeated (a). Article 72 is apportionment arithmetic, not (b); franchise/access alone is not a second dimension. |
| 1951–1957 | Fiscal/economic proposals and rejected civil-defence/initiative proposals | Excluded policy content and failed proposals establish no effective dimension. |
| 1958–1964 | Responsibility Act, civil defence, Article 72 and replacement standing orders | These are repeated checking/authority changes under (a). Fixed seats/apportionment are arithmetic, and no new (b), (c) or (d) dimension exists. |
| 1965–1970 | Facilitated voting, audit, Swiss-abroad legal relations and policy amendments | Facilitated access is not changed representative independence under (b); audit and other authority changes are (a); no party-finance or ruler-control dimension exists. |
| 1971–1973 | Female franchise, group grants, housing/economic amendments and 1973 religion/research | PS-CHE-01 starts with new dimension (c) in 1972. Female suffrage is access alone, not (b). There is no second dimension in 1973, and persistence cannot roll forward. |
| 1974–1977 | National Council checking, expenditure brake, Swiss-abroad access, Political Rights Act, treaty referendum | PS-CHE-01 pairs (c) 1972 with (a) 1974. The first 1974 expenditure text is ineffective; the 1975 expenditure rule and 1977 referendum changes repeat (a). Voting access and consolidation are not (b). |
| 1978–1985 | Jura, voting-age rejection, citizenship, media and policy amendments | Territorial/seat arithmetic and policy/status content do not supply different dimensions. No operative new representation, party–state or ruler-control change is shown. |
| 1986–1991 | Council rules, counterproposal ballot, 1988 group-finance replacement, 1990 National Council rules, voting age 18 | Counterproposal and standing orders remain (a). The 1988 Act recasts existing 1972 finance and cannot manufacture a new (c). Voting age is access alone. No valid pair. |
| 1992–1998 | Rejected resource bills, fiscal/territorial amendments, 1995 expenditure brake | Failed bills have no effect. The 1995 rule is (a); there is no new (b), (c) or (d). Party-resource persistence is not reused. |
| 1999–2005 | New Constitution, justice reform, Parliament Act/popular rights, Federal Supreme Court Act | Constitutional, judicial and parliamentary reforms repeatedly occupy (a). Eligibility for Federal Council is not direct popular control under (d), and no new (b)/(c) dimension is shown. |
| 2006–2011 | Education, political rights, incapacity determination, oversight information | Electoral access and incapacity rules do not create recall or a new electoral control over executive continuity under (d); oversight remains (a). No second dimension. |
| 2012–2017 | Failed direct Federal Council election, Swiss-abroad replacement, intelligence reform, 2016 referendum | The failed 2013 initiative cannot establish (d). Swiss-abroad access is not (b); intelligence oversight is (a); the 2016 referendum operates the 2015 Act. No pair. |
| 2018–2019 | Parliamentary disclosure/document access and treaty-competence allocation | Both are (a) checking/authority changes. No new representation, party–state or ruler-control dimension exists. |

All remaining windows have at most one supported new dimension, repeated dimension (a), access or seat arithmetic without changed representative independence, excluded policy/local content, failed proposals, implementation of an earlier act, or persistence of the 1972 finance relationship.

## 9. Annual-file construction, interpretation and review sensitivities

The CHE rows in `data_clean/regime_structural.csv` contain exactly the six required columns: `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.

- 75 ordered CHE rows, 1945–2019, with no duplicates;
- one sequential `RC-CHE` ID for each of the 32 formal-positive years and blank IDs on formal-zero rows;
- `structural_change = 1` only for `PS-CHE-01` in 1974, with blank structural IDs elsewhere;
- multiple acts in a year collapse into one annual formal ID;
- the structural pair satisfies `1974-1972 = 2`.

A formal one marks a new national rule. A structural one marks the year the second different effective dimension became operative. Formal ones without structural ones record legal changes without an established independent pair.

### Review-sensitive judgments

1. **PS-CHE-01 (1974), medium-high:** the episode depends on the 1974 replacement creating real checking capacity through additional sessions and small questions, rather than being only editorial consolidation. Official histories establish 1972 annual payments; no itemized 1972 appropriation ledger was recovered. Rejecting either point defeats the episode, and no alternative endpoint is available.
2. **1959 civil defence, medium:** Article 22bis is included as a general national emergency legislative/allocation rule, not as social policy. A reading limited to ordinary civil-protection administration would remove RC-CHE-05.
3. **1972 and 1988 group finance:** the 1972 general annual mechanism qualifies formally and structurally. The 1988 replacement also qualifies formally but does not reset dimension (c). Amount/indexation changes alone are excluded.
4. **1974/1975 expenditure rules:** the 1974 amendment could not commence and is excluded; the revised 1975 rule qualifies. The 1974 National Council rules independently support both the formal year and the structural (a) dimension.
5. **1976/1977 dating:** the Political Rights Act is formal in 1976, while the treaty-referendum and signature constitutional amendments use popular adoption in 1977. Approval/commencement does not create extra annual events.
6. **2015 intelligence reform, medium:** inclusion rests on AB-ND's independent inspection/information authority and parliamentary oversight, not on intelligence policy alone. Treating the Act as ordinary security administration would remove RC-CHE-30; the 2016 referendum remains implementation evidence.
7. **2018 parliamentary reform, medium:** the mixed package qualifies through disclosure, public committee-document access and substantive initiative rules. A reading confined to technical parliamentary administration would remove RC-CHE-31.
8. **CCP discrepancies:** 2007, 2008 and 2018 are content-only but positive through separate statutes; 2016 is content-only and zero; 2019 is chronology-only and positive through a separate statute. The 2011 chronology/content ID mismatch and reused `evntid 10175` in 2018/2019 are preserved. No CCP label is used to override the official referendum record.

### Source limitations

Pre-1999 CCP content rows contain no usable legal coding, and most post-1999 content is imputed from 2002. Accordingly, all accepted constitutional content was independently checked against official decrees, the referendum record or primary-text reproductions. Early standing orders and grant instruments are verified through official parliamentary reproductions and revision histories. The 1972 structural payment evidence is an official institutional history rather than a recovered line-item ledger; this is why the episode is medium-high rather than high. No accepted formal act rests solely on a secondary historical claim without a verifiable legal instrument.

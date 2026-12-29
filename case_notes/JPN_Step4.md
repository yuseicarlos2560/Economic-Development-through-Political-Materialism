# Japan Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** This coding applies
`docs/Coding_Protocol.md` §§3–4.1 and `docs/STEP4_CODING_WORKFLOW.md` §§1–15 and
§17. The validated annual rows are merged into `data_clean/regime_structural.csv`,
the canonical panel. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.
Elections, government formation, and alternation are used only as operative
corroboration where the changed legal rule actually governed an election.

## Result

- `RegimeChange = 1` in **22 country-years**: **1945–1950, 1952, 1975, 1980,
  1982, 1992, 1994, 1998–2000, 2005–2007, 2013–2015, and 2018**.
- `StructuralChange = 1` in **1947 and 1996 only**, for **PS-JPN-01
  [1945,1947]** and **PS-JPN-02 [1994,1996]**. Their effective pairs are
  respectively `(b) 1945 + (a) 1947` and `(c) 1995 + (b) 1996`.
- CCP has explicit coverage for all 75 years and one chronology/content event:
  **1946 new, evntid 575**. It is accepted as **RC-JPN-02** on the official legal
  text. CCP's other 74 rows are non-events; each was screened for separate national
  statutes and authoritative political rules rather than treated as proof of no
  qualifying act.
- Formal dating follows promulgation or formal entry into force. The Constitution
  was **promulgated on 3 November 1946**, producing RC-JPN-02, and **entered into
  force on 3 May 1947**, contributing to PS-JPN-01. The 1947 formal positive rests
  on separate implementing statutes, not a duplicate constitutional event.
- The 1994 party-subsidy statute is a 1994 formal event but became effective on
  **1 January 1995**. The new lower-house electoral system first operated in the
  **20 October 1996** general election. Thus 1996 is the second-dimension and
  principal structural year.

## Source register

S1 and S2 are candidate sources only. Official legal texts determine formal content;
official institutional, administrative, election, and parliamentary records determine
operation. The local CCP citations below deliberately identify the original raw files,
not the temporary Japan extracts.

- **S1 — Comparative Constitutions Project, Chronology v6:** original local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`, COW 740, 75 covered Japan rows;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — Comparative Constitutions Project, Content v3:** original local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, Japan's 1946 content row;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — Meiji constitutional baseline and occupation settlement:** National Diet
  Library (NDL), [constitutional and related documents](https://www.ndl.go.jp/constitution/e/etc/constitution.html),
  [Instrument of Surrender, 2 September 1945](https://www.ndl.go.jp/constitution/e/etc/c05.html);
  National Archives of Japan, [surrender and occupation record](https://www.archives.go.jp/exhibition/digital/tanjo_kenpo/contents/1_01.html).
- **S4 — SCAPIN-93, 4 October 1945:** NDL, [original directive image record](https://www.ndl.go.jp/modern/e/img_r/M003/M003-001r.html),
  [SCAP directive register](https://ndlsearch.ndl.go.jp/rnavi/occupation/SCA_1),
  [occupation and legal-repeal account](https://www.ndl.go.jp/modern/e/cha5/description03.html),
  and [operative reconstruction of political parties](https://www.ndl.go.jp/modern/e/cha5/description04.html).
- **S5 — 1945 election-law replacement and 1946 operation:** NDL,
  [general-election record](https://www.ndl.go.jp/modern/e/cha5/description05.html);
  Ministry of Internal Affairs and Communications (MIC),
  [official electoral history, including 17 December 1945 voting and candidacy changes](https://www.soumu.go.jp/main_content/001042908.pdf).
- **S6 — SCAPIN-550 public-office purge, 4 January 1946:** NDL,
  [SCAP directive register](https://ndlsearch.ndl.go.jp/rnavi/occupation/SCA_1) and
  [its application in the 1946 party/election record](https://www.ndl.go.jp/modern/e/cha5/description05.html).
- **S7 — Constitution of Japan:** NDL,
  [Government Printing Bureau-based text, including promulgation and Articles 41–100](https://www.ndl.go.jp/constitution/e/etc/c01.html);
  House of Representatives, [official English text](https://www.shugiin.go.jp/internet/itdb_english.nsf/html/statics/english/constitution_e.htm);
  NDL, [promulgation chronology](https://www.ndl.go.jp/constitution/etc/history.html).
- **S8 — 1947 implementing statutes and operation:** NDL,
  [detailed implementation chronology](https://www.ndl.go.jp/constitution/e/etc/history05.html) and
  [first Diet and elections](https://www.ndl.go.jp/constitution/e/outline/05outline.html);
  NDL Japanese Law Index, [House of Councillors Election Act, Act 11 of 24 February](https://hourei.ndl.go.jp/simple/detail?lawId=0000038692&current=-1),
  [Diet Act, Act 79 of 30 April](https://hourei.ndl.go.jp/simple/detail?lawId=0000038900&current=-1);
  e-Gov, [Cabinet Act, Act 5 of 1947](https://elaws.e-gov.go.jp/document?lawid=322AC0000000005),
  [Imperial House Act, Act 3 of 1947](https://elaws.e-gov.go.jp/document?lawid=322AC0000000003),
  and [Court Act, Act 59 of 1947](https://elaws.e-gov.go.jp/document?lawid=322AC0000000059);
  Supreme Court, [official history: Court launched with the Constitution on 3 May 1947](https://www.courts.go.jp/vc-files/courts/file2/20916002.pdf).
- **S9 — Political Funds Control Act and amendment history:** NDL Japanese Law Index,
  [Act 194 of 29 July 1948 and official amendment register](https://hourei.ndl.go.jp/simple/detail?lawId=0000040323&current=-1);
  e-Gov, [current statutory text and enactment metadata](https://elaws.e-gov.go.jp/document?lawid=323AC0000000194);
  MIC, [official overview of organization, reporting, and donation regulation](https://www.soumu.go.jp/senkyo/seiji_s/data_seiji/pdf/siking.pdf).
- **S10 — Organization Control Order, Cabinet Order 64 of 4 April 1949:** NDL,
  [official legal metadata and repeal history](https://hourei.ndl.go.jp/simple/detail?lawId=0000041219&current=-1);
  National Archives, [signed original](https://www.digital.archives.go.jp/file/132753) and
  [dissolution/public-office-removal implementation record](https://www.digital.archives.go.jp/item/2327935).
- **S11 — Public Offices Election Act, Act 100 of 15 April 1950:** NDL,
  [official legal metadata and complete amendment history](https://hourei.ndl.go.jp/simple/detail?current=2&lawId=0000042425);
  e-Gov, [statutory text](https://elaws.e-gov.go.jp/document?lawid=325AC0000000100).
  The Act consolidated the general lower- and upper-house selection rules; the
  history separately identifies later substantive and technical amendments.
- **S12 — 1952 sovereignty restoration and organization controls:** Ministry of
  Foreign Affairs, [San Francisco Peace Treaty effective 28 April 1952 and sovereignty restoration](https://www.mofa.go.jp/region/europe/russia/territory/edition92/period4.html);
  Ministry of Justice Japanese Law Translation,
  [Subversive Activities Prevention Act, Act 240 of 21 July 1952, especially Articles 5–11 and supplementary repeal of the 1949 Order](https://www.japaneselawtranslation.go.jp/ja/laws/view/4045/tb);
  House of Representatives, [enacted text](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/houritsu/01319520721240.htm).
- **S13 — 1975 party-finance reform:** NDL,
  [official Diet consideration of Act 64 of 1975](https://kokkai.ndl.go.jp/simple/detail?minId=107515254X02219750704&spkNum=63);
  S9 for promulgation on 15 July and the substantive first-revision record. The reform
  supplied general donation ceilings and party/political-organization finance rules;
  associated election-law cross-references were technical.
- **S14 — 1980 party-finance reform:** NDL,
  [Act 107 of 8 December 1980, official bill record](https://hourei.ndl.go.jp/simple/detail?lawId=0000069161&current=-1);
  S9 for the second substantive revision. It brought politicians' funds within
  political-organization handling and disclosure rules.
- **S15 — 1982 upper-house electoral replacement:** NDL,
  [official upper-house selection review](https://dl.ndl.go.jp/view/download/digidepo_1166395_po_200901.pdf?contentNo=1),
  [Diet record on the replacement of the nationwide candidate constituency by closed-list PR](https://kokkai.ndl.go.jp/simple/detail?minId=109614226X00419820421&spkNum=0);
  S11 for Act 81 of 24 August 1982 and its 1983 application.
- **S16 — 1992 party-finance reform:** NDL,
  [Act 99 of 16 December 1992](https://hourei.ndl.go.jp/simple/detail?lawId=0000078764&current=-1) and
  [Diet explanation of fundraising-party and financial regulation](https://kokkai.ndl.go.jp/simple/detail?minId=112504219X00219921130&spkNum=100);
  S9 for the third substantive revision.
- **S17 — 1994 electoral, party-finance, subsidy, and party-legal-personality acts:**
  NDL, [Public Offices Election Act amendment, Act 2 of 4 February](https://hourei.ndl.go.jp/simple/detail?lawId=0000079798&current=-1),
  [Party Subsidies Act, Act 5 of 4 February](https://hourei.ndl.go.jp/simple/detail?lawId=0000079801&current=-1), and
  [Party Legal Personality Act, Act 106 of 25 November](https://hourei.ndl.go.jp/simple/detail?lawId=0000080578&current=-1);
  MIC, [party-subsidy legal and administrative guide](https://www.soumu.go.jp/main_content/000161030.pdf);
  NDL, [parliamentary explanation of the four political-reform bills](https://kokkai.ndl.go.jp/simple/detail?minId=112805254X00419931013&spkNum=6).
- **S18 — Actual party-subsidy operation in 1995:** MIC S17 establishes effect on
  1 January 1995 and quarterly payments on party applications; NDL,
  [official 1995–1996 party-grant use-report publication catalogue](https://ndlsearch.ndl.go.jp/books/R000000004-I4346376);
  NDL, [11 December 1995 Diet record discussing a party's grant for that year](https://kokkai.ndl.go.jp/simple/detail?minId=113415254X01719951211).
  These establish operation through the first annual grant/reporting cycle, rather
  than inferring it from enactment.
- **S19 — 1996 electoral operation:** MIC,
  [official review recording the first single-member/parallel-PR election on 20 October 1996](https://www.soumu.go.jp/main_content/000562329.pdf) and
  [election results noting introduction from 1996](https://www.soumu.go.jp/main_content/000930924.pdf).
- **S20 — Overseas voting, 1998 and 2006:** MIC,
  [official dates, scope, and implementation record](https://www.soumu.go.jp/senkyo/hoho.html) and
  [2006 amendment comparison](https://www.soumu.go.jp/senkyo/senkyo_s/news/senkyo/pdf/060830_1_1.pdf).
  The 1998 Act was promulgated on 6 May; registration and voting provisions operated
  from 1999 and 2000. The 2006 Act was promulgated on 14 June and extended overseas
  voting to lower-house single-member and upper-house territorial districts from
  1 June 2007.
- **S21 — 1999 party-finance reform:** House of Representatives,
  [official summary of Act 159 of 1999](https://www.shugiin.go.jp/internet/itdb_annai.nsf/html/statics/ugoki/h12ugoki/146/f146senk.htm);
  NDL, [promulgation on 20 December 1999](https://hourei.ndl.go.jp/simple/detail?lawId=0000086222&current=-1).
  It prohibited corporate and other organizational donations to politicians' fund
  management organizations and revised party-fundraising rules from 2000.
- **S22 — 2000 open-list upper-house reform:** MIC,
  [official amendment record: promulgation 1 November, effect 21 November 2000](https://www.soumu.go.jp/senkyo/senkyo_s/news/senkyo/san_kaisei/index.html) and
  [candidate-choice provisions](https://www.soumu.go.jp/senkyo/senkyo_s/news/senkyo/san_kaisei/san_kaisei_1.html);
  NDL, [official selection-system review](https://dl.ndl.go.jp/view/download/digidepo_1000581_po_0610.pdf?contentNo=1).
  It first governed the 2001 ordinary upper-house election.
- **S23 — 2005 party-finance amendments:** MIC,
  [official notices of Acts 104 and 105 of 2 November 2005](https://www.soumu.go.jp/menu_kyotsuu/melmaga/mail-back/200511/051102.html);
  S9 for the sixth and seventh substantive revisions. They restricted inter-
  organizational donations and supplied general party-branch dissolution/reporting
  rules.
- **S24 — 2007 constitutional-referendum and party-finance rules:** NDL,
  [Act on Procedures for Amendment of the Constitution, Act 51 of 18 May 2007](https://hourei.ndl.go.jp/simple/detail?lawId=0000110146&current=5);
  MIC, [official referendum rules and operation](https://www.soumu.go.jp/senkyo/kokumin_touhyou/syushi.html),
  [18 May 2007 promulgation and 18 May 2010 effect](https://www.soumu.go.jp/senkyo/kokumin_touhyou/common/pdf/leaflet.pdf), and
  [December 2007 Political Funds Control Act reform](https://www.soumu.go.jp/senkyo/seiji_s/kspamph19/);
  S9 for Acts 107 and 135 of 2007.
- **S25 — 2013 restoration of adult wards' voting rights:** NDL,
  [Act 21 of 31 May 2013](https://hourei.ndl.go.jp/simple/detail?lawId=0000129608&current=-1);
  MIC, [30 June 2013 implementation](https://www.soumu.go.jp/main_content/000233157.pdf) and
  [administrative instructions to election commissions](https://www.soumu.go.jp/main_content/000233484.pdf).
- **S26 — 2014 referendum voting age:** NDL,
  [Act amending the constitutional-referendum procedure, 20 June 2014](https://hourei.ndl.go.jp/simple/detail?lawId=0000132904&current=-1);
  MIC, [official account of the reduction from 20 to 18 after four years](https://www.soumu.go.jp/main_content/000302295.pdf).
- **S27 — 2015 national voting age and upper-house districts:** MIC,
  [official voting-age amendment record, promulgated 2015 and effective 19 June 2016](https://www.soumu.go.jp/senkyo/senkyo_s/news/senkyo/senkyo_nenrei/);
  NDL, [constitutional/electoral review identifying Act 43 of 2015](https://dl.ndl.go.jp/view/download/digidepo_11643610_po_20200304.pdf?contentNo=1);
  S19 for the official electoral review's account of the first cross-prefecture
  combined districts. S11 identifies promulgation on 19 June 2015.
- **S28 — 2018 upper-house priority-candidate rule:** MIC,
  [official amendment summary](https://www.soumu.go.jp/main_content/000566100.pdf),
  [statutory explanation](https://www.soumu.go.jp/senkyo/senkyo_s/news/senkyo/san_kaisei_h30/index.html), and
  [implementation instructions](https://www.soumu.go.jp/main_content/000751553.pdf);
  S11 for Act 75 of 25 July 2018. The rule first operated in the 2019 election.
- **S29 — Screen for rejected electoral, judicial, parliamentary, emergency, and
  administrative candidates:** S11's complete amendment register; MIC,
  [official post-reform institutional review](https://www.soumu.go.jp/main_content/000562329.pdf),
  [overseas-voting history](https://www.soumu.go.jp/senkyo/hoho.html), and
  [election-system chronology](https://www.soumu.go.jp/main_content/000652738.pdf);
  NDL, [Diet and electoral legislation review](https://dl.ndl.go.jp/view/prepareDownload?itemId=info%3Andljp%2Fpid%2F11343116&contentNo=1);
  Supreme Court S8 for continued exercise of existing review authority.

## 1. Continuity, national scope, and dating

JPN is **one continuous panel country**. It follows the Meiji constitutional order,
the 1945 surrender and Allied occupation, the 1946/1947 postwar constitutional
replacement, and the continuing postwar order through 2019. The 1889 Constitution and
its elected lower house, appointed/hereditary House of Peers, imperial executive, and
pre-1947 judiciary supply the pre-period baseline; they are not redated into 1945
(S3). Territorial changes, the occupation, and restoration of sovereignty do not
create separate panel countries.

The 1945–1947 instruments require separate determinations:

1. The **Instrument of Surrender** subjected the Emperor and Japanese Government to
   the Supreme Commander and accepted implementation of the Potsdam terms. This was
   a direct formal allocation of national political authority and is included in
   RC-JPN-01. Military disarmament and territorial clauses alone would not qualify
   (S3).
2. **SCAPIN-93** required abrogation of the Peace Preservation Law and related
   restrictions, released political prisoners, and removed restrictions on assembly,
   association, and political organization. Its direct national component was the
   restoration of opposition organization and competition, not rights language in
   isolation (S4).
3. The **17 December 1945 House of Representatives election-law amendment** gave
   women voting and candidacy rights on the same terms as men and reduced voting and
   candidacy ages from 25 to 20 and 30 to 25. It directly changed national political
   access (S5).
4. **SCAPIN-550** imposed general removal and exclusion rules for public office,
   including national political candidacy, and operated in the 1946 election. It is
   included in RC-JPN-02. The year's constitutional replacement independently
   qualifies (S6, S7).
5. The **3 November 1946 Constitution** directly supplied popular sovereignty, a
   symbolic emperor, elected bicameral legislature, parliamentary cabinet, judicial
   independence and constitutional review, national investigation and impeachment,
   legislative finance, and amendment by Diet initiative plus popular ratification
   (S7). Its **3 May 1947** implementation is an effective structural date, not a
   second formal promulgation year (S8).
6. The 1947 **House of Councillors Election Act, Diet Act, Cabinet Act, Court Act,
   Imperial House Act, national electoral-administration, audit, and judicial-
   impeachment instruments** created the new general rules implementing national
   selection, succession, interbranch authority, and checks. They collapse into
   RC-JPN-03. Local Autonomy Act provisions alone would be subnational and excluded
   (S8).
7. The **San Francisco Peace Treaty**, effective 28 April 1952, ended the occupation
   settlement and restored full sovereignty. The 1952 organization-control statute
   separately supplied national restrictions and dissolution authority. Both belong
   to RC-JPN-07 (S12).

For RegimeChange, national voting/candidacy, party recognition/competition and
substantive finance, selection and tenure of national officers, constitutional
review, interbranch allocation, emergency/decree authority, and operative national
checks qualify. Local autonomy alone, rights or policy without a direct national
rule, ordinary judicial procedure, technical voting/campaign administration,
constituency maintenance, seat arithmetic alone, individual succession, failed
proposals, and court judgments under existing powers do not.

For StructuralChange, each dimension has a distinct substantive meaning. Franchise
expansion is not automatically `(b)`; repeated electoral/checking changes remain one
dimension; private campaign regulation is not permanent party–state integration;
and alternation or routine institutional operation cannot supply a new dimension.
Effective years control the `end-start <= 2` test.

## 2. Accepted formal-event ledger

“Non-event” means CCP records no constitutional event in that year. Multiple acts
collapse into one annual ID. Every formal positive year below is supported by an
official act, not by a CCP label alone.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-JPN-01 | 1945 | Non-event | Surrender subjected national government to the Supreme Commander; SCAPIN-93 removed national political-organization restrictions; the 17 December election-law amendment changed national voting, candidacy, and selection rules | S1–S5 |
| RC-JPN-02 | 1946 | **New, evntid 575** | Constitution promulgated 3 November replaced national sovereign, executive, legislative, judicial, checking, and amendment rules; SCAPIN-550 supplied general national public-office/candidacy exclusions | S1, S2, S6, S7 |
| RC-JPN-03 | 1947 | Non-event | House of Councillors Election Act established direct national upper-house selection and staggered terms; Diet, Cabinet, Court, Imperial House, electoral-administration, audit, and impeachment instruments supplied the new general national authority, checking, and succession rules effective with the Constitution | S8 |
| RC-JPN-04 | 1948 | Non-event | Political Funds Control Act supplied general political-organization notification, financial reporting, disclosure, and donation rules governing national party competition | S9 |
| RC-JPN-05 | 1949 | Non-event | Organization Control Order replaced the 1946 order and supplied general designation, dissolution, property, and public-office exclusion rules for political and related organizations; dissolutions were implemented | S10 |
| RC-JPN-06 | 1950 | Non-event | Public Offices Election Act consolidated and replaced the general lower- and upper-house national selection, candidacy, administration, and dispute rules | S11 |
| RC-JPN-07 | 1952 | Non-event | Peace Treaty restored full national sovereignty on 28 April; Subversive Activities Prevention Act replaced the 1949 Order with general organization restriction/dissolution and independent commission procedures | S12 |
| RC-JPN-08 | 1975 | Non-event | First substantive Political Funds Control Act revision supplied general donation ceilings and national party/political-organization finance rules | S9, S13 |
| RC-JPN-09 | 1980 | Non-event | Second substantive Political Funds Control Act revision brought politicians' funds within general political-organization handling and disclosure rules | S9, S14 |
| RC-JPN-10 | 1982 | Non-event | Public Offices Election Act amendment replaced the upper-house nationwide candidate constituency with closed-list proportional representation and supplied party-list selection rules | S11, S15 |
| RC-JPN-11 | 1992 | Non-event | Third substantive Political Funds Control Act revision supplied general political-fundraising-party, donation, asset, and reporting rules | S9, S16 |
| RC-JPN-12 | 1994 | Non-event | Political-reform acts replaced lower-house medium-district SNTV with single-member districts plus regional closed-list PR, revised party finance, created recurring state party subsidies, and supplied legal personality for subsidized permanent parties | S11, S17 |
| RC-JPN-13 | 1998 | Non-event | Public Offices Election Act amendment created overseas registration and voting access for national proportional elections | S11, S20 |
| RC-JPN-14 | 1999 | Non-event | Fifth substantive Political Funds Control Act revision prohibited corporate/organizational donations to politicians' fund management organizations and changed party-fundraising rules | S9, S21 |
| RC-JPN-15 | 2000 | Non-event | Public Offices Election Act amendment replaced closed-list upper-house PR with candidate-preference open-list PR, changing voters' choice and representatives' dependence on predetermined party order | S11, S22 |
| RC-JPN-16 | 2005 | Non-event | Sixth and seventh Political Funds Control Act revisions restricted inter-organizational donations and supplied general party-branch dissolution and reporting rules | S9, S23 |
| RC-JPN-17 | 2006 | Non-event | Public Offices Election Act amendment extended overseas voting from PR only to lower-house single-member and upper-house territorial elections and expanded registration opportunities | S11, S20 |
| RC-JPN-18 | 2007 | Non-event | Act 51 supplied the general constitutional-initiative and national-referendum procedure implementing Article 96; Political Funds Control Act revisions supplied general political-organization audit, reporting, and donation rules | S9, S24 |
| RC-JPN-19 | 2013 | Non-event | Act 21 removed adult guardianship as a national voting/candidacy disqualification and restored those rights | S11, S25 |
| RC-JPN-20 | 2014 | Non-event | Amendment to the constitutional-referendum procedure reduced national referendum voting age from 20 to 18 after four years | S26 |
| RC-JPN-21 | 2015 | Non-event | Act 43 reduced national voting age from 20 to 18 and introduced cross-prefecture combined upper-house districts | S11, S27 |
| RC-JPN-22 | 2018 | Non-event | Public Offices Election Act amendment introduced party-designated priority candidates within open-list upper-house PR and changed national district/PR selection provisions | S11, S28 |

All other years have `regime_change = 0`. Effective implementation years such as 1947,
1995, 1996, 2000, 2001, 2007, 2010, 2016, 2018, and 2019 do not generate additional
formal events unless a separate qualifying act was promulgated in that year.

## 3. Complete CCP-event disposition

| CCP event | Disposition and legal reason |
|---|---|
| 1946 new, evntid 575 | **Accepted — RC-JPN-02.** The official text, promulgated 3 November 1946, directly replaces national access, selection, tenure, institutional authority, and checking rules. Article 100 and the implementation record preserve 3 May 1947 as the effective date (S7, S8) |

There are no other CCP amendments, replacements, reinstatements, suspensions, or
content-only events in the supplied Japan inputs. The 74 non-event years are not a
legal-content finding; 21 of them have separate qualifying national acts in the
ledger. S1's explicit `ccp_coverage` is true for all 75 years.

## 4. Non-CCP candidates and rejected formal acts

The screen used the full Public Offices Election Act and Political Funds Control Act
histories, the post-reform official electoral review, national judicial and Diet
records, and targeted national emergency/security and parliamentary instruments.
The following dispositions record why the remaining serious candidates do not create
additional positive years.

| Act/window | Determination |
|---|---|
| Meiji Constitution and pre-1945 election/parliamentary rules | Baseline only; no pre-period act is redated into 1945 (S3) |
| Potsdam Declaration and surrender's disarmament/territorial clauses | The surrender's direct subordination of national authority is included in RC-JPN-01. Military, territorial, economic, and general-policy components do not independently qualify (S3) |
| 1945 ordinary reconstruction, economic, education, and local directives | No direct general national political-access or authority rule; excluded. SCAPIN-93 is accepted specifically for national political organization/competition (S4) |
| 1946–1947 individual appointments, cabinet formation, and public-office purge administration | Individual decisions are not separate events. SCAPIN-550's general candidacy rule belongs to 1946; later individual exclusions are implementation only (S6) |
| 1947 Local Autonomy Act and civil/criminal/civil-service revisions | Local-only authority, general rights, routine procedure, or administration do not independently qualify; the national implementing statutes are accepted in RC-JPN-03 (S8) |
| 1948 National Diet Library and routine parliamentary administration | Research/support organization and administration do not create a new national checking power (S29) |
| 1951 Public Offices Election Act 25 and 1952 Act 307 | Principal changes concerned election administration, campaign rules, and abolition/alteration of home-voting procedure. They did not change national voting eligibility, selection form, or institutional authority; excluded as technical voting/campaign administration (S11, S29) |
| 1953–1958 numbered electoral amendments | The screened Acts 180/1953, 122, 170 and 207/1954, 183/1955, 8/1956, and 75/1958 concern campaign, polling, local rules, administrative consolidation, or district/seat maintenance rather than a new general national access/authority rule (S11) |
| 1954–1955 police, Self-Defense Forces, and LDP formation | Security/public administration and party formation/turnover do not themselves change national political rules; no structural inference from the start of LDP dominance |
| 1960 security settlement and subsequent foreign/security policy | External alliance and policy content do not directly change national access or interbranch authority (S29) |
| 1962, 1964–1970, and 1974 numbered electoral amendments | Screened Acts 112/1962, 132 and 164/1964, 49/1965, 77/1966, 39/1968, 30 and 48/1969, 127/1970, and 72/1974: apportionment, constituency maintenance, campaign, polling, and technical administration; no new general national selection form or voting/candidacy right established (S11, S29) |
| 1968 Ogasawara and 1971–1972 Okinawa reversion instruments | Territorial application/reversion and associated technical election adjustments do not alone change the national political rule set (S11) |
| 1975 associated Public Offices Election Act 63 | Technical cross-references accompanying party-finance reform; the qualifying 1975 content is Act 64 (S9, S13) |
| 1978, 1981, 1983–1989 electoral amendments | Campaign communications, deposits/administration, apportionment, and constituency maintenance. No direct new national voting/candidacy right or different representative-selection rule beyond the accepted 1982 closed-list replacement (S11, S29) |
| 1980 and 1992 finance changes as StructuralChange | Accepted formally as general finance rules, but disclosure, donation, and fundraising regulation do not themselves establish durable public financing of permanent parties |
| 1990–1991 electoral/constitutional proposals and 1993 government alternation | Failed proposals and government formation are excluded; no enacted qualifying national rule established (S29) |
| 1994 electoral district-drawing commission | Its general selection role is included in the 1994 reform. Routine boundary recommendations and later redistricting are not separate events (S17, S19) |
| 1995 Party Subsidies Act amendment | Removal/recalculation of a grant ceiling is an amount/formula revision to an existing mechanism, not a new structural episode; associated electoral changes concerned campaign/administration (S9, S11, S17) |
| 1996 Public Offices Election Act 102 | The record identifies revised party election-campaign rules and implementation of the existing 1994 system, not a new representative-selection form; excluded as a separate formal event. The 1996 first election supplies operative structural evidence only (S11, S19) |
| 1997 polling-hour/register amendments | Technical election administration; no change in eligibility or selection authority (S19, S29) |
| 1998–1999 constitutional research commissions and Diet procedural changes | Internal deliberation and research support do not create a new constitutional proposal or checking power. Overseas voting (1998) and substantive party finance (1999) are accepted separately (S29) |
| 1999 shipboard/overseas voting mechanics | Voting-channel and administrative changes do not create a separate general national right; the substantive 1998 access rule is already coded (S20, S29) |
| 2000 reduction of PR seats and associated amendments | Seat arithmetic alone is not a structural dimension; technical parts are not formal events. Act 118's open-list candidate-choice change is accepted (S22) |
| 2001 first open-list election | Operative corroboration only; no new 2001 general rule (S22) |
| 2002 electoral redistricting/apportionment | Constituency maintenance and seat arithmetic, excluded (S19, S29) |
| 2003 early voting, overseas voting-channel choice, and manifesto rules | Voting convenience and campaign communication do not change national eligibility or selection form (S19, S20) |
| 2004 civil-protection and justice-system reforms | Emergency response organization and lay adjudication/routine judicial procedure do not create a national emergency decree power or new constitutional check (S8, S29) |
| 2005 Supreme Court overseas-voting judgment | A judgment applying existing constitutional/review authority is not itself a new formal rule. The enacted 2006 extension qualifies (S20) |
| 2006 upper-house apportionment and special overseas/absentee voting procedures | Seat/district maintenance and technical voting channels excluded; Act 62's extension to national territorial elections is accepted (S11, S20) |
| 2007 national campaign/electronic-voting proposals and electoral amendments | Campaign-method changes and an unconsummated electronic-voting proposal are excluded. The referendum and substantive finance acts qualify independently (S19, S24, S29) |
| 2008–2012 government alternation, annual appropriations, and recurring party grants | Alternation and persistence under existing rules are excluded; no new permanent-party integration episode arises |
| 2011 disaster administration and 2012 influenza/emergency/security legislation | Disaster/public-health and security measures do not establish a general national emergency/decree allocation or suspend ordinary legislative authority (S29) |
| 2012–2013 lower-house apportionment and redistricting | Technical constituency maintenance and seat arithmetic excluded (S11, S19) |
| 2013 internet campaigning and National Security Council creation | Campaign communication and administrative/security coordination do not directly change national voting, candidacy, selection, or interbranch authority. Adult-ward voting restoration is accepted separately (S25, S29) |
| 2014 national security and administrative legislation | Policy/administration without a new national political-access or authority rule; the referendum voting-age amendment qualifies (S26) |
| 2015 national security legislation | Defense policy and military authority in external operations do not themselves change national political access or checks; Act 43 qualifies separately (S27) |
| 2016 operation of 18-year voting, common polling places, registers, and redistricting | Delayed implementation of Act 43 is not a new formal event; voting convenience and district maintenance are excluded (S11, S27, S29) |
| 2017 district revision and ordinary government formation | Constituency maintenance and officeholding under existing rules excluded (S11, S19) |
| 2018 Act on Promotion of Gender Equality in the Political Field | It asks parties to set targets and improve candidate selection but imposes no binding national candidacy quota or selection rule; excluded. Act 75's operative priority-list rule qualifies independently (S28) |
| 2018–2019 referendum voting-environment amendments | Witness selection, broadcasting, and voting-environment mechanics do not create a new general constitutional-decision rule (S24) |
| 2019 imperial succession, individual cabinet succession, election-cost, and technical administration | The special abdication/succession concerns an individual transition under the constitutional order, not a new general succession rule; annual appropriations and technical administration excluded |

## 5. Accepted StructuralChange episodes

### PS-JPN-01 — process interval [1945,1947], effective pair 1945–1947, principal year 1947

**Confidence: high. Direction: separation of national authority and more independent
representative competition under continuing occupation constraints.** The positive
code records change, not completion of democracy. The 1946 purge restricts candidacy
but remains within dimension `(b)` and is not relabelled as a second dimension.

#### Dimension (b): independence of representation — opposition organization and competition restored

- **Legal/institutional anchors:** SCAPIN-93 required abrogation of the Peace
  Preservation Law and other restrictions on assembly, association, speech, and
  political imprisonment; the 17 December 1945 election law then supplied general
  national voting and candidacy rules (S4, S5).
- **Effective date:** **1945**, when the directive was implemented and opposition
  parties reorganized.
- **Operative evidence:** the Communist Party resumed open publication and activity;
  Socialist, Liberal, and Progressive parties were founded in November–December
  1945. These organizations competed in the 10 April 1946 general election under the
  new access rules (S4, S5). Party competition supplies the dimension; winners and
  seat shares do not.
- **Distinct content:** this is the admission of previously suppressed opposition to
  national representative competition. The franchise expansion alone is not relied
  on as `(b)`.

#### Dimension (a): separation/checking — parliamentary cabinet and independent constitutional judiciary operating

- **Legal/institutional anchors:** the 1946 Constitution made the elected Diet the
  sole law-making organ, vested executive power in a Cabinet collectively
  responsible to the Diet, supplied confidence/designation rules, vested judicial
  power in an independent Supreme Court and inferior courts, transferred judicial
  administration/rule-making to the Supreme Court, and supplied constitutional
  review and investigation/impeachment powers (Articles 41–81, 90 and 96). The Diet,
  Cabinet, Court, audit, and impeachment statutes implemented those capacities (S7,
  S8).
- **Effective date:** **3 May 1947**, when the Constitution and implementing statutes
  entered into force.
- **Operative evidence:** the Supreme Court began operation on 3 May with judicial
  administration independent of the executive; the first House of Councillors and
  House of Representatives elections under the new order occurred on 20 and 25 April,
  and the first National Diet convened on 20 May (S8). These are institutional
  operations, not an inference from the subsequent Katayama cabinet.
- **Distinct content:** the new interbranch allocation and checking capacity are
  independent of party admission and representative competition.

The effective pair satisfies `1947 - 1945 = 2`. **Alternative reading:** if `(b)` is
dated only when the wholly elected House of Councillors replaced the House of Peers,
the 24 February 1947 election act, 20 April election, and May Diet operation put both
`(b)` and `(a)` in 1947. The principal year therefore remains **1947**. The 1945
surrender's external supreme authority is a formal national-authority change but is
not counted as a separate domestic separation-of-powers dimension; counting it again
in 1947 would manufacture a rolling occupation episode.

### PS-JPN-02 — process interval [1994,1996], effective pair 1995–1996, principal year 1996

**Confidence: medium-high. Direction: mixed.** Single-member territorial selection
and closed-list PR changed representative relationships and party dependence, while
rule-based state financing integrated qualifying permanent parties into annual public
support. Multiparty integration can reduce discretionary ruling-party capture while
still being `(c)`; it is not described as simple party–state separation.

#### Dimension (c): party–state relationship — recurring permanent-party finance operating

- **Legal/institutional anchors:** the Party Subsidies Act, Act 5 of 4 February 1994,
  established annual grants to qualifying continuing political parties, based on Diet
  membership and prior national vote, with notification, legal-personality,
  application, payment, accounting, audit, and publication machinery. The companion
  Party Legal Personality Act enabled recipient parties to obtain corporate status
  (S17).
- **Effective date:** **1 January 1995**, the Act's official effective date and first
  annual reference/payment cycle (S17, S18).
- **Operative evidence:** MIC records quarterly grant payments on party requests and
  annual use reporting; the official 1995/1996 use-report publication and the December
  1995 Diet record document the first operating annual grant cycle (S18). This was
  support for continuing parties' ordinary political activity, not a candidate
  reimbursement or one-off campaign payment.
- **Distinct content:** durable public financing of permanent party organizations is
  independent of the way representatives are selected.

#### Dimension (b): independence/form of representation — territorial/list selection replacement operating

- **Legal/institutional anchor:** Act 2 of 4 February 1994 and associated boundary
  legislation replaced lower-house medium-district single non-transferable voting
  with single-member territorial districts plus regional closed-list PR. Voters and
  representatives consequently faced distinct territorial candidacy and party-list
  selection rules (S17).
- **Effective date:** **20 October 1996**, when the new selection rule first governed
  a general election (S19).
- **Operative evidence:** MIC's election records and official institutional review
  identify the 41st general election on that date as the first conducted under the
  single-member/parallel-PR system (S19). The legal rule supplies `(b)`; resulting
  seat shares and subsequent alternation do not.
- **Distinct content:** the direct territorial/list selection replacement is not
  another description of party finance. The addition of PR seats alone would be
  arithmetic; the accepted content is the replacement of the prior territorial
  candidate-selection system and party-list dependence.

The effective pair satisfies `1996 - 1995 = 1`. **Alternative endpoint:** a purely
legal-capacity reading could treat the electoral rule as effective at its 1994
promulgation and place the second dimension at subsidy operation in 1995. The retained
coding uses actual first application in 1996, consistent with the operative-evidence
rule; **1995 is the review-sensitive alternative principal year**, not an additional
episode. Later annual subsidies and elections are persistence and do not generate new
events.

## 6. Rejected structural windows

| Window | Rejection reason |
|---|---|
| 1945 surrender plus opposition restoration | The surrender qualifies formally because it directly allocated national authority. It is not separately relabelled as a new domestic separation-of-powers dimension; PS-JPN-01 rests on the operative 1947 parliamentary/judicial allocation |
| 1945–1946 franchise expansion and public-office purge | Franchise expansion alone does not establish `(b)`. Opposition admission and subsequent candidacy exclusions are opposite movements within the same `(b)` dimension, not independent dimensions. The 1947 pair is evaluated separately |
| 1947–1949 implementing institutions and organization dissolutions | The 1947 checking institutions are `(a)` and 1949 actual organization exclusions could affect `(b)`, but reusing the already-consummated 1947 dimension to create a second 1949 episode would be rolling persistence. No new 1949 `(a)`, `(c)`, or `(d)` change was established |
| 1948–1950 party-finance regulation and electoral consolidation | Disclosure/donation regulation does not show durable public support for permanent parties, and the 1950 consolidation did not introduce a new independent representative form comparable to the 1947 upper-house replacement. No two dimensions |
| 1952 sovereignty restoration and Subversive Activities Prevention Act | Sovereignty restoration supplies at most `(a)`. The statute created formal dissolution capacity, but no actual party exclusion/dissolution under the new Act was established in the window; formal text alone cannot supply `(b)` |
| 1955 LDP formation and long one-party predominance | Party merger, electoral success, and continued officeholding are political outcomes under existing rules, not party–state fusion or another new dimension |
| 1960s–1970s court judgments and parliamentary disputes | Courts and Diet operated existing checking powers. Judgments, resistance, and government turnover are not new formal rules or new structural capacities (S8) |
| 1975, 1980, and 1992 finance reforms | General donation, disclosure, and fundraising rules qualify formally but do not demonstrate durable permanent-party public financing or another effective dimension. No two-dimension pair |
| 1982–1983 closed-list upper-house PR | The party-list replacement can support `(b)` and operated in 1983, but it is one dimension only. Seat totals and changed party shares are arithmetic corroboration, not a second dimension |
| 1993 alternation and non-LDP coalition | Government formation/alternation under existing rules cannot supply a dimension or move the structural date. The accepted 1994–1996 episode instead rests on legal selection and permanent-party-finance changes |
| 1994–1996 election and subsidy reforms if treated as one dimension each of “party power” | That would relabel party dependence and public finance as the same substantive effect. They are retained as `(b)` and `(c)` only because selection rules and actual recurring state support are independently documented |
| 1998–2001 overseas voting and open-list reform | Overseas voting expands access and is not automatically `(b)`. The 2001 open-list operation can support `(b)` through candidate preference, but it is one dimension. Continued party subsidies since 1995 are persistence and cannot create a new pair |
| 2005–2007 overseas-voting judgment, finance/audit reform, and referendum procedure | The judgment is not a new formal rule; audit/reporting is not permanent party–state integration; the referendum procedure did not supply a second effective power dimension, and no constitutional referendum occurred by 2019 |
| 2009 and 2012 alternations | DPJ/LDP government changes under existing rules are corroborating political events only, not structural changes |
| 2013–2015 adult-ward and 18-year voting reforms | Both expand national access; neither by itself changes independence of representation. Combined districts and later seat/district changes do not supply another effective dimension |
| 2015 security legislation and emergency-policy proposals | External security policy and proposed constitutional change do not establish new operative domestic checking, representation, party–state, or ruler-control dimensions |
| 2018–2019 priority candidates and gender-parity act | The priority-list rule first operated as `(b)` in 2019, but stands alone. The gender-parity act is aspirational rather than a binding candidate-selection rule; the 2019 imperial succession is individual succession, not `(d)` |
| Recurrent elections, party grants, court review, and cabinet changes through 2019 | Continued operation of prior rules cannot create rolling structural episodes. No additional pair with two different new effective dimensions was established |

## 7. Annual-file construction and interpretation

The JPN rows in `data_clean/regime_structural.csv` use exactly:

```text
iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id
```

It contains 75 ordered JPN rows from 1945 through 2019. The 22 formal positives carry
`RC-JPN-01` through `RC-JPN-22` in ledger order. `PS-JPN-01` appears only in 1947 and
`PS-JPN-02` only in 1996. Corresponding IDs are empty on zero rows; all structural
zero rows have empty structural IDs, including process-interval years other than the
principal year.

A formal one denotes a qualifying national general-rule event in its formal year. A
structural one denotes the year the second different effective dimension became
operative. Thus 1946 is formal-only, 1947 is both because separate implementing
statutes were promulgated that year, 1994 is formal-only, and 1996 is structural-only.
Neither series measures government turnover, democratic quality, policy change, or
economic outcomes.

### Validation record

- CCP disposition: one event, accepted; 74 explicit non-events screened.
- Formal count: 22 ledger rows and 22 annual IDs.
- Structural count: two episodes and two principal-year IDs.
- Effective windows: `1947-1945=2`; `1996-1995=1`.
- Formal/structural dates are separated for the 1946/1947 Constitution and the
  1994–1996 reforms.
- Review-sensitive judgments: external occupation authority is formal but not a
  separate domestic structural dimension; major private-finance amendments are
  formal but not `(c)`; 1995 permanent-party finance qualifies only with actual
  operation; PS-JPN-02 has an alternative 1995 endpoint under a legal-capacity
  reading.

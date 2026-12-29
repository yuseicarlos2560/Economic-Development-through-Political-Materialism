# South Korea Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel.
`StructuralChange` is the episode-level label for the panel's `power_structure`
variable. No economic outcome, V-Dem, Polity, or CHISOLS classification was used.
Elections and alternation corroborate operation only where expressly stated.

KOR is the **Republic of Korea series**, one continuous panel country. The
1945–1947 United States Army Military Government in Korea (USAMGIK) and its
Korean interim organs are the pre-constitutional baseline for the territory that
became the Republic of Korea. The 1948 Constitution, subsequent republican and
military orders, and the post-1987 order are successive national orders within
that series. North Korean and Japanese imperial legal events are not assigned to
KOR. A coup changes the governing order, not the panel identifier.

## Result

- `RegimeChange = 1` in **55 country-years**: **1945, 1946, 1948, 1950–1954,
  1958, 1960–1965, 1969, 1970, 1972, 1973, 1975, 1980, 1981, 1983, 1984,
  1987–1995, 1997, 1998, 2000–2019**.
- `StructuralChange = 1` in **12 principal years**: **1946, 1948, 1960, 1961,
  1963, 1971, 1972, 1980, 1981, 1988, 1992, and 2004**.
- CCP coverage is absent in **1945–1947**, not a set of CCP non-events. CCP covers
  1948–2019 with **nine events**, all accepted after checking the official text:
  1948 new and amendments in 1952, 1954, 1960, 1962, 1969, 1972, 1980, and 1987.
  Two uncovered years and 44 of the 63 CCP non-event years independently qualify
  through primary instruments. Every year remains binary regardless of the number
  of qualifying acts.
- Formal dating uses official promulgation/formal entry into force under the
  instrument's dating convention. In particular, the Constitution was promulgated
  in **1962** but took effect on **17 December 1963**; the 1987 Constitution was
  promulgated in **1987** but generally took effect on **25 February 1988**, with
  transitional authorization for the December 1987 presidential election. Those
  effective dates are not substituted for the formal years.

## Named source register

S1 and S2 were screened through the supplied compact extracts covering every KOR
row and every content-file event row; the register cites the original raw files.
The 1948–1980 S2 rows are imputed and reproduce constitutional-order fields rather
than supplying event-specific legal content. Official instruments therefore decide
content.

- **S1 — Comparative Constitutions Project, Chronology v6, Korea/Korea, Republic
  of rows:** local `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
  COW code 732; 72 covered years and nine events.
- **S2 — Comparative Constitutions Project, Content v3, South Korea rows:** local
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`;
  [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
  The extract retains all nine event rows, including the two 1960 amendments only
  as one chronology event year.
- **S3 — Ministry of Government Legislation, National Law Information Center,
  complete constitutional enactment/amendment reasons and dated texts:**
  [all constitutional revision reasons](https://www.law.go.kr/LSW/lsRvsRsnListP.do?lsId=001444&chrClsCd=010102);
  [English constitutional text and enactment history](https://www.law.go.kr/LSW/eng/engLsInfoR.do?lsiSeq=61603).
  This supplies the official content and dates for 1948, 1952, 1954, both 1960
  amendments, 1962, 1969, 1972, 1980, and 1987.
- **S4 — US military-government and interim-order primary/official records:**
  [Constitutional Court decision recounting Proclamation No. 1 and USAMGIK's
  legislative authority](https://www.law.go.kr/LSW/detcInfoP.do?detcSeq=135528);
  [National Institute of Korean History, Ordinance No. 118 and the Interim
  Legislative Assembly](https://db.history.go.kr/item/cons/level.do?levelId=cons_001_0050_0010_0020_0010);
  [NIKH, the Assembly's subordinate but actual delegated authority](https://db.history.go.kr/item/cons/level.do?levelId=cons_001_0050_0010_0010);
  [National Archives, 1946 opening photograph and 45 elected/45 appointed
  membership](https://theme.archives.go.kr/next/onlineGallery/relationRecord.do?menuType=1&page=2);
  [Ordinance No. 141, South Korean Interim Government](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=63208);
  [National Archives, the unapproved 1947 draft provisional constitution](https://theme.archives.go.kr/next/nationalArchives/subPage/nationalArchives.do).
- **S5 — 1948 constituent election and parliamentary statutes:**
  [Military Government Ordinance No. 175, National Assembly Election Act,
  17 March 1948](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=66055);
  [National Assembly Act, Act No. 5, 2 October 1948](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=4013);
  [NEC, 10 May 1948 constituent election](https://museum.nec.go.kr/museum2018/bbs/2/1/1/20170912155756377100_view.do?bbs_id=20170912155756377100&article_id=20171208134717661100&article_category=1&imgNum=%EA%B5%AD%ED%9A%8C%EC%9D%98%EC%9B%90%EC%84%A0%EA%B1%B0%EC%82%AC);
  [NEC, constituent Assembly and constitution-making](https://museum.nec.go.kr/museum2018/bbs/6/3/1/20170912155756377100_view.do?article_id=20180702153548909100&article_category=12&conditions=&words=).
- **S6 — National Assembly Election Act and predecessor statutes, complete
  official enactment/amendment reasons:**
  [1948–1994 history](https://www.law.go.kr/LSW/lsRvsRsnListP.do?lsId=001724&chrClsCd=010202&lsRvsGubun=all).
  It covers the 1950 replacement, 1951 eligibility rule, 1958 replacement,
  1960/1963 replacements, 1970 threshold, 1972 Yushin rules, 1981 replacement,
  1984 amendment, 1988 single-member districts, and 1991 allocation rules.
- **S7 — Political Party Act and party-merger legislation, official
  enactment/amendment reasons:**
  [Political Party Act, 1962–2019 history](https://www.law.go.kr/LSW/lsRvsRsnListP.do?lsId=001722&chrClsCd=010202&lsRvsGubun=all);
  [Act 1643/1964, party-merger procedure and effects](https://law.go.kr/LSW/lsRvsRsnListP.do?lsId=001389&chrClsCd=010202&lsRvsGubun=all).
  They cover formation, registration, membership, internal selection, merger,
  dissolution, organizational and candidate rules, including Acts 1246/1962,
  2089/1969, 2403/1972, 3263/1980, 4087/1989, 4609/1993, 6269/2000, 6661/2002,
  7190/2004, 7683/2005, 10396/2010, and 11375/2012.
- **S8 — Political funds legislation, complete official enactment/amendment
  reasons:** [1965–2019 history](https://www.law.go.kr/LSW/lsRvsRsnListP.do?lsId=001721&chrClsCd=010202&lsRvsGubun=all).
  It distinguishes the 1965 private-deposit/tax mechanism, the 1980 permanent
  state operating subsidy (Act 3302), later allocation and reporting rules, and
  candidate-specific support.
- **S9 — Election Commission Act and predecessors, complete official
  enactment/amendment reasons:** [1960–2019 history](https://www.law.go.kr/LSW/lsRvsRsnListP.do?lsId=001399&chrClsCd=010102).
  It covers Act 550/1960, Act 1255/1963, the 1973 replacement, 1980/1984/1987
  appointment and authority changes, 1990 independent budgeting, and 1992
  enforcement and independent recruitment.
- **S10 — National Assembly Act, complete official enactment/amendment reasons:**
  [1948–2019 history](https://www.law.go.kr/LSW/lsRvsRsnListP.do?lsId=001416&chrClsCd=010202&lsRvsGubun=all).
  It supplies the parliamentary budget, audit, inquiry, impeachment, evidence,
  personnel-hearing, minority-protection, and petition provisions identified below.
- **S11 — Constitutional Court Act:** [complete official history, including the
  unconsummated 1961 Act and the 1988 Act](https://www.law.go.kr/LSW/lsRvsRsnListP.do?lsId=001419&chrClsCd=010202&lsRvsGubun=all);
  [Act 4017, 5 August 1988](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=106049&viewCls=lsRvsDocInfoR).
- **S12 — 1961–1963 military order and restoration:** [Presidential Archives,
  Supreme Council for National Reconstruction records and instruments](https://www.pa.go.kr/portal/online_contents/instant_record/instantRecordDetail.do?seq=10);
  [National Reconstruction Emergency Measures Act, Supreme Council Decree No. 42,
  6 June 1961](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=92860);
  [Supreme Council Act, Act No. 618 and amendments](https://www.law.go.kr/LSW/lsRvsDocListP.do?lsId=001415&chrClsCd=010202&lsRvsGubun=all);
  [Presidential Archives, first Third Republic National Assembly opening address,
  17 December 1963](https://dams.pa.go.kr/dams/DOCUMENT/2009/11/26/DOC/SRC/0104200911264137600041376013343.PDF).
- **S13 — Political Activities Purification Act, Act No. 1032, 16 March 1962:**
  [official text](https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EC%A0%95%EC%B9%98%ED%99%9C%EB%8F%99%EC%A0%95%ED%99%94%EB%B2%95/(19620316,01032,19620316)).
- **S14 — 1980 emergency/legislative and political-exclusion instruments:**
  [National Security Legislative Council Act, Act 3260](https://www.law.go.kr/LSW/lsRvsRsnListP.do?lsId=001414&chrClsCd=010202&lsRvsGubun=all);
  [Constitutional Court account of the Council's actual legislative succession](https://www.law.go.kr/LSW/detcInfoP.do?detcSeq=185603);
  [Special Measures for Political Climate Reform Act, Act 3261, 5 November 1980](http://www.law.go.kr/lsInfoP.do?lsiSeq=49601);
  [court record of an actual November 1980 political-activity prohibition notice](https://www.law.go.kr/LSW/precInfoP.do?precSeq=120785).
- **S15 — NEC institutional and electoral operation:** [status and history](https://www.nec.go.kr/site/eng/01/10101020000002020070611.jsp);
  [1960 election, the new constitutional commission's first administered contest](https://museum.nec.go.kr/museum2018/bbs/2/1/1/20170912155756377100_view.do?bbs_id=20170912155756377100&article_id=20171208140227189100&article_category=1&imgNum=%EA%B5%AD%ED%9A%8C%EC%9D%98%EC%9B%90%EC%84%A0%EA%B1%B0%EC%82%AC);
  [1963 election](https://museum.nec.go.kr/museum2018/bbs/2/1/1/20170912155756377100_view.do?bbs_id=20170912155756377100&article_id=20171208140829934100&article_category=1&imgNum=%EA%B5%AD%ED%9A%8C%EC%9D%98%EC%9B%90%EC%84%A0%EA%B1%B0%EC%82%AC);
  [official party registration history, beginning with 1963 registrations](https://www.nec.go.kr/site/abroad/ex/bbs/View.do?cbIdx=1188&bcIdx=10081);
  [1971 election](https://museum.nec.go.kr/museum2018/bbs/2/1/1/20170912155756377100_view.do?bbs_id=20170912155756377100&article_id=20171208141104196100&article_category=1&imgNum=%EA%B5%AD%ED%9A%8C%EC%9D%98%EC%9B%90%EC%84%A0%EA%B1%B0%EC%82%AC);
  [1972 indirect presidential selection](https://museum.nec.go.kr/museum2018/bbs/2/2/1/20170912155756377100_view.do?bbs_id=20170912155756377100&article_id=20171208141229923100&article_category=2&imgNum=%EB%8C%80%ED%86%B5%EB%A0%B9%EC%84%A0%EA%B1%B0%EC%82%AC);
  [1980 presidential selection and nationwide emergency/political-activity ban](https://museum.nec.go.kr/museum2018/bbs/2/1/1/20170912155756377100_view.do?bbs_id=20170912155756377100&article_id=20171208141652285100&article_category=1&imgNum=%EB%8C%80%ED%86%B5%EB%A0%B9%EC%84%A0%EA%B1%B0%EC%82%AC);
  [1981 National Assembly election](https://museum.nec.go.kr/museum2018/bbs/2/3/1/20170912155756377100_view.do?bbs_id=20170912155756377100&article_id=20171208141835922100&article_category=3&imgNum=%EA%B5%AD%ED%9A%8C%EC%9D%98%EC%9B%90%EC%84%A0%EA%B1%B0%EC%82%AC);
  [1987 direct presidential election](https://museum.nec.go.kr/museum2018/bbs/2/2/1/20170912155756377100_view.do?bbs_id=20170912155756377100&article_id=20171208142208811100&article_category=2&imgNum=%EB%8C%80%ED%86%B5%EB%A0%B9%EC%84%A0%EA%B1%B0%EC%82%AC);
  [NEC, *Sixty Years of Korean Elections*, including the 1961 party dissolutions](https://www.nec.go.kr/files/nec_lab/outstudy/00103_01.pdf).
- **S16 — Constitutional Court operation:** [official history: nine justices
  appointed on 15 September 1988 and first unconstitutionality ruling in January
  1989](https://english.ccourt.go.kr/site/eng/01/10103010000002020081101.jsp).
- **S17 — 1992 and 2004 operative electoral evidence:** [NEC, 1992 National
  Assembly election](https://museum.nec.go.kr/museum2018/bbs/2/3/1/20170912155756377100_view.do?bbs_id=20170912155756377100&article_id=20171208142707582100&article_category=3&imgNum=%EA%B5%AD%ED%9A%8C%EC%9D%98%EC%9B%90%EC%84%A0%EA%B1%B0%EC%82%AC);
  [NEC-commissioned review of 1992 enforcement expansion](https://www.nec.go.kr/files/nec_lab/outstudy/00103_01.pdf);
  [NEC, 2004 chronology recording the Internet Election News Deliberation
  Commission's creation on 15 March and the 15 April election](https://museum.nec.go.kr/museum2018/bbs/2/1/1/20170912155756377100_list.do?article_category=1);
  [NEC study recording the 2004 party-primary changes](https://nec.go.kr/common/board/Download.do?bcIdx=15423&cbIdx=1132&streFileNm=BBS_201412161027575653.pdf).
- **S18 — Public Official Election Act/integrated election statute, complete
  official enactment/amendment reasons:** [1994–2020 history](https://www.law.go.kr/LSW/lsRvsRsnListP.do?lsId=001725&chrClsCd=010202&lsRvsGubun=all).
  It includes national suffrage/candidacy, party competition, list allocation,
  overseas and shipboard voting, electoral enforcement, the 2015 transfer of
  redistricting to an independent NEC-affiliated commission, and the 2018
  candidate-list enforcement rule. The electoral bill passed in December 2019 was
  promulgated as Act 16864 on 14 January 2020 and is therefore outside the panel.
- **S19 — Public Service Ethics Act:** [official history, including Act 4566 of
  11 June 1993 and its public-official disclosure/checking machinery](http://www.law.go.kr/LSW/lsRvsRsnListP.do?lsId=001718&chrClsCd=010102).
- **S20 — Presidential Transition Act:** [official history, including Act 6854 of
  4 February 2003, the president-elect's authority and personnel-hearing mechanism](https://www.law.go.kr/LSW/lsRvsRsnListP.do?lsId=002037&chrClsCd=010202&lsRvsGubun=all).
- **S21 — Special Inspector Act:** [Act 12422, promulgated 18 March 2014,
  effective 19 June](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=152098&viewCls=lsRvsDocInfoR).
- **S22 — NEC party-finance payment records:** [official party-subsidy data page](https://www.nec.go.kr/site/nec/ex/bbs/View.do?cbIdx=1129&bcIdx=14373);
  [1981–2004 payment table, recording 1981 payments totaling KRW 799,999,991](https://www.nec.go.kr/cmm/dozen/view.do?cbIdx=1129&bcIdx=14426&fileNo=1).

## 1. National scope, continuity and formal dating

At the beginning of 1945 the southern Korean territory was under Japanese imperial
rule. Proclamation No. 1 of **7 September 1945** then vested occupation and
lawmaking authority in USAMGIK; it is a within-window formal allocation of national
authority, not the attribution of a Japanese event to KOR. Ordinance No. 118 created
the Interim Legislative Assembly in 1946 with 45 indirectly elected and 45 appointed
members. It remained subordinate to the Military Governor, but actually met and
performed delegated drafting/legislative functions. Ordinance No. 141's 1947
collective renaming of Korean organs as the South Korean Interim Government did not
by itself create a new general allocation rule. The 1947 draft provisional
constitution was not promulgated because approval was withheld.

Military Government Ordinance No. 175 supplied direct, equal, secret national
election rules for the May 1948 Constituent Assembly. The 1948 Constitution then
established the Republic's unicameral legislature, indirectly elected president,
impeachment and constitutional-review institutions. Subsequent amendments and de
facto instruments concern this same KOR series. The 1961 Supreme Council order and
1980 National Security Legislative Council are legally consequential national acts
despite their contested legitimacy. The 1962 and 1987 promulgation/effective-date
distances matter to structural coding but do not create duplicate formal events.

Accepted acts directly change national voting/candidacy, national party
registration/competition or continuing party finance, national executive or
legislative selection/composition/tenure/succession/removal, emergency/decree
authority, constitutional adjudication, electoral administration/adjudication, or
substantive parliamentary checking. Local autonomy and local-only electoral rules,
general rights or security/criminal provisions without a direct national political
component, economic policy, technical administration, constituency maintenance,
routine procedure, individual succession, failed drafts, and ordinary judgments are
excluded. Multiple qualifying acts in one year collapse into one annual ID.

## 2. Accepted formal-event ledger

“Non-event” means that S1 records no constitutional event; the separate official
act supplies the formal event. S1+S2 are included in every CCP year and are not
repeated as proof of content.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-KOR-01 | 1945 | Outside coverage | Proclamation No. 1 vested occupation, legislative and governing authority in USAMGIK for the southern Korean national order | S4 |
| RC-KOR-02 | 1946 | Outside coverage | Ordinance No. 118 created the 90-member Interim Legislative Assembly, its mixed appointed/indirect selection and delegated legislative functions | S4 |
| RC-KOR-03 | 1948 | New, evntid 826 | Ordinance No. 175 supplied direct national constituent selection; the 17 July Constitution established the national executive, unicameral legislature, parties, elections, impeachment and constitutional checks; Act No. 5 organized parliamentary authority | S1, S2, S3, S4, S5 |
| RC-KOR-04 | 1950 | Non-event | Act No. 121 replaced the general National Assembly election law, including national franchise/eligibility, single-member selection and electoral administration | S1, S2, S6 |
| RC-KOR-05 | 1951 | Non-event | Act No. 204 changed ministerial membership/compatibility with national legislative office; Act No. 179 recast parliamentary review of the national accounts | S1, S2, S6, S10 |
| RC-KOR-06 | 1952 | Amendment, evntid 827 | Constitution No. 2 introduced direct presidential/vice-presidential election, a bicameral legislature, cabinet no-confidence and appointment rules; Act No. 251 implemented national voting on those institutional matters | S1, S2, S3, S10 |
| RC-KOR-07 | 1953 | Non-event | Act No. 275 created a standing Budget and Accounts Committee and restricted executive/legislative role combinations, directly changing national parliamentary checking and office tenure | S1, S2, S10 |
| RC-KOR-08 | 1954 | Amendment, evntid 828 | Constitution No. 3 removed the first president's reelection limit, abolished cabinet collective responsibility, changed succession, referendums and national institutional rules | S1, S2, S3 |
| RC-KOR-09 | 1958 | Non-event | Act No. 470 replaced the general National Assembly election statute and implemented the constitutional two-chamber selection, candidacy and electoral-commission framework | S1, S2, S6 |
| RC-KOR-10 | 1960 | Amendment, evntid 829 | Constitution No. 4 introduced parliamentary government, bicameralism, lower voting age, constitutional adjudication and a constitutional election commission; Constitution No. 5 authorized specified political-rights restrictions; Acts 550/551 and the National Assembly Act implemented electoral and bicameral authority | S1, S2, S3, S6, S9, S10, S15 |
| RC-KOR-11 | 1961 | Non-event | Military Revolutionary Committee proclamations, Supreme Council Decree No. 42 and Act No. 618 displaced the elected order and allocated national legislative/executive/judicial authority; Act No. 601 organized the proposed Constitutional Court; Act No. 605 changed national candidacy by excluding active-duty soldiers | S1, S2, S6, S11, S12 |
| RC-KOR-12 | 1962 | Amendment, evntid 831 | Constitution No. 6 replaced parliamentary/bicameral government with a presidential/unicameral order and changed national judicial, electoral and party rules; Act No. 1246 created the general party statute; Act No. 1032 imposed national political-activity eligibility screening | S1, S2, S3, S7, S12, S13 |
| RC-KOR-13 | 1963 | Non-event | Acts 1255/1256 replaced election-administration and National Assembly selection rules, including territorial and national-list selection; Act No. 1452 supplied the restored unicameral legislature's general organization and procedures | S1, S2, S6, S9, S10, S15 |
| RC-KOR-14 | 1964 | Non-event | Act No. 1643 created general party-merger procedure and effects; Act No. 1666 supplied general National Assembly impeachment investigation, decision and effect rules | S1, S2, S7, S10 |
| RC-KOR-15 | 1965 | Non-event | Act No. 1685 created general national political-fund deposit, NEC allocation to permanent parties, quarterly distribution, publicity and tax treatment | S1, S2, S8 |
| RC-KOR-16 | 1969 | Amendment, evntid 1200 | Constitution No. 7 allowed a third presidential term, changed legislative size and presidential impeachment; Act No. 2089 tightened national party formation/survival and merger rules; Act No. 2090 changed recurring party-fund allocation | S1, S2, S3, S7, S8 |
| RC-KOR-17 | 1970 | Non-event | Act No. 2241 changed national party/list allocation eligibility from three to five district seats, candidacy and campaign competition; Act No. 2242 added national referendum administration to the election commissions; Act No. 2243 allocated impeachment business within the National Assembly | S1, S2, S6, S9, S10 |
| RC-KOR-18 | 1972 | Amendment, evntid 1201 | The Yushin Constitution created the National Conference for Unification, indirect unlimited-term presidency, presidential appointment-linked legislative selection, emergency/constituent authority and weakened checks; Acts 2403/2404 replaced party and National Assembly selection rules | S1, S2, S3, S6, S7, S9, S15 |
| RC-KOR-19 | 1973 | Non-event | Act No. 2445 replaced election-commission organization for Yushin elections/referendums and parties; Act No. 2496 recast National Assembly authority; Act No. 2619 changed recurring distribution to parties and parliamentary negotiation groups | S1, S2, S8, S9, S10 |
| RC-KOR-20 | 1975 | Non-event | Act No. 2784 expressly created parliamentary investigation and witness/expert attendance authority and supplied the statutory checking framework | S1, S2, S10 |
| RC-KOR-21 | 1980 | Amendment, evntid 1202 | Constitution No. 9 instituted a seven-year nonrenewable indirectly selected presidency and new legislative/checking rules; Act No. 3260 created the interim National Security Legislative Council; Act No. 3261 imposed national political-activity exclusions; Acts 3263/3264/3302 changed party admission, electoral administration and permanent party operating subsidies | S1, S2, S3, S7, S8, S9, S14 |
| RC-KOR-22 | 1981 | Non-event | Act No. 3359 replaced National Assembly selection with two-member territorial districts and a national-list allocation rule; Act No. 3360 recast legislative organization, inquiry and checking; the new permanent party-subsidy mechanism entered its first documented payment year | S1, S2, S6, S10, S15, S22 |
| RC-KOR-23 | 1983 | Non-event | Act No. 3659 gave standing committees preliminary budget/account review and changed committee operation during recess, a substantive parliamentary checking change | S1, S2, S10 |
| RC-KOR-24 | 1984 | Non-event | Act No. 3732 changed party participation in electoral-commission selection; Act No. 3731 changed national candidacy and election-competition rules | S1, S2, S6, S9 |
| RC-KOR-25 | 1987 | Amendment, evntid 832 | Constitution No. 10 restored direct presidential election with a single five-year term, abolished dissolution/extraordinary emergency powers, restored legislative audit and created the Constitutional Court; Act No. 3938 recast electoral-commission composition and internal rule authority | S1, S2, S3, S9, S15 |
| RC-KOR-26 | 1988 | Non-event | Act No. 4017 organized the Constitutional Court's binding review, impeachment, party-dissolution, competence-dispute and complaint jurisdiction; Act No. 4003 replaced multi-member with single-member territorial selection; Act No. 4010 restored parliamentary evidence/report powers | S1, S2, S6, S10, S11, S16 |
| RC-KOR-27 | 1989 | Non-event | Act No. 4087 relaxed national party formation/activity; Act No. 4088 changed party participation in electoral governance; Act No. 4186 changed continuing party subsidies and support associations | S1, S2, S7, S8, S9 |
| RC-KOR-28 | 1990 | Non-event | Act No. 4224 independently budgeted the NEC and expanded its administrative support authority; Act No. 4237 supplied a cross-party mechanism when a committee chair blocked proceedings | S1, S2, S9, S10 |
| RC-KOR-29 | 1991 | Non-event | Act No. 4462 replaced the largest-party national-list bonus with proportional allocation and a 3% minor-party access route, and changed national candidacy; Act No. 4463 changed quarterly continuing party subsidies; Act No. 4385 created the legislative Ethics Special Committee | S1, S2, S6, S8, S10 |
| RC-KOR-30 | 1992 | Non-event | Act No. 4496 gave election commissions stop/warning/correction, investigation-referral and complaint authority, independent staff recruitment and legislative-proposal input; Act No. 4497 changed permanent party/candidate public support | S1, S2, S8, S9, S17 |
| RC-KOR-31 | 1993 | Non-event | Act No. 4609 relaxed party formation and membership and recast party organizational rules; Act No. 4566 created general national public-official asset disclosure, review and accountability machinery | S1, S2, S7, S19 |
| RC-KOR-32 | 1994 | Non-event | Act No. 4739 integrated and replaced national election rules, including candidacy, campaign competition, party-list tenure and election invalidation; Act No. 4740 changed continuing party finance; Act No. 4761 created urgent parliamentary questioning and a standing intelligence check | S1, S2, S8, S10, S18 |
| RC-KOR-33 | 1995 | Non-event | Act No. 5128 changed permanent central/local party support associations, fundraising and continuing political-finance rules | S1, S2, S8 |
| RC-KOR-34 | 1997 | Non-event | Acts 5261/5413 replaced designated deposits, expanded support associations and required continuing parties to use subsidies for policy development; Acts 5262/5412 changed national candidacy, campaign competition and electoral adjudication; Act No. 5293 strengthened transmission of executive legislation to Parliament | S1, S2, S8, S10, S18 |
| RC-KOR-35 | 1998 | Non-event | Act No. 5537 changed national campaign competition, electoral enforcement and eligibility of local officeholders for national office; the local-only components are not the qualifying basis | S1, S2, S18 |
| RC-KOR-36 | 2000 | Non-event | Act No. 6265 changed national candidate access, party competition and electoral adjudication; Act No. 6269 introduced national candidate-list requirements; Act No. 6270 changed party finance; Act No. 6266 created a standing budget committee and standing-committee review of executive decrees | S1, S2, S7, S8, S10, S18 |
| RC-KOR-37 | 2001 | Non-event | Act No. 6518 changed national candidate deposits and vote-based return thresholds after constitutional review, directly changing national candidacy access | S1, S2, S18 |
| RC-KOR-38 | 2002 | Non-event | Acts 6661/6662 changed party organization, internal selection, permanent finance and subsidy audit; Act No. 6663 changed electoral competition and public campaign support | S1, S2, S7, S8, S18 |
| RC-KOR-39 | 2003 | Non-event | Act No. 6988 changed the national candidacy resignation rule; Act No. 6854 created a general presidential-transition authority and pre-inauguration personnel-hearing mechanism | S1, S2, S18, S20 |
| RC-KOR-40 | 2004 | Non-event | Act No. 7189 created Internet electoral-report adjudication, new national candidacy restrictions and electoral-administration powers; Act No. 7190 abolished district party organizations and changed binding internal candidate selection; Act No. 7191 replaced party-finance and continuing-subsidy controls | S1, S2, S7, S8, S17, S18 |
| RC-KOR-41 | 2005 | Non-event | Act No. 7681 lowered the national voting age, changed national list candidacy and campaign rules; Acts 7682/7683 replaced political-finance and permanent-party organization/activity rules; Act No. 7614 expanded national personnel hearings | S1, S2, S7, S8, S10, S18 |
| RC-KOR-42 | 2006 | Non-event | Act No. 8134 added the Chair of the Joint Chiefs of Staff to parliamentary personnel hearings; the National Finance Act recast general parliamentary budget submission/review; local-only electoral amendments are not the basis | S1, S2, S10 |
| RC-KOR-43 | 2007 | Non-event | Act No. 8685 created a general mechanism for hearings on ministers nominated by a president-elect; Act No. 8232 changed continuing party policy-competition and campaign rules | S1, S2, S10, S18 |
| RC-KOR-44 | 2008 | Non-event | Act No. 8879 created permanent electoral-integrity monitoring, changed party-primary competition and state administration/cost support; Act No. 8880 allowed presidential candidate support associations and changed the continuing party-subsidy mechanism | S1, S2, S8, S18 |
| RC-KOR-45 | 2009 | Non-event | Act No. 9466 created overseas voting for national presidential and proportional National Assembly elections and overseas electoral-administration machinery | S1, S2, S18 |
| RC-KOR-46 | 2010 | Non-event | Act No. 10396 strengthened national party-formation requirements; Act No. 10395 changed continuing party support and added a permanent candidate-recommendation subsidy; Act No. 10067 changed candidacy enforcement | S1, S2, S7, S8, S18 |
| RC-KOR-47 | 2011 | Non-event | Act No. 11071 changed national district voting eligibility for overseas permanent residents; Act No. 10652 expanded committee hearings, minority document-request and public-hearing authority | S1, S2, S10, S18 |
| RC-KOR-48 | 2012 | Non-event | Act No. 11374 created shipboard and integrated-register early voting for national elections and expanded online party competition; Act No. 11453 created minority-triggered agenda adjustment, unlimited debate and fast-track/budget referral rules; Act No. 11416 expanded national personnel hearings | S1, S2, S10, S18 |
| RC-KOR-49 | 2013 | Non-event | Act No. 12149 changed national candidacy following conviction for obstructing Parliament; Act No. 12108 recast national legislators' tenure, incompatibility and discipline | S1, S2, S10, S18 |
| RC-KOR-50 | 2014 | Non-event | Act No. 12422 created a standing independent Special Inspector over presidential relatives/close officials with legislative nomination and investigative powers; Act No. 12267 changed national voting eligibility; Act No. 12393 changed national candidacy and electoral adjudication | S1, S2, S18, S21 |
| RC-KOR-51 | 2015 | Non-event | Act No. 13497 restored national voting rights for suspended-sentence persons and narrowed prisoner exclusions; Act No. 13334 transferred national redistricting proposal work to an independent NEC-affiliated commission and constrained parliamentary alteration | S1, S2, S18 |
| RC-KOR-52 | 2016 | Non-event | Act No. 13755 regulated national party-primary elector recruitment and expanded overseas voting access; Act No. 14376 created a parliamentary response channel to Constitutional Court decisions and changed arrest-consent/checking procedures; Act No. 13758 changed recurring party-subsidy allocation | S1, S2, S8, S10, S18 |
| RC-KOR-53 | 2017 | Non-event | Act No. 14571 extended overseas voting to an early presidential vacancy and expanded administration; Act No. 14556 created general pollster registration/enforcement and expanded online competition; Act No. 14838 restored central-party support associations under durable fundraising/audit rules | S1, S2, S8, S18 |
| RC-KOR-54 | 2018 | Non-event | Act No. 15551 made national proportional-list gender/order requirements enforceable through refusal and invalidation of candidate registration and changed national party-primary eligibility | S1, S2, S18 |
| RC-KOR-55 | 2019 | Non-event | Act No. 16325 created public-supported and electronic national petition access and regularized subcommittee checking, directly changing national access to Parliament and its review machinery | S1, S2, S10 |

All other years have `regime_change = 0`. Formal acceptance does not imply that a
rule was democratic, implemented, or constitutionally valid.

## 3. Complete CCP disposition

| CCP year/event | Disposition |
|---|---|
| 1948 new, evntid 826 | **Accepted — RC-KOR-03:** the official Constitution and constituent-election/parliamentary acts establish national access, selection and institutional authority |
| 1952 amendment, evntid 827 | **Accepted — RC-KOR-06:** direct presidential selection, bicameralism, no-confidence and appointment rules; bicameralism was not structurally operative until 1960 |
| 1954 amendment, evntid 828 | **Accepted — RC-KOR-08:** first-president reelection exception, cabinet responsibility, succession and referendum changes |
| 1960 amendment, evntid 829 | **Accepted — RC-KOR-10:** both the 15 June parliamentary/institutional amendment and the 29 November specified political-rights/retroactivity amendment fall in the same annual ID |
| 1962 amendment, evntid 831 | **Accepted — RC-KOR-12:** presidential/unicameral replacement order; formal year 1962, general effective date 1963 |
| 1969 amendment, evntid 1200 | **Accepted — RC-KOR-16:** third presidential term, legislative and impeachment changes; separate party statutes also qualify |
| 1972 amendment, evntid 1201 | **Accepted — RC-KOR-18:** Yushin national executive, legislative, emergency and checking order |
| 1980 amendment, evntid 1202 | **Accepted — RC-KOR-21:** Fifth Republic selection/checking rules and separate emergency, exclusion, party and finance acts |
| 1987 amendment, evntid 832 | **Accepted — RC-KOR-25:** direct single-term presidency, restored parliamentary checks and Constitutional Court; formal year 1987, main effective year 1988 |

The **63 covered non-event years** are 1949–1951, 1953, 1955–1959, 1961,
1963–1968, 1970, 1971, 1973–1979, 1981–1986, and 1988–2019. Forty-four are accepted
through the separate instruments in the ledger. The other 19 are 1949, 1955–1957,
1959, 1966–1968, 1971, 1974, 1976–1979, 1982, 1985, 1986, 1996, and 1999. Together
with the two positive and one zero uncovered years, this accounts for all 75 rows.

## 4. Additional non-CCP candidates and rejected formal acts

| Act/year/window | Determination |
|---|---|
| 1947 Ordinance No. 141 | **Rejected:** collective renaming of the Korean organs as the Interim Government did not itself substantively alter selection, access or authority; continued subordination to USAMGIK remained |
| 1947 draft provisional constitution | **Rejected failed/unpromulgated proposal:** the National Archives records that approval was withheld and it was not promulgated |
| 1949 National Security Act | **Rejected as a formal basis:** its general security/criminal and association provisions do not by themselves enact a general national party registration/competition rule or dissolve a national party; subsequent enforcement is not a new statute |
| 1949 National Assembly Act amendment | **Rejected:** negotiating-group and bill-consideration procedure, without a demonstrated new substantive checking capacity |
| 1955–1957 National Assembly/electoral administration | **Rejected:** session timing, routine procedure and technical administration; no new general national access/authority rule identified |
| 1959 ordinary electoral/administrative activity | **Rejected:** no qualifying general national political act identified |
| 1961 Constitutional Court Act as structural evidence | The Act qualifies formally, but the Court was not constituted before the coup; it supplies no operative structural dimension |
| 1962–1964 special revolutionary courts and criminal laws | Ordinary retroactive/criminal provisions are not independent bases; RC-KOR-12 instead rests on national authority, party and political-eligibility rules |
| 1966–1968 election and commission amendments | **Rejected:** registers, campaign logistics, membership arithmetic, staffing and ranks without a demonstrated transfer of general national authority |
| 1971 elections and Park's third term | Operate existing rules; operative evidence for PS-KOR-06, not a new formal event |
| 1974–1979 emergency decrees, Park's assassination, constitutional succession and the December 1979 coup | Activation of existing Yushin emergency authority, individual succession and coercive action do not themselves supply a new general rule; no durable new national instrument was identified before the accepted 1980 acts |
| 1977 election/National Assembly amendments | **Rejected:** seat and constituency arithmetic, deposits, notice, electronic voting, agency names and ranks; no substantive new access/checking rule |
| 1978 Yushin elections | Operation of existing rules, not a new formal act |
| 1982 ordinary National Assembly and electoral administration | No new general national rule demonstrated |
| 1985 partial restoration of individually banned politicians | Individual relief under the existing exclusion order, not a new general national rule; ordinary election legislation remains administrative |
| 1986 constituency and electoral administration | Technical maintenance, no substantive selection/access change established |
| 1996 Public Official Election Act amendment | **Rejected:** predominantly constituency-boundary maintenance and enforcement correction; no new general selection/access rule |
| 1999 ordinary electoral, party and parliamentary operation | No qualifying general act identified; continuation of earlier statutes is not a new event |
| 2004 Roh Moo-hyun impeachment and Constitutional Court judgment | Operation of pre-existing impeachment/review authority; corroborates checking but creates no formal rule or new structural dimension |
| 2006 local candidate-list and Jeju provisions | Local/subnational scope; RC-KOR-42 rests on national personnel-hearing and parliamentary budget rules |
| 2009 Newspaper Act | Media/economic regulation without a demonstrated direct national access or institutional-check change; RC-KOR-45 rests on overseas national voting |
| 2014 Constitutional Court party-registration judgment | A judgment operating existing constitutional review, not a new formal statute; no independent structural dimension |
| 2016–2017 Park Geun-hye impeachment and removal | Operation of the pre-existing constitutional mechanism, not a new rule or new capacity to control rulers |
| 2019 Public Official Election Act bill | Passed on 27 December 2019 but promulgated as Act No. 16864 on 14 January 2020, lowering the voting age to 18 and introducing capped linked-seat allocation. The promulgation event is outside the panel; it supplies neither RC-KOR-55 nor a 2019 structural dimension |
| 2019 High-ranking Officials' Corruption Investigation Agency proposal | The governing Act was promulgated in January 2020 and began operation later; it is outside the 2019 formal event and supplies no structural dimension within the window |
| Ordinary elections, alternation, party mergers, appointments and court judgments throughout | Operate existing rules; used only as expressly identified operative evidence |

## 5. Accepted StructuralChange episodes

Each pair uses **different dimensions** and satisfies
`effective_end_year - effective_start_year <= 2`. Formal enactment alone is not
used as operation. Persistence, seat totals, incumbent victories and alternation
do not supply dimensions.

### PS-KOR-01 — process [1946,1946], principal year 1946

**Effective pair: (a) 1946 + (b) 1946. Confidence: medium-high. Direction: mixed —
limited delegated legislative capacity and mixed appointed/indirect representation
under continuing occupation.**

- **(a) Legislative allocation — anchor:** Ordinance No. 118 authorized the
  Interim Legislative Assembly to draft legislation and to legislate on matters
  entrusted by the Military Governor, subject to his approval (S4).
- **Operative evidence:** the Assembly opened in December 1946 and conducted
  legislative business. NIKH's account makes its subordination explicit; the
  finding is a real transfer/delegation of functions, not independent sovereign
  legislature (S4).
- **(b) Form of representation — anchor:** the same Ordinance independently
  replaced purely occupation-appointed consultation with a 90-member body composed
  of 45 indirectly elected and 45 appointed members (S4).
- **Operative evidence:** elections selected the elected component and the National
  Archives records the Assembly's opening with the 45/45 composition in 1946 (S4).

Both effects were operative in 1946. Confidence reflects the Assembly's limited
delegated authority and the need to review whether this constrained institution
should be retained as a structural episode.

### PS-KOR-02 — process [1948,1948], principal year 1948

**Effective pair: (a) 1948 + (b) 1948. Confidence: high. Direction: positive
establishment of representative national institutions, bounded by the southern
election and continuing transition from occupation.**

- **(a) National legislative/executive and checking allocation — anchors:**
  Ordinance No. 175 and the 1948 Constitution established the Constituent/National
  Assembly, presidential and judicial/checking offices; Act No. 5 organized the
  Assembly's work (S3, S5).
- **Operative evidence:** the elected Assembly convened, enacted the Constitution,
  and the Republic's national organs assumed their functions in 1948 (S5).
- **(b) Direct competitive representation — anchor:** Ordinance No. 175 supplied
  universal adult, equal, direct and secret selection of territorial national
  representatives, replacing the 1946 indirect/appointed design (S4, S5).
- **Operative evidence:** on 10 May 1948, 948 candidates associated with 48 parties
  and social organizations or running independently contested the constituent
  election and selected the Assembly (S5). Participation documents operation; the
  winners do not decide coding.

Both dimensions were effective in 1948; no alternative endpoint is needed.

### PS-KOR-03 — process [1960,1960], principal year 1960

**Effective pair: (a) 1960 + (d) 1960. Confidence: high. Direction: positive
parliamentary checking and control of executive continuity.**

- **(a) Separation/institutional allocation — anchor:** Constitution No. 4 replaced
  presidential government with cabinet government and established a functioning
  bicameral legislature and constitutional electoral administration (S3, S6, S9).
- **Operative evidence:** the new constitutional Central Election Commission
  administered the 29 July 1960 elections, after which the two chambers selected
  the president and Chang Myon formed the parliamentary government in August (S15).
- **(d) Control of rulers — anchor:** the parliamentary Constitution made the
  effective executive dependent on legislative confidence and supplied a new
  no-confidence/removal capacity (S3).
- **Operative evidence:** the Chang Myon cabinet actually received parliamentary
  investiture and governed under the new confidence relationship in 1960 (S15).
  This is independent of the separate allocation of executive and electoral
  authority. The 1960 Constitutional Court text is not used because no Court began
  operating before the 1961 coup.

Both dimensions were effective in 1960. No alternative endpoint is required.

### PS-KOR-04 — process [1961,1961], principal year 1961

**Effective pair: (a) 1961 + (b) 1961. Confidence: high. Direction: negative
military concentration and political exclusion.**

- **(a) Concentration — anchors:** the Military Revolutionary Committee's May
  proclamations, the National Reconstruction Emergency Measures Act and the Supreme
  Council Act displaced the elected institutions and assigned national governing,
  legislative and judicial authority to military organs (S12).
- **Operative evidence:** the Presidential Archives records that the Supreme Council
  controlled the legislative, judicial and executive branches from 18 May 1961; its
  own proclamations, decrees, meeting records and personnel instruments demonstrate
  actual exercise (S12).
- **(b) Opposition/representative exclusion — anchor/evidence:** the coup
  proclamations dissolved/suspended national parties and political activity. NEC's
  institutional electoral history records that existing parties were dissolved in
  1961, ending their participation in representation (S12; NEC institutional
  histories linked in S15). The 1962 Purification Act deepened later eligibility
  exclusion but is not needed for the 1961 pair.

Both dimensions were effective in 1961; no alternative endpoint is needed.

### PS-KOR-05 — process [1962,1963], principal year 1963

**Effective pair: (a) 1963 + (b) 1963. Confidence: high. Direction: positive
restoration of elected legislative and organized party representation.**

- **(a) Legislative/executive restoration — anchors:** the 1962 Constitution and
  the 1963 National Assembly and National Assembly Act replaced the Supreme Council
  order with a directly selected presidential/unicameral order (S3, S6, S10, S12).
- **Operative evidence:** the new National Assembly convened and began legislative
  operation on 17 December 1963, when the emergency order ended (S12).
- **(b) Party competition/representation — anchors:** Act No. 1246 restored general
  party formation/registration and the 1963 electoral statute supplied territorial
  and national-list competition (S6, S7).
- **Operative evidence:** NEC's registry records the Democratic Republican Party's
  registration on 10 May 1963 and further party registrations before multiple
  parties contested the 26 November 1963 national election (S15). Registration and
  competition, not the resulting seat shares, establish operation.

The process interval retains the 1962 formal anchor; the effective pair is 1963
(a)+(b), difference 0. Direct presidential selection supplies additional (d)
corroboration but is not split into an unnecessary third effect.

### PS-KOR-06 — process [1969,1971], principal year 1971

**Effective pair: (d) 1969 + (b) 1971. Confidence: medium-high. Direction: negative —
longer presidential continuity and a higher barrier to national-list mandates.**

- **(d) Control of rulers — anchor/effective evidence:** Constitution No. 7 extended
  permissible presidential continuity from two to three terms in October 1969. This
  self-executing change altered legal capacity immediately; Park's 1971 third-term
  election corroborates but does not supply the dimension (S3).
- **(b) Independence/access of representation — anchor:** Act No. 2241/1970 raised
  eligibility for national-list allocation from three to five territorial-district
  seats, a rule directly governing parties' access to national representative
  mandates rather than merely changing seat totals (S6).
- **Operative evidence:** that new allocation rule governed the 25 May 1971 National
  Assembly election; NEC records the national-list allocation to the qualifying
  Democratic Republican and New Democratic parties (S15). The legal threshold and
  its application, not the winners, supply (b).

Effective difference: `1971 - 1969 = 2`. The 1969 Party Act's higher formation
requirements are a serious alternative (b) candidate, but the reviewed record did
not identify a specific 1969 deregistration; 1971 supplies the clearer operative
endpoint. Confidence is medium-high for review of this cross-year pairing.

### PS-KOR-07 — process [1972,1972], principal year 1972

**Effective pair: (a) 1972 + (d) 1972. Confidence: high. Direction: negative
executive concentration and removal of direct electoral/term control.**

- **(a) Emergency/institutional concentration — anchors:** the October emergency
  instruments dissolved/displaced the National Assembly and the December Yushin
  Constitution concentrated authority in the president, created the National
  Conference for Unification and weakened legislative and judicial checks (S3).
- **Operative evidence:** the National Conference was elected on 15 December and
  actually exercised its new presidential-selection authority on 23 December 1972;
  the replacement election and party statutes then implemented the new allocation
  (S6, S7, S15).
- **(d) Control of rulers — anchor/effective evidence:** the Constitution replaced
  direct election with indirect National Conference selection and removed the
  presidential reelection limit. It was used for Park's selection on 23 December,
  demonstrating the changed continuity mechanism (S3, S15). This is independent
  of the broader displacement of legislative authority.

Both dimensions were effective in 1972. The president-linked selection of one-third
of legislators supplies additional (b) corroboration, fully implemented in 1973,
but does not move the principal year or create a rolling episode.

### PS-KOR-08 — process [1980,1980], principal year 1980

**Effective pair: (a) 1980 + (b) 1980. Confidence: high. Direction: negative
emergency/military concentration and political exclusion.**

- **(a) Legislative/emergency concentration — anchors:** the nationwide May
  emergency measures, the 1980 Constitution and Act No. 3260 allocated interim
  national legislative authority to the National Security Legislative Council (S3,
  S14).
- **Operative evidence:** the Council actually exercised the National Assembly's
  powers until the new legislature convened; the Constitutional Court's account
  identifies it as the organ that legislated in succession to the suspended National
  Assembly (S14).
- **(b) Opposition/representative exclusion — anchors:** the nationwide emergency
  prohibited political activity and Act No. 3261 imposed general political-activity
  eligibility restrictions on designated national politicians (S14, S15).
- **Operative evidence:** NEC records the nationwide political-activity ban in 1980,
  and the official judicial record documents an actual political-activity prohibition
  notice issued on 12 November under Act No. 3261 (S14, S15).

Both dimensions were effective in 1980. Chun's replacement of Choi is not the
basis. No alternative endpoint is needed.

### PS-KOR-09 — process [1980,1981], principal year 1981

**Effective pair: (b) 1981 + (c) 1981. Confidence: high. Direction: mixed — a new
representative allocation/exclusion design and durable multiparty integration into
public operating finance.**

- **(b) Independence/form of representation — anchor:** Act No. 3359 replaced the
  Yushin selection design with two-member territorial districts and national-list
  mandates, restricting list allocation to parties meeting its district-seat rule
  and assigning the leading party a two-thirds list bonus (S6).
- **Operative evidence:** these rules governed the 25 March 1981 National Assembly
  election and actual territorial/list selection (S15). The finding concerns the
  representative selection and exclusion rules, not the resulting seat shares.
- **(c) Party–state relationship — anchor:** the 1980 Constitution authorized state
  operating funds and Act No. 3302/1980 created rule-based recurring subsidies to
  continuing parties for ordinary operation, with allocation, accounting and public
  reporting (S3, S8).
- **Durable-integration and operative test:** beneficiaries were continuing party
  organizations; support concerned ordinary/permanent activity rather than a
  candidate reimbursement; entitlement was durable and rule-based; and NEC's payment
  table records actual allocations totaling **KRW 799,999,991 in 1981**, including
  payments to multiple parties (S22). Direction is mixed because rule-based
  multiparty support also created durable party dependence on public finance.

Both new dimensions were effective in 1981. This episode uses the 1981 electoral
and financing changes, not persistence of the 1980 emergency/exclusion dimensions.
No alternative endpoint is required.

### PS-KOR-10 — process [1987,1989], effective pair 1987+1988, principal year 1988

**Effective pair: (d) 1987 + (a) 1988. Confidence: high. Direction: positive direct
presidential continuity control and operative constitutional adjudication.
Alternative robustness endpoint: 1989.**

- **(d) Control of rulers — anchor:** the 1987 Constitution restored direct
  presidential election and imposed a single five-year term (S3).
- **Operative evidence:** the transitional rules authorized the new direct selection
  before general entry into force, and voters directly elected the president on
  16 December 1987 (S3, S15). The term limit was self-executing; the candidates and
  winner are irrelevant.
- **(a) Constitutional adjudication/checking — anchors:** the 1987 Constitution and
  Act No. 4017/1988 created an independent Constitutional Court with binding review,
  impeachment, party-dissolution, competence-dispute and complaint jurisdiction (S3,
  S11).
- **Operative evidence:** all nine justices were appointed and the Court came into
  being on 15 September 1988; it then received and adjudicated cases, delivering its
  first unconstitutionality ruling in January 1989 (S16). The institution and
  docket supply 1988 operation; the 1989 judgment is corroboration.

Effective difference: `1988 - 1987 = 1`. The process/robustness interval retains the
first 1989 ruling as an alternative endpoint, but the principal code uses actual
constitution and operation in 1988. The 1960–1961 unconstituted court is not treated
as an equivalent operative event.

### PS-KOR-11 — process [1991,1992], principal year 1992

**Effective pair: (a) 1992 + (b) 1992. Confidence: medium-high. Direction: positive —
stronger independent electoral enforcement and less majoritarian national-list
allocation with a minor-party access route.**

- **(a) Electoral administration/checking — anchor:** Act No. 4496/1992 gave the
  election commissions stop, warning and correction powers, referral/complaint
  authority for electoral violations, independent staff recruitment and express
  input into electoral legislation (S9).
- **Operative evidence:** NEC's institutional review records the expansion of its
  enforcement role and its implementation in the 1992 electoral cycle (S9, S17).
  This is changed durable authority and actual enforcement, not staff arithmetic.
- **(b) Independence/access of representation — anchor:** Act No. 4462/1991 removed
  the largest party's preferential half of national-list seats, adopted proportional
  allocation and allowed parties with fewer than five district seats but at least
  3% of the national vote to obtain a list seat (S6).
- **Operative evidence:** those selection and party-access rules governed the
  24 March 1992 National Assembly election (S17). The changed rule, not the DLP's
  seat total or the election winner, supplies (b).

Both dimensions were effective in 1992; process begins with the 1991 formal act.
Confidence is medium-high because the 1992 enforcement record is an institutional
review rather than a complete case-level dataset. No alternative endpoint is needed.

### PS-KOR-12 — process [2004,2004], principal year 2004

**Effective pair: (a) 2004 + (b) 2004. Confidence: medium-high. Direction: mixed —
new electoral-report adjudication and greater statutory structuring of party-based
candidate selection.**

- **(a) Electoral adjudication/administration — anchor:** Act No. 7189 created the
  NEC Internet Election News Deliberation Commission with authority to review online
  electoral reporting and order corrections or other measures, and added new
  electoral-investigation powers (S18).
- **Operative evidence:** NEC's chronology records the Commission's creation on
  15 March 2004 and its operation in the institutional framework for the 15 April
  2004 national election (S17). The finding rests on the new adjudicatory authority,
  not on Roh's impeachment or the electoral winner.
- **(b) Candidate-choice/representatives' party dependence — anchor:** Act No. 7190
  required party primaries where used for candidate selection and barred a registered
  primary candidate who was not selected from registering for that office, while also
  restructuring the permanent party organization (S7).
- **Operative evidence:** these rules governed party candidate selection for the
  2004 national election; NEC's review identifies 2004 as the point when bottom-up
  nomination practices were partially introduced under the reformed rules (S17).
  This is a candidate-choice rule affecting dependence on party leadership, not seat
  arithmetic or a gender-quota/access claim.

Both dimensions were effective in 2004. Confidence is medium-high and the episode is
flagged for review because a narrower reading could treat the primary rule as
candidate access alone; the retained reading rests on the express binding
primary/candidacy relationship and its actual national-election application.

## 6. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945 | Proclamation No. 1 and occupation administration | Strong (a) concentration only; no operative independent representation or second dimension established |
| 1947 | Interim Government label and draft provisional constitution | Renaming/continuing subordination plus an unpromulgated draft; no new operative pair |
| 1949–1951 | Security legislation, 1950 election code and parliamentary account review | At most (a) electoral/checking change; general criminal/security provisions and franchise administration do not supply a different dimension |
| 1952–1954 | Direct presidential election, no-confidence, bicameral text and 1954 first-president exception | Direct presidential selection and the later reelection exception support (d) at different points. The 1952 bicameral rule did not operate until 1960, and no operative no-confidence transformation supplying a separate timely second dimension was documented |
| 1958–1959 | Replacement electoral statute | National selection/administration without a new different effective dimension; no pair |
| 1960 Constitutional Court | June Constitution and April 1961 Constitutional Court Act | Formal text without an appointed/operating court before the coup; excluded from PS-KOR-03 and PS-KOR-04 |
| 1962 purification before restoration | Political Activities Purification Act and Supreme Council continuity | New (b) exclusion, but no independent new dimension after the 1961 pair; the 1962 Constitution did not restore elected institutions until 1963 |
| 1964–1965 | Impeachment procedure and Political Funds Act | 1964 supplies (a). The 1965 private-deposit/tax mechanism is a serious (c) candidate, but actual payments/tax operation sufficient for durable integration were not established; no accepted pair |
| 1969 same-year alternative | Third presidential term and stricter party formation | Strong (d), but specific operative exclusion under the Party Act was not documented. PS-KOR-06 instead uses the demonstrably applied 1970/1971 national-list threshold |
| 1973–1975 | Party/negotiation-group fund allocation and express parliamentary inquiry | 1973 distributed privately deposited funds rather than establishing public permanent-party integration; 1975 is (a). No different-dimension pair established |
| 1977–1979 | Election arithmetic, emergency measures, succession and coup | Technical administration, operation of existing emergency rules, individual succession and coercive replacement; no new two-dimension transformation |
| 1980–1981 rolling alternative | 1980 concentration/exclusion, 1981 election and permanent subsidies | PS-KOR-08 uses new 1980 (a)+(b); PS-KOR-09 uses independently new 1981 (b)+(c). Neither reuses persistence to manufacture another episode |
| 1983–1984 | Committee budget review, electoral-commission party participation and candidacy | Repeated electoral/parliamentary (a) or candidacy access; no supported different second dimension |
| 1989–1990 | Party relaxation, NEC party participation and independent budget | At most (a) electoral governance; formation relaxation did not supply a separately demonstrated operative exclusion/admission transformation paired with it |
| 1993–1995 | Easier party formation, ethics, urgent questions, intelligence check and support associations | Candidate/membership access is not automatically (b); parliamentary and electoral checks remain (a), and continuing-finance adjustments are not a new durable public-integration mechanism. No operative two-dimension pair established |
| 1994 party-tenure alternative | Loss of national-list seat after party departure plus urgent questioning/intelligence committee | Serious (b)+(a) candidate, but no documented operative member removal under the new tenure rule was established; it is not accepted from text alone |
| 1997–1998 | Personnel/decree checks, candidacy and campaign finance | Repeated (a), candidate access and campaign regulation; no independent new (b), (c) or (d) |
| 2000 | Standing budget/decree review, list requirements and district changes | (a) only; candidate requirements are access and district/seat changes are arithmetic. No second dimension |
| 2001–2003 | Candidate deposits, party organization and presidential transition | Candidacy access and general succession/administration; no effective different-dimension pair |
| 2004–2005 rolling alternative | 2004 adjudication/primaries, 2005 voting age, quotas and party-finance rewrite | PS-KOR-12 uses new 2004 (a)+(b). The 2005 franchise/quota changes are access, and candidate-specific subsidies do not create new permanent-organizational (c); no rolling episode |
| 2006–2008 | Personnel hearings, budget procedure, electoral monitoring and subsidy indexation | Repeated (a), routine procedure and candidate support; an amount/indexation change does not create new (c) |
| 2009–2012 | Overseas/early/shipboard voting, party formation and National Assembly procedural reforms | Franchise and technical access are not automatically (b); parliamentary/electoral changes remain (a). No different operative pair |
| 2013–2014 | Candidate restrictions, legislative discipline and Special Inspector | 2014 supplies an (a) anchor, with actual appointment developing later; candidacy/access does not supply (b), and no second different dimension is established |
| 2014–2016 | Special Inspector and independent redistricting commission | Both are checking/administration under (a); they cannot be relabelled as two dimensions. Franchise restoration and primary administration do not supply (b) |
| 2016–2017 | Constitutional-decision referral, overseas voting, pollster enforcement and central-party support associations | Electoral/parliamentary (a) and access; privately financed support associations do not establish new public party–state integration under (c) |
| 2018–2019 | Enforced candidate-list gender/order rules, voting age and capped linked seats | Candidate/franchise access and seat-allocation arithmetic alone do not establish (b); no new second dimension by 2019 |
| Ordinary elections, impeachment and alternation throughout | 1960, 1963, 1971, 1987, 1992, 1997, 2002, 2004, 2007, 2012, 2016–2017 and others | Corroborate operation only where expressly used; routine operation and removal under existing rules do not independently create dimensions or move dates |

All remaining windows have at most one supported new effective dimension,
unimplemented text, same-dimension repetition, candidacy/franchise access without
changed representative independence, seat arithmetic, candidate/campaign support
without permanent public integration, subnational scope, or persistence of a prior
transformation.

## 7. Annual-file construction and interpretation

The KOR rows in `data_clean/regime_structural.csv` contain exactly **75 rows**,
1945–2019 inclusive, with the required six-column schema:

- `regime_change = 1` for RC-KOR-01 through RC-KOR-55, otherwise 0;
- `structural_change = 1` only in **1946, 1948, 1960, 1961, 1963, 1971, 1972,
  1980, 1981, 1988, 1992, and 2004**;
- `regime_event_id` carries the sequential annual RC-KOR ID and is empty in formal
  zero years;
- `structural_episode_id` appears only in the principal threshold year and is empty
  elsewhere;
- multiple qualifying acts in a year collapse into one annual formal ID.

Thus 1971 is structural without a new formal act because the 1969 term change and
1970 electoral rule then formed the documented effective pair; 1962 is formal while
the restored institutions became structurally operative in 1963; 1987 is formal while
the new Constitutional Court supplied the second dimension in 1988; and 1981 is both
formal and structural through its new election and party-finance operation. These
are event series, not democracy scores or claims of institutional completion.

### Review-sensitive judgments

1. **PS-KOR-01 (1946):** retained because a subordinate but functioning delegated
   legislature and mixed indirect/appointed representation actually changed power;
   review whether its constrained authority meets the intended structural threshold.
2. **PS-KOR-06 (1971):** uses 1969 (d) and the 1970 rule's actual 1971 application
   (b), exactly two effective years apart. The less documented 1969 party-formation
   alternative is not used as the endpoint.
3. **PS-KOR-08 and PS-KOR-09 (1980/1981):** separate pairs rest on new acts and
   effects—1980 emergency/legislative displacement plus exclusion, then 1981 new
   representative selection plus actual permanent-party subsidies. No persistence
   pairing is used.
4. **PS-KOR-10 (1988):** principal year follows actual Court constitution/operation;
   **1989** is retained for a first-ruling robustness interpretation.
5. **PS-KOR-11 (1992):** medium-high because operative enforcement evidence is an
   NEC institutional review rather than a complete enforcement docket.
6. **PS-KOR-12 (2004):** medium-high because the binding party-primary/candidacy
   rule is treated as changed representative dependence; review the narrower
   candidate-access-only alternative.
7. The 1965 financing mechanism, 1994 party-tenure rule, and 2014 Special Inspector
   were not promoted to episodes without the required operative second dimension.

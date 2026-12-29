# North Korea Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel.
`StructuralChange` is the episode-level label for the panel's `power_structure`
variable. No economic outcome, V-Dem, Polity, or CHISOLS classification was used.
CCP supplied candidates only; legal and institutional content decided every code.

PRK is the **Democratic People's Republic of Korea (DPRK) series**, one continuous
panel country. The acronym does not refer to the short-lived People's Republic of
Korea proclaimed in Seoul in 1945. The 1945–1947 Soviet occupation and the
northern Korean central institutions are the pre-state baseline for the territory
that became the DPRK. The 1948 people's-democratic Constitution, the 1972
Socialist Constitution, and later revisions are successive orders within this
series. Soviet, South Korean, and Japanese legal events are not mechanically
assigned to PRK; only northern institutions' own general rules are considered.

## Result

- `RegimeChange = 1` in **15 country-years**: **1946, 1947, 1948, 1954, 1955,
  1956, 1962, 1972, 1990, 1992, 1998, 2009, 2012, 2016, and 2019**.
- `StructuralChange = 1` in **one principal year: 1948**, as `PS-PRK-01`.
- CCP has no coverage in **1945–1947**; these are not CCP non-events. It covers
  1948–2019 with **12 event years**. Eleven are accepted and **2013 is excluded**.
  Two non-CCP pre-1948 institutional acts (1946 and 1947) and the **1956**
  franchise amendment and **1990** National Defence Commission separation also
  qualify. The **2010** amendment, absent from CCP, is excluded as a renaming.
- Annual collapse matters: 1954 contains one qualifying and one non-qualifying
  constitutional act; 2019 contains qualifying acts at two SPA sessions. Each
  receives only one annual formal ID.

## Named source register

S1–S2 were read through the supplied complete chronology and content-event
extracts. The register cites the original raw files, not temporary extracts.
Several CCP content rows are imputed constitutional-order snapshots, including
1954–1962 and later rows imputed from 1998; their fields are not treated as
amendment-specific legal evidence.

- **S1 — Comparative Constitutions Project, Chronology v6, “Korea, People's
  Republic of” rows:** original local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
  COW 731; 72 covered years and 12 events.
- **S2 — Comparative Constitutions Project, Content v3, “North Korea” rows:**
  original local file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`;
  [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
  All 12 content-event rows were retained and screened.
- **S3 — 1948 Constitution as adopted on 8 September 1948 and amended at the
  Seventh, Eighth, and Ninth SPA Sessions (1954–1955), primary-text reproduction:**
  [HRNK, *Constitution of the Democratic People's Republic of Korea*](https://www.hrnk.org/wp-content/uploads/pdfs/nkhr-resource-center/DPRK_Constitution.pdf).
  It supplies the directly elected SPA, its composition and authority, Presidium,
  Cabinet, courts, procuratorate, and amendment rule (especially arts. 2–4, 12,
  32–67, 82–94, and 104).
- **S4 — National Institute of Korean History, *North Korean Chronology*, official
  institutional record:** [chronology and commentary](https://db.history.go.kr/common/front.do?levelId=ch_008&frontTitle=%EC%97%B0%ED%91%9C%ED%95%B4%EC%84%A4&elName=commentary&elType=%EC%97%B0%ED%91%9C%ED%95%B4%EC%84%A4&era=diachronic).
  It records the Soviet occupation structure, central administrative bureaus,
  1946 Provisional People's Committee, 1947 People's Assembly, 1948 election and
  constitution, and the dated 1954 SPA acts. The 25 August 1948 election record
  identifies 212 territorial districts, 227 registered candidates, and 212 elected
  deputies.
- **S5 — ROK Ministry of Unification/National Unification Education Institute,
  “North Korean Constitution,” institutional history and dated amendment table:**
  [entry](https://nkinfo.unikorea.go.kr/nkp/knwldg/view/knwldg.do?menuId=NK_KNWLDG_DICARY&knwldgNo=271).
  It distinguishes the two 1954 acts, 1955, 1956, 1962, 2010, 2013, and both 2019
  sessions and summarizes their content. Its institutional interpretation is
  corroborative; text and session records control where available.
- **S6 — ROK Ministry of Unification/National Unification Education Institute,
  “Establishment of the regime,” official institutional record:**
  [entry](https://nkinfo.unikorea.go.kr/nkp/pge/view.do?menuId=PO004).
  It records the Provisional People's Committee's combined executive and temporary
  lawmaking authority under Soviet control (February 1946), the central People's
  Assembly and permanent People's Committee (February 1947), the 1948 election,
  the 8 September Constitution, and the 9 September Cabinet.
- **S7 — 1972 Socialist Constitution, adopted 27 December 1972, primary-text
  reproduction:** [Wikisource text](https://en.wikisource.org/wiki/Socialist_Constitution_of_the_Democratic_People%27s_Republic_of_Korea_(1972)).
  See arts. 73–88 (SPA and Standing Committee), 89–106 (President and Central
  People's Committee), 107–114 (Administration Council), and 133–146 (courts and
  procurators). The repository flags uncertain source provenance; the text was
  therefore checked against S5 and the later consolidated texts.
- **S8 — 1992 Socialist Constitution as amended on 9 April 1992, primary-text
  reproduction:** [Wikisource text](https://en.wikisource.org/wiki/Socialist_Constitution_of_the_Democratic_People%27s_Republic_of_Korea_(1992)).
  It newly states in art. 11 that the DPRK conducts all activities under WPK
  leadership and separately constitutes the National Defence Commission. As with
  S7, uncertain repository provenance is acknowledged.
- **S9 — 1998 Socialist Constitution as amended on 5 September 1998, official
  translation/primary-text repositories:**
  [Constitute text](https://www.constituteproject.org/constitution/Peoples_Republic_of_Korea_1998);
  [ILO NLEX PDF](https://natlex.ilo.org/dyn/natlex2/natlex2/files/download/56761/PRK56761.pdf);
  [Refworld record](https://www.refworld.org/legal/legislation/natlegbod/1998/17536).
  The text abolishes the presidency and Central People's Committee, reconstitutes
  the Cabinet and SPA Presidium, and reallocates national powers in arts. 87–162.
- **S10 — 2009 Socialist Constitution as amended on 9 April 2009:**
  [ICL text](https://www.servat.unibe.ch/icl/kn00000_.html);
  [ICRC national-practice record](https://ihl-databases.icrc.org/en/national-practice/socialist-constitution-democratic-peoples-republic-korea-1972-2009).
  Arts. 100–111 designate the NDC Chairman as supreme leader and allocate overall
  state guidance, armed-forces, treaty, pardon, emergency, war, and mobilization
  powers.
- **S11 — 2012 Socialist Constitution as amended on 13 April 2012, DPRK government
  translation:** [NCNK PDF](https://www.ncnk.org/sites/default/files/content/resources/publications/DPRK_Constitution_2012.pdf).
  It creates the NDC First Chairman and assigns that office the former Chairman's
  national powers. Preamble and nuclear-state language are separately excluded as
  non-qualifying content.
- **S12 — 2016 Socialist Constitution as amended on 29 June 2016:**
  [Constitute consolidated text](https://www.constituteproject.org/constitution/Peoples_Republic_of_Korea_2016);
  [KCNA session record](http://www.kcna.co.jp/item//2016/201606/news29/20160629-25ee.html).
  It replaces the NDC with the State Affairs Commission, supplies SPA selection and
  recall rules, and assigns the SAC President and Commission national policy,
  military, appointment, and decree authority.
- **S13 — 2019 constitutional texts and SPA records:**
  [NCNK, DPRK-government translation of the 2019 Constitution](https://www.ncnk.org/resources/publications/dprk-constitution-2019.pdf/file_view);
  [University of Hawai'i PDF](https://manoa.hawaii.edu/koreanstudies/wp-content/uploads/2024/10/DPRK-Constitution-2019-EN.pdf);
  [KCNA record of the first 14th SPA session](https://kcnawatch.org/newstream/1555124470-928340252/first-session-of-14th-spa-held/);
  [Yonhap's 29 August 2019 report quoting KCNA on the second session](https://en.yna.co.kr/view/AEN20190828003053325).
  The August act adds SAC-Chairman election/non-deputy, promulgation, and diplomatic
  appointment/recall rules. The first session also elected the SAC and other state
  organs and adopted the constitutional ordinance.
- **S14 — ROK National Election Commission, *Study of Methods of Selecting
  Representatives in North Korean Elections* (2018), official commissioned legal
  review:** [PDF](https://www.nec.go.kr/files/B0000235/201811/BBS_201811201056357560.pdf).
  It identifies the July 1948 SPA election regulation, the 1957 rules, the 8 August
  1962 SPA regulation, the 1963 local rules, the 1967 integrated law, and the 1992
  integrated law, and compares their substantive and procedural content.
- **S15 — National Unification Education Institute, *How to Read North Korean Law*:**
  [PDF](https://nkinfo.unikorea.go.kr/nkp/attach/pblictn/pblictn_20.pdf).
  It identifies the 1955 national Presidium/Cabinet changes, the 1956 reduction of
  voting and candidacy age from 20 to 18, and the 1962 change in the SPA population
  ratio from 50,000 to 30,000 per deputy.
- **S16 — Hahm Sung-deuk and Yang Da-seung, “A Study of North Korea's Constitutional
  Amendments and Changes in Power Structure” (2010), Ministry of Unification-funded
  legal study:** [text](https://www.unilaw.go.kr/data1/fileupload/A/20130329/META_A21890_201303290907170400).
  Used as secondary corroboration for amendment chronology and institutional
  direction, not as a substitute for legal text or as proof of effectiveness.
- **S17 — Workers' Party of Korea Rules as revised at the Seventh Congress,
  9 May 2016, original Korean document:** [NCNK record](https://www.ncnk.org/resources/publications/kwp-rules-2016-original-korean-lang.pdf/file_view).
  Used to screen party-office and party-organization rules independently of the
  constitutional amendment.
- **S18 — DPRK Common Core Document submitted to the UN treaty bodies (2019):**
  [OHCHR document HRI/CORE/PRK/2019](https://docstore.ohchr.org/SelfServices/FilesHandler.ashx?enc=DxwMEJz3cjJ8VRk7BJYuXBH98HPpvudWaehWT4ZsvXfkRy2sTYXwzHcQFiA4%2Bz2Vw%2FquPQHqBjfHNT5p3kokSw%3D%3D).
  Its legal inventory assists the election-law and institutional screen; it does
  not supply regime ratings or effectiveness conclusions.
- **S19 — Korea Institute for National Unification, review of the 2010 amendment:**
  [research report](https://repo.kinu.or.kr/bitstream/2015.oak/1853/1/0001447684.pdf).
  It identifies the Central Court's renaming as Supreme Court; S5 supplies the
  session date of 9 April 2010.
- **S20 — Academy of Korean Studies, “National Defence Commission,” institutional
  record:** [entry](https://encykorea.aks.ac.kr/Article/E0006338).
  It records the May 1990 SPA decision separating the NDC from the Central People's
  Committee, its 1992 constitutional elevation, and the routine 1993 selection of
  its chairman.

## 1. National scope, continuity, and documentary limits

At the start of the window, Japanese imperial rule ended and the Soviet 25th Army
occupied the northern zone. The occupation's chain of command, local commanders,
and use of existing local people's committees are the baseline. The November 1945
Justice Bureau Proclamation No. 2 and creation of central administrative bureaus
changed legal/administrative implementation, but the recovered record does not
identify a new general rule for national political access, officer selection, or
checks. They therefore do not create a PRK formal event. The Soviet Union's own
acts are not assigned to PRK merely because they governed the occupation.

The 8 February 1946 formation decision created a zone-wide Provisional People's
Committee with actual executive and temporary lawmaking power, subject to prior
Soviet review. That is a direct general allocation of central political authority,
not a local or routine administrative act. In February 1947, the indirectly chosen
People's Assembly of North Korea became the central legislature and selected the
permanent People's Committee. In 1948, a new directly elected SPA adopted the
first DPRK Constitution and formed the Cabinet. These are successive PRK pre-state
and state orders, not imported Soviet constitutional events.

“National” throughout means these central institutions. Local people's-committee
and local-assembly rules, territorial divisions, and ministry implementation alone
are excluded. Formal dates use adoption or promulgation, not the next election.
Claims about effective authority require actual institutional operation; formal
party or ideological language, leadership succession, political labels, famine,
and economic performance do not decide either variable.

The principal limitation is documentary. No complete official gazette covering
all 75 years was available online. Early legal texts survive in primary-text
reproductions and official institutional/legal reviews; S7 and S8 expressly have
uncertain provenance. Later DPRK-government translations are fuller. The review
therefore does not infer unrecorded acts from CCP non-events and does not claim
that the absence of an online instrument proves legal inactivity. Accepted early
acts require an identified rule in these records. Structural coding is especially
conservative where only formal consolidation of pre-existing party dominance is
shown.

## 2. Accepted formal-event ledger

| Formal ID | Formal date/year | CCP status | Act and qualifying national content | Sources |
|---|---|---|---|---|
| **RC-PRK-01** | 8 Feb 1946 | Outside coverage | Formation of the Provisional People's Committee of North Korea: central executive and temporary lawmaking authority actually exercised under occupation. | S4, S6 |
| **RC-PRK-02** | 17–21 Feb 1947 | Outside coverage | Establishment of the central People's Assembly and its selection of the permanent People's Committee: new central legislative/executive selection and allocation rules. | S4, S6 |
| **RC-PRK-03** | 9–10 Jul and 8 Sep 1948 | New | SPA election regulation/decision and the 1948 Constitution: direct, universal, equal, secret national representation; SPA composition, tenure and powers; Presidium, Cabinet, Supreme Court and procuratorial selection and checks; constitutional amendment rule. The August election and September government are implementation, not additional formal years. | S1–S4, S6, S14 |
| **RC-PRK-04** | 23 Apr 1954 | Amendment | Seventh-Session constitutional act amending art. 58's general Cabinet-membership rule to match ministries created or abolished by decree. The territorial component in art. 37(8) is excluded. | S1–S5 |
| **RC-PRK-05** | 11 Mar 1955 | Amendment | Ninth-Session constitutional amendment changing SPA Presidium composition and Cabinet composition, alongside excluded local-authority provisions. | S1–S3, S5, S15 |
| **RC-PRK-06** | 7 Nov 1956 | CCP non-event | Twelfth-Session constitutional amendment reducing national voting and candidacy age from 20 to 18. | S5, S15 |
| **RC-PRK-07** | 18 Oct 1962 | Amendment | Third SPA's constitutional amendment changing the general national apportionment rule from one deputy per 50,000 to one per 30,000 people. This qualifies formally as composition/apportionment; seat arithmetic is not used as structural dimension (b). | S1–S2, S5, S15 |
| **RC-PRK-08** | 27 Dec 1972 | New | Socialist Constitution replacing the 1948 order: SPA-elected President, Central People's Committee, Administration Council, revised SPA tenure/selection and national legislative, military, emergency, judicial and checking authority. | S1–S2, S5, S7 |
| **RC-PRK-09** | May 1990 | CCP non-event | SPA decision separating the National Defence Commission from the Central People's Committee as an independent national institution. The 1992 text is separately qualifying because it makes additional general changes rather than merely repeating this decision. | S20 |
| **RC-PRK-10** | 9 Apr 1992 | Amendment | Socialist Constitution amendment: WPK leadership of all state activities (art. 11), independent NDC and reallocation of military authority, revised presidential/SPA powers including recall and treaties. Ideological and economic provisions alone are excluded. | S1–S2, S5, S8, S20 |
| **RC-PRK-11** | 5 Sep 1998 | Amendment | Extensive Socialist Constitution amendment abolishing the presidency and Central People's Committee, reconstituting the Cabinet and SPA Presidium, and reallocating legislative, executive, military, judicial, treaty and checking powers. | S1–S2, S5, S9 |
| **RC-PRK-12** | 9 Apr 2009 | Amendment | Constitutional amendment creating a separate NDC-Chairman section, designating the office as supreme leader, and assigning overall state, military, treaty, pardon, emergency, war and mobilization powers. | S1–S2, S5, S10 |
| **RC-PRK-13** | 13 Apr 2012 | Amendment | Constitutional amendment creating the NDC First Chairman and transferring to that office the national powers formerly assigned to the Chairman. Preamble and nuclear-status provisions do not supply the code. | S1–S2, S5, S11 |
| **RC-PRK-14** | 29 Jun 2016 | Amendment | Constitutional amendment replacing the NDC with the State Affairs Commission and establishing SAC-President/Commission selection, tenure, accountability, national-policy, military, appointment and decree powers. | S1–S2, S5, S12 |
| **RC-PRK-15** | 11 Apr and 29 Aug 2019 | Amendment | Two SPA constitutional ordinances. April consolidates SAC-centred national leadership and constitutional committee organization; August adds SAC-Chairman election and non-SPA-deputy status, promulgation of SPA ordinances and major SAC acts, and appointment/recall of diplomatic envoys. Collapsed to one annual event. | S1–S2, S5, S13 |

## 3. Complete CCP disposition

| CCP year/type | Disposition and actual-content reason |
|---|---|
| 1948 new | **Accepted**, RC-PRK-03. New national representative, executive, judicial and checking rules. |
| 1954 amendment | **Accepted in part through the 23 April act**, RC-PRK-04. The separate 30 October amendment is local-only and rejected; annual collapse retains one positive year. |
| 1955 amendment | **Accepted**, RC-PRK-05. National Presidium and Cabinet composition changed; local provisions are not the qualifying component. |
| 1962 amendment | **Accepted**, RC-PRK-07. National apportionment/composition rule changed. CCP's imputed fields do not supply this content; S5/S15 do. |
| 1972 new | **Accepted**, RC-PRK-08. A replacement constitutional order created the presidency and Central People's Committee and reorganized national authority. |
| 1992 amendment | **Accepted**, RC-PRK-10. Party-state, NDC, presidential and SPA rules changed. |
| 1998 amendment | **Accepted**, RC-PRK-11. National executive and legislative/checking organization changed. |
| 2009 amendment | **Accepted**, RC-PRK-12. NDC-Chairman selection/status and substantive national powers changed. |
| 2012 amendment | **Accepted**, RC-PRK-13. The new NDC-First-Chairman office and its powers qualify; preamble changes do not. |
| 2013 amendment | **Excluded.** The 1 April act added Kumsusan Palace language to the preamble and reflected 12-year compulsory education. Neither directly changes national access, officer selection/tenure, or national institutional authority/checks. |
| 2016 amendment | **Accepted**, RC-PRK-14. The NDC-to-SAC replacement and its authority/selection rules qualify. |
| 2019 amendment | **Accepted**, RC-PRK-15. Both April and August contain direct national institutional/selection rules; one annual ID is retained. |

All 12 CCP event years therefore have an explicit accepted or excluded
 disposition. CCP non-event years remain subject to the independent statutory and
institutional screen below.

## 4. Additional non-CCP candidates and rejected formal acts

| Year/window | Instrument or candidate | Formal disposition |
|---|---|---|
| 1945 | Soviet command arrangements, Justice Bureau Proclamation No. 2, and central administrative bureaus | Occupation baseline; no recovered general PRK national access/authority rule. Ordinary legal continuity and administrative implementation excluded. |
| 1946 | Local people's-committee election rules and land/nationalization decrees | Local-only selection or social/economic content; excluded. The central Provisional Committee is separately accepted as RC-PRK-01. |
| 1947 | Local election rules and November constitution-drafting committee | Local rules excluded; committee/draft was preparatory and not a promulgated constitution. The operating central Assembly is separately accepted as RC-PRK-02. |
| 30 Oct 1954 | Eighth-Session constitutional act and Local State-Power Organ Composition Law | Changes concern local assemblies/committees and territorial organization; no qualifying national component identified. |
| 1957 | SPA deputy-election rules | General electoral implementation; no demonstrated new substantive national voting/candidacy, selection-form, or independent electoral-administration rule beyond the constitutional scheme. |
| 8 Aug 1962 | SPA Presidium election regulation | The revised ballot/nomination procedure is screened as electoral administration, without a new substantive access or representative-selection rule. It does not duplicate the October constitutional apportionment event. |
| 1963, 1967, 1992 | Local election rules and integrated election laws | 1963 is local-only. The 1967 consolidation and 1992 revision largely restate existing age, direct-election, constituency, nomination and administration rules. Multiple-candidate wording in 1992 did not by itself demonstrate an operative change in access or independence. |
| Party-rule years, including 1946, 1949, 1956, 1961, 1966, 1970, 1980, 2010, 2012 and 2016 | Party formation/merger, WPK congress/conference rules, internal offices and leader selection | No separate formal code absent a new general national party-registration/competition rule or a direct party-state authority allocation. Internal office names and Kim succession are excluded. The 1992 Constitution's party-state clause is already in RC-PRK-10. S17 supplies the 2016 party-rule check. |
| Party-finance screen | Election-cost/state-budget provisions and party financial rules | No general durable public financing mechanism for permanent party organizations was identified in the reviewed legal inventories. Election-cost administration is not permanent-party integration; no party-finance structural dimension is inferred. |
| Judicial/constitutional-review and emergency screen | Court organization/procedure acts and SPA/Presidium interpretation, annulment and emergency provisions | Routine court organization and procedure excluded. No independently operative constitutional court was found. New emergency, interpretation, annulment or appointment allocations are recorded only within the accepted constitutional acts. |
| 1990 | SPA separation of the NDC from the Central People's Committee | **Accepted as non-CCP RC-PRK-09**; it directly reallocates national institutional authority. |
| 1994, 1997 | Kim Il-sung's death and Kim Jong-il's WPK selection | Individual death/succession under the existing party-state order; no general rule change. |
| 2010 | 9 April constitutional amendment | **Excluded.** It renames the Central Court as Supreme Court without a demonstrated new authority, appointment, review, or checking rule. |
| 2011 | Kim Jong-il's death and Kim Jong-un's succession | Individual succession; excluded. The 2012 First-Chairman rule is evaluated separately on its text. |
| 2017 | SPA creation of a Foreign Affairs Committee | A new parliamentary committee without demonstrated new general audit, inquiry, treaty-blocking or other substantive checking authority; routine parliamentary organization. Its later constitutional treatment is included in the 2019 review. |
| Recurring SPA elections, budgets and officer appointments through 2019 | Operation of existing constitutional/statutory rules | No new general rule; not formal events. In particular, elections and leadership alternation cannot create StructuralChange. |

This screen covered national electoral instruments, party and party-finance rules,
constitutional/judicial review, emergency/decree powers, and parliamentary checking
in pre-CCP and non-event years. The lack of a comprehensive gazette is a coverage
limitation, not evidence that every unlocated year was legally inactive.

## 5. Accepted structural episode

### PS-PRK-01 — constitutional representation and institutional reorganization, principal year 1948

- **Process interval:** February 1947–September 1948. The 1947 indirect central
  Assembly is the immediate precursor; the July election rules, August election,
  September Constitution and formation of the government complete the retained
  process.
- **Effective pair:** dimensions **(a)** and **(b)**, both effective in **1948**;
  `1948 - 1948 = 0`, satisfying the three-year rule.
- **Principal panel year:** **1948**, when the second/inseparable same-year
  constitutional component operated through the first SPA and new government.

**Dimension (a) — allocation and checking of national authority in practice.**

- **Legal/institutional anchor:** the 1948 Constitution, especially arts. 32–51
  (SPA and Presidium), 52–67 (Cabinet and ministries), 82–94 (courts and
  procurators), and 104 (amendment). These provisions replace the provisional
  combined-committee arrangement with defined legislative, executive and judicial
  appointments, responsibilities and checking capacities (S3).
- **Operative evidence:** the first SPA actually convened on 2–10 September,
  adopted the Constitution on 8 September, selected its organs, and formed the
  Kim Il-sung Cabinet on 9 September (S4, S6). This is actual operation of the new
  allocation, not an inference from promulgation alone.
- **Direction:** mixed. Distinct institutional capacities and formal checks began
  operating, within democratic centralism and continued occupation/party control.
  No democratic-completion judgment is made.

**Dimension (b) — independence/form of representation.**

- **Legal/institutional anchor:** the July 1948 SPA election regulation/decision
  and Constitution arts. 3, 12 and 34–36 establish universal, equal, direct and
  secret selection of national deputies in territorial constituencies (S3, S14).
  This independently changes the representative relationship from the 1947
  indirect central Assembly.
- **Operative evidence:** on 25 August 1948, voting occurred in 212 northern
  territorial districts, 227 candidates were registered, and 212 deputies were
  elected; those deputies then formed and worked in the first SPA (S4, S6). This
  operation proves the new form, not electoral freedom or opposition capacity.
- **Direction:** mixed: direct territorial representation was instituted while
  party/occupation control constrained independence. Election results and claimed
  turnout are not coding evidence beyond showing operation.

**Confidence and alternative.** **Medium**, because the complete authenticated
early gazette texts were not recovered and because the 1947 indirect Assembly is a
plausible earlier representation change. The alternative would pair the 1946
centralization with 1947 representation and use **1947** as principal year. It is
retained for user review, not coded additionally. Counting both would split one
state-formation process into rolling episodes. No midpoint is needed for the
retained effective pair because both dimensions are documented in 1948.

## 6. Rejected structural windows and serious alternatives

| Window | Candidate effective changes and rejection |
|---|---|
| 1945–1947 | Soviet command, local committees and central administrative bureaus show occupation and administrative formation. A standalone two-dimension PRK transformation is not established independently of PS-PRK-01. The 1947 alternative is recorded above rather than duplicated. |
| 1954–1956 | Cabinet/Presidium changes could support (a), but lowering voting/candidacy age is franchise expansion, not automatically independent representation (b). Local reorganization is excluded; no second dimension. |
| 1957–1963 | Election-rule consolidation, ballot procedure and the 1962 population ratio do not establish opposition admission, changed representative dependence, or direct/territorial replacement. Seat arithmetic alone is not (b); no second dimension. |
| 1970–1974 | The 1972 presidency/Central People's Committee concentration supports (a). The Constitution's reference to the WPK's Juche idea and existing party dominance do not demonstrate a new operative party-state relationship (c); absence of a presidential term limit is not abolition of an existing limit (d). Direct SPA election persists. One supported dimension only. |
| 1990–1993 | NDC separation/elevation supports (a). New art. 11 WPK leadership in 1992 is a possible party-state anchor (c), but the record shows constitutional consolidation of an already operative party-led order rather than a demonstrated effective change in that relationship. Kim Jong-il's 1993 NDC selection is an individual appointment. No qualifying second dimension. |
| 1994–1998 | Kim Il-sung's 1994 death and Kim Jong-il's 1997 party selection do not establish (d). The 1998 abolition/reallocation of presidency, CPC, Cabinet and Presidium authority supports (a), while direct representation and WPK leadership continue. No new (b), (c), or (d) is demonstrated. |
| 2009–2012 | The 2009 NDC-Chairman and 2012 First-Chairman rules are successive same-dimension (a) changes. They are also three calendar years apart (`2012 - 2009 = 3`). Kim Jong-il's death and Kim Jong-un's succession are not dimensions. No episode. |
| 2013 | Preamble and compulsory-education changes supply neither a formal national political rule nor an effective structural dimension. |
| 2016 | NDC replacement by the SAC supports (a). The WPK's Seventh-Congress rules and new party chairmanship alter internal party organization, but no independent new durable party-state integration or operation is demonstrated for (c). One dimension only. |
| 2017–2019 | The Foreign Affairs Committee, April SAC consolidation, and August promulgation/envoy/non-deputy rules concern institutional organization and authority (a) or eligibility, not a new electoral control over executive continuity (d). Direct representation and WPK leadership continue. Repeated strengthening cannot turn (a) into two dimensions. |
| All later SPA elections and leadership successions | Elections and officeholding can corroborate operation only. They do not supply new dimensions or move an endpoint. Persistence of the 1948 arrangement cannot generate rolling episodes. |

No accepted later episode therefore rests on a formal act alone. Conversely, the
formal-positive years 1972, 1990–1992, 1998, 2009, 2012, 2016 and 2019 remain
formal events even though they do not meet StructuralChange's operative
 two-dimension threshold.

## 7. Annual-file construction and interpretation

The PRK rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows for 1945–2019 and the schema
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.
`regime_event_id` values RC-PRK-01 through RC-PRK-15 follow the ledger and occur
only in their formal-positive years. `PS-PRK-01` occurs only in 1948. All other
corresponding ID cells are empty.

A formal zero means that no qualifying act was established by this review; for
1945–1947 it also means no CCP coverage, not a CCP non-event. A structural zero
means no second different effective dimension was demonstrated within the allowed
window. These are event indicators, not measures of regime quality or continuity
of authoritarian rule.

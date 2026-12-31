# Slovenia (SVN): Step 4 RegimeChange and StructuralChange

## 1. Calibration and continuity

This note codes Slovenia annually from 1945 through 2019. `RegimeChange` marks a year with a formal legal change in the selection of rulers, the rules of political competition, or the allocation and checking of governing authority. `StructuralChange` marks the principal year of an episode in which at least two different dimensions became effective within two years: (a) executive/legislative allocation or checking; (b) selection and representation; (c) political organization and resources; and (d) societal capacity to control rulers. Enactment alone is insufficient for an episode: each dimension has a legal anchor and evidence of operation. Persistence of an established institution is not a new episode.

There is one continuous SVN country series. It follows Slovene republican institutions from SNOS and the People's Republic through the Socialist Republic to the sovereign Republic of Slovenia. Yugoslav federal acts are used when they directly bound Slovene institutions or allocated authority to them; the parallel republican constitution and statutes remain essential. Independence in 1991 did not create a new coding series, and no later Federal Republic of Yugoslavia order is imported. Subnational-only reorganization, including the abolition of districts (`okraji`), is screened but does not by itself establish a national event.

The main continuity references are Cerar and Gašparič's [constitutional history](https://nastajanje-ustave.si/preface.3.html), Gašparič's [assembly history](https://www.sistory.si/cdn/publikacije/36001-37000/36117/article.html), and the government's [index of independence acts](https://www.gov.si/teme/osamosvojitveni-akti-republike-slovenije/).

## 2. Result and CCP coverage reconciliation

The annual rows merged into `data_clean/regime_structural.csv` contain **36 RegimeChange years** and **nine StructuralChange principal years**. Formal years are:

`1945, 1946, 1947, 1953, 1963, 1967, 1968, 1969, 1971, 1974, 1981, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2013, 2014, 2015, 2017`.

Structural principal years are `1946, 1953, 1964, 1974, 1990, 1992, 1995, 2001, 2004`. The year 1964 is deliberately structural-only.

CCP chronology covers 28 years, 1992–2019; 1945–1991 comprises 47 uncovered years and is not treated as 47 non-events. The original source paths are `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta` and `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`.

| CCP year and event | Disposition |
|---|---|
| 1991, `evntid 889`, `evnttype 3` | **Accepted**, through the Basic Constitutional Charter and implementation act (UL RS 1/91-I) and the Constitution and implementation act (UL RS 33/91-I). This is a content-only row with no chronology counterpart. It is coded in 1991 and is not moved to 1992. |
| 1997, `evntid 1199` | **Rejected.** Amendment 68 concerns foreign property rights; property rights alone do not change ruler selection, competition, or governing authority. [Consolidated Constitution](https://www.varuh-rs.si/en/about-us/legal-framework/the-constitution-of-the-republic-of-slovenia). |
| 2000, `evntid 890` | **Accepted.** UZ80 (UL 66/00) introduced proportional representation, a 4% threshold, and decisive voter influence, with immediate application in 2000. [Official text](https://www.uradni-list.si/glasilo-uradni-list-rs/vsebina/2000-01-3052). |
| 2003, `evntid 891` | **Accepted.** UZ3a,47,68 (UL 24/03) governs transfer of sovereign powers, direct effect, referendum, and National Assembly participation. [Official issue](https://www.uradni-list.si/_pdf/2003/Ur/u2003024.pdf). |
| 2004, `evntid 1198` | **Accepted.** The UL 69/04 package includes Article 3a and voting/candidacy restrictions, alongside the EU-cooperation and EP-election legislation. |
| 2006, `evntid 2894` | **Accepted, narrowly.** Article 121 generally authorizes delegation of public powers; Articles 140 and 143 are local/regional and are not relied on. [Official issue](https://www.uradni-list.si/_pdf/2006/Ur/u2006068.pdf). |
| 2013, `evntid 4112` | **Accepted.** UZ90,97,99 (UL 47/13) changes legislative-referendum exclusions and Court of Audit/budget authority. [Official proclamation](https://www.uradni-list.si/glasilo-uradni-list-rs/vsebina/2013-01-1778/odlok-o-razglasitvi-ustavnega-zakona-o-spremembah-90--97--in-99--clena-ustave-republike-slovenije-oduz909799). |
| 2016, `evntid 10050` | **Rejected.** Article 70a establishes a right to drinking water; a rights/environmental amendment alone is outside the formal definition. [Official issue](https://www.uradni-list.si/_pdf/2016/Ur/u2016075.pdf). |

## 3. Named source register

The register supplies the named sources used in the formal ledger and episode tests. Official gazette texts control inclusion; institutional histories and election records supply operation.

- **S01, postwar legal history:** [Cerar/Gašparič, constitutional discontinuity and assembly system](https://nastajanje-ustave.si/preface.3.html); [Gašparič, Slovenian Socialist Parliament](https://www.sistory.si/cdn/publikacije/36001-37000/36117/article.html).
- **S02, 1945–1946:** [Federal 1946 gazette scan](https://www.sistory.si/media/legacy/publikacije/39001-40000/39751/Uradni_list_1946-02-01_010.pdf); [Slovene Constituent Assembly election act, UL LRS 77/1946](https://www.sistory.si/media/legacy/publikacije/39001-40000/39820/Uradni_list_1946-09-24_077.pdf).
- **S03, 1947:** [Constitution of the People's Republic of Slovenia, UL LRS 4.A/47](https://www.sistory.si/cdn/publikacije/38001-39000/38564/ustava_ljudske_republike_slovenije.pdf).
- **S04, 1953:** [IUS constitutional-law record](https://www.iusinfo.si/zakonodajna-knjiznica/zakon/Z5300EAC/clen/1), together with S01.
- **S05, 1963–1964:** [Adoption and dissolution record, 9 April 1963](https://www.sistory.si/cdn/publikacije/1001-2000/1104/Seje_9.4.1963.pdf); [Constitutional Court, position and history](https://www.us-rs.si/en/about-the-court/position).
- **S06, federal amendments:** [Archive of Yugoslavia, constitutional acts](https://www.arhivyu.rs/en/leksikon-jugoslavije/konstitutivni_akti_jugoslavije), used with S01.
- **S07, 1969:** [Assembly session record, January 1969](https://www.sistory.si/media/legacy/publikacije/27001-28000/27266/Sejni_zapiski_1.1.-31.1.1969.pdf); [Kopač, state organization and territorial development](https://sistory.si/media/legacy/publikacije/1-1000/707/ARHIVI_2001-1.pdf).
- **S08, 1971:** [Implementation of Amendments XXV–LII, UL SRS 51/1971](https://www.iusinfo.si/zakonodajna-knjiznica/zakon/87111FAC/clen/1), together with S06.
- **S09, 1974:** [Republican Constitution, UL SRS 6/74, text reproduction](https://sl.wikisource.org/wiki/Ustava_Socialisti%C4%8Dne_republike_Slovenije_(1974)/Pravice_in_dol%C5%BEnosti_Socialisti%C4%8Dne_republike_Slovenije_ter_organizacija_in_pristojnost_republi%C5%A1kih_organov), together with S01 and S06.
- **S10, 1981:** [Republican Amendments I–VIII and implementation act, official reporter scan, pp. 7–9](https://www.sistory.si/cdn/publikacije/36001-37000/36506/Porocevalec_1981-09-28_priloga_05.pdf#page=7); [parliamentary reporter index](http://www.porocevalec-dz.si/listbibl1981.html).
- **S11, 1989:** [Amendments IX–XC, PISRS metadata](https://pisrs.si/pregledPredpisa?sop=1989-04-1704); [implementation act](https://www.uradni-list.si/Data/File/vip_akti/1989-02-1075.pdf); government independence index above.
- **S12, 1990:** [Amendments XCVI–XCVIII, UL RS 35/90](https://www.uradni-list.si/Data/File/vip_akti/1990-02-1790.pdf); government independence index above.
- **S13, 1991:** [Constitution, UL RS 33/91-I](https://www.uradni-list.si/glasilo-uradni-list-rs/vsebina/1991-01-1409); [independence issue, UL RS 1/91-I](https://www.uradni-list.si/_pdf/1991/ur/u1991001.pdf); [constitutional issue](https://www.uradni-list.si/_pdf/1991/ur/u1991033.pdf).
- **S14, 1992:** [National Assembly electoral consolidation and change register](https://pisrs.si/api/datoteke/integracije/402611382); [President Elections Act](https://pisrs.si/api/datoteke/integracije/463380506); [IPU 1992 operation](http://archive.ipu.org/parline-e/reports/arc/2287_92.htm).
- **S15, 1993:** [Ombudsman Act](https://pisrs.si/pregledPredpisa?id=ZAKO300); [Parliamentary Inquiry Act and inquiry rules, UL 63/93](https://pisrs.si/api/uradni-list/objava/u1993063.pdf).
- **S16, 1994–1995:** [Political Parties Act consolidation and amendment register](https://pisrs.si/api/datoteke/integracije/356772029); [Court of Audit Act, UL 48/94](https://pisrs.si/api/uradni-list/objava/u1994048.pdf); [Ombudsman institutional history](https://www.varuh-rs.si/en/about-us/history-of-the-leadership-of-the-institution/).
- **S17, 1995–1996:** [ZVDZ-A, UL 60/95](https://pisrs.si/api/uradni-list/objava/u1995060.pdf); [ZRLI-A, UL 38/96](https://pisrs.si/pregledPredpisa?sop=1996-01-2501).
- **S18, 2000:** [UZ80 official text](https://www.uradni-list.si/glasilo-uradni-list-rs/vsebina/2000-01-3052); [IPU election, 15 October 2000](https://data.ipu.org/parliament/SI/SI-LC01/election/SI-LC01-E20001015).
- **S19, 2001:** [Replacement Court of Audit Act, UL 11/01](https://pisrs.si/api/uradni-list/objava/u2001011.pdf); [referendum amendment, UL 59/01](https://www.uradni-list.si/_pdf/2001/Ur/u2001059.pdf); [Court of Audit 2002 report](https://www.rs-rs.si/fileadmin/user_upload/Datoteke/Letna_porocila/Letno_porocilo_RSRS_2002.pdf); [institutional account of performance audit](https://www.rs-rs.si/fileadmin/user_upload/Datoteke/Dokumenti_staticne_strani/RS-brosura-SLO2014-web.pdf).
- **S20, 2002:** [National Assembly standing orders, UL 35/02](https://pisrs.si/api/uradni-list/objava/u2002035.pdf); [ZPolS-B, UL 51/02](https://www.uradni-list.si/_pdf/2002/ur/u2002051.pdf); [European Parliament Elections Act](https://pisrs.si/api/datoteke/integracije/359030397).
- **S21, 2003:** [UZ3a,47,68 and Access to Public Information Act, UL 24/03](https://www.uradni-list.si/_pdf/2003/Ur/u2003024.pdf).
- **S22, 2004:** [EU-cooperation Act](https://pisrs.si/pregledPredpisa?sop=2004-01-1470); [official first EP-election results](https://www.dvk-rs.si/arhivi/ep2004/en/index.html); [National Assembly historical publications](https://www.dz-rs.si/wps/portal/Home/odz/publikacije/BrosureZgibanke/).
- **S23, 2005:** [ZPolS-C, UL 69/05](https://www.uradni-list.si/_pdf/2005/Ur/u2005069.pdf), together with the UL 61/05 access-information amendment and UL 113/05 Information Commissioner Act.
- **S24, 2006:** [Constitutional amendment, UL 68/06](https://www.uradni-list.si/_pdf/2006/Ur/u2006068.pdf), together with ZVDZ-B/consolidation, UL 78/06 and 109/06.
- **S25, 2007:** [Constitutional Court amendment, UL 51/07](https://pisrs.si/api/uradni-list/objava/u2007051.pdf), together with the replacement Referendum and Popular Initiative Act (UL 26/07), Election and Referendum Campaign Act (UL 41/07), ZPolS-D (UL 103/07), and Courts Act (UL 94/07).
- **S26, 2008:** [ZS-H, UL 45/08, official record](https://pisrs.si/pregledPredpisa?sop=2008-01-1982).
- **S27, 2009:** [ZS-I, UL 96/09, official record](https://pisrs.si/pregledPredpisa?id=ZAKO5542).
- **S28, 2010–2011:** [Integrity and Prevention of Corruption Act, UL 45/10](https://pisrs.si/pregledPredpisa?id=ZAKO5523), its UL 26/11 and 43/11 amendments and UL 69/11 consolidation, the State Prosecutor Act (UL 58/11), and Courts Act (UL 33/11).
- **S29, 2012 exclusions:** [ZRacS-1A official record](https://pisrs.si/pregledPredpisa?sop=2012-01-4325); [ZUstS-B official text](https://pisrs.si/api/datoteke/integracije/470722060).
- **S30, 2013–2014:** [2013 constitutional proclamation](https://www.uradni-list.si/glasilo-uradni-list-rs/vsebina/2013-01-1778/odlok-o-razglasitvi-ustavnega-zakona-o-spremembah-90--97--in-99--clena-ustave-republike-slovenije-oduz909799); [ZPolS-F, UL 46/14](https://www.uradni-list.si/_pdf/2014/Ur/u2014046.pdf).
- **S31, 2015:** [ZS-L and ZSS-M, UL 17/15, official issue](https://www.uradni-list.si/_pdf/2015/Ur/u2015017.pdf); [Judicial Council ethics commission](https://www.sodni-svet.si/?p=keiPredstavitev).
- **S32, 2017:** [ZVDZ-C, UL 23/17](https://www.uradni-list.si/glasilo-uradni-list-rs/vsebina/2017-01-1207).

## 4. Formal legal-event ledger

Each row is one annual indicator, not a claim that every instrument listed is independently structurally important.

| Year | Legal anchor and inclusion rationale | Source |
|---|---|---|
| 1945 | Slovene government formed on 5 May; federal Constituent Assembly/election rules and the November election established and operated revolutionary/republican legislative-executive authority. | S01–S02 |
| 1946 | Federal Constitution and Slovene Constituent Assembly election act (UL LRS 77/1946); election on 27 October and first sitting on 18 November. | S01–S02 |
| 1947 | Republican Constitution adopted and proclaimed effective on 16 January: direct universal suffrage/recall, unicameral People's Assembly, legislative/budget and government appointment/accountability powers, inquiry/interpellation, courts and prosecutor. | S03 |
| 1953 | Federal and republican constitutional laws introduced the Council of Producers, bicameralism, and Executive Council. | S01, S04 |
| 1963 | Federal/republican Constitutions and implementing election legislation established the five-council/self-management system, rearranged the executive, and created constitutional adjudication. | S05 |
| 1967 | Federal Amendments I–VI altered institutions and authority directly binding on Slovene republican bodies. | S01, S06 |
| 1968 | Federal Amendments VII–XIX further altered federation/republic allocation and the federal Chamber of Nations, directly affecting Slovene institutions. | S01, S06 |
| 1969 | Republican amendments adopted on 30 January changed the constitutional allocation of seats among the economic, educational-cultural, and social-health chambers. Retained as a selection/representation rule, not as a structural episode based on arithmetic. | S07 |
| 1971 | Federal Amendments XX–XLII and republican Amendments XXV–LII/LIII reallocated federal/republican authority and altered republican institutions including the presidency. | S06, S08 |
| 1974 | Federal/republican Constitutions introduced the three-chamber delegate system and reallocated republican/federal authority. | S01, S06, S09 |
| 1981 | Amendments I–VIII limited and shortened terms for assembly, presidency, executive and Constitutional Court offices, changed executive nomination/voting, and imposed collective accountability rules. | S10 |
| 1988 | Federal amendments changed institutions and authority binding on the republics; counted only to that extent. | S01, S06 |
| 1989 | Amendments IX–XC ended the constitutionally leading party monopoly, enabled party formation and direct secret elections, and increased republican authority; December election and political-association acts implemented the new competition rules. | S11 |
| 1990 | Amendments XCI–XCV and XCVI–XCVIII, sovereignty declaration and plebiscite act: inconsistent federal constitutional provisions ceased to apply, later federal laws required republican consent, territorial-defence authority changed, and multiparty elections operated in April. | S12 |
| 1991 | Amendment XCIX; Amendment C and Basic Constitutional Charter/independence implementation; new Constitution and implementation act created the sovereign two-chamber/presidential order, confidence/dissolution and emergency rules, judicial council, constitutional adjudication, and Court of Audit. | S13 |
| 1992 | National Assembly Elections Act, National Council Act, and President Elections Act supplied the operative selection rules used in the December elections. | S14 |
| 1993 | Ombudsman Act and Parliamentary Inquiry Act/rules created external complaint review and coercive documentary/evidentiary inquiry powers, including minority and National Council initiation. | S15 |
| 1994 | Political Parties and Election Campaign Acts; Constitutional Court, Referendum/Popular Initiative, Courts/Judicial Service, and Court of Audit Acts constructed the new competition, direct-democracy, judicial and audit framework. | S16 |
| 1995 | ZVDZ-A added Article 53.a prohibiting foreign-state/party names in candidate lists; the Courts Act amendment is additional judicial-governance screening. The electoral amendment is narrow but directly regulates national competition and is review-sensitive. | S17 |
| 1996 | ZRLI-A changed referendum initiation/signature/timing rules and added the special National Assembly electoral-referendum rule (Article 12.a, operative from 1 January 1997). | S17 |
| 2000 | UZ80 introduced PR with a 4% threshold and decisive voter influence for immediate use; ZPolS-A separately altered recurring party finance/reporting/audit but does not create a fresh structural dimension. | S18 |
| 2001 | Replacement Court of Audit Act expanded checking to performance (`smotrnost`) audit and reorganized appointment/independence and enforcement; referendum amendment also qualifies. | S19 |
| 2002 | Replacement National Assembly standing orders, ZPolS-B, and the first European Parliament Elections Act altered parliamentary/checking, party-resource, and future EP-selection rules. | S20 |
| 2003 | UZ3a,47,68 authorized transfer of sovereign powers/direct effect and required government reporting/National Assembly positions; the Access to Public Information Act created an independent appeal Commissioner appointed by and reporting to the National Assembly. | S21 |
| 2004 | Constitutional package (including Article 3a and voting/candidacy restrictions), EU-cooperation Act, and EP-election amendments operated with accession and the first direct Slovene EP election. | S22 |
| 2005 | ZDIJZ-A and the Information Commissioner Act strengthened independent information review; ZPolS-C changed party finance. | S23 |
| 2006 | Article 121 generally authorized delegation of public powers. ZVDZ-B/consolidation introduced the 35% candidate-list gender rule and raised voter-sponsored list signatures from 100 to 1,000. Gender composition is not converted into dimension (b) without evidence about representative independence. | S24 |
| 2007 | Replacement Referendum/Popular Initiative Act and campaign legislation, ZPolS-D, Constitutional Court standing/complaint/review changes, and Courts Act altered direct-democracy, competition, and checking rules. The UL 92/07 standing-order consolidation is not an extra event. | S25 |
| 2008 | ZS-H changed Judicial Council member terms/staggered election and replacement, judicial appointment/removal procedures, access to official evidence, and court administration. | S26 |
| 2009 | ZS-I expanded Judicial Council reporting/transparency and personnel powers and created the specialized judicial department and assignment rules. ZVPEP-B's eighth MEP is only additional seat arithmetic and is not used as a structural dimension. | S27 |
| 2010 | The Integrity and Prevention of Corruption Act created an independent Commission overseeing officials' assets/conflicts; the EU-cooperation amendment changed the accession-era checking framework. | S28 |
| 2011 | Integrity amendments/consolidation strengthened the anti-corruption framework; the State Prosecutor Act and Courts Act changed national judicial/prosecutorial governance. | S28 |
| 2013 | UZ90,97,99 changed referendum exclusions and Court of Audit/budget authority. ZPolS-E and the campaign amendment altered finance rules effective in 2014 but do not constitute another structural episode. | S30 |
| 2014 | ZPolS-F added up to 50% extra state support tied to parliamentary-group expert assistance and changed donations/reporting/audit; ZVPEP-C changed EP rules. Neither persistence of finance nor EP modification alone creates a new episode. | S30 |
| 2015 | ZS-L created the Judicial Council ethics/integrity commission, revised Judicial Council selection criteria and oversight, and transferred specified rulemaking from the minister to the Supreme Court president; ZSS-M revised judicial eligibility/selection. | S31 |
| 2017 | ZVDZ-C repealed campaign silence and changed by-election/list/candidate rules. The Judicial Council Act and ZVPEP-D were screened but are not needed for the annual indicator or a new dimension. | S32 |

## 5. Additional candidates, exclusions, and zero-year screening

- **1948–1952:** consolidation of the 1947 order, annual budgets, appointments and routine statutes did not establish a new national selection or authority rule. The absence of CCP coverage is not evidence of a non-event; the constitutional and statutory baseline was checked directly.
- **1954–1962:** ordinary elections, administrative reorganization and communal/local statutes did not add a qualifying republican/federal change. The 1955 communal reform is subnational-only for this screen.
- **1964:** the Constitutional Court began functioning in January; this is operation of the 1963 legal anchor, not a second formal event.
- **1965–1966:** abolition of districts and transfer of their tasks concerned subnational administration; no new national ruler-selection or checking dimension followed.
- **1970, 1972–1973:** implementation and harmonization of the 1969/1971 amendments, without a new qualifying instrument identified.
- **1975–1980:** parliamentary procedures, self-management court rules, referendums and annual legislation did not establish a sufficiently new national selection/checking arrangement. No episode is rolled forward from the 1974 delegate system.
- **1982–1987:** the 1982 elections applied the 1981 term rules rather than creating a new event. The replacement standing orders in UL SRS 34/85 are excluded as an ordinary procedural revision: existence is established, but a sufficiently new checking mechanism is not. Other routine judicial/administrative amendments do not meet the threshold.
- **1997–1999:** the 1997 property amendment is excluded above. The 1998 party-registration judgment operated existing authority and is not a new formal act. ZDT-A (UL 59/99) concerned specialized/organizational prosecutorial administration rather than a demonstrated national appointment/checking transfer; the UL 1/99 party-index change was mechanical. Failed electoral-system proposals/referendums and court judgments are not treated as enacted formal events.
- **2012:** ZRacS-1A and ZUstS-B (both UL 109/12) regulate post-office salary compensation and administration. The operative text does not change audit/constitutional-review jurisdiction, selection of rulers, or checking capacity, so 2012 is zero. Other court amendments and annual budgets do not alter that conclusion.
- **2016:** excluded drinking-water rights amendment, as above.
- **2018–2019:** no qualifying national act was identified. Elections, appointments, constitutional judgments, party-finance judgments and annual budgets operate existing rules and are not manufactured into formal events.

## 6. Accepted StructuralChange episodes

### PS-SVN-01 — principal year 1946 (window 1945–1946)

- **(a), 1945:** the Slovene government and revolutionary/republican legislative-executive institutions were operating from May, with the federal constituent/election framework in S01–S02.
- **(b), 1946:** the UL LRS 77/1946 election act supplied the new representative mechanism; the Constituent Assembly was elected on 27 October and actually convened on 18 November.
- The second dimension became effective in 1946. The 1947 Constitution consolidates this settlement and is not rolled into another episode.

### PS-SVN-02 — principal year 1953 (window 1953)

- **(a):** the federal/republican constitutional laws reorganized executive authority and legislative checking through the Executive Council and the new chamber system.
- **(b):** the Council of Producers introduced a distinct producer-based representative channel and bicameral selection, operating in 1953 as documented by S01 and S04.
- Both dimensions share the 1953 constitutional package; window length is zero.

### PS-SVN-03 — principal year 1964 (window 1963–1964)

- **(b), 1963:** the republican Constitution and election legislation created the five-council/self-management representative order, with elections called and held under the implementing acts (S05).
- **(a), 1964:** the 1963 Constitution established the Constitutional Court; the Court was constituted on 5 June 1963 and began functioning in January 1964 (S05).
- The principal year is actual operation of constitutional adjudication in 1964, not a fictitious new 1964 legal event.

### PS-SVN-04 — principal year 1974 (window 1974)

- **(a):** the federal/republican Constitutions reallocated federal and republican authority and rearranged executive/checking institutions.
- **(b):** the three-chamber delegate system created a new representative mechanism under the republican Constitution (S09).
- Both dimensions became effective with the 1974 constitutional order; no rolling episode is inferred from later delegate elections.

### PS-SVN-05 — principal year 1990 (window 1989–1990)

- **(c), 1989–1990:** Amendments IX–XC and the December political-association legislation ended the ruling-party monopoly and enabled independent party organization; parties actually organized for the new contest (S11–S12).
- **(b), 1990:** direct secret multiparty elections were held in April 1990 under the new constitutional/electoral rules.
- The second dimension is the actual competitive election in 1990. December implementation and later electoral persistence do not create another episode.

### PS-SVN-06 — principal year 1992 (window 1991–1992)

- **(a), 1991:** the Basic Constitutional Charter and new Constitution established the sovereign national allocation/checking order, including constructive confidence/dissolution, emergency powers, judicial review, and audit institutions (S13).
- **(b), 1992:** the National Assembly, National Council, and presidential selection rules in S14 operated in the December 1992 elections; the National Council and directly elected presidency are distinct from the 1990 republican electoral contest.
- The principal year is the first operation of the new selection arrangements in 1992. The 1990 multiparty election is not reused. A same-year 1991 **(a)+(d)** pairing was considered, but the 1992 selection operation supplies the clearer independently dated second dimension and avoids relying only on the foundational Constitution's bundled provisions. This is a review-sensitive calibration choice.

### PS-SVN-07 — principal year 1995 (window 1993–1995)

- **(a), 1993–1995:** the 1993 Parliamentary Inquiry Act supplied coercive evidence/document powers and compulsory minority/National Council initiation, while the Ombudsman Act created external review; the Ombudsman actually began work on 1 January 1995 (S15–S16).
- **(c), 1994–1995:** the Political Parties Act transformed party resources and assets inherited from former socio-political organizations. Article 35 expressly began recurring party financing on 1 January 1995 and Article 34 governed the specified asset transfers (S16).
- The principal year is 1995, when the finance and Ombudsman arrangements became operative, not 1994 enactment. The 2000, 2002, 2005, 2007, 2013, and 2014 finance amendments are continuations and do not reset this dimension.

### PS-SVN-08 — principal year 2001 (window 2000–2001)

- **(b), 2000:** UZ80's 4% PR threshold and decisive voter influence operated in the 15 October 2000 National Assembly election (S18).
- **(a), 2001:** the replacement Court of Audit Act materially expanded checking to performance audit and reorganized independence, appointment, reporting and follow-up. The Court's own institutional account identifies performance audit as the 2001 expansion, and its 2002 report records the new ZRacS-1 programme and completed audit cycle (S19).
- The second dimension became effective in 2001. The later report is evidence of operation, not a substitute principal year. This episode is review-sensitive because it depends on treating the 2001 performance-audit expansion as a material checking change rather than routine continuation; the legal and operational evidence supports that treatment.

### PS-SVN-09 — principal year 2004 (window 2003–2004)

- **(a), 2003–2004:** UZ3a,47,68 and the Access to Public Information Act established the transfer/reporting/position and independent information-check framework, operating through accession on 1 May 2004 (S21–S22).
- **(b), 2002–2004:** the EP Elections Act supplied the legal mechanism, amended for accession, and Slovene voters directly selected their MEPs for the first time on 13 June 2004 (S20, S22).
- The second dimension is the first actual EP selection in 2004. Treatment of MEP selection as dimension (b) follows the HRV calibration and is expressly flagged for cross-country review; later changes in MEP numbers are not new dimensions.

## 7. Rejected structural windows and alternative pairings

- **1947–1952:** the 1947 Constitution and subsequent consolidation persist the 1945–1946 transformation; there is no independent second new dimension.
- **1967–1971:** repeated federal/republican authority, chamber and apportionment changes supply formal years, but not a new independent second dimension beyond the operating 1963–1964 self-management/checking order. Seat arithmetic alone is not inflated into an episode.
- **1975–1989:** isolated procedural, referendum, judicial, local and federal amendments do not form a valid pair. The 1985 standing orders are not a new national check; 1989 belongs to the competitive-party episode ending in 1990.
- **1991 alternative:** a same-year 1991 **(a)+(d)** reading is weaker than PS-SVN-06 because the new representative institutions have direct first-operation evidence in 1992. The 1990 competition is not recycled as the second dimension.
- **1993–1999:** inquiry, Ombudsman, referendum, electoral-name and judicial changes are isolated **(a)** or competition-rule events; party finance persists after 1995 and judgments are not new legal episodes. No 1997 property-rights pairing is made.
- **2000:** party-finance amendment continues the 1995 **(c)** relationship; it does not independently pair with UZ80.
- **2002–2007:** repeated checking, finance, gender-list, referendum, campaign, judicial and seat-rule amendments do not demonstrate another independent **(b)**, **(c)**, or **(d)** relationship. The 2004 EP episode is bounded; gender composition and an eighth MEP are not converted into fresh dimensions.
- **2008–2012:** Judicial Council, integrity, prosecutorial and audit changes repeat **(a)** checking. The 2012 compensation amendments do not qualify formally, and there is no valid new second dimension.
- **2013–2014:** constitutional referendum/audit changes and party-finance continuation do not establish a new pair; EP modifications are bounded by the 2004 episode.
- **2015–2019:** judicial-ethics and electoral-procedure changes do not supply a second new dimension. The 2016 water right is excluded and no episode is inferred from judgments or routine operation.

## 8. Annual-file construction and review-sensitive judgments

The SVN rows in `data_clean/regime_structural.csv` use the exact schema `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`, 75 ordered SVN rows for 1945–2019, sequential `RC-SVN-01` through `RC-SVN-36`, and `PS-SVN-01` through `PS-SVN-09`. Zero rows have blank corresponding IDs. The 1964 row has `regime_change=0`, a blank regime ID, and `PS-SVN-03`.

Review-sensitive decisions are the narrow 1995 candidate-name amendment; constitutional chamber apportionment in 1969; the 1992 choice over a same-year 1991 alternative; the 1995 operative party-finance/Ombudsman pairing; the 2001 performance-audit expansion; and the 2004 treatment of direct MEP selection. Each is stated explicitly above so it can be revised without hidden changes to other years. The annual rows are merged into the canonical file; all results remain calibration pending user review.

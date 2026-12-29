# Bulgaria Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. No economic outcome,
V-Dem, Polity, or CHISOLS evidence was used. Elections and alternation corroborate
operative implementation only where expressly stated.

## Result

- `RegimeChange = 1` in **30 country-years**: 1945–1949, 1953, 1961, 1965,
  1969, 1971, 1973, 1990, 1991, 1994–1996, 2001–2003, 2005–2011, 2014–2016,
  and 2018.
- `StructuralChange = 1` in **six principal years**: **1949, 1990, 1991, 2004,
  2009, and 2014**, carrying respectively PS-BGR-01 through PS-BGR-06.
- CCP has coverage in all 75 years and records **12 events**: two new constitutions
  (1947 and 1971), a third new constitution in 1991, and nine amendment years.
  Every event is accepted on actual legal content. Local, territorial, rights-only,
  and other non-qualifying components of mixed acts are identified separately.
- Eighteen additional formal years rest on national statutes in CCP non-event years.
  CCP non-events were never treated as proof that no national statute qualified.

## Source register

S1 and S2 were screened through the supplied 75-year chronology and all 12 content
rows. The register deliberately identifies the original raw CCP files, not those
temporary extracts. CCP supplies candidates and navigation only; the legal texts and
institutional records below decide content, dates, and operation.

- **S1 — Comparative Constitutions Project, Chronology v6, Bulgaria rows:** original
  raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  COW code 355 has 75 covered rows for 1945–2019.
- **S2 — Comparative Constitutions Project, Content v3, Bulgaria event rows:**
  original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  The 1961, 1965 and 1969 rows are imputed reproductions of the 1947 order and do
  not describe the amendments; the consolidated legal text is therefore decisive.
- **S3 — National Assembly, official constitutional record:** [brief institutional
  history](https://www.parliament.bg/en/15); [1879 Tarnovo
  Constitution](https://www.parliament.bg/bg/17); [1947 Constitution with the 1961,
  1965 and 1969 amendment notes](https://www.parliament.bg/bg/18); [1971
  Constitution and 1990 amendments](https://www.parliament.bg/bg/19); [1991
  Constitution as subsequently amended](https://www.parliament.bg/bg/const);
  [constitutional-act archive](https://www.parliament.bg/bg/36); [official 1971 State
  Gazette text](https://www.parliament.bg/pub/costitution/71/DV/39_1971_08_C1971_tom_4_2.pdf);
  [National Assembly chronology](https://www.parliament.bg/bg/16).
- **S4 — 1945 electoral ordinance:** [State Archives document containing the decree-law
  on election of ordinary National Assembly deputies](https://politburo.archives.bg/2013-04-24-11-12-48/dokumenti/1944-1949/764---24-----48--23--1945--);
  [official parliamentary record identifying the instrument as promulgated in State
  Gazette No. 136 of 15 June 1945](https://parliament.bg/pub/StenD/2013070503295627121945_8.pdf);
  [legal-historical review of the 1945–1946 franchise and list rules](https://bulgarianhistory.org/opozitsia-izbori-veliko-narodno-subranie/).
- **S5 — 1946–1949 republican, electoral and candidacy instruments:** [BetterJustice's
  National Assembly-sourced 1947 constitutional record, including the 26 July 1946
  referendum Act, State Gazette No. 174 of 2 August 1946](https://www.betterjustice.bg/bg/constitution/556);
  [official National Assembly debate on the referendum and convocation of the Grand
  National Assembly](https://parliament.bg/pub/StenD/2013071709584225071946_84.pdf);
  [Todor Galunov's review of the 1948 eligibility amendment and the 1949 electoral
  Act, with session-record citations](https://hermesbg.org/tr/nova-biblioteka/book-26/857-Izbori-i-reformi-prez-1947-1952-g..html);
  [NALIS catalogue record for the 1949 Act, State Gazette No. 175 of 1 August
  1949](http://unicat.nalis.bg/Record/LSU.000828006).
- **S6 — 1953–1973 electoral legislation:** [primary-text reproduction of the 10 July
  1973 Act on Election of Representative Organs and Recall of Deputies and
  Councillors, including its repeal of the 1953 National Assembly election Act and
  its later amendments](https://www.omda.bg/page.php?tittle=%D0%98%D0%97%D0%91%D0%98%D0%A0%D0%90%D0%A2%D0%95%D0%9B%D0%95%D0%9D_%D0%97%D0%90%D0%9A%D0%9E%D0%9D__%D0%94%D0%92_%D0%B1%D1%80_91_%D0%BE%D1%82_19111982%D0%B3.&IDMenu=984&IDArticle=5594);
  [2001 replacement Act and historical source note](https://www.lex.bg/laws/ldoc/2135182336);
  [electoral-system chronology](https://e-vestnik.bg/25772/izbiratelnite-sistemi-v-balgariya-ot-1879-g-dosega/).
- **S7 — 1990 pluralism and Grand National Assembly election:** [Election of the Grand
  National Assembly Act, State Gazette No. 28 of 6 April 1990](https://lex.bg/index.php/laws/ldoc/2132293633);
  [Political Parties Act and the complete State Gazette No. 29 of 10 April
  1990](https://magistrat.bg/registries/dv/dv-issue:29/1990);
  [constitutional-law account of the January and April 1990 reforms](https://chitanka.info/text/29884-konstitutsionno-pravo/21).
- **S8 — 1991 constitutional, adjudication and electoral instruments and operation:**
  [Ministry of Justice constitutional text](https://www.justice.government.bg/home/normdoc/521957377);
  [Constitutional Court Act, State Gazette No. 67 of 16 August 1991](https://www.constcourt.bg/en/legal-info-96);
  [Constitutional Court's official history](https://www.constcourt.bg/en/history),
  recording the judges' oath on 3 October, rules on 6 December and two decisions by
  the end of 1991; [President and Vice President Election Act](https://lex.bg/laws/ldoc/2132583425);
  [1991 parliamentary election Act and its legal lineage](https://www.lex.bg/laws/ldoc/2135182336).
- **S9 — Judicial governance and national audit, 1994–2010:** [Judicial System Act](https://www.lex.bg/laws/ldoc/2135560660),
  originally State Gazette No. 59 of 22 July 1994; [National Audit Office official
  institutional history](https://www.bulnao.government.bg/en/about-us/history/);
  [1995 National Audit Office Act, State Gazette No. 71 of 1995](https://magistrat.bg/registries/dv/dv-issue:71/1995);
  [2001 National Audit Office Act](https://www.lex.bg/bg/laws/ldoc/2135219205);
  [2010 replacement National Audit Office Act](https://www.lex.bg/bg/laws/ldoc/2135708285).
- **S10 — Referendum and direct-participation legislation:** [Direct Citizen
  Participation in State and Local Government Act](https://www.lex.bg/laws/ldoc/2135636485),
  expressly repealing the 1996 Referendum Act, State Gazette No. 100 of 1996;
  [official 2009 Act](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=21933);
  [2015 amendment reducing the national initiative threshold from 500,000 to
  400,000](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=96183).
- **S11 — Party registration and permanent party finance:** [2001 Political Parties
  Act, State Gazette No. 30 of 28 March 2001](https://www.astro.bas.bg/~petrov/sdp/zpp.html);
  [2005 replacement Political Parties Act, State Gazette No. 28 of 1 April
  2005](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=15118);
  [National Audit Office's 20 March 2002 implementation statement](https://www.bulnao.government.bg/bg/novini/pressyobshteniq/syobshtenie-na-smetnata-palata-327/),
  documenting its reporting organization and parties eligible for annual subsidies;
  [National Audit Office audit account of subsidies and their actual expenditure](https://www.mediapool.bg/bulgaria/darzhavni-predpriyatiya-sa-finansirali-mandatonositelite-na-tsarya/);
  [historical account of the first per-vote payments in 2002](https://ekipnews.com/%D0%B2%D0%BE%D0%B4%D0%B8%D0%BC-%D0%B2-%D0%B5%D0%B2%D1%80%D0%BE%D0%BF%D0%B0-%D0%BF%D0%BE-%D1%80%D0%B0%D0%B7%D0%BC%D0%B5%D1%80-%D0%BD%D0%B0-%D0%BF%D0%B0%D1%80%D1%82%D0%B8%D0%B9%D0%BD%D0%B0%D1%82/).
- **S12 — Constitutional amendments, 2003–2015:** [Venice Commission, Opinion on the
  2003 judicial amendments, CDL-AD(2003)016](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2003)016-e);
  [Constitutional Court Decision No. 1 of 2006, recording the 2003 amendment's 1
  January 2004 effective date](https://www.constcourt.bg/en/act-1956); [2005 EU-related
  amendment, State Gazette No. 18](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=14898);
  [2006 amendment, State Gazette No. 27](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=1614);
  [2007 amendment, State Gazette No. 12](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=3233);
  [2015 judicial amendment, State Gazette No. 100](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=99569).
- **S13 — Operative judicial implementation:** [Supreme Judicial Council decision of
  15 April 2004](https://vss.justice.bg/page/view/2458); [Supreme Judicial Council
  record of a renewed judicial appointment on 7 July 2004](http://www.vss.justice.bg/root/f/upload/18/Dopust.-AdmS-Kyrdjali.pdf);
  [Inspectorate to the Supreme Judicial Council, official authority and institutional
  record](https://www.inspectoratvss.bg/en); [National Assembly's election of the first
  Chief Inspector on 19 December 2007](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=4618);
  [European Commission's February 2008 implementation report](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:52008DC0063R(01)),
  recording the constituted Supreme Judicial Council and the expected operational
  start of the Inspectorate in the first quarter of 2008.
- **S14 — National integrity/checking bodies:** [2008 Conflict of Interest Prevention
  and Ascertainment Act, adopted on 16 October 2008](https://www.unodc.org/documents/treaties/UNCAC/WorkingGroups/workinggroup4/2012-August-27-29/Responses_NVs_2012/20120419_Bulgaria_English_7.pdf);
  [National Assembly record of the 2018 replacement anti-corruption statute](https://parliament.bg/bg/laws/ID/77820);
  [Council of Europe primary-text reproduction of the 2018 Act](https://rm.coe.int/bulgaria-anti-corruption-act-2018-/16808b2c86).
- **S15 — 2009 electoral reform and operation:** [2009 amendment establishing one vote
  for a single-member candidate and one for a party list](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=19363);
  [Central Election Commission methodology for the 31 single-member districts](https://pi2009.cik.bg/metodika.html);
  [CEC official results, including the majoritarian contest](https://pi2009.cik.bg/results/);
  [PACE observation record confirming 31 majoritarian and 209 proportional
  seats](http://assembly.coe.int/nw/xml/XRef/Xref-XML2HTML-en.asp?fileid=12875&lang=en).
- **S16 — 2011 Electoral Code:** [official text, State Gazette No. 9 of 28 January
  2011](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=43535);
  [Venice Commission/OSCE Joint Opinion, CDL-AD(2011)013](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2011)013-e).
- **S17 — 2014 Electoral Code and operation:** [official text, State Gazette No. 19 of
  5 March 2014](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=82965);
  [National Assembly election of CEC leaders on 20 March 2014](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=83703);
  [Venice Commission/OSCE Joint Opinion, CDL-AD(2014)001](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2014)001-e);
  [OSCE/ODIHR final report on the 5 October 2014 parliamentary election](https://www.cik.bg/upload/56746/Final+Report+OSCE+ODIHR+Early+Parliamentary+Elections+5+October+2014.pdf).
- **S18 — 2016 electoral amendments and subsequent operation:** [official 26 May 2016
  amendment](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=104043);
  [Venice Commission/OSCE Joint Opinion on the 2014–2016 amendments,
  CDL-AD(2017)016](http://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2017)016);
  [OSCE/ODIHR report on the 26 March 2017 parliamentary election](https://cdn.osce.org/sites/default/files/f/documents/f/c/305111.pdf).

## 1. Continuity and national-scope application

BGR is one continuous country throughout the panel. At the beginning of 1945 the
Tarnovo Constitution supplied the formal late-monarchy baseline, while the 1944
settlement, regency and decree-laws had already displaced important parts of its
operation. The 1946 referendum/republic and Grand National Assembly arrangements,
the 1947 socialist constitution, the 1971 socialist constitution, the 1990 transition
amendments and the 1991 Constitution are successive national legal events in that
same series. No new panel country is created for a constitutional replacement.
Pre-1945 institutional changes remain baseline rather than being redated to 1945.

A formal one requires a new general rule directly governing national access or
authority. The screen included national electoral, party and party-finance statutes,
constitutional adjudication, judicial governance, emergency powers, national audit,
the Ombudsman and other institutional checks, referendum access, and EU-related
parliamentary authority. Local government, territorial organization, general rights,
economic policy, ordinary procedure, technical electoral administration, individual
succession, government turnover and failed proposals do not qualify by themselves.
A mixed act qualifies through a national component, but excluded components are not
used as alternative reasons.

Formal dates follow promulgation or the formal entry-into-force convention of the
applicable order. Structural dates instead use operative implementation. Seat totals
and election winners never supply a structural dimension. Party finance requires a
continuing party organization, ordinary or recurring institutional activity, durable
rules and actual operation. Later persistence cannot create another episode.

## 2. Accepted formal-event ledger

For CCP years, S1+S2 supply the candidate and the official/primary source decides the
content. For non-CCP years, S1 records a non-event and the listed statute supplies the
new general rule. Multiple acts in a year collapse to one annual ID.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-BGR-01 | 1945 | Non-event | Decree-law for ordinary National Assembly elections replaced the general selection framework with proportional lists and regulated national suffrage and candidacy | S1, S4 |
| RC-BGR-02 | 1946 | Non-event | Referendum Act supplied a national vote on abolishing the monarchy, republican succession and convocation/election of a Grand National Assembly; the associated electoral rules lowered voting and candidacy ages and regulated competing party lists | S1, S4, S5 |
| RC-BGR-03 | 1947 | New, evntid 150 | Replacement republican order: National Assembly, its Presidium, government selection and responsibility, decree and emergency authority, national courts and prosecution, elections and recall | S1, S2, S3 |
| RC-BGR-04 | 1948 | Non-event | Electoral amendment removed the general bar on state administrative officials standing for the National Assembly, directly changing national candidacy and executive–legislative compatibility | S1, S5 |
| RC-BGR-05 | 1949 | Non-event | Replacement National Assembly election Act regulated eligibility, candidate-list nomination and registration, territorial selection, electoral commissions and recall | S1, S5 |
| RC-BGR-06 | 1953 | Non-event | Replacement National Assembly election Act supplied general national selection, candidacy, nomination, electoral-administration and mandate rules | S1, S6 |
| RC-BGR-07 | 1961 | Amendment, evntid 151 | Amended National Assembly representation and convocation/session rules (Articles 18–19); Article 47's territorial/local component is excluded | S1, S2, S3 |
| RC-BGR-08 | 1965 | Amendment, evntid 152 | Revised Article 18(2)'s rule for the National Assembly's elected composition/representation | S1, S2, S3 |
| RC-BGR-09 | 1969 | Amendment, evntid 3276 | Added emergency extension of the National Assembly's mandate and reconvocation of a dissolved Assembly (Article 30); Article 48's local-council change is excluded | S1, S2, S3 |
| RC-BGR-10 | 1971 | New, evntid 153 | Replacement socialist order: constitutionalized BCP leadership, National Assembly tenure and authority, the new State Council, government, courts, prosecution and emergency powers | S1, S2, S3 |
| RC-BGR-11 | 1973 | Non-event | Replacement Act on representative-organ elections and recall recast national single-member selection, candidacy, nomination, electoral commissions, voting and recall | S1, S6 |
| RC-BGR-12 | 1990 | Amendment plus statutes, evntid 154 | Removed the BCP's constitutional leading role; created the presidency and recast national authority; Political Parties Act established registration and competition; Grand National Assembly Act supplied mixed national selection and opposition access | S1, S2, S3, S7 |
| RC-BGR-13 | 1991 | New plus statutes, evntid 155 | New parliamentary constitution: national parties, elections, direct presidential selection and term limit, executive responsibility, emergency powers, judicial governance and Constitutional Court; implementing electoral, presidential and Constitutional Court Acts collapse into the year | S1, S2, S8 |
| RC-BGR-14 | 1994 | Non-event | Judicial System Act supplied general national judicial organization and Supreme Judicial Council appointment, promotion, transfer, tenure and dismissal machinery | S1, S9 |
| RC-BGR-15 | 1995 | Non-event | Restored the National Audit Office as a national parliamentary financial-control institution with its own composition, jurisdiction and reporting authority | S1, S9 |
| RC-BGR-16 | 1996 | Non-event | General Referendum Act regulated national initiative, calling, participation and validation of referendums | S1, S10 |
| RC-BGR-17 | 2001 | Non-event | Replacement parliamentary electoral Act; Political Parties Act recast registration, competition, annual permanent-party subsidies, premises, reporting and Audit Office enforcement; replacement National Audit Office Act supplies a further national audit framework | S1, S6, S9, S11 |
| RC-BGR-18 | 2002 | Non-event | Constitutional Court Act amendment barred refusal to supply evidence requested by the Court merely because it was classified, directly strengthening national constitutional adjudication | S1, S8 |
| RC-BGR-19 | 2003 | Amendment plus statute, evntid 156 | Judicial amendment recast tenure, removal and immunity; Ombudsman Act created the national elected Ombudsman, investigative authority and reporting/checking machinery | S1, S2, S12 |
| RC-BGR-20 | 2005 | Amendment plus statute, evntid 2070 | EU amendment authorized transfer of constitutional powers, prescribed a two-thirds ratification rule and required advance parliamentary information/accountability for EU acts; replacement Political Parties Act revised registration, permanent-party finance and audit | S1, S2, S11, S12 |
| RC-BGR-21 | 2006 | Amendment, evntid 3277 | Changed parliamentary criminal-immunity rules, annual judicial/prosecutorial reporting, Ombudsman selection and Constitutional Court standing, and removal of the highest judicial officers | S1, S2, S12 |
| RC-BGR-22 | 2007 | Amendment, evntid 3278 | Gave the National Assembly an autonomous budget and further reporting authority; recast Supreme Judicial Council functions and created the independent judicial Inspectorate and its parliamentary election/tenure rules | S1, S2, S12 |
| RC-BGR-23 | 2008 | Non-event | Conflict of Interest Act created a national commission with investigative and decision powers over covered national officeholders; promulgated in 2008 although general operation began in 2009 | S1, S14 |
| RC-BGR-24 | 2009 | Non-event | Parliamentary electoral amendment introduced 31 single-member majoritarian seats alongside 209 list seats; Direct Citizen Participation Act replaced the general national referendum framework | S1, S10, S15 |
| RC-BGR-25 | 2010 | Non-event | Replacement National Audit Office Act recast national audit jurisdiction, organization, tenure, reporting and accountability | S1, S9 |
| RC-BGR-26 | 2011 | Non-event | Replacement Electoral Code recast national selection, candidacy, electoral commissions and adjudication, restored an entirely proportional 240-member Assembly and supplied five-year CEC arrangements | S1, S16 |
| RC-BGR-27 | 2014 | Non-event | Replacement Electoral Code created a permanent CEC, divided appointment between the National Assembly and President, introduced single-preference voting and recast candidacy, electoral administration and adjudication | S1, S17 |
| RC-BGR-28 | 2015 | Amendment plus statutes, evntid 10006 | Split Supreme Judicial Council decision authority into judges' and prosecutors' colleges, changed parliamentary election to a two-thirds rule and expanded integrity/checking powers and Constitutional Court standing; referendum-access changes collapse into the year | S1, S2, S10, S12 |
| RC-BGR-29 | 2016 | Non-event | Electoral amendments changed national voting access and administration, including an against-all option, compulsory-voting provisions, polling abroad and adjudication; the Political Parties Act amendment barred free use of public administrative resources | S1, S11, S18 |
| RC-BGR-30 | 2018 | Non-event | Replacement anti-corruption statute created an independent permanent national commission covering high public officials, with parliamentary appointment, reporting, investigation and asset-review authority | S1, S14 |

All other years have `regime_change = 0`. Court judgments operating existing authority
are not separate formal events. Annual appropriations and changes only in the amount
of a party subsidy are not new general mechanisms.

## 3. Complete CCP-event disposition

| CCP event | Disposition and legal reason |
|---|---|
| 1947 new, evntid 150 | **Accepted — RC-BGR-03:** replacement of the national constitutional order |
| 1961 amendment, evntid 151 | **Accepted — RC-BGR-07:** Articles 18–19 directly concern national representation and Assembly sessions; local Article 47 is unnecessary |
| 1965 amendment, evntid 152 | **Accepted — RC-BGR-08:** Article 18(2) changes the national legislature's elected composition rule; it is not treated as structural seat arithmetic |
| 1969 amendment, evntid 3276 | **Accepted — RC-BGR-09:** Article 30 changes national legislative tenure and emergency/reconvocation authority; local Article 48 is excluded |
| 1971 new, evntid 153 | **Accepted — RC-BGR-10:** replacement socialist national order, including the State Council and constitutional party leadership |
| 1990 amendment, evntid 154 | **Accepted — RC-BGR-12:** removal of party monopoly, new presidency and related national rules; separate party and electoral statutes collapse into the year |
| 1991 new, evntid 155 | **Accepted — RC-BGR-13:** replacement parliamentary constitutional order and implementing national statutes |
| 2003 amendment, evntid 156 | **Accepted — RC-BGR-19:** judicial tenure/removal/immunity; the separate Ombudsman Act also qualifies |
| 2005 amendment, evntid 2070 | **Accepted — RC-BGR-20:** EU transfer-of-powers and parliamentary information/accountability rules; land, extradition and local-voting provisions are not the basis |
| 2006 amendment, evntid 3277 | **Accepted — RC-BGR-21:** national immunity, judicial reporting/removal, Ombudsman and Constitutional Court rules |
| 2007 amendment, evntid 3278 | **Accepted — RC-BGR-22:** parliamentary autonomy/checking and judicial Inspectorate; armed-forces and local-tax components are not the basis |
| 2015 amendment, evntid 10006 | **Accepted — RC-BGR-28:** national judicial governance, integrity review and Constitutional Court standing |

This accounts for all 12 CCP events. CCP's sparse or imputed content is not used to
override the actual amending text.

## 4. Additional non-CCP candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1944 regency and early Fatherland Front institutional changes | Pre-period baseline. Their continuation in 1945 is not redated into a new 1945 constitution |
| 1945–1949 government formation, individual succession and party mergers | Individual or organizational events, not new general state rules; the accepted years rest on legal instruments |
| 1958–1959 electoral amendments and territorial reorganization | Territorial, constituency and implementation adjustments; no additional substantive national access/authority rule was established from the consolidated record |
| 1976, 1978, 1981, 1982 and 1986 electoral amendments | Screened against the consolidated 1973/2001 texts. They concern administration, dates, implementation or already-existing candidate rules; no further new general national rule was verified |
| 1989 removal of Todor Zhivkov and subsequent successions | Individual succession/government control under existing rules, not a formal event |
| Local self-government and administrative-territorial statutes, including 1991 and 1995 | Subnational authority alone; not a national structural or formal event |
| 1996 and later individual referendums | Applications of general referendum legislation, not a new rule each time |
| 1998–2000 party, audit and electoral amount/reporting amendments | No additional qualifying mechanism was required for the ledger; rate, administrative and reporting adjustments do not automatically create a new event |
| 2004 Ombudsman dating | The Ombudsman Act is a **2003**, not 2004, formal act. The first Ombudsman's 2005 election is operative evidence, not another formal event |
| 2005 land, extradition and EU-citizen local-voting provisions | Property/rights and local-scope components; RC-BGR-20 rests on the national transfer and parliamentary-checking rules |
| 2006 Constitutional Court judgments | Operation/review of existing authority, not a separate new general rule; the constitutional amendment remains the formal act |
| 2007 EU accession and armed-forces provisions | Accession itself does not supply a new domestic national political rule; armed-forces provisions effective in 2008 do not add a qualifying checking rule |
| Party-subsidy amount revisions, including 2010–2011 and 2018–2019 | Rate or amount changes are not new permanent-organizational integration and are not formal events |
| 2012 Constitutional Court retirement/pension amendments | Personnel/social provisions, not a new national adjudication or checking authority |
| 2015–2017 referendum initiatives and failed electoral proposals | Proposals and unsuccessful referendum outcomes do not change the formal rules |
| 2017 Constitutional Court invalidation of the non-voting sanction | Court operation of existing review authority; no separate formal event. Other 2016 provisions suffice for RC-BGR-29 |
| 2019 electoral and machine-voting amendments | Technical voting/counting and implementation changes without a demonstrated new general national selection/access or checking rule |
| Elections, alternation, court decisions and parliamentary resistance throughout | Operation under existing rules; used only as operative corroboration where expressly identified |

## 5. Accepted StructuralChange episodes

Every episode below joins **different** dimensions, has a primary legal or
institutional anchor and operative evidence for each, and satisfies
`effective_end_year - effective_start_year <= 2`. Direction concerns the observed
change, not democratic completion.

### PS-BGR-01 — process [1947,1949], effective pair 1947 (a) + 1949 (b), principal year 1949

**Confidence: medium-high. Direction: concentration and less independent
representation.**

- **(a) Concentration/reorganization of national authority — anchor:** the 1947
  Constitution made the National Assembly the supreme and sole legislative organ,
  created its Presidium with decree and emergency functions, and subordinated the
  government, courts and prosecution within the new national order (S3, especially
  Articles 15–17, 33–40 and 61–64).
- **Effective date and operative evidence:** **6 December 1947**. The Grand National
  Assembly and the newly selected Presidium and government actually assumed the
  constitutional functions; the official parliamentary chronology records the new
  institutional sequence (S3).
- **(b) Opposition exclusion/representatives' dependence — anchor:** the 1947
  Constitution introduced recall and the 1949 electoral Act confined list formation
  to the Fatherland Front, parties and enumerated mass organizations through their
  leaderships, rather than preserving open independent nomination (S3, Article 4;
  S5).
- **Effective date and operative evidence:** **18 December 1949**, when the National
  Assembly was selected under the new Act. The parliamentary record reviewed in S5
  establishes that only Fatherland Front lists were registered, that independent
  nomination was rejected, and that the recall machinery had already been used
  against deputies after party/Fatherland Front exclusion. The finding rests on
  exclusion and organizational dependence, not the resulting seat totals.

The two operative changes are two years apart. A 1948 endpoint based solely on early
recalls was considered but not used because the fully operative national candidate
selection rule was demonstrated in 1949.

### PS-BGR-02 — process/effective pair [1990,1990], principal year 1990

**Confidence: high. Direction: end of party monopoly and competitive, more independent
representation.**

- **(c) End of ruling-party monopoly/fusion — anchors:** the January 1990 amendment
  repealed Article 1(2)–(3)'s BCP leadership; the April Political Parties Act created
  voluntary, court-registered parties and prohibited party workplace organizations in
  state administration and interference in its management (S3, S7).
- **Effective date and operative evidence:** repeal was effective on promulgation in
  **January 1990**, and registration and multiparty organization operated during the
  1990 electoral cycle. Opposition organizations actually registered and competed;
  this is not inferred from a later government alternation (S7).
- **(b) Opposition admission and representative selection — anchor:** the 1990 Grand
  National Assembly Act allowed competing party and initiative lists and combined 200
  proportional seats with 200 two-round majoritarian seats, replacing Fatherland
  Front single-list selection (S7).
- **Effective date and operative evidence:** the elections of **10 and 17 June 1990**
  operated under those rules with the opposition admitted to national competition.
  The result is used only to show implementation of the rule (S7).

The additional April creation of the presidency and its actual occupation in August
1990 support dimension (a), but are not needed for the threshold and do not create a
second episode. Both required dimensions were new and operative in 1990.

### PS-BGR-03 — process/effective pair [1991,1991], principal year 1991

**Confidence: high. Direction: new constitutional checking and direct electoral control
with a binding executive term limit.**

- **(a) Independent constitutional adjudication — anchors:** the 1991 Constitution's
  Chapter Eight created a Constitutional Court independent of the legislative,
  executive and ordinary judicial branches, with binding review and interbranch
  jurisdiction; the Constitutional Court Act supplied selection, tenure and powers
  (S8).
- **Effective date and operative evidence:** judges took office on **3 October 1991**,
  the Court adopted operating rules on **6 December**, and issued two decisions before
  the end of **1991** (S8, official Court history). This was actual operation, not a
  constitutional text awaiting an institution.
- **(d) Control over executive continuity — anchor:** Articles 92–93 introduced direct
  national presidential election and a five-year term with a two-consecutive-term
  limit, replacing indirect selection without that electoral/term-limit arrangement
  (S8).
- **Effective date and operative evidence:** the direct constitutional rule and
  self-executing term limit became effective with the Constitution on **13 July
  1991**. The presidential Election Act supplied the operating procedure, and the
  January 1992 direct election corroborates implementation without moving the legal
  capacity's effective date (S8).

The two dimensions are independently demonstrated: constitutional review is not a
relabelled presidential term limit. The first direct election in 1992 is not used as
an alternative principal year because the term limit was self-executing in 1991.

### PS-BGR-04 — process [2001,2004], effective pair 2002 (c) + 2004 (a), principal year 2004

**Confidence: medium-high. Direction: mixed — durable multiparty public integration
alongside changed judicial independence/accountability.**

- **(c) Durable public financing of permanent parties — anchor:** the 2001 Political
  Parties Act's Articles 13–18 established annual budget subsidies for continuing
  parliamentary parties and nonparliamentary parties obtaining at least one percent,
  allocated by votes and paid in four installments; Articles 19 and 25–28 added
  continuing premises, reporting and National Audit Office control (S11).
- **Effective date and operative evidence:** the first payment/reporting cycle operated
  in **2002**. The Audit Office established the implementation machinery and received
  reports from eligible permanent organizations; its audit record documents subsidies
  being used for party assets and activities. The first per-vote payments in 2002 are
  independently corroborated by S11. These were ordinary continuing organizations,
  not candidate reimbursement or a one-off campaign grant.
- **(a) Judicial-governance/checking change — anchor:** the 2003 constitutional
  amendment changed acquisition and loss of tenure, grounds and voting for removal,
  and immunity of judges, prosecutors and investigators, altering Supreme Judicial
  Council authority and national accountability (S12, especially Venice Commission
  paragraphs 4–25).
- **Effective date and operative evidence:** the amendment became effective on **1
  January 2004**, as expressly recorded by the Constitutional Court. Supreme Judicial
  Council decisions and judicial appointments under the new framework in April and
  July 2004 document operation (S12, S13).

The effective pair satisfies `2004 - 2002 = 2`. The formal 2003 year is not used as
the structural endpoint. The 2005 replacement Party Act continued and adjusted the
same permanent-finance relationship and is not used to manufacture a rolling episode.

### PS-BGR-05 — process [2007,2009], effective pair 2008 (a) + 2009 (b), principal year 2009

**Confidence: high. Direction: mixed — a new judicial inspectorate/check and a partial
return to direct single-member territorial representation.**

- **(a) New judicial checking capacity — anchors:** the 2007 constitutional amendment
  created the Inspectorate attached to the Supreme Judicial Council, with independent
  inspectors elected by a two-thirds National Assembly majority, fixed tenure,
  investigative powers and public reporting; the 2007 Judicial System Act supplied
  implementation (S12, S13).
- **Effective date and operative evidence:** the Chief Inspector and eight inspectors
  were elected on 19 December 2007, and the institution became operational in the
  **first quarter of 2008**. The European Commission's February 2008 report records
  that implementation sequence and the constituted Supreme Judicial Council's actual
  decisions (S13). Promulgation alone in 2007 is not used as the effective year.
- **(b) Direct territorial representation — anchor:** the 2009 parliamentary election
  amendment gave each voter one vote for a candidate in a single-member district and
  one for a party list, assigning 31 National Assembly seats through territorial
  first-past-the-post selection and 209 through PR (S15).
- **Effective date and operative evidence:** the **5 July 2009** election actually used
  31 single-member districts; CEC methodology and official results and the PACE record
  document operation (S15). This is a change in representative selection, not an
  inference from party seat shares.

The pair satisfies `2009 - 2008 = 1`. A 2007 structural endpoint would incorrectly
use the unimplemented Inspectorate text.

### PS-BGR-06 — process/effective pair [2014,2014], principal year 2014

**Confidence: medium-high. Direction: more continuous electoral administration and
voter choice, with continuing party influence expressly retained as a limitation.**

- **(a) Durable electoral administration/checking — anchor:** the 2014 Electoral Code
  made the CEC the permanent electoral body, introduced five-year continuity and a
  support administration, and divided selection: the National Assembly elected the
  chair, deputy chairs and secretary while the President appointed other members on
  party nominations. This transferred the leadership-selection component away from
  purely presidential appointment and strengthened continuing non-executive capacity
  (S17).
- **Effective date and operative evidence:** the National Assembly actually elected
  the CEC leadership on **20 March 2014**, the reconstituted body administered the
  2014 electoral cycle, and OSCE/ODIHR documents its permanent status, appointment,
  public sessions and implementation of the Code (S17). Continued party nominations
  and remaining presidential appointments limit the direction; they do not erase the
  demonstrated partial transfer.
- **(b) Candidate choice/party dependence — anchor:** the Code newly allowed a voter
  to mark one candidate preference on a national parliamentary list; a candidate
  receiving at least seven percent of the list's votes could obtain a preference seat
  instead of depending solely on the party's initial ordering (S17).
- **Effective date and operative evidence:** the rule first operated in the national
  parliamentary election of **5 October 2014**. OSCE/ODIHR records the new single
  preference and its administration and counting. The finding concerns the legal
  ability to alter list order, not electoral winners or seat arithmetic (S17).

Both changes became effective in 2014. The seven-percent threshold and continued
party influence are part of the direction and medium-high confidence. Later operation
of the same preference rule in 2017 is persistence, not another episode.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1946 | PR/franchise expansion, party-list restrictions and the republican referendum | Franchise expansion alone does not establish (b); the pre-existing party–state relationship was not a new 1945 dimension (c), and no completed two-dimension pair precedes PS-BGR-01 |
| 1947 only | New concentrated constitutional order and party–state consolidation | A constitution and political dominance are not automatically separate operative changes. PS-BGR-01 waits for the independently demonstrated 1949 representative-selection change |
| 1948 recall alternative | New recall rule and actual deputy recalls | Considered as process evidence for (b); the clearer completed pair uses the operative 1949 national candidate-selection framework |
| 1953–1973 | Replacement electoral statutes and recurring Fatherland Front elections | Continued exclusion and administration are persistence, not new transformations; no new different-dimension pair was established |
| 1961–1969 | Assembly representation/session changes and emergency tenure | Formal composition arithmetic and changes within (a); no new (b), (c), or (d) and no operative emergency transformation was demonstrated |
| 1971 | State Council and constitutional BCP leadership | State Council supplies (a). Constitutionalizing an already operative BCP monopoly does not establish a new effective (c); representation continued under the established Front system |
| 1973–1989 | Single-member selection, nomination/recall and repeated socialist elections | One representative framework persisted; no new second dimension or new transformation was shown |
| 1989 | Zhivkov's removal and elite/government changes | Individual succession and political change, not institutional dimensions |
| 1990–1991 alternative consolidation | Party pluralism, mixed election, presidency, direct presidential selection and Constitutional Court | The two accepted episodes use new changes effective in each year. Combining them is unnecessary; a later 1992 endpoint based only on the first presidential election would confuse corroboration with the self-executing term limit |
| 1994–1996 | Judicial System Act, restored National Audit Office and general referendum Act | Judicial governance and audit are both checking under (a); referendum access is not automatically (b) or (d). No different-dimension pair |
| 2001–2002 early audit endpoint | 2001 National Audit Office Act plus new party subsidies | Rejected as the principal interpretation because the 1995 independent audit institution already existed and incremental modernization did not demonstrate the same material transfer as the later judicial change. PS-BGR-04 uses effective 2002 finance and the substantive 2004 judicial reform |
| 2003 formal-year alternative | Party finance plus promulgated judicial amendment | The judicial amendment became effective in 2004; formal promulgation cannot move the episode backward |
| 2005 | EU parliamentary information/accountability and replacement Party Act | EU reporting supplies at most (a). The replacement finance statute continued the existing durable integration and did not create a new (c) episode |
| 2006 | Ombudsman, parliamentary reports, judicial removal and CC standing | Repeated national checking under (a); no distinct new representation, party–state or ruler-control change |
| 2007 formal-year alternative | Inspectorate created by constitutional amendment | The Inspectorate was not yet operative. PS-BGR-05 uses its 2008 operation and the 2009 election |
| 2008–2010 | Conflict-of-interest commission, party-finance adjustments and audit modernization | Integrity/audit changes remain within (a); amount changes are not (c), and no new (b) or (d) was shown |
| 2010–2013 | 2010 National Audit Office Act, 2011 Code and 2013 return to fully PR selection | Audit modernization was incremental within an existing institution; the 2011 CEC retained presidential appointment. No demonstrated new (a) comparable to a transfer out of executive control, so the 2013 representation change remains alone |
| 2011 | Five-year CEC and restoration of fully proportional selection | Continued presidential appointment means formal autonomy alone did not transfer durable administration out of executive control; the representation change could at most supply (b) |
| 2014–2016 | Preference voting, permanent CEC and split Supreme Judicial Council | PS-BGR-06 is complete in 2014. The 2015–2016 judicial split supplies another (a) change, but the preference rule's later operation is persistence and supplies no new (b) |
| 2015–2017 | Judicial colleges, integrity review, CC standing and electoral proposals | New judicial changes remain within (a); unsuccessful referendum proposals and routine court/election operation supply no second dimension |
| 2018–2019 | Replacement anti-corruption commission and machine-voting/subsidy changes | National integrity checking is (a); technical voting and subsidy-rate changes do not establish (b) or (c) |
| Elections and alternation throughout | 1949, 1990, 1991–1992, 2009 and 2014 elections; later government turnover | Elections corroborate implementation of legal rules only. Winners, seat shares and alternation neither supply dimensions nor move principal dates |

All remaining windows have at most one supported new effective dimension, only formal
or unimplemented text, repeated same-dimension changes, or persistence of an earlier
transformation.

## 7. Annual-file construction and interpretation

The BGR rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows,
1945–2019 inclusive, with schema
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.

- `regime_change = 1` for RC-BGR-01 through RC-BGR-30, otherwise 0;
- `structural_change = 1` only in 1949, 1990, 1991, 2004, 2009 and 2014;
- `regime_event_id` carries the sequential annual ID only in formal positive years;
- `structural_episode_id` appears only in the principal threshold year;
- corresponding IDs are empty on zero rows.

The distinction is visible in the delayed structural dates: the 2003 judicial
amendment is a formal event but PS-BGR-04 starts with the amendment's operative 2004
implementation; the 2007 Inspectorate amendment is formal, while PS-BGR-05 uses the
Inspectorate's 2008 operation and the 2009 representative reform. The series records
specified formal and effective changes, not democratic-quality scores or institutional
completion.

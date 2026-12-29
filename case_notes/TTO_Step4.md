# Trinidad and Tobago (TTO): Step 4 RegimeChange and StructuralChange

## 1. Calibration status and continuity

**Status:** calibration pending user review. The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel.

TTO is one continuous country for all 75 years, 1945–2019. The series runs through the pre-independence constitutional orders, independence on 31 August 1962, the republican Constitution effective 1 August 1976, and later reforms through 2019. Independence and constitutional replacement are events in this series; they do not create new panel countries.

At the start of 1945 the baseline was the colonial order of Letters Patent, Orders in Council, authoritative conventions, limited-fringe elections, and a governor-centred executive. The 1945 universal-suffrage reform, the 1950 and 1951 executive/legislative reforms, the 1956 ministerial reforms, the 1959 Cabinet and judicial/service reforms, the 1960 electoral order, and the 1961 internal-self-government Constitution changed that order within the window. The 1962 Order revoked the 1961 Order, and the 1976 Act repealed the 1962 Constitution; both transitions preserved legal and institutional continuity through detailed transitional provisions.

CCP coverage is 1962–2019. The 17 years 1945–1961 are outside coverage (`ccp_coverage=False`), not CCP non-events. I screened those years directly against colonial Orders in Council and official institutional histories. CCP's 22 event rows are candidates only. Enacted legal text and formal commencement instruments decide all coding.

## 2. Results

- **RegimeChange:** 19 country-years and 19 sequential annual IDs, `RC-TTO-01` through `RC-TTO-19`.
- **StructuralChange:** 1 episode, `PS-TTO-01`, principal year **1995**.
- Positive formal years: **1945, 1950, 1951, 1956, 1959, 1960, 1961, 1962, 1967, 1968, 1970, 1976, 1978, 1981, 1982, 1988, 1995, 2000, 2007**.
- Positive structural year: **1995**.
- CCP dispositions: **22/22** rows covered: 11 accepted event years, 9 excluded event years, and 2 date-corrected event years (1999 to 2000; 2006 to 2007). The date-corrected years are zero in the annual file, while the destination years include the qualifying acts.
- Non-CCP accepted acts also enter 1945, 1950, 1951, 1956, 1959, 1960, 1961, 1967, 1995, 2000, and 2007.

Formal and effective dates are kept separate. In particular, the 1993 Police Complaints Authority Act commenced in 1995; the 1999 parliamentary-oversight amendment commenced when Standing Orders were adopted in 2000; and the 2006 police-governance package commenced on 1 January 2007.

## 3. Named source register

### Candidate data (original raw paths)

- **CCP-CHRON:** Comparative Constitutions Project, chronology, `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`. Used through the supplied 75-year extract, with explicit coverage flags.
- **CCP-CONTENT:** Comparative Constitutions Project, content, `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`. Used through the supplied 22-row event extract. Imputed rows are not treated as legal evidence.

### Constitutions and pre-independence instruments

- **OFF-1962:** Ministry of Legal Affairs, [Trinidad and Tobago (Constitution) Order in Council 1962, SI 1962/1875](https://laws.gov.tt/pdf/A7.pdf). Independence, Parliament, executive, judiciary, Elections Commission, service commissions, amendment history, and transition.
- **OFF-1976:** Ministry of Legal Affairs, [Constitution of the Republic of Trinidad and Tobago Act and consolidated Constitution](https://laws.gov.tt/pdf/Constitution.pdf). Act 4 of 1976, amendment list and commencement notes, President, Parliament, emergency rules, Elections and Boundaries Commission, DPP, Ombudsman, Integrity Commission, service commissions, Public Service Appeal Board, and 1999 Standing Orders note.
- **HIST-1945:** Elections and Boundaries Commission, [Our History](https://ebctt.com/about-us/our-history/); Parliament, [Commemorating 70 Years of Universal Adult Suffrage](https://www.ttparliament.org/commemorating-70-years-of-universal-adult-suffrage/). The 1945 Order in Council granted universal adult suffrage at age 21; first Legislative Council election under it was 1 July 1946.
- **UK-1950:** UK legislation, [Trinidad and Tobago (Constitution) Order in Council 1950, SI 1950/510](https://www.legislation.gov.uk/uksi/1950/510/pdfs/uksi_19500510_en.pdf).
- **UK-1951:** UK legislation, [Trinidad and Tobago (Constitution) (Amendment) Order in Council 1951, SI 1951/1944](https://www.legislation.gov.uk/uksi/1951/1944/pdfs/uksi_19511944_en.pdf).
- **UK-1956:** UK legislation, [Trinidad and Tobago (Constitution) (Amendment) Order in Council 1956, SI 1956/835](https://www.legislation.gov.uk/uksi/1956/835/pdfs/uksi_19560835_en.pdf).
- **UK-1958:** UK legislation, [Trinidad and Tobago (Constitution) Order in Council 1958, SI 1958/428](https://www.legislation.gov.uk/uksi/1958/428/pdfs/uksi_19580428_en.pdf).
- **UK-1959:** UK legislation, [Trinidad and Tobago (Constitution) (Amendment) Order in Council 1959, SI 1959/1044](https://www.legislation.gov.uk/uksi/1959/1044/pdfs/uksi_19591044_en.pdf).
- **UK-1960:** UK legislation, [Trinidad and Tobago (Electoral Provisions) Order in Council 1960, SI 1960/1961](https://www.legislation.gov.uk/uksi/1960/1961/pdfs/uksi_19601961_en.pdf); [searchable primary-text reproduction](https://vlex.co.uk/vid/trinidad-and-tobago-electoral-861267707).
- **UK-1961:** Constitutional Reform Secretariat, [Trinidad and Tobago (Constitution) Order in Council 1961, SI 1961/1192](https://constitutionalreform2024.gov.tt/wp-content/uploads/2024/03/1961-Constitution.pdf); [UK legislation record](https://www.legislation.gov.uk/uksi/1961/1192/made); [searchable primary-text reproduction](https://vlex.co.uk/vid/trinidad-and-tobago-constitution-861215354).
- **HIST-PARLIAMENT:** Parliament, [Evolution of a Nation: Trinidad and Tobago at 50](https://www.ttparliament.org/wp-content/uploads/2021/10/Evolution-of-a-Nation-Trinidad-and-Tobago-at-50.pdf), institutional history of reforms in 1945, 1950, 1955/1956, 1959, and 1961.
- **ACTS-INDEX:** Digital Legislative Library, [alphabetical constitutional acts index](https://laws.gov.tt/ttdll-web/revision/bytitle?format=&max=30&offset=330&q=c). The post-2007 sequence runs to Act 6 of 2025, corroborating no constitutional amendment in 2008–2019.

### Enacted acts and institutional evidence

- **RPA-1967:** Ministry of Legal Affairs, [Representation of the People Act, Chap. 2:01, Act 41 of 1967](https://laws.gov.tt/ttdll-web2/revision/download/93282?type=act), including Commission supervision, franchise, registration, candidates, election expenses, and election petitions.
- **A-1964:** Digital Legislative Library, [Trinidad and Tobago Constitution (Amendment) Act 1964, Act 13 of 1964](https://laws.gov.tt/ttdll-web/revision/download/63559?type=amendment).
- **A-1965:** Digital Legislative Library, [Trinidad and Tobago Constitution (Amendment) Act 1965, Act 22 of 1965](https://laws.gov.tt/ttdll-web/revision/download/63543?type=amendment).
- **A-1968:** Digital Legislative Library, [Trinidad and Tobago Constitution (Amendment) Act 1968, Act 25 of 1968](https://laws.gov.tt/ttdll-web2/revision/download/8710?type=amendment), especially new sections 99A–99C creating the Teaching Service Commission and transferring teacher appointment/discipline authority.
- **A-1970:** Digital Legislative Library, [Trinidad and Tobago Constitution (Amendment) Act 1970, Act 15 of 1970](https://laws.gov.tt/ttdll-web/revision/download/63827?type=amendment).
- **A-1978-15:** Digital Legislative Library, [Constitution (Amendment) Act 1978, Act 15 of 1978](https://laws.gov.tt/ttdll-web/revision/download/9295?type=amendment), party-resignation/expulsion seat-vacancy rules.
- **A-1978-16:** Digital Legislative Library, [Constitution (Amendment) (No. 2) Act 1978, Act 16 of 1978](https://laws.gov.tt/ttdll-web/revision/download/9297?type=amendment), 90-day by-election rule.
- **MCLEOD:** Judicial Committee of the Privy Council, [Attorney General of Trinidad and Tobago v McLeod [1984] UKPC 2](https://vlex.co.uk/vid/g-of-trinidad-and-807551193), holding Act 15 of 1978 invalid for lack of the constitutionally required House majority.
- **A-1979:** Digital Legislative Library, [Constitution (Amendment) Act 1979, Act 30 of 1979](https://laws.gov.tt/ttdll-web2/revision/download/47736?type=amendment), Salaries Review Commission report routing.
- **A-1981:** Oxford Constitutional Law, [Constitution (Amendment) Act 1981, Act 8 of 1981](https://oxcon.ouplaw.com/display/10.1093/law:ocw/law-ocw-cd567.regGroup.1/law-ocw-cd567?prd=OCW&print&result=1049&rskey=QdlwdL), section 130; read with OFF-1976 sections 130–132 on the Appeal Board's composition.
- **A-1982:** Oxford Constitutional Law, [Constitution (Amendment) Act 1982, Act 13 of 1982](https://oxcon.ouplaw.com/display/10.1093/law:ocw/law-ocw-cd556.regGroup.1/law-ocw-cd556?p=emailAMvvCjEROkhw.&d=/10.1093/law:ocw/law-ocw-cd556.regGroup.1/law-ocw-cd556&print), sections 132(3)–(3C); read with OFF-1976 on evidence and final decisions by the Appeal Board.
- **A-1983:** Digital Legislative Library, [Constitution (Amendment) Act 1983, Act 17 of 1983](https://laws.gov.tt/ttdll-web/revision/download/47748?type=amendment).
- **A-1987:** Digital Legislative Library, [Constitution (Amendment) Act 1987, Act 21 of 1987](https://laws.gov.tt/ttdll-web/revision/download/47752?type=amendment).
- **A-1988-2:** Digital Legislative Library, [Constitution (Amendment) Act 1988, Act 2 of 1988](https://laws.gov.tt/ttdll-web/revision/download/47756?type=amendment); [ILO NATLEX summary](https://natlex.ilo.org/dyn/natlex2/r/natlex/fe/details?p3_isn=47037), temporary judicial appointments on Judicial and Legal Service Commission advice for fixed periods.
- **A-1988-8:** Digital Legislative Library, [Constitution (Amendment) (No. 2) Act 1988, Act 8 of 1988](https://laws.gov.tt/ttdll-web/revision/download/47760?type=amendment).
- **A-1994:** Digital Legislative Library, [Constitution (Amendment) Act 1994, Act 30 of 1994](https://laws.gov.tt/ttdll-web/revision/download/73491?type=amendment).
- **A-1995-10:** Digital Legislative Library, [Constitution (Amendment) (No. 2) Act 1995, Act 10 of 1995](https://laws.gov.tt/ttdll-web/revision/download/73489?type=amendment).
- **A-1995-17:** Digital Legislative Library, [Constitution (Amendment) (No. 2) Act 1995, Act 17 of 1995](https://laws.gov.tt/ttdll-web/revision/download/47772?type=amendment), Speaker-removal sections 50(9)–(19).
- **A-1996:** Digital Legislative Library, [Constitution (Amendment) Act 1996, Act 39 of 1996](https://laws.gov.tt/ttdll-web/revision/download/47776?type=amendment), Tobago House of Assembly; [commencement Proclamation LN 195/1996](https://www.ttparliament.org/wp-content/uploads/2023/03/ln1996-195.pdf), 6 December 1996.
- **A-1999:** Digital Legislative Library, [Constitution (Amendment) Act 1999, Act 29 of 1999](https://laws.gov.tt/ttdll-web/revision/download/47784?type=amendment), sections 66A–66D; commencement governed by section 4 and OFF-1976's note recording House Standing Orders of 27 October 2000 and Senate Standing Orders of 31 October 2000.
- **A-1993:** Digital Legislative Library, [Police Complaints Authority Act 1993, Act 17 of 1993](https://laws.gov.tt/ttdll-web/revision/download/62775?type=amendment), establishment, independence, complaints monitoring, information powers, hearings and review.
- **PCOM-1995:** Digital Legislative Library, [Police Complaints Authority Act commencement Proclamation, LN 153/1995](https://laws.gov.tt/ttdll-web/revision/download/99154?type=amendment), 16 October 1995.
- **H-1995-APPOINT:** Senate, [9 May 1995 Hansard](https://www.ttparliament.org/wp-content/uploads/2022/01/hs19950509.pdf), records appointments under the 1993 Act.
- **H-1995-SPEAKER:** House of Representatives, [7 August 1995 Hansard](https://www.ttparliament.org/wp-content/uploads/2022/01/hh19950807.pdf), records service on the Speaker of a removal resolution under section 50 at 12:38 p.m. that day.
- **H-1998-PCA:** Senate, [2 June 1998 Hansard](https://www.ttparliament.org/wp-content/uploads/2022/01/hs19980602.pdf), laying the Authority's first annual report for 1 May 1996–30 April 1997.
- **A-2000-43:** Parliament, [Constitution (Amendment) Act 2000, Act 43 of 2000](https://www.ttparliament.org/wp-content/uploads/2022/01/a2000-43.pdf).
- **A-2000-60:** Digital Legislative Library, [Judicial Review Act 2000, Act 60 of 2000](https://laws.gov.tt/ttdll-web/revision/download/46620?type=act), especially public-interest standing and public-authority review.
- **A-2000-81:** Parliament, [Constitution (Amendment) (No. 2) Act 2000, Act 81 of 2000](https://www.ttparliament.org/wp-content/uploads/2022/01/a2000-81.pdf), Integrity Commission coverage and monitoring.
- **A-2000-82:** Parliament, [Constitution (Amendment) (No. 3) Act 2000, Act 82 of 2000](https://www.ttparliament.org/wp-content/uploads/2022/01/a2000-82.pdf), service-commission conduct standards.
- **A-2000-89:** Digital Legislative Library, [Constitution (Amendment) (No. 4) Act 2000, Act 89 of 2000](https://laws.gov.tt/ttdll-web/revision/download/47796?type=amendment), Integrity Commission jurisdiction over Senators, judges and other senior public officers.
- **A-2006:** Digital Legislative Library, [Constitution (Amendment) Act 2006, Act 6 of 2006](https://laws.gov.tt/ttdll-web/revision/download/47808?type=amendment), Police Service Commission and Commissioner powers, parliamentary approval, appointment/removal and reporting.
- **LN-2006:** Parliament, [Proclamation LN 329/2006](https://www.ttparliament.org/wp-content/uploads/2022/01/ln2006-329.pdf), commencing Acts 6, 7 and 8 of 2006 on 1 January 2007.
- **POLICE-2006:** Digital Legislative Library, [Police Service Act 2006, Act 7 of 2006](https://laws.gov.tt/ttdll-web/revision/download/56971?type=act), Commissioner appointments, promotions, discipline and management.
- **PCA-2006:** Ministry of Legal Affairs, [Police Complaints Authority Act 2006, Act 8 of 2006](https://laws.gov.tt/ttdll-web2/revision/download/105905?type=act), independent investigative Authority, information and hearing powers; commencement recorded as 1 January 2007.
- **A-2007:** Parliament, [Constitution (Amendment) Act 2007, Act 12 of 2007](https://www.ttparliament.org/wp-content/uploads/2022/01/a2007-12.pdf); [commencement Proclamation LN 147/2007](https://www.ttparliament.org/wp-content/uploads/2022/01/ln2007-147.pdf), deemed in force 12 June 2007.
- **PREZ-1987:** Digital Legislative Library, [Constitution (Election of President) Act 1987, Act 1 of 1987](https://laws.gov.tt/ttdll-web/revision/download/62893?type=amendment).
- **PREZ-2003:** Digital Legislative Library, [Constitution (Election of President) Act 2003, Act 1 of 2003](https://laws.gov.tt/ttdll-web/revision/download/62967?type=amendment).
- **SED-1971:** Digital Legislative Library, [Sedition (Amendment) Act 1971, Act 36 of 1971](http://laws.gov.tt/ttdll-web/revision/download/30431?type=amendment).
- **IRA-1972:** Digital Legislative Library, [Industrial Relations Act 1972](http://laws.gov.tt/ttdll-web/revision/download/106415?type=act).
- **EMERG-2011:** Digital Legislative Library, [Proclamation of a state of public emergency, LN 162/2011](https://laws.gov.tt/ttdll-web/revision/download/48050?type=amendment).
- **BILL-2014:** Parliament, [Constitution (Amendment) Bill 2014](https://www.ttparliament.org/publication/the-constitution-amendment-bill-2014/), unsuccessful proposal for prime-ministerial term limits, recall and run-off rules.

## 4. National-scope application and continuity reasoning

The national-content test is applied to national access and authority, not to the mere presence of a constitutional amendment. Colonial institutions are the appropriate pre-independence national baseline for this continuous TTO series. Acts are accepted when they directly change voting/candidacy, national executive or legislative selection and tenure, or authority and checks among national institutions. A CCP non-event does not eliminate qualifying ordinary statutes.

The following boundaries are decisive:

- Tobago House of Assembly and municipal reforms are subnational and excluded by themselves.
- Citizenship, general rights, labour, criminal and regulatory provisions do not qualify without a direct national political rule.
- Personnel delegation, remuneration, and ordinary public administration are excluded; creation or material alteration of an independent checking institution, judicial-governance authority, or parliamentary scrutiny power is not dismissed as mere administration.
- Election outcomes, government turnover, individual appointments, and one-off election-date extensions are not general regime changes.
- Emergency proclamations operate existing emergency authority and are not new general rules.
- Failed bills and invalid amendments do not create RegimeChange. Act 15 of 1978 is excluded on the authority of **MCLEOD**; Act 16 of 1978 independently qualifies.
- Seat arithmetic alone is not structural dimension (b). Franchise expansion changes access but is not automatically independence of representation.
- Party finance requires durable rule-based support for permanent party organizations and actual operation. The Representation of the People Act's candidate/election-agent expense rules do not establish party–state integration or dimension (c).

## 5. Accepted formal-event ledger

| Annual ID | Year | CCP status | Formal act and qualifying national content | Source keys |
|---|---:|---|---|---|
| RC-TTO-01 | 1945 | Outside coverage | Order in Council introducing universal adult suffrage at 21, replacing property/income-restricted access to the Legislative Council. | HIST-1945 |
| RC-TTO-02 | 1950 | Outside coverage | SI 1950/510 created an Executive Council with five elected members as principal instrument of policy and an 18-elected-member Legislative Council; altered executive selection and legislative composition/access. | UK-1950 |
| RC-TTO-03 | 1951 | Outside coverage | SI 1951/1944 required a Governor's message of desirability before the Legislative Council could elect a temporary elected member of the Executive Council: a direct executive-selection/succession rule. | UK-1951 |
| RC-TTO-04 | 1956 | Outside coverage | SI 1956/835 created the Chief Minister and a predominantly elected Executive Council, elected Speaker, revised Legislative Council and a Police Service Commission. | UK-1956 |
| RC-TTO-05 | 1959 | Outside coverage | SI 1959/1044 created a Premier-led Cabinet, required gubernatorial action on Cabinet advice, changed executive tenure, judicial appointments/tenure, and public/judicial/police service institutions. | UK-1959 |
| RC-TTO-06 | 1960 | Outside coverage | SI 1960/1961 established an independent Boundaries Commission and 30 electoral districts for the proposed House of Representatives. | UK-1960 |
| RC-TTO-07 | 1961 | Outside coverage | SI 1961/1192 replaced the colonial order with internal self-government, a bicameral Senate/House legislature, Cabinet responsibility, DPP and revised constitutional checks. | UK-1961 |
| RC-TTO-08 | 1962 | CCP new | SI 1962/1875 established the independent Constitution: sovereign national Parliament and Cabinet, Governor-General, constitutional review, emergency rules, an independent Court of Appeal, Elections Commission and service commissions. | CCP-CHRON; OFF-1962 |
| RC-TTO-09 | 1967 | CCP non-event | Representation of the People Act re-enacted national parliamentary franchise/registration, candidacy, election administration, expense and petition rules, and required impartial administration by the Elections and Boundaries Commission. | RPA-1967 |
| RC-TTO-10 | 1968 | CCP amendment | Act 25 of 1968 created the Teaching Service Commission, set tenure and independence protections, and vested teacher appointment, promotion and disciplinary powers in it. Citizenship and other housekeeping elements are not the qualifying component. | A-1968; OFF-1962 |
| RC-TTO-11 | 1970 | CCP amendment | Act 15 of 1970 raised the permitted number of Ministers appointed from the Senate and the combined Senate/other-minister categories, directly changing executive composition. | A-1970 |
| RC-TTO-12 | 1976 | CCP new | Act 4 of 1976 replaced the monarch/Governor-General with an indirectly elected President, reorganized Parliament and electoral administration, reduced voting age to 18, and created/reframed the DPP, Ombudsman, Integrity Commission and other national checks. | CCP-CHRON; OFF-1976 |
| RC-TTO-13 | 1978 | CCP amendment | Act 16 of 1978 required by-elections within 90 days after a House vacancy in the first four years of Parliament: direct national legislative selection/vacancy rule. | A-1978-16 |
| RC-TTO-14 | 1981 | CCP amendment | Act 8 of 1981 revised Public Service Appeal Board composition and qualifications/consultation for the Chairman and two other members, altering the national appellate checking institution. | A-1981; OFF-1976 |
| RC-TTO-15 | 1982 | CCP amendment | Act 13 of 1982 empowered the Appeal Board to obtain further evidence and to affirm, modify, set aside, or substitute a Service Commission decision: substantive national checking authority. | A-1982; OFF-1976 |
| RC-TTO-16 | 1988 | CCP amendment | Act 2 of 1988 authorized fixed-term temporary judicial appointments on Judicial and Legal Service Commission advice where Court of Appeal or High Court business required them: judicial-governance appointment authority. | A-1988-2 |
| RC-TTO-17 | 1995 | CCP amendment plus separate statute | Act 17 of 1995 introduced majority-initiated Speaker removal, temporary suspension, and Special Tribunal review. The 1993 Police Complaints Authority Act also commenced on 16 October 1995, establishing independent civilian complaint monitoring and review. | A-1995-17; A-1993; PCOM-1995 |
| RC-TTO-18 | 2000 | CCP amendment and separate statutes | Act 29 of 1999 commenced on adoption of Standing Orders, requiring Joint Select Committees to scrutinize ministries, state enterprises and service commissions and annual reporting. Acts 81, 82 and 89 expanded Integrity Commission jurisdiction and service-commission conduct enforcement. The Judicial Review Act created public-interest standing to challenge public-authority decisions. | A-1999; OFF-1976; A-2000-81; A-2000-82; A-2000-89; A-2000-60 |
| RC-TTO-19 | 2007 | CCP amendment (dated 2006, corrected) | Acts 6, 7 and 8 of 2006 commenced on 1 January 2007: parliamentary approval of police leaders, reallocated police management/appointment authority, management reporting, and an independent investigative Police Complaints Authority. Act 12 of 2007 added six-month management reports and document-production authority. | A-2006; LN-2006; POLICE-2006; PCA-2006; A-2007 |

## 6. Complete CCP disposition

| CCP year and event ID | Disposition | Actual-content determination |
|---|---|---|
| 1962, evntid 1767, new | **Accepted — RC-TTO-08** | Full independent Constitution directly establishes national access, executive/legislative organization and checks. |
| 1964, evntid 1768, amendment | **Excluded** | Act 13 of 1964 extends the period for renouncing other citizenship to avoid loss of TTO citizenship. It is citizenship-only, not national political access or authority. |
| 1965, evntid 1769, amendment | **Excluded** | Act 22 of 1965 exempts specified dual citizens from loss provisions and is retrospective citizenship law only. |
| 1968, evntid 1770, amendment | **Accepted — RC-TTO-10** | Accepted for the Teaching Service Commission and transferred appointment/discipline authority, not for citizenship or housekeeping. |
| 1970, evntid 1771, amendment | **Accepted — RC-TTO-11** | Changes the number and Senate composition of Cabinet ministers. |
| 1971, evntid 3069, amendment (content imputed from 1970) | **Excluded** | No qualifying constitutional amendment was identified in the official 1962 amendment list or repeal index. CCP repeats 1970 content and supplies no independent legal content. The contemporaneous Sedition Act is criminal/association law, not a qualifying constitutional event. |
| 1972, evntid 3070, amendment (content imputed from 1970) | **Excluded** | Same defect: no independent constitutional amendment in the official list. The Industrial Relations Act regulates labour institutions and is not a qualifying constitutional event. |
| 1976, evntid 1000, new | **Accepted — RC-TTO-12** | Full republican replacement and direct changes to head of state, Parliament, franchise and checking institutions. |
| 1978, evntid 3071, amendment | **Accepted through Act 16 — RC-TTO-13** | Act 16 supplies the qualifying by-election rule. Act 15 is excluded because MCLEOD held it invalid for want of the required House majority. |
| 1979, evntid 3072, amendment | **Excluded** | Act 30 of 1979 changes routing of the Salaries Review Commission report to the President, Prime Minister, Cabinet and Houses. It does not create a new general political access or checking capacity. |
| 1981, evntid 1772, amendment | **Accepted — RC-TTO-14** | Directly changes Public Service Appeal Board composition and appointment/consultation rules. |
| 1982, evntid 1773, amendment | **Accepted — RC-TTO-15** | Directly expands the Appeal Board's evidence and final decision authority. |
| 1983, evntid 3073, amendment | **Excluded** | Extends public-service appointment provisions to the Tobago House of Assembly; subnational personnel administration. |
| 1987, evntid 3074, amendment | **Excluded** | Expands delegated police/public-service appointment powers; personnel administration, not a new national political access or checking rule. |
| 1988, evntid 1774, amendment | **Accepted through Act 2 — RC-TTO-16** | Act 2 changes judicial appointment authority. Act 8 redefines public service to include the THA and repeals the 1983 provision; subnational personnel content is excluded. |
| 1994, evntid 1775, amendment | **Excluded** | Permits delegation to Regional Health Authority boards; sectoral personnel administration. |
| 1995, evntid 3075, amendment | **Accepted through Act 17 — RC-TTO-17** | Act 17 creates the Speaker-removal mechanism. Act 10 revises public-service/Regional Health Authority delegation and is excluded. The separate 1993 Police Complaints Authority Act also commenced this year. |
| 1996, evntid 3076, amendment | **Excluded** | Creates the Tobago House of Assembly, Executive Council and Fund: subnational devolution and finance, not a national political rule. |
| 1999, evntid 3077, amendment | **Date-corrected to 2000 — RC-TTO-18** | Act 29 required Standing Orders before commencement. Both Houses adopted them in October 2000; no qualifying entry into force occurred in 1999. |
| 2000, evntid 1001, amendment | **Accepted — RC-TTO-18** | Acts 81, 82 and 89 qualify through Integrity Commission jurisdiction and service-commission conduct enforcement. Act 43 concerns disciplinary treatment of public officers after criminal conviction and is excluded as personnel administration. The 1999 Act and Judicial Review Act independently qualify. |
| 2006, evntid 3078, amendment | **Date-corrected to 2007 — RC-TTO-19** | Assent occurred in 2006, but Act 6 commenced with Acts 7 and 8 on 1 January 2007. No qualifying formal event is assigned to 2006. |
| 2007, evntid 3884, amendment | **Accepted — RC-TTO-19** | Act 12 refines police management reporting, document production, removal and related rules; Proclamation made it effective 12 June 2007. |

## 7. Additional non-CCP candidates and rejected formal acts

The complete pre-1962 sequence is in the ledger except the following rejection:

- **1958, SI 1958/428:** retrospective validation of nominated/elected membership and clarification of travelling/subsistence allowances. It validates past arrangements and does not create a new general political rule.
- **1946 and subsequent election years:** elections operate existing law; they corroborate implementation but are not independent formal events.
- **1987 and 2003 Constitution (Election of President) Acts:** each extends the dates of one particular presidential election. They are one-off timing provisions, not a new general selection rule.
- **1993 Police Complaints Authority Act:** assent alone is not coded in 1993. It is accepted on commencement in 1995.
- **1980 and 1996 Tobago House of Assembly Acts:** subnational devolution only.
- **2011 emergency proclamation:** operates the pre-existing constitutional emergency framework and is not a new general emergency power. The 1970, 1990 and 1995 emergency declarations are treated the same way.
- **Judicial Review Act 2000:** accepted because it creates public-interest standing and public-authority review, not because it restates routine court procedure.
- **Party/party-finance screen:** RPA sections 40–59 regulate election agents and candidate/election expenses; they do not provide recurring state finance to permanent ordinary party organizations. No qualifying durable permanent-party integration or dimension (c) was established through 2019.
- **Post-2007 failed reforms:** the 2014 term-limit/recall/run-off Bill was unsuccessful. Later proposals do not create formal events; the official amendment sequence has no enacted constitutional amendment through 2019.

## 8. Accepted structural episode

### PS-TTO-01 — independent oversight and a new operative control over the Speaker

- **Process interval:** 13 July 1993 (Police Complaints Authority Act assent) to 16 October 1995 (commencement). The Speaker-removal anchor was enacted 5 August 1995.
- **Effective pair:** dimension (a), 16 October 1995; dimension (d), 5 August 1995. Difference: **0 years**, satisfying `end-start <= 2`.
- **Principal panel year:** **1995**, when the second dimension became operative.
- **Direction:** strengthened external checking and strengthened legislative control of a national presiding officer.
- **Confidence:** **medium-high**. Legal anchors and dates are strong. The review-sensitive issue is classification of Speaker removal as dimension (d), capacity to control a national ruler/presiding officer, rather than as another checking change under (a). The actual August resolution demonstrates operation, not merely formal text.

**Dimension (a): independent civilian police oversight**

- **Legal/institutional anchor:** Police Complaints Authority Act 1993, sections 4–6 and 18, establishing an independent Authority to receive complaints, monitor impartial investigation, request information, review dispositions and hold hearings; sections 30–35 supply review/hearing authority.
- **Effective date:** 16 October 1995, stated in the consolidated Act and LN 153/1995.
- **Operative evidence:** LN 153/1995 commenced the Act; the 9 May 1995 Senate record documents appointments under its authority; and Parliament laid the first annual report for May 1996–April 1997 in June 1998. These establish an appointed and operating independent oversight institution rather than a paper reform.
- **Direction and confidence:** stronger independent checking; high on dimension existence and date.

**Dimension (d): new capacity to remove/control the Speaker**

- **Legal/institutional anchor:** Act 17 of 1995, inserting section 50(9)–(19): a majority-signed resolution immediately suspends the Speaker, followed by House proceedings and a Special Tribunal recommendation and confirmation process.
- **Effective date:** 5 August 1995 (assent; no delayed commencement clause).
- **Operative evidence:** on 7 August 1995 at 12:38 p.m., the Speaker was served with a resolution requiring removal under section 50. The new capacity was therefore invoked immediately. The episode does not rely on the outcome of that political dispute.
- **Direction and confidence:** increased legislative control over a national presiding officer; medium-high because the dimension's scope requires treating Speaker control as dimension (d), not merely another institutional check under (a).

**Alternative endpoint/robustness:** 1996 is a possible endpoint only if a completed post-commencement Police Complaints Authority reporting cycle were demanded. It is not selected: the 1995 proclamation, appointments, and immediate invocation of the Speaker mechanism establish operation in 1995. The two dimensions have independent subject matter and are not two labels for one act or one effect.

## 9. Rejected structural windows

- **1945–1950:** universal suffrage expanded access, but direct territorial election existed beforehand and franchise expansion alone does not establish dimension (b). The 1950 elected-executive changes support dimension (a) only; no second different dimension exists within two years.
- **1950–1956:** elected-majority/seat changes are arithmetic, not dimension (b). Chief Minister, elected Speaker and executive accountability are dimension (a), with no independent second dimension.
- **1959–1962:** Cabinet, judicial and service-commission reforms are dimension (a). Direct territorial representation pre-dated these years; bicameralism and independence did not newly introduce it. Constitutional replacement alone supplies no structural threshold.
- **1967–1970:** the RPA and Teaching Service Commission support electoral/institutional checking under (a), while the 1970 Cabinet change is executive organization, not an independent (b), (c), or (d). No durable party–state integration exists.
- **1976–1978:** the republican Constitution provides checking changes under (a). Act 15 of 1978 could have implicated representatives' party dependence under (b), but MCLEOD held it invalid; it supplies no operative dimension. Act 16's by-election rule is not a different structural dimension.
- **1981–1988:** Appeal Board and judicial-governance reforms remain dimension (a). Personnel delegation and THA provisions do not create a national second dimension.
- **1995–2000:** PS-TTO-01 is not rolled forward. The 1996 THA reform is subnational; the 1999/2000 Joint Select Committee, Integrity Commission and judicial-review reforms are further dimension (a) changes, and their effective dates are more than two years from the 1995 dimension (d). No new different-dimension pair exists.
- **2006–2007:** police management, appointment, reporting and complaints reforms are dimension (a) only. Commencement is 2007, and no independent representation, party–state, or control-of-rulers change supports a pair.
- **2014 proposal:** the unsuccessful term-limit/recall/run-off Bill supplies no legal anchor or operative dimension.

Elections and alternation corroborate implementation only. They are never used as a dimension, principal-date substitute, or outcome-based reason for coding.

## 10. Annual-file construction and interpretation

The TTO rows in `data_clean/regime_structural.csv` use exactly:

```text
iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id
```

Construction rules applied:

- one `TTO` row for each year 1945–2019, in ascending order, with no duplicate country-years;
- binary flags throughout;
- `regime_event_id` appears only in the 19 positive formal years and follows the ledger sequentially;
- `structural_episode_id=PS-TTO-01` appears only in 1995, the principal year when the second dimension became effective;
- corresponding ID fields are empty on zero rows;
- multiple qualifying acts in 1995, 2000, and 2007 are collapsed to one annual formal ID, with full act-level detail retained above;
- persistence, elections, and repeated operation do not create rolling structural episodes.

Validation assertions for the delivered file: exact schema and 75 ordered years; one ISO3; binary flags; sequential formal IDs; empty IDs on corresponding zeros; counts matching this note; all 22 CCP rows dispositioned; PS-TTO-01's effective difference of zero; and named sources for every accepted formal row and structural dimension.

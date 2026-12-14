# Poland Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** Annual rows are merged into
`data_clean/regime_structural.csv`. No economic outcome, V-Dem, Polity, or CHISOLS
evidence was used. Elections and alternation corroborate operation only where
expressly stated; they do not independently supply a structural dimension.

## Result

- `RegimeChange = 1` in **39 country-years**: 1946, 1947, 1949, 1952,
  1956, 1957, 1960, 1961, 1976, 1980–1983, 1985, 1987, 1989–2003,
  2006, 2007, 2009, 2011, and 2015–2019.
- `StructuralChange = 1` in **11 principal years**: 1947, 1952, 1957,
  1986, 1989, 1992, 1995, 1998, 2003, 2011, and 2016.
- CCP records **four new constitutions** (1947, 1952, 1992, 1997) and **21
  amendment years**. All four new constitutions and 13 amendment years qualify;
  eight amendment years are excluded for want of national political content.
  Twenty-two additional years qualify through national statutes/decrees rather than
  a CCP amendment/new event.
- The 1944 PKWN interim order is the pre-period baseline. Its continuation in
  1945 is not redated as a 1945 constitution. The first in-window formal events
  are the 1946 national referendum and Legislative Sejm election statutes.

## Source register

S1 and S2 were screened for every Polish row in 1945–2019. S2 was read with
`read_stata(..., convert_categoricals=False)`. CCP content rows reproduce the
constitutional order at successive events and impute content in several
amendment years; they do not supply the text of each amending act. The official
instruments below therefore decide content and formal dates.

- **S1 — Comparative Constitutions Project, Chronology v6, Poland rows:**
  local file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  COW-code 290 has 75 rows for 1945–2019.
- **S2 — Comparative Constitutions Project, Content v3, Poland event rows:**
  local file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — Official 1946–1947 referendum, election, and Small Constitution
  instruments (ELI/Sejm):** [Act of 27 April 1946 on the popular vote,
  Dz.U. 1946 poz. 104](https://eli.gov.pl/eli/DU/1946/104/ogl);
  [Legislative Sejm Electoral Ordinance of 22 September 1946,
  Dz.U. 1946 poz. 274](https://eli.gov.pl/eli/DU/1946/274/ogl);
  [Constitutional Act of 19 February 1947 on the highest organs,
  Dz.U. 1947 poz. 71](https://eli.gov.pl/api/acts/DU/1947/71/text.html).
- **S4 — Official 1949–1952 instruments:** [1949 Council of State amendment,
  Dz.U. 1949 poz. 447](https://eli.gov.pl/api/acts/DU/1949/447/text.html);
  [1950 amendment, Dz.U. 1950 poz. 129](https://eli.gov.pl/api/acts/DU/1950/129/text.html);
  [1952 Constitution, Dz.U. 1952 poz. 232](https://eli.gov.pl/eli/DU/1952/232/ogl);
  [1952 Sejm Electoral Ordinance, Dz.U. 1952 poz. 246](https://eli.gov.pl/eli/DU/1952/246/ogl);
  [January 1952 extension of the Legislative Sejm term,
  Dz.U. 1952 poz. 1](https://eli.gov.pl/api/acts/DU/1952/1/text.html).
- **S5 — Official 1954–1967 instruments:** [1954 local-unit amendment,
  Dz.U. 1954 poz. 190](https://eli.gov.pl/api/acts/DU/1954/190/text.html);
  [1956 Sejm Electoral Ordinance, Dz.U. 1956 poz. 210](https://eli.gov.pl/eli/DU/1956/210/ogl);
  [1957 NIK amendment, Dz.U. 1957 poz. 329](https://eli.gov.pl/api/acts/DU/1957/329/text.html);
  [1960 Sejm-composition amendment, Dz.U. 1960 poz. 322](https://eli.gov.pl/api/acts/DU/1960/322/text.html);
  [1961 Council of State amendment, Dz.U. 1961 poz. 120](https://eli.gov.pl/api/acts/DU/1961/120/text.html);
  [1963 national-council tenure amendment, Dz.U. 1963 poz. 306](https://eli.gov.pl/api/acts/DU/1963/306/text.html);
  [1967 Common Defence Duty Act, Dz.U. 1967 poz. 220](https://eli.gov.pl/eli/DU/1967/220/ogl).
- **S6 — Official 1972–1983 constitutional instruments and martial-law decree:**
  [1972 amendment](https://eli.gov.pl/api/acts/DU/1972/311/text.html);
  [September 1973 amendment](https://eli.gov.pl/api/acts/DU/1973/222/text.html);
  [November 1973 amendment](https://eli.gov.pl/api/acts/DU/1973/275/text.html);
  [1975 amendment](https://eli.gov.pl/api/acts/DU/1975/89/text.html);
  [1976 amendment, including PZPR leadership and NIK subordination](https://eli.gov.pl/api/acts/DU/1976/29/text.html);
  [1980 NIK amendment](https://eli.gov.pl/api/acts/DU/1980/81/text.html);
  [Council of State decree of 12 December 1981 on martial law,
  Dz.U. 1981 poz. 154](https://eli.gov.pl/api/acts/DU/1981/154/text.pdf);
  [1982 Constitutional Tribunal and Tribunal of State amendment](https://eli.gov.pl/api/acts/DU/1982/83/text.html);
  [1983 PRON/emergency amendment](https://eli.gov.pl/api/acts/DU/1983/175/text.html).
- **S7 — Official 1985–1991 instruments:** [1985 Constitutional Tribunal Act,
  Dz.U. 1985 poz. 98](https://eli.gov.pl/eli/DU/1985/98/ogl);
  [1985 Sejm Electoral Ordinance, Dz.U. 1985 poz. 112](https://eli.gov.pl/api/acts/DU/1985/112/text.html);
  [1987 referendum amendment](https://eli.gov.pl/api/acts/DU/1987/82/text.html);
  [1987 Ombudsman Act, Dz.U. 1987 poz. 123](https://eli.gov.pl/eli/DU/1987/123/ogl);
  [1988 communal-property amendment](https://eli.gov.pl/api/acts/DU/1988/129/text.html);
  [April 1989 Round Table constitutional amendment](https://eli.gov.pl/api/acts/DU/1989/101/text.html);
  [December 1989 amendment](https://eli.gov.pl/api/acts/DU/1989/444/text.html);
  [March 1990 amendment](https://eli.gov.pl/api/acts/DU/1990/94/text.html);
  [April 1990 transitional amendment](https://eli.gov.pl/api/acts/DU/1990/171/text.html);
  [1990 Political Parties Act](https://eli.gov.pl/api/acts/DU/1990/312/text.html);
  [September 1990 presidential-election amendment](https://eli.gov.pl/api/acts/DU/1990/397/text.html);
  [April 1991 parliamentary-tenure/candidacy amendment](https://eli.gov.pl/api/acts/DU/1991/176/text.html);
  [1991 Sejm Electoral Ordinance](https://eli.gov.pl/eli/DU/1991/252/ogl);
  [October 1991 asylum amendment](https://eli.gov.pl/api/acts/DU/1991/514/text.html).
- **S8 — Official 1992 constitutional order:** [Constitutional Act of 23 April
  1992 on preparing and adopting the Constitution](https://eli.gov.pl/api/acts/DU/1992/336/text.html);
  [Small Constitution of 17 October 1992, Dz.U. 1992 poz. 426, Sejm text](http://libr.sejm.gov.pl/tek01/txt/kpol/1992a-0.html);
  [English primary-text reproduction](https://constitutionnet.org/sites/default/files/poland_small_constitution_1992-1997.pdf).
- **S9 — Official 1993–1997 statutes and Constitution:** [1993 Sejm Electoral
  Ordinance](https://eli.gov.pl/eli/DU/1993/205/ogl);
  [1994 constitutional-initiative amendment](https://eli.gov.pl/api/acts/DU/1994/251/text.html);
  [NIK Act dated 23 December 1994, promulgated in 1995](https://eli.gov.pl/eli/DU/1995/59/ogl);
  [1995 Referendum Act](https://eli.gov.pl/eli/DU/1995/487/ogl);
  [1996 Deputy/Senator Mandate Act](https://eli.gov.pl/eli/DU/1996/350/ogl);
  [1996 Council of Ministers Act](https://eli.gov.pl/eli/DU/1996/492/ogl);
  [1997 Constitution](https://eli.gov.pl/eli/DU/1997/483/ogl) and
  [official English text](https://www.sejm.gov.pl/prawo/konst/angielski/konse.htm);
  [1997 Political Parties Act, original Sejm text](https://orka.sejm.gov.pl/proc2.nsf/ustawy/1122_u.htm);
  [1997 Constitutional Tribunal Act, Dz.U. 1997 poz. 643](https://eli.gov.pl/eli/DU/1997/643/ogl).
- **S10 — Official 1998–2003 national statutes:** [1998 overseas armed-forces
  decision act](https://eli.gov.pl/api/acts/DU/1998/1117/text.html);
  [1999 Sejm Investigative Committee Act](https://eli.gov.pl/eli/DU/1999/321/ogl);
  [1999 Citizens' Legislative Initiative Act](https://eli.gov.pl/eli/DU/1999/688/ogl);
  [2000 presidential-election and referendum amendment](https://eli.gov.pl/eli/DU/2000/488/ogl);
  [2001 Sejm/Senate electoral and party-finance act](https://eli.gov.pl/eli/DU/2001/499/ogl);
  [2002 Natural Disaster State Act](https://eli.gov.pl/eli/DU/2002/558/ogl);
  [2002 State of Emergency Act](https://eli.gov.pl/eli/DU/2002/985/ogl);
  [2002 Martial Law and Commander-in-Chief Act](https://eli.gov.pl/eli/DU/2002/1301/ogl);
  [2003 Nationwide Referendum Act](https://eli.gov.pl/eli/DU/2003/507/ogl).
- **S11 — Official 2006–2011 instruments:** [2006 lustration/candidacy Act](https://eli.gov.pl/eli/DU/2006/1592/ogl);
  [2007 replacement lustration rules](https://eli.gov.pl/eli/DU/2007/162/ogl);
  [2009 constitutional candidacy amendment](https://eli.gov.pl/api/acts/DU/2009/946/text.html);
  [2009 presidential-election/party-finance amendment](https://eli.gov.pl/eli/DU/2009/1652/ogl);
  [2010 party-subsidy rate amendment](https://eli.gov.pl/api/acts/DU/2010/1702/text.html);
  [2011 Electoral Code](https://eli.gov.pl/eli/DU/2011/112/ogl).
- **S12 — Official 2015–2019 judicial, media, and electoral instruments:**
  [2015 Constitutional Tribunal Act](https://eli.gov.pl/eli/DU/2015/1064/ogl);
  [22 December 2015 Tribunal amendment](https://eli.gov.pl/eli/DU/2015/2217/ogl);
  [2016 Prosecution Act, Dz.U. 2016 poz. 177](https://eli.gov.pl/eli/DU/2016/177/ogl);
  [2016 National Media Council Act, Dz.U. 2016 poz. 929](https://eli.gov.pl/eli/DU/2016/929/ogl);
  [22 July 2016 Constitutional Tribunal Act](https://eli.gov.pl/eli/DU/2016/1157/ogl);
  [2017 Ordinary Courts amendment](https://eli.gov.pl/eli/DU/2017/1452/ogl);
  [2017 National Council of the Judiciary amendment, promulgated 2018](https://eli.gov.pl/eli/DU/2018/3/ogl);
  [2017 Supreme Court Act, promulgated 2018](https://eli.gov.pl/eli/DU/2018/5/ogl);
  [11 January 2018 public-body/electoral amendment](https://eli.gov.pl/eli/DU/2018/130/ogl);
  [31 January 2019 Electoral Code amendment](https://eli.gov.pl/api/acts/DU/2019/273/text.html);
  [31 July 2019 electoral-adjudication amendment](https://eli.gov.pl/api/acts/DU/2019/1504/text.html).
- **S13 — Andrzej Rzepliński, legal study of unfree parliamentary elections,
  1947–1989:** [full text](http://kryminologia.ipsir.uw.edu.pl/images/stronka/Pracownicy_publikacje/A.%20Rzeplinski_Niewolne%20wybory%20parlamentarne_Doswiadczenie%20polskie%2019479_1989.pdf);
  [author-hosted summary/text page](https://monitorkonstytucyjny.eu/archiwa/2160).
  Used for the legal/operative history of 1947, 1952, 1956–1957, and 1985,
  not as a country rating.
- **S14 — NIK, official institutional history and legal authority:**
  [Tradition of state auditing in Poland](https://www.nik.gov.pl/en/about-us/history/tradition-of-state-auditing-in-poland.html);
  [Act on the Supreme Audit Office](https://www.nik.gov.pl/en/about-us/legal-regulations/act-on-the-supreme-audit-office.html).
- **S15 — Constitutional Tribunal institutional/legal history:**
  [Origins, 1982–1997](https://trybunal.net/en/origins-1982-1997/), recording
  the first bench, first judgment U 1/86 of 28 May 1986, and the 1997 changes;
  [current powers and complaint operation](https://trybunal.net/en/how-the-tribunal-works/).
- **S16 — Election operation and results:** [IPU 1985 election record](http://archive.ipu.org/parline-e/reports/arc/POLAND_1985_E.PDF);
  [IPU 1991 election record](http://archive.ipu.org/parline-e/reports/arc/2255_91.htm);
  [IPU 1993 election record](http://archive.ipu.org/parline-e/reports/arc/2255_93.htm);
  [official 1991 NEC results](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WMP19910410288);
  [official 1957 election-results record](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WMP19570050030).
- **S17 — Anna Rytel-Warzocha, legal review of the 1989–1991 and later
  constitutional amendments:** [Constitutional reforms in Poland after 7 April
  1989](https://apcz.umk.pl/TSP-W/article/download/38224/32178/91907).
- **S18 — Party-finance operation:** [Batory Foundation, *Finanse polskich
  partii*](https://www.batory.org.pl/upload/files/Programy%20operacyjne/Masz%20Glos/Raport_Finansowanie.pdf),
  using party and NEC financial reports; [Minister of Finance's 1997 subsidy
  payment regulation](https://eli.gov.pl/api/acts/DU/1997/1036/text/O/D19971036.pdf);
  [NEC-published example of an actual 2002 statutory-activity grant](https://wybory.kbw.gov.pl/uploaded_files/1456407830_spr_fin_2002_EwP_n012.pdf).
- **S19 — Parliamentary inquiry operation:** [Młynarska-Sobaczewska,
  *Committees of Inquiry*](https://opo.iisj.net/index.php/osls/article/view/1434/1754),
  identifying Poland's first committee under the 1999 Act in 2003;
  [Sejm investigative-committee records](https://www.sejm.gov.pl/sejm10.nsf/agent.xsp?symbol=KOMISJE_SLEDCZE&Nrkadencji=10).
- **S20 — OSCE/ODIHR, operative 2011 electoral institutions and rules:**
  [Parliamentary Elections, 9 October 2011, final report](https://odihr.osce.org/sites/default/files/f/documents/7/5/87024_0.pdf).
- **S21 — Public-media legal transfer and operation:** [National Broadcasting
  Council, National Media Council Act entry into force](http://www.archiwum.krrit.gov.pl/en/for-journalists/press-releases/news,2355,act-on-the-national-media-council-enters-into-force.html);
  [EPRA legal/institutional account](https://www.epra.org/news_items/poland-act-on-the-national-media-council);
  [International Press Institute, actual 2016 leadership replacement](https://ipi.media/new-report-polands-public-media-serve-as-propaganda-tool-2/).
- **S22 — Judicial change and implementation after 2015:** [Venice Commission,
  Opinion on the 22 July 2016 Tribunal Act](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2016)026-e);
  [Commission Recommendation (EU) 2017/1520](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32017H1520&from=EN);
  [European Commission reasoned proposal of 20 December 2017](https://www.europarl.europa.eu/RegData/docs_autres_institutions/commission_europeenne/com/2017/0835/COM_COM(2017)0835_EN.pdf).

## 1. Revised RegimeChange rule applied to Poland

A formal event requires a new general rule directly governing national political
access or authority. CCP supplies candidate events, not qualifying content.
National electoral, party, constituent, emergency, executive-legislative,
constitutional-adjudication, impeachment, and legislative-audit/inquiry rules
qualify. Local self-government, territorial administration, rights or economic
policy, ordinary court/procedure, military service and defense administration,
and technical terminology do not qualify by themselves. Mixed acts qualify
through a national component. Multiple acts in one year collapse to one event.

Formal years use promulgation or formal entry into force, not the date written
in an act's title. Thus the NIK Act dated 23 December 1994 is a **1995** formal
event, while the ordinary-courts amendment is a **2017** event and the KRS and
Supreme Court Acts promulgated in January 2018 are **2018** events. Structural
years below use operative implementation instead.

## 2. Accepted formal-event ledger

For CCP rows, S1+S2 identify the event and the listed official source decides
content. For non-CCP additions, S1+S2 record no CCP amendment/new event and the
listed official act supplies the qualifying rule.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-POL-01 | 1946 | Non-event | National popular-vote rules and Legislative Sejm suffrage, candidacy, nomination, exclusion, and electoral-commission rules | S1, S2, S3 |
| RC-POL-02 | 1947 | New | Small Constitution: Sejm, President, Council of State, government, decree powers, emergency consent, ministerial responsibility, NIK and judicial independence | S1, S2, S3 |
| RC-POL-03 | 1949 | Amendment | Removed the three-member cap on additional Council of State members, changing national executive composition; the separate NIK Act collapses into the year | S1, S2, S4 |
| RC-POL-04 | 1952 | New | Replacement socialist constitutional order: Sejm/Council of State, abolition of the presidency, government and decree authority, national audit and elections; the new national electoral ordinance and January tenure extension collapse into the year | S1, S2, S4 |
| RC-POL-05 | 1956 | Non-event | Replacement Sejm electoral ordinance: candidate numbers exceeding seats, voter deletion/cross-out choice, nomination and electoral-administration rules | S1, S2, S5, S13 |
| RC-POL-06 | 1957 | Amendment | Constitutionalized NIK's Sejm subordination, audit jurisdiction, appointment/removal and annual budget/discharge reporting | S1, S2, S5, S14 |
| RC-POL-07 | 1960 | Amendment | Fixed the Sejm's statutory composition at 460 deputies | S1, S2, S5 |
| RC-POL-08 | 1961 | Amendment | Changed the Council of State's composition, including four deputy chairs and eleven ordinary members | S1, S2, S5 |
| RC-POL-09 | 1976 | Amendment | Constitutionalized PZPR leadership and bloc-party cooperation; altered Sejm direction/discharge authority, NIK supervision and appointment, Government Presidium, and national judicial appointment | S1, S2, S6 |
| RC-POL-10 | 1980 | Amendment | Restored NIK as a Sejm-subordinate national audit institution with Sejm appointment/removal and reporting | S1, S2, S6, S14 |
| RC-POL-11 | 1981 | Non-event | Martial-law decree and associated instruments changed national emergency authority, suspended organizations/rights, and allocated special executive and military powers | S1, S2, S6 |
| RC-POL-12 | 1982 | Amendment | Created the Constitutional Tribunal and Tribunal of State, their selection/independence, constitutional review and accountability of highest state officers | S1, S2, S6 |
| RC-POL-13 | 1983 | Amendment | Replaced the Front of National Unity with PRON in the constitutional party-state order and rewrote martial-law/state-of-emergency authority | S1, S2, S6 |
| RC-POL-14 | 1985 | Non-event | Constitutional Tribunal Act supplied general composition, tenure, jurisdiction and decision rules; the new Sejm ordinance created PRON-controlled conventions and a 50-member national list | S1, S2, S7, S15 |
| RC-POL-15 | 1987 | Amendment | Added nationwide referendum as a form of state authority; the Ombudsman Act created a national institutional check and Constitutional Tribunal standing | S1, S2, S7 |
| RC-POL-16 | 1989 | Amendment | Round Table April amendment restored Senate and presidency, created National Assembly selection, veto/emergency and judicial-appointment rules; December amendment removed PZPR leadership and constitutionalized equal, voluntary party pluralism | S1, S2, S7, S17 |
| RC-POL-17 | 1990 | Amendment plus statutes | Direct universal presidential election, five-year tenure and candidacy; Political Parties Act created general registration, prohibition and competition rules. Local-government-only components are not the basis | S1, S2, S7 |
| RC-POL-18 | 1991 | Amendment plus statutes | Parliamentary tenure/election calling, national eligibility and disqualification; fully competitive Sejm/Senate electoral statutes. The October asylum-only amendment is not needed | S1, S2, S7 |
| RC-POL-19 | 1992 | New | Small Constitution recast executive-legislative selection, responsibility, dissolution, veto and government authority; the separate constituent Act allocated National Assembly/committee/referendum authority | S1, S2, S8 |
| RC-POL-20 | 1993 | Non-event | Replacement Sejm/Senate electoral rules: national party/coalition thresholds, national list, candidate nomination and finance | S1, S2, S9 |
| RC-POL-21 | 1994 | Non-event | Constitutional-procedure amendment gave 500,000 citizens constitutional initiative and added signature review, Supreme Court remedy and referendum on principles | S1, S2, S9 |
| RC-POL-22 | 1995 | Non-event | General Referendum Act; NIK Act replacement modernized Sejm-subordinate national audit jurisdiction, independence and reporting. The NIK Act was promulgated and effective in 1995 despite its 1994 title date | S1, S2, S9, S14 |
| RC-POL-23 | 1996 | Non-event | General rules for deputy/senator mandate, immunity, incompatibilities and parliamentary association; Council of Ministers Act allocated national executive authority; constitutional executive amendments collapse into the year | S1, S2, S9 |
| RC-POL-24 | 1997 | New plus statutes | New Constitution: national elections, parties, referendum, executive-legislative relations, emergency powers, constitutional adjudication and audit; Political Parties Act and new Constitutional Tribunal Act supply registration, finance and checking rules | S1, S2, S9 |
| RC-POL-25 | 1998 | Non-event | General overseas-deployment Act allocated decisions among President, Council of Ministers, Prime Minister and ministers and required information to Sejm/Senate Marshals | S1, S2, S10 |
| RC-POL-26 | 1999 | Non-event | Sejm Investigative Committee Act created compulsory national inquiry powers; Citizens' Legislative Initiative Act implemented the 100,000-citizen national bill initiative | S1, S2, S10 |
| RC-POL-27 | 2000 | Non-event | Recast presidential election timing, committees, candidacy and adjudication and added general national-referendum initiative/procedure rules | S1, S2, S10 |
| RC-POL-28 | 2001 | Non-event | Replacement Sejm/Senate election law and party-finance regime: electoral committees, candidacy, thresholds, adjudication, recurring statutory-activity subsidies, donation restrictions and NEC enforcement | S1, S2, S10, S18 |
| RC-POL-29 | 2002 | Non-event | Three general emergency statutes allocated President/Sejm/Council of Ministers/command authority and emergency decree powers. Direct mayoral-election and local electoral changes are excluded components | S1, S2, S10 |
| RC-POL-30 | 2003 | Non-event | Replacement Nationwide Referendum Act regulated initiative, calling, citizen participation, campaign, finance and judicial validation | S1, S2, S10 |
| RC-POL-31 | 2006 | Amendment excluded; statute accepted | Constitutional extradition amendment is excluded; the lustration Act directly imposed national office/candidacy disclosure, adjudication and loss-of-eligibility rules | S1, S2, S11 |
| RC-POL-32 | 2007 | Non-event | Replacement lustration rules revised definitions, national office/candidacy coverage, court findings and the period of electoral ineligibility | S1, S2, S11 |
| RC-POL-33 | 2009 | Amendment plus statute | Article 99(3) barred persons finally sentenced for intentional indictable offences from Sejm/Senate election; presidential-election and party-finance amendments changed national committee, donation, reporting and enforcement rules | S1, S2, S11 |
| RC-POL-34 | 2011 | Non-event | Electoral Code replaced national selection rules, created 100 single-member Senate constituencies, gender candidate quotas and new voting access, and transferred durable electoral administration to permanent NEC-appointed judicial commissioners | S1, S2, S11, S20 |
| RC-POL-35 | 2015 | Non-event | New Constitutional Tribunal Act and November/December amendments changed judicial selection/tenure, panels, supermajorities, sequencing and publication of national constitutional review | S1, S2, S12, S22 |
| RC-POL-36 | 2016 | Non-event | Replacement Constitutional Tribunal Act and implementing statutes again changed review authority and operation; the Prosecution Act merged Prosecutor General with the Justice Minister and expanded hierarchical national authority | S1, S2, S12, S22 |
| RC-POL-37 | 2017 | Non-event | Ordinary Courts/National School amendments gave the Justice Minister new appointment/dismissal and disciplinary authority and changed national judicial administration/checking | S1, S2, S12, S22 |
| RC-POL-38 | 2018 | Non-event | KRS amendment transferred election of judicial members to the Sejm and shortened sitting terms; Supreme Court Act restructured chambers, tenure and discipline; January electoral amendment changed NEC selection and electoral administration | S1, S2, S12, S22 |
| RC-POL-39 | 2019 | Non-event | Electoral Code amendment reallocated polling-commission membership, privileging parliamentary parties and assigning residual appointment to commissioners; July amendment changed Supreme Court chambers for national election/referendum validity | S1, S2, S12 |

All other years have `regime_change = 0`. Multiple qualifying acts in an accepted
year remain one annual indicator.

## 3. Complete CCP-event disposition

| CCP year and event | Disposition and legal reason |
|---|---|
| 1947 new, evntid 802 | **Accepted — RC-POL-02:** replacement national constitutional order |
| 1949 amendment, evntid 2769 | **Accepted — RC-POL-03:** Council of State composition |
| 1950 amendment, evntid 2770 | **Excluded:** local self-government/national councils and NIK's local reach; no new national political rule |
| 1952 new, evntid 803 | **Accepted — RC-POL-04:** replacement national constitutional order |
| 1954 amendment, evntid 804 | **Excluded:** replacement of gminy by gromady/osiedla and corresponding local councils |
| 1957 amendment, evntid 805 | **Accepted — RC-POL-06:** national legislative audit/checking |
| 1960 amendment, evntid 806 | **Accepted — RC-POL-07:** national legislature's composition |
| 1961 amendment, evntid 807 | **Accepted — RC-POL-08:** Council of State composition |
| 1963 amendment, evntid 808 | **Excluded:** national-council (local) tenure only |
| 1972 amendment, evntid 1654 | **Excluded:** local councils and their executive/managerial organs |
| 1973 amendment, evntid 2771 | **Excluded:** two local-government/administrative amendments; no national political component |
| 1975 amendment, evntid 2772 | **Excluded:** two-tier territorial administration/local councils and routine court-level renaming |
| 1976 amendment, evntid 2773 | **Accepted — RC-POL-09:** PZPR-bloc/party-state rule and national institutional authority |
| 1980 amendment, evntid 2774 | **Accepted — RC-POL-10:** NIK independence/Sejm audit check |
| 1982 amendment, evntid 2775 | **Accepted — RC-POL-12:** constitutional adjudication and state-officer accountability |
| 1983 amendment, evntid 1561 | **Accepted — RC-POL-13:** PRON party-state provision and emergency authority |
| 1987 amendment, evntid 2776 | **Accepted — RC-POL-15:** national referendum authority |
| 1988 amendment, evntid 2777 | **Excluded:** local councils' disposal of communal property only |
| 1989 amendment, evntid 1562 | **Accepted — RC-POL-16:** April and December national institutional/party reforms |
| 1990 amendment, evntid 1563 | **Accepted — RC-POL-17:** direct presidential selection; local and transitional components are not needed |
| 1991 amendment, evntid 2778 | **Accepted — RC-POL-18:** April parliamentary tenure/candidacy rules; October asylum text alone would not qualify |
| 1992 new, evntid 809 | **Accepted — RC-POL-19:** Small Constitution replacement order |
| 1997 new, evntid 810 | **Accepted — RC-POL-24:** replacement national Constitution |
| 2006 amendment, evntid 4100 | **Excluded as CCP content:** Article 55 citizen-extradition exceptions and judicial extradition procedure; separate national lustration/candidacy statute accepted as RC-POL-31 |
| 2009 amendment, evntid 4101 | **Accepted — RC-POL-33:** national parliamentary passive suffrage restriction |

This accounts for all **21 CCP amendment years** and all **four new
constitutions**. CCP non-events remain zero unless a separate official national
act is accepted in the ledger.

## 4. Other screened formal candidates rejected

| Act/window | Determination |
|---|---|
| 1945 Provisional Government of National Unity and continuation of the 1944 PKWN order | Government formation/coalition and continuity, not a new 1945 general constitutional rule; the 1944 interim event lies outside the panel |
| 1948 PPR–PPS merger and creation of PZPR | Party organization/leadership event, not a state legal act changing national political rules |
| 1967 Common Defence Duty Act and 1959–1967 defense-committee arrangements | Military service, preparedness and defense administration; no distinct new general national political check or emergency-decree rule demonstrated |
| 1969, 1972 and routine pre-1976 electoral amendments | Administrative/constituency adjustments without a demonstrated new substantive national access or authority rule |
| 1980–1982 Gdańsk agreements, Solidarity registration and trade-union statutes | Important labor/association changes; no national party/executive/legislative selection or interbranch rule by themselves |
| 1990 local self-government restoration; 1998–1999 territorial devolution | Subnational authority only; the national 1990 and 1998 events rest on different acts |
| 1996 and later individual referenda | Implementation of general referendum statutes, not a new general rule each time |
| 2002 direct election of mayors and associated local election changes | Subnational offices only; RC-POL-29 rests on the three national emergency statutes |
| 2004 European Parliament electoral ordinance and candidate reimbursement | Supranational office plus election-cost reimbursement; no new general national political-access or permanent party-finance rule demonstrated |
| 2005 parliamentary boundary/annex adjustments | Electoral district demarcation/technical changes; no new general selection or authority rule |
| 2008 electronic-terminology amendments | Technical terminology, expressly excluded |
| 2009 prosecution separation | National institutional change corroborates the already positive year through a separate prosecutorial check, but the annual event rests on the constitutional candidacy and electoral/finance acts |
| 2010 party-subsidy amendment | Rate/amount reduction effective 2011 without a new organizational, eligibility or checking mechanism; not a formal event and not a new dimension (c) |
| 2012–2014 Electoral Code amendments and 2015 Wałbrzych boundary correction | Local, technical, boundary or procedural adjustments without a new general national political rule |
| 2016 public-media appointment statutes | Used as operative party–state evidence below; media administration alone is not counted as a separate §3 national selection/checking rule |
| 2019 December judicial-discipline bill | Not a 2019 formal event: promulgation and entry into force occurred in 2020; RC-POL-39 rests on the January and July electoral statutes |
| Elections, government formation, presidential successions and alternation throughout | Operation of existing rules, not new general legislation; used only as operative corroboration where stated |

## 5. Accepted StructuralChange episodes

Each episode has two independently demonstrated dimensions with
`effective_end_year - effective_start_year <= 2`. A formal interval may be
longer when an anchor required later implementation; the effective pair, not the
formal endpoints, controls the three-year rule. Direction is recorded because
several episodes simultaneously expanded one capacity and restricted another.

### PS-POL-01 — interval [1946,1947], principal panel year 1947

**Confidence: medium.** This detects the establishment of a new national order
with formally separated organs but administratively excluded opposition and
severely compromised representation; it does not treat constitutional text as
proof of effective checking.

- **(a) Separation/concentration — legal anchor:** the 1947 Small Constitution
  allocated legislative, executive and judicial authority among the Sejm,
  President, Council of State, government and courts, while permitting limited
  government decrees and emergency action (S3, Articles 2–25).
- **Effective date and operative evidence:** **20 February 1947**. The elected
  Legislative Sejm enacted the order and the new highest organs actually assumed
  legislative, executive and audit functions (S3).
- **(b) Independence of representation — legal anchor:** the 1946 electoral
  ordinance's national suffrage/candidacy exclusions and administrative removal
  powers (S3, especially Articles 2–4).
- **Effective date and operative evidence:** **19 January 1947**, when the
  election was conducted under those rules. Rzepliński documents discretionary
  exclusion of perceived opponents, repression and systematic falsification;
  this is an operative opposition-exclusion finding, not a seat calculation
  (S13).

Both dimensions were effective in 1947; the formal/effective process began with
the 1946 statutes. The direction is mixed: a new elected national legislature
coexisted with less independent representation.

### PS-POL-02 — interval [1952,1952], principal panel year 1952

**Confidence: high.** The direction is concentration of national authority and
reduced choice among representatives.

- **(a) Concentration — legal anchors:** the 1952 Constitution made the Sejm and
  Council of State the central organs, abolished the presidency, retained broad
  Council of State decree authority, and ended independent NIK auditing in favor
  of a government ministry (S4; S14).
- **Effective date and operative evidence:** the Constitution entered into force
  on **22 July 1952**; the new Sejm and Council of State operated after the
  October election, and NIK's official history records its 1952 replacement by
  the Ministry of State Audit (S4, S14).
- **(b) Opposition exclusion/representation — legal anchor:** the 1 August 1952
  electoral ordinance restricted nominations to the enumerated political and
  mass organizations operating through the National Front and applied the
  single-list/no-choice design (S4; S13).
- **Effective date and operative evidence:** **26 October 1952**, when voters
  confronted the National Front list and the new Sejm was selected under it
  (S4, S13). The finding rests on nomination exclusion and absence of candidate
  choice, not the reported seat totals.

The two effective changes occurred in 1952. Pre-existing PZPR dominance is not
relabelled as a new dimension (c).

### PS-POL-03 — interval [1956,1957], principal panel year 1957

**Confidence: medium-high.** This was a limited, direction-mixed liberalization;
National Front control persisted.

- **(b) Independence of representation — legal anchor:** the 24 October 1956
  ordinance allowed substantially more candidates than seats and permitted
  voters to cross out names, replacing the prior no-choice rule (S5; S13).
- **Effective date and operative evidence:** **20 January 1957**, when the new
  rules operated in the Sejm election and voters could determine which listed
  candidates received mandates (S5, S13, S16). Candidate screening by the Front
  limits the finding but does not erase the new operative choice.
- **(a) Separation/checking — legal anchor:** the 13 December 1957 amendment's
  Articles 28a–28d restored NIK as a Sejm-subordinate auditor, with Sejm
  appointment/removal and annual budget/discharge submissions (S5).
- **Effective date and operative evidence:** **1957**. NIK was actually restored
  under the new framework and made subordinate to the Sejm rather than operated
  as a government ministry (S14).

Both effective years are 1957. The result is increased candidate choice plus a
new parliamentary audit capacity, not democratic completion.

### PS-POL-04 — interval [1985,1986], principal panel year 1986

**Confidence: high.** The direction is mixed: a new constitutional check became
operative while national-list design increased central party-state control over
representation.

- **(b) Representation's territorial/party dependence — legal anchors:** the
  1985 ordinance removed 50 seats from district competition to a national list
  and vested candidate-list formation in national/voivodeship PRON conventions;
  Article 43 fixed three-fifths representation for PRON, PZPR and allied parties
  and two-fifths for enumerated mass organizations (S7, especially Articles
  43–46).
- **Effective date and operative evidence:** **13 October 1985**. The election
  used 410 district seats and the 50-person national list under those rules
  (S13, S16). This is a change in territorial representation and dependence on
  central party organizations, not proportional-seat arithmetic.
- **(a) Constitutional checking — legal anchors:** the 1982 amendment and 1985
  Constitutional Tribunal Act created a separately selected national court with
  binding review of substatutory norms and review of statutes subject to a Sejm
  override (S6, S7).
- **Effective date and operative evidence:** the first bench was elected in late
  1985, the Act took effect on **1 January 1986**, and the Tribunal issued its
  first ruling, **U 1/86 on 28 May 1986**, actually deciding against the
  government regulation under review (S15).

The effective pair is 1985 (b) and 1986 (a), satisfying `1986 - 1985 = 1`.
The Tribunal's limited original powers are part of the finding.

### PS-POL-05 — interval [1989,1989], principal panel year 1989

**Confidence: high.** This is the Round Table transformation, with competitive
representation and divided authority still limited by the contract-Sejm design.

- **(b) Opposition participation and independent representation — legal
  anchors:** the April amendment restored a directly elected Senate and allowed
  voters as well as political/social organizations to nominate candidates; the
  associated electoral statutes opened all Senate seats and 35 percent of Sejm
  seats to opposition competition (S7, Articles 28 and 100 among others).
- **Effective date and operative evidence:** **4 and 18 June 1989**, when the
  opposition actually contested those seats and the reconstituted Senate and
  partially competitive Sejm were selected (S7, S17). Reserved Sejm seats remain
  a limitation on the direction/magnitude.
- **(a) Separation/checking — legal anchors:** the April amendment created the
  presidency and National Assembly selection, bicameral legislation, presidential
  veto/reference to the Tribunal, new government responsibility, judicial
  nomination through the National Council of the Judiciary, and emergency
  constraints (S7).
- **Effective date and operative evidence:** the Senate, presidency, National
  Assembly and revised government-accountability arrangements operated in
  **June–July 1989** (S7, S17).
- **Additional (c) evidence:** the 29 December amendment removed PZPR's leading
  role and made parties voluntary/equal with Constitutional Tribunal review
  (S7). This independently confirms party-state change but is not needed for the
  threshold and does not create a second episode.

The two necessary dimensions were effective in 1989. Mazowiecki's government and
later alternation corroborate operation but neither supply a dimension nor move
the principal year.

### PS-POL-06 — interval [1990,1992], principal panel year 1992

**Confidence: medium-high.** The effective pair uses fully open parliamentary
representation in 1991 and the Small Constitution's operative interbranch order
in 1992.

- **(b) Independence of representation — legal anchors:** the 1990 amendment and
  presidential statute introduced direct national presidential election; the
  1991 Sejm/Senate statutes then removed the Round Table's reserved-seat system
  and supplied general competitive nomination and selection rules (S7).
- **Effective date and operative evidence:** direct presidential selection
  operated in **1990**, and the first fully open post-Round-Table Sejm election
  occurred on **27 October 1991** (S7, S16). The effective (b) year used for the
  pair is **1991**; no seat share supplies the dimension.
- **(a) Separation/checking — legal anchors:** the Small Constitution's Articles
  1 and 4–68 allocated legislative and executive authority, government formation
  and responsibility, constructive no-confidence, presidential veto and
  dissolution, and ministerial direction (S8).
- **Effective date and operative evidence:** **8 December 1992**, when the new
  allocation entered into force and governed the sitting President, Sejm, Senate
  and government. Wałęsa's actual dissolution of the Sejm on **31 May 1993**
  under this order is subsequent operative corroboration and does not move the
  effective start (S8, S16).

The effective pair is 1991 (b) and 1992 (a), satisfying `1992 - 1991 = 1`.
The 1990 direct-presidential reform is retained as process context; the threshold
pair is strictly 1991–1992.

### PS-POL-07 — interval [1993,1995], principal panel year 1995

**Confidence: high.** Direction is mixed: new party exclusion from parliamentary
representation combined with stronger independent audit.

- **(b) Opposition exclusion in representation — legal anchor:** the 1993 Sejm
  electoral ordinance introduced nationwide five-percent party and eight-percent
  coalition thresholds, with a national-minority exception, plus national-list
  rules (S9).
- **Effective date and operative evidence:** **19 September 1993**, when list
  access to mandate allocation was actually governed by those exclusions. IPU's
  record that over one third of votes went to lists below the threshold
  corroborates the exclusion rule's operation; it is not used as seat arithmetic
  to infer (b) (S9, S16).
- **(a) Independent legislative audit — legal anchor:** the NIK Act dated 23
  December 1994 made NIK Sejm-subordinate, modernized independent audit planning,
  broadened jurisdiction and protected reporting/decision authority (S9, S14).
- **Effective date and operative evidence:** promulgation was **16 February
  1995** and general entry into force **16 August 1995**. NIK then actually
  operated under the modernized statutory framework; NIK's official history
  identifies this as the post-1989 modernization (S9, S14).

The effective pair is 1993 (b) and 1995 (a), satisfying `1995 - 1993 = 2`.
Neither 1994 title dating nor promulgation supplies the principal year.

### PS-POL-08 — interval [1997,1998], principal panel year 1998

**Confidence: high.** The episode combines stronger final constitutional review
with durable, rule-based integration of permanent parties into public finance.

- **(a) Separation/checking — legal anchors:** the 1997 Constitution's Articles
  10 and 173–197 separated courts/tribunals, made Constitutional Tribunal
  judgments generally final, and created constitutional complaint; the 1997
  Tribunal Act supplied jurisdiction and procedure (S9).
- **Effective date and operative evidence:** **17 October 1997**, when the new
  order took effect and the complaint/final-review framework became available.
  The Tribunal's subsequent constitutional-complaint judgments, including
  SK 7/98 in 1998, document actual use and do not move the start date (S9, S15).
- **(c) Durable party–state integration — legal anchors:** the 1997 Political
  Parties Act's Articles 28–34 created a distinct statutory-activity grant, paid
  in four installments over a Sejm term with annual applications, indexation and
  reporting, separately from candidate/election reimbursement (S9).
- **Effective date and operative evidence:** Article 61 required the first annual
  grants in the **1998 budget**; the Finance Minister issued the payment/forms
  regulation in December 1997 and the recurring statutory-activity system began
  actual payments in **1998** (S9, S18).
- **Durable-integration finding:** beneficiaries were continuing party
  organizations and their ordinary statutory activities, not merely candidates.
  Direction is mixed: rule-based multiparty support and transparency replaced
  discretionary/private capture while parties became durably dependent on public
  finance (S18).

The effective pair is 1997 (a) and 1998 (c), satisfying `1998 - 1997 = 1`.
The formal party statute and Constitution both date to 1997, but the panel code
waits for operative financing in 1998.

### PS-POL-09 — interval [1999,2003], principal panel year 2003

**Confidence: medium-high.** The long formal interval is retained, while the
threshold uses only effective 2002 party finance and effective 2003 inquiry.

- **(c) New durable party-finance relationship — legal anchor:** Article 238 of
  the 12 April 2001 electoral Act replaced the prior finance mechanism with
  larger recurring annual subventions for statutory activity, three-/six-percent
  eligibility, quarterly payment, private-source restrictions, election and
  expert funds, reporting and NEC sanctions (S10, S18).
- **Effective date and operative evidence:** the new post-election payment cycle
  operated in **2002**. NEC-published party financial records show actual 2002
  statutory-activity grants, and the Batory review documents quarterly payments
  and their durable central role in party budgets (S18).
- **Durable-integration finding:** this was a new general regime for permanent
  parties' ordinary activity, not candidate reimbursement. Direction is mixed:
  legal-person donations and opaque private capture were curtailed while
  rule-based state integration and dependence intensified (S18).
- **(a) Parliamentary inquiry/checking — legal anchor:** the 1999 Sejm
  Investigative Committee Act supplied compulsory testimony, documents and
  judicial-type investigative authority (S10).
- **Effective date and operative evidence:** **2003**, when the first Sejm
  committee under this Act was actually established and could exercise the new
  machinery (S19). Enactment in 1999 without a committee is not used as an
  effective structural date.

The effective pair is 2002 (c) and 2003 (a), satisfying `2003 - 2002 = 1`.
A 2001 principal year would incorrectly use the unimplemented 1999 inquiry text.

### PS-POL-10 — interval [2011,2011], principal panel year 2011

**Confidence: high.** Two distinct electoral effects operated in the same
national election; neither rests on a change in seat shares.

- **(a) Electoral administration/checking — legal anchor:** the Electoral Code
  made the NEC and election commissioners permanent electoral bodies and gave
  the NEC appointment of judicial commissioners for fixed five-year terms,
  replacing the prior voivode-linked administrative arrangement (S11, especially
  Articles 151–167).
- **Effective date and operative evidence:** the Code took effect on **1 August
  2011** and the new commissioners and NEC-led structure administered the
  **9 October 2011** election. OSCE/ODIHR documents the 51 commissioners, NEC
  appointment/supervision and impartial professional operation (S20).
- **(b) Direct territorial representation — legal anchor:** the Code replaced
  multi-member Senate districts with **100 single-member territorial
  constituencies**, each voters' district selecting one senator (S11).
- **Effective date and operative evidence:** **9 October 2011**, when senators
  were for the first time selected through those constituencies (S20). This is a
  direct territorial-representation change, not d'Hondt/seat-allocation
  arithmetic.

Both dimensions became effective in 2011. The 2010 subsidy-rate reduction is
excluded as a second dimension and is unnecessary to this episode.

### PS-POL-11 — interval [2015,2016], principal panel year 2016

**Confidence: medium.** The episode detects effective concentration of checking
authority and durable ruling-party capture of public-media appointments. The
confidence reflects contested legality and competing institutional claims, not
absence of documented operation.

- **(c) Party–state relationship — legal anchors:** the interim broadcasting
  amendment, operative **7 January 2016**, terminated existing public-media
  boards and gave the Treasury Minister sole appointment/dismissal authority.
  The National Media Council Act then created a six-year body with three Sejm
  and two presidential appointees and transferred appointment/dismissal of TVP,
  Polish Radio, regional radio and PAP governing boards from the independent
  broadcasting regulator/supervisory arrangements (S12, S21).
- **Effective date and operative evidence:** public-media leadership was actually
  replaced in **2016**, including appointment of former PiS politician Jacek
  Kurski to TVP, and the National Media Council framework began operation on
  **7 July 2016** (S21). Later reporting of ruling-party dominance in public
  media corroborates the capture finding but does not supply the date.
- **Durable-integration finding:** this is sustained ruling-party control over a
  national public apparatus through fixed-term appointment machinery, not a
  claim that every state-owned organization is automatically dimension (c).
- **(a) Separation/concentration of checking — legal anchors:** the 2015 Tribunal
  Act and November/December amendments, the 22 July 2016 replacement Act and
  implementing statutes changed judicial composition, panels, supermajorities,
  case sequencing, publication and presidential selection of Tribunal leadership;
  the 2016 Prosecution Act additionally merged the Prosecutor General with the
  Justice Minister (S12).
- **Effective date and operative evidence:** during **2016** the executive did
  not publish adverse Tribunal judgments, the reconstituted Tribunal operated
  under the new rules, and Julia Przyłębska assumed its presidency in December
  with disputed judges admitted to adjudication. These were operative changes in
  the national check, not merely promulgated text (S22).

The effective pair is January 2016 (c) and 2016 (a), completing in **2016**.
The 2017–2019 judicial and electoral changes consolidate the same checking
dimension and do not generate another episode without a new second dimension.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1946 | PKWN continuity, national referendum and election statutes | No completed two-dimension episode before the 1947 election/constitution; PS-POL-01 uses the operative 1947 pair |
| 1949–1950 | Council of State size and local council/NIK changes | National composition arithmetic and subnational authority; no distinct effective (a)/(b) pair |
| 1954–1956 pre-election | Local-unit reform and discussion of political thaw | Subnational-only change and informal politics; PS-POL-03 begins with the 1956 electoral statute |
| 1960–1961 | Sejm size and Council of State size | Formal composition changes; seat/member arithmetic alone does not establish (a) or (b) |
| 1963–1975 | Local council tenure, territorial reorganization, defense/service and court-level rules | Subnational or administrative changes; no national two-dimension transformation |
| 1976 | PZPR leadership plus NIK/Government Presidium/judicial appointment changes | NIK subordination supplies (a); PZPR control was already operative, so constitutional codification alone does not establish a new effective (c). No second dimension |
| 1976–1980 | NIK subordination then restoration | Repeated changes within (a); the four-year formal span also cannot rescue a 1976/1980 pair |
| 1980–1983 | NIK restoration, Solidarity, martial law, Constitutional/State Tribunals and PRON | NIK, emergency and tribunal changes remain within (a); labor-union pluralism is not automatically party competition, and PRON replaced one PZPR-led umbrella with another without demonstrated new effective (c) |
| 1982–1985 early Constitutional Tribunal endpoint | 1982 constitutional text and 1985 statute before first adjudication | Formal anchor only; PS-POL-04 correctly uses effective first adjudication in 1986 |
| 1986–1988 | Operative Tribunal, 1987 referendum and 1988 Ombudsman | Tribunal and Ombudsman are both checking under (a); referendum access is not automatically independence of representation or ruler control. No second dimension |
| 1987–1989 alternative | Referendum/Ombudsman followed by Round Table | PS-POL-05 is independently complete in 1989; persistence of the earlier check is not a new dimension |
| 1990 local government | Municipal autonomy and local elections | Vertical devolution alone does not change independence of national representation |
| 1990–1992 early/late alternatives | Direct presidency, 1991 open Sejm, Small Constitution | Accepted PS-POL-06 uses effective 1991 (b) and 1992 (a); a 1990-to-1993 pairing would fail `1993 - 1990 = 3` |
| 1993–1994 title-date alternative | 1993 electoral thresholds plus act titled December 1994 | NIK promulgation/effectiveness occurred in 1995; accepted PS-POL-07 uses effective 1995, not the title year |
| 1994–1996 | Citizens' constitutional initiative, referendum and mandate/executive statutes | Direct initiative/access is not automatically (b); mandate rules do not demonstrate independence from party leadership; no new second effective dimension |
| 1997 only | New Constitution and Political Parties Act | Formal enactment alone cannot supply (c); PS-POL-08 waits for actual recurring statutory-activity finance in 1998 |
| 1998–1999 | Overseas-deployment and inquiry/initiative statutes plus existing 1998 finance | 1998 finance already completes PS-POL-08; its persistence is not a new (c), and inquiry implementation only occurred in 2003 |
| 1999–2001 early endpoint | Inquiry Act and 2001 finance statute | Rejected as principal-year dating: no inquiry committee yet operated. PS-POL-09 uses effective 2002 finance and 2003 inquiry |
| 2001 electoral redesign | Constituencies, formulas, thresholds and national list | Formal selection changes qualify as RC-POL-28, but seat/district arithmetic alone does not supply (b); durable finance supplies (c) only |
| 2002 emergency statutes | Martial law, emergency and natural-disaster frameworks | Important formal reserve powers, but no activation or separately instituted operative capacity demonstrated; no structural dimension from text alone |
| 2003–2005 referenda/local elections | General referendum operation and local direct elections | Operation of existing rules and subnational selection; no new two-dimension episode |
| 2006–2009 lustration and candidacy exclusions | Disclosure, lustration findings and criminal-conviction disqualification | Formal national access changes, but individual integrity/eligibility restrictions do not demonstrate opposition exclusion, territorial representation or representatives' party independence under (b) |
| 2009–2010 prosecution separation | Operative separation of Prosecutor General and Justice Minister | Checking change under (a) at most; no distinct new (b), (c), or (d) within the applicable window |
| 2010–2011 subsidy-rate alternative | 2010 rate reduction plus 2011 Electoral Code | Amount adjustment is not a new durable party-finance mechanism; PS-POL-10 instead rests on independently demonstrated 2011 (a)+(b) |
| 2011 seat arithmetic alternative | d'Hondt, thresholds, district magnitudes and gender quota | These are not the (b) basis. PS-POL-10 uses the change to single-member territorial Senate representation; quota/access alone would not suffice |
| 2012–2014 | Technical, local and procedural electoral amendments | No qualifying new effective dimension |
| 2015 only | Tribunal appointment/rule dispute before public-media transfer | Checking/concentration candidate under (a) only; PS-POL-11 completes with operative media capture in 2016 |
| 2016 prosecution/media relabelling | Prosecutor-minister merger and media appointments | Prosecution is additional (a) concentration; media appointment is distinct (c). The two descriptions are not interchanged to manufacture dimensions |
| 2017–2019 | KRS/Supreme Court/common-court changes, NEC and polling-commission redesign | Repeated changes in judicial/electoral checking under (a); no new effective (b) from administration and no new durable (c) after PS-POL-11 |
| Elections and alternation throughout | 1989, 1991 and later competitive elections and government turnover | Corroborate operative institutions only; they neither independently supply dimensions nor move threshold dates |

All remaining windows have at most one supported effective dimension, only
formal/unimplemented text, or an effective gap greater than two years.

## 7. Annual construction and interpretation

`data_clean/regime_structural.csv` contains exactly 75 rows, 1945–2019 inclusive:

- `regime_change = 1` for RC-POL-01 through RC-POL-39, otherwise 0;
- `structural_change = 1` only in the eleven principal years;
- `regime_event_id` carries the sequential annual RC-POL ID, empty in zero years;
- `structural_episode_id` appears only in the principal threshold year.

Thus 1986, although not a formal amendment year, carries PS-POL-04 because that
is when the Tribunal first operated. Conversely, 1997 carries only the formal
new-Constitution event and 1998 carries PS-POL-08 when recurring party finance
became operative. The series records effective changes in specified dimensions,
not scores of democratic quality or claims of institutional completion.

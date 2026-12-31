# Finland (FIN) Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel. CCP supplies candidates only. Inclusion rests on official legal texts and institutional evidence, not CCP labels, economic outcomes, V-Dem, Polity, or CHISOLS. Elections and institutional decisions are used as operative evidence only where expressly identified.

## 1. Continuity and result

FIN is one continuous country throughout 1945–2019. The legal baseline is the 1919 Constitution Act together with the 1928 Parliament Act and the other constitutional acts then in force. The 1995 fundamental-rights reform, the 1990s integration and parliamentary reforms, and the 1999 Constitution, effective 1 March 2000, amend or replace that order without creating a new panel country. Åland's autonomy and municipal or other local-only rules are screened separately from national political rules.

**Counts:** 75 annual rows; **46 RegimeChange years** and **6 StructuralChange episodes**. Formal IDs run RC-FIN-01 through RC-FIN-46 and structural IDs PS-FIN-01 through PS-FIN-06.

- `regime_change = 1` in **1947, 1948, 1949, 1951, 1954, 1955, 1956, 1957, 1966, 1969, 1970, 1971, 1972, 1973, 1975, 1976, 1977, 1978, 1981, 1983, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1997, 1998, 1999, 2000, 2002, 2007, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2017, and 2019**.
- `structural_change = 1` only in **1967, 1975, 1988, 1992, 1996, and 2000**.
- All 75 chronology rows have `ccp_coverage = True`. CCP records **35 amendments and one new constitution**. Thirty CCP-event years are positive here, including years accepted through separate statutes; 1964, 1967, 1979, 1980, 1996, and 2018 are fully excluded. Sixteen CCP non-event years qualify through separate official acts. The other **23 non-event years remain zero**, giving 29 formal-zero years in total.
- The structural series uses effective years rather than formal years. Thus 1967 has no qualifying general formal act but crosses the checking/party-finance threshold; 1996 crosses the EU-checking/direct-representation threshold although the relevant statutes were promulgated in 1994–1995; and the 1999 Constitution is formally coded in 1999 but its operative effects are assessed in 2000.

## 2. Named source register

S1–S2 are the original CCP sources. S3 is the official annual Statute Book screen for all 75 years, including CCP non-event years. S4–S26 supply the original legal texts. Later institutional sources S27–S32 establish operation; they do not independently create formal events.

- **S1 — Comparative Constitutions Project, Chronology v6:** original raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). COW 375, 75 covered years.
- **S2 — Comparative Constitutions Project, Content v3:** original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). All 36 FIN event rows, including non-imputed and imputed rows, were checked; content and imputation fields were navigation aids only.
- **S3 — Finlex annual Statute Book indexes:** [example and index convention for 1945](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1945), with the corresponding `/1946` through `/2019` pages screened for constitutional, national electoral, party registration/finance, ombudsman and parliamentary checking, judicial governance/review, emergency, and substantive parliamentary instruments.
- **S4 — 1947–1951:** [Act 539/1947, military and other national appointments](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1947/539/vertaile-kieliversioita); [Act 775/1948, written ministerial questions](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1948/775/vertaile-kieliversioita); [Acts 619/1948 and 626/1948, pension and Library provisions](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1948/626/vertaile-kieliversioita); [Act 804/1949, Supreme Court appointment and tenure](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1949/804/vertaile-kieliversioita); [Ombudsman instruction 773/1949](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1949/773/vertaile-kieliversioita); [State Auditors' instruction 391/1951](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1951/391/vertaile-kieliversioita).
- **S5 — 1954–1957:** [Act 276/1954, four-year parliamentary terms](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1954/276/vertaile-kieliversioita); [Act 335/1955, participation by citizens abroad](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1955/335/vertaile-kieliversioita); [Act 209/1955, member remuneration](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1955/209/vertaile-kieliversioita); [Act 588/1956, presidential incapacity and succession](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1956/588/vertaile-kieliversioita); [Act 176/1957, Parliamentary Ombudsman selection and powers](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1957/176/vertaile-kieliversioita).
- **S6 — 1964–1967:** [Act 534/1964, order and right to speak](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1964/534/vertaile-kieliversioita); [Act 54/1965, Supreme Court leave-panel quorum](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1965/54/vertaile-kieliversioita); [Act 117/1966, new oral ministerial questions](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1966/117/vertaile-kieliversioita); [Act 518/1967, citizenship by descent](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1967/518/vertaile-kieliversioita).
- **S7 — 1969:** [Act 4/1969, termination of a member's mandate](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1969/4/vertaile-kieliversioita); [Political Parties Act 10/1969, registration, accounts and recurring public activity grants](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1969/10/vertaile-kieliversioita); [Act 341/1969, voting age 20](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1969/341/vertaile-kieliversioita); [Election Act 391/1969](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1969/391/vertaile-kieliversioita); [Act 685/1969, government reports and Foreign Affairs Committee](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1969/685/vertaile-kieliversioita).
- **S8 — 1970–1972:** [Acts 662/1970 and 663/1970, parliamentary approval and the Pay Commission](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1970/663/vertaile-kieliversioita); [Act 19/1971, Deputy Ombudsman](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1971/19/vertaile-kieliversioita); [Act 744/1971, eligibility and military service](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1971/744/vertaile-kieliversioita); [Act 357/1972, voting age 18, electoral exclusions and eligibility](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1972/357/vertaile-kieliversioita); [Act 592/1972, labour policy](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1972/592/vertaile-kieliversioita).
- **S9 — 1973–1978:** [Act 1/1973, grant allocation following party defections](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1973/1/vertaile-kieliversioita); [Decree 27/1973, application, payment, reporting and audit of party grants](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1973/27/vertaile-kieliversioita); [Act 319/1975, party-member candidate ballots, candidate access and election review](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1975/319/vertaile-kieliversioita); [Act 334/1976, Nordic citizens in municipal administration](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1976/334/vertaile-kieliversioita); [Act 455/1976, removal of the age-20 candidacy rule](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1976/455/vertaile-kieliversioita); [Act 490/1977, presidential electors and runoff procedure](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1977/490/vertaile-kieliversioita); [Ombudsman instruction 403/1978, substantive annual reporting and corrective proposals](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1978/403/vertaile-kieliversioita).
- **S10 — 1979–1983:** [Acts 105/1979 and 237/1979, court quorum and terminology](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1979/105/vertaile-kieliversioita); [Act 607/1980, publication and commencement mechanics](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1980/607/vertaile-kieliversioita); [Act 738/1981, 301 presidential electors](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1981/738/vertaile-kieliversioita); [Acts 278/1983 and 279/1983, parliamentary organization and presidential dissolution](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1983/278/vertaile-kieliversioita).
- **S11 — 1984–1986:** [State Auditors' instruction 440/1984](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1984/440/vertaile-kieliversioita); [Act 152/1985, annual government report to Parliament](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1985/152/vertaile-kieliversioita); [Act 754/1986, judicial appointment, tenure and appointment proposals](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1986/754/vertaile-kieliversioita); [Act 763/1986, Pay Commission decisions](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1986/763/vertaile-kieliversioita).
- **S12 — 1987 reform package:** [Act 457/1987, parliamentary immunity](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1987/457/vertaile-kieliversioita); [Act 570/1987 and Act 571/1987, consultative referendums](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1987/570/vertaile-kieliversioita); [Act 573/1987, direct popular presidential vote alongside electors](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1987/573/vertaile-kieliversioita); [Act 575/1987, parliamentary override, confidence and dissolution](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1987/575/vertaile-kieliversioita); [Acts 576/1987 and 577/1987, substantive legislative procedure](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1987/576/vertaile-kieliversioita); [Act 637/1987, judicial appointment proposals](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1987/637/vertaile-kieliversioita).
- **S13 — 1988–1989:** [Act 80/1988, home voting for voters with severe disabilities](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1988/80/vertaile-kieliversioita); [Act 630/1988, State Auditors' expanded support/loan/guarantee audit and information powers](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1988/630/vertaile-kieliversioita); [Act 297/1989, government question hour and reports](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1989/297/vertaile-kieliversioita); [Act 724/1989, eligibility for national legal and other offices](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1989/724/vertaile-kieliversioita).
- **S14 — 1990:** [Act 343/1990, senior executive appointments](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1990/343/vertaile-kieliversioita); [Act 432/1990, direct presidential vote and elector selection](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1990/432/vertaile-kieliversioita); [Act 1056/1990, committees and legislative review](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1990/1056/vertaile-kieliversioita); [Acts 1221/1990, 1222/1990 and 1224/1990, Chancellor/Ombudsman mandates, parliamentary legal review and division of labour](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1990/1222/vertaile-kieliversioita).
- **S15 — 1991:** [Act 548/1991, treaty preparation in the Foreign Affairs Committee](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1991/548/vertaile-kieliversioita); [Act 1074/1991, direct two-round presidential election, two consecutive terms and constrained dissolution](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1991/1074/vertaile-kieliversioita); [Presidential Election Act 1076/1991](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1991/1076/vertaile-kieliversioita); [Acts 1077/1991 and 1078/1991, state finance and parliamentary budget authority](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1991/1077/vertaile-kieliversioita); [Emergency Powers Act 1080/1991, emergency decree authority and immediate parliamentary review](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1991/1080/vertaile-kieliversioita); [Act 1717/1991, aliens in municipal administration](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1991/1717/vertaile-kieliversioita).
- **S16 — 1992:** [Acts 101/1992 and 818/1992, constitutional legislative deferral and exceptions](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1992/818/vertaile-kieliversioita); [Act 205/1992, Finance Committee and service-condition approval](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1992/205/vertaile-kieliversioita); [Act 1418/1992, national appointment rules](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1992/1418/vertaile-kieliversioita).
- **S17 — 1993–1994:** [Act 1116/1993, parliamentary participation in national preparation of international decisions](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1993/1116/vertaile-kieliversioita); [Act 1117/1993, Grand Committee and foreign-relations information](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1993/1117/vertaile-kieliversioita); [Act 1119/1993, allocation of executive decision authority](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1993/1119/vertaile-kieliversioita); [Act 128/1994, Åland autonomy](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1994/128/vertaile-kieliversioita); [Act 1551/1994, advance EU information, committee consideration and parliamentary positions](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1994/1551/vertaile-kieliversioita); [Act 578/1994, one-off EU-accession referendum](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1994/578/vertaile-kieliversioita).
- **S18 — 1995–1996:** [Acts 270/1995 and 271/1995, ministers' interests and parliamentary disclosure](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1995/270/vertaile-kieliversioita); [Act 579/1995, presidential prosecution](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1995/579/vertaile-kieliversioita); [Act 580/1995, member removal](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1995/580/vertaile-kieliversioita); [Act 969/1995, fundamental-rights reform](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1995/969/vertaile-kieliversioita); [Act 970/1995, Constitutional Law Committee review](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1995/970/vertaile-kieliversioita); [Act 272/1995, direct selection of Finland's European Parliament delegation](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1995/272/vertaile-kieliversioita); [Acts 1641/1995 and 1642/1995, national/local franchise rules](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1995/1642/vertaile-kieliversioita); [Act 167/1996, extension of a temporary commencement rule](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1996/167/vertaile-kieliversioita).
- **S19 — 1997–1998:** [Act 198/1997, Chancellor prosecution and national prosecution leadership](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1997/198/vertaile-kieliversioita); [Act 647/1997, judicial appointment proposals](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1997/647/vertaile-kieliversioita); [Act 1113/1997, two Deputy Ombudsmen and High Court of Impeachment](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1997/1113/vertaile-kieliversioita); [Act 480/1998, repeal of Constitution Act section 31](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1998/480/vertaile-kieliversioita); [Election Act 714/1998](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1998/714/vertaile-kieliversioita); [Act 1069/1998, tenure when a national member serves in the European Parliament](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1998/1069/vertaile-kieliversioita).
- **S20 — 1919 baseline and 1999–2000:** [Constitution Act 94-001/1919, baseline sections 2, 27–28 and 36](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1919/94-001/vertaile-kieliversioita); [Constitution 731/1999, especially sections 3, 54–68, 77–80, 106 and 130](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1999/731/vertaile-kieliversioita); [Chancellor of Justice Act 193/2000](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2000/193/vertaile-kieliversioita); [Act 414/2000, candidate election-finance disclosure](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2000/414/vertaile-kieliversioita); [State Auditors' instruction 745/2000](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2000/745/vertaile-kieliversioita); [Parliament's Rules of Procedure 40/2000](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2000/40/vertaile-kieliversioita).
- **S21 — 2002–2005:** [Parliamentary Ombudsman Act 197/2002](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2002/197/vertaile-kieliversioita); [Government Act 175/2003](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2003/175/vertaile-kieliversioita); [Supreme Court Act 665/2005](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2005/665/vertaile-kieliversioita).
- **S22 — 2007:** [Act 596/2007, Audit Committee and National Audit Office information/checking powers](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2007/596/vertaile-kieliversioita); [Act 802/2007, movement/extradition and a Deputy Ombudsman substitute](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2007/802/vertaile-kieliversioita); [Parliament decision 609/2007, substantive audit checking](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2007/609/vertaile-kieliversioita).
- **S23 — 2009–2010:** [Act 273/2009, candidate campaign-finance restrictions and disclosure](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2009/273/vertaile-kieliversioita); [Act 680/2010, party-board residence eligibility](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2010/680/vertaile-kieliversioita); [Act 683/2010, party/affiliate support, public grants, accounts, reporting and audit](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2010/683/vertaile-kieliversioita).
- **S24 — 2011–2012:** [Act 1112/2011, EU membership, emergency review, citizens' initiative and institutional checking](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2011/1112/vertaile-kieliversioita); [Emergency Powers Act 1552/2011](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2011/1552/vertaile-kieliversioita); [Citizens' Initiative Act 12/2012](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2012/12/vertaile-kieliversioita); [Act 372/2012, party registration and removal](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2012/372/vertaile-kieliversioita).
- **S25 — 2013–2015:** [Act 495/2013, national preventive mechanism with inspection, information and recommendation powers](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2013/495/vertaile-kieliversioita); [Act 1213/2013, European electoral eligibility](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2013/1213/vertaile-kieliversioita); [Acts 674/2014 and 675/2014, court review of Ombudsman/Chancellor guilt findings](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2014/674/vertaile-kieliversioita); [Acts 1688/2015 and 1196/2015, party registration/removal, support accounting and audit](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2015/1688/vertaile-kieliversioita); [Act 374/2015, disability-convention monitoring](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2015/374/vertaile-kieliversioita).
- **S26 — 2016–2019:** [Act 939/2017, postal voting from abroad](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2017/939/vertaile-kieliversioita); [Act 817/2018, privacy and communications secrecy](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2018/817/vertaile-kieliversioita); [Act 1223/2018, electoral-register administration](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2018/1223/vertaile-kieliversioita); [Act 436/2019, citizens'-initiative responsible persons, support collection and approved systems](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2019/436/vertaile-kieliversioita); [Acts 1132/2019 and 1276/2019, electoral administration and European-initiative consequential amendments](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2019/1276/vertaile-kieliversioita).
- **S27 — Party-finance operation:** [Government proposal HE 8/2000, official history of the 1967 appropriation and the 1969 statutory/decree framework](https://www.finlex.fi/api/media/government-proposal/716772/mainPdf/main.pdf?timestamp=2000-02-24T22%3A00%3A00.000Z); [Finnish Government, annual subsidies for parties' political activities](https://valtioneuvosto.fi/en/prime-minister-s-office/finance/party-subsidies); S7, S9.
- **S28 — Parliamentary-election operation:** [Statistics Finland, parliamentary-election records including the September 1975 election](https://stat.fi/til/evaa/2003/index_en.html); [Statistics Finland, long-run official election series](https://stat.fi/til/evaa/2015/evaa_2015_2015-04-30_tie_001_en.html); S9.
- **S29 — Presidential-election operation:** [Statistics Finland, 1988 mixed direct/elector system and the 1991 direct-vote reform used in 1994](https://stat.fi/til/pvaa/2018/pvaa_2018_2018-04-03_laa_001_en.html); S12, S15.
- **S30 — EU checking and direct European representation:** [Parliament, institutional history of the Grand Committee and the 2000 reform](https://www.eduskunta.fi/en/parliament-and-its-activities/brief-history-of-parliament); [Parliament, Grand Committee's operative EU function](https://www.eduskunta.fi/en/members-and-parliamentary-bodies/committees/grand-committee); [Statistics Finland, first Finnish European Parliament election in 1996](https://stat.fi/tk/he/vaalit/vaalit96euro/index_en.html); S17, S18.
- **S31 — 2000 constitutional operation and delayed court review:** [Parliament, new Constitution enhancing Parliament and providing for election of the Prime Minister](https://www.eduskunta.fi/en/parliament-and-its-activities/brief-history-of-parliament); [OECD, the 1999 Constitution's shift to parliamentary government from 2000](https://www.oecd.org/en/publications/constitutions-in-oecd-countries-a-comparative-study_ccb3ca1b-en/full-report/component-8.html); [Supreme Court KKO 2004:26, actual application of section 106](https://www.finlex.fi/fi/oikeuskaytanto/korkein-oikeus/ennakkopaatokset/2004/26); S20.
- **S32 — Ombudsman operation:** [Parliamentary Ombudsman, designation and operation as the National Preventive Mechanism from 7 November 2014](https://www.oikeusasiamies.fi/en/opcat-the-national-preventive-mechanism); [Ombudsman, disability-rights monitoring and own-initiative inspections](https://www.oikeusasiamies.fi/en/the-rights-of-persons-with-disabilities); S25.

## 3. National-scope application and dating

RegimeChange requires a new general rule directly governing national political access or authority. Accepted components include national voting and candidacy, party registration and finance, selection and tenure of national officers, judicial appointment and accountability, ombudsman and legislative audit, emergency/decree authority, and substantive parliamentary checking. Åland-only autonomy, municipal suffrage or administration, Sámi cultural autonomy, rights and socioeconomic policy alone, ordinary court organization/procedure, technical election administration, routine ministry organization, individual succession or appointments, annual appropriations without a new general mechanism, and failed proposals are excluded. Mixed years are accepted only through an independently qualifying national component.

Formal years use promulgation under Finland's constitutional dating practice. Formal entry into force is retained separately. Constitution 731/1999 is therefore RC-FIN-34 in **1999**, while section 130's **1 March 2000** commencement controls structural analysis. StructuralChange requires different dimensions with `effective_end - effective_start <= 2`. Franchise expansion alone, seat/elector arithmetic, party shares, ordinary elections, and persistence do not qualify. Candidate-selection rules qualify only through changed party dependence. Party–state financing requires continuing organizations, recurring ordinary support, a durable institutional rule, and actual payments or audit.

## 4. Accepted formal-event ledger

“Non-event” means CCP records no constitutional event; the listed official act independently qualifies. Multiple acts in one year collapse to one annual ID.

| ID | Year | CCP status | Qualifying act(s) and national content | Sources |
|---|---:|---|---|---|
| RC-FIN-01 | 1947 | Amendment, evntid 390 | Act 539/1947 allocates military and other national appointment authority to the President and specifies the relevant special appointment regimes. | S1, S2, S4 |
| RC-FIN-02 | 1948 | Amendment, evntid 391 | Act 775/1948 creates a general written-question rule requiring ministers to answer or explain refusal within 30 days. Acts 619 and 626 concern pension/Library administration and are not needed. | S1, S2, S4 |
| RC-FIN-03 | 1949 | Non-event | Act 804/1949 changes Supreme Court appointment, temporary judicial appointments, qualifications and retirement tenure. | S1, S4 |
| RC-FIN-04 | 1951 | Non-event | State Auditors' instruction 391/1951 supplies general legality/expediency audit, inspection, information and reporting authority. | S1, S4 |
| RC-FIN-05 | 1954 | Amendment, evntid 2244 | Act 276/1954 changes national parliamentary elections and terms from three to four years. | S1, S2, S5 |
| RC-FIN-06 | 1955 | Amendment, evntid 392 | Act 335/1955 authorizes a general statutory channel for citizens abroad to participate in parliamentary elections. | S1, S2, S5 |
| RC-FIN-07 | 1956 | Amendment, evntid 393 | Act 588/1956 establishes general presidential incapacity, permanent-vacancy succession and acting-authority rules. | S1, S2, S5 |
| RC-FIN-08 | 1957 | Amendment, evntid 394 | Act 176/1957 fixes Ombudsman selection/term and confirms attendance, information, prosecution and annual-report powers. | S1, S2, S5 |
| RC-FIN-09 | 1966 | Amendment, evntid 2246 | Act 117/1966 creates oral parliamentary questions to ministers, including answers and supplementary questions. | S1, S2, S6 |
| RC-FIN-10 | 1969 | Amendment, evntid 2248 | Act 4 changes member-removal rules; Act 10 creates party registration, accounting and recurring public activity grants; Act 341 lowers national voting age; Acts 391 and 685 replace electoral selection and parliamentary checking rules. | S1, S2, S7 |
| RC-FIN-11 | 1970 | Amendment, evntid 2249 | Acts 662/1970 and 663/1970 create parliamentary monitoring/approval of public-service agreements and a Pay Commission with reporting and decision authority. | S1, S2, S8 |
| RC-FIN-12 | 1971 | Amendment, evntid 2250 | Act 19 creates the Deputy Ombudsman and vacancy arrangements; Act 744 changes national candidacy and military-service ineligibility. | S1, S2, S8 |
| RC-FIN-13 | 1972 | Amendment excluded; separate statute accepted | CCP's Act 592 concerns labour policy. Act 357 independently lowers national voting age to 18 and changes electoral exclusion and eligibility rules. | S1, S2, S8 |
| RC-FIN-14 | 1973 | Non-event | Act 1 changes recurring party-grant allocation after defections; Decree 27 replaces the general grant application, payment, reporting and audit rules. | S1, S9, S27 |
| RC-FIN-15 | 1975 | Non-event | Act 319/1975 requires secret, equal party-member candidate ballots, limits leadership override to one-quarter, regulates independent candidate associations, and expands electoral review. | S1, S9, S28 |
| RC-FIN-16 | 1976 | Amendment excluded; separate statute accepted | CCP's Act 334 concerns Nordic citizens in municipal administration. Act 455 independently removes the separate age-20 national candidacy requirement. | S1, S2, S9 |
| RC-FIN-17 | 1977 | Amendment, evntid 2252 | Act 490 changes national presidential elector selection dates and repeated/runoff voting rules. | S1, S2, S9 |
| RC-FIN-18 | 1978 | Non-event | Instruction 403 requires the Ombudsman to identify legal deficiencies and unclear/conflicting rules and to propose corrections in the annual parliamentary report. | S1, S9 |
| RC-FIN-19 | 1981 | Amendment, evntid 1427 | Act 738 changes the composition of the national presidential electoral college to 301 electors. This is formal composition, not a structural dimension. | S1, S2, S10 |
| RC-FIN-20 | 1983 | Amendment, evntid 2255 | Acts 278 and 279 replace substantive parliamentary selection, committee, legislative, review, session and presidential-dissolution rules. | S1, S2, S10 |
| RC-FIN-21 | 1985 | Amendment, evntid 2256 | Act 152 requires an annual government report on action taken on parliamentary decisions and significant administration/foreign relations. | S1, S2, S11 |
| RC-FIN-22 | 1986 | Amendment, evntid 2257 | Act 754 changes judicial appointment proposals, qualifications and retirement/tenure; Act 763 changes parliamentary Pay Commission approval authority. | S1, S2, S11 |
| RC-FIN-23 | 1987 | Amendment, evntid 2258 | Acts 457, 570–577, 637 and related instruments change parliamentary immunity, referendum access, presidential selection, legislative override, confidence/dissolution, emergency legislation and judicial appointment. | S1, S2, S12 |
| RC-FIN-24 | 1988 | Non-event | Act 80 creates home voting for severely disabled voters; Act 630 expands national audit to support, loans, guarantees and recipients, with information powers. | S1, S13 |
| RC-FIN-25 | 1989 | Amendment, evntid 2259 | Act 297 creates a general government question hour and committee processing of reports; Act 724 changes eligibility for national legal and other offices. | S1, S2, S13 |
| RC-FIN-26 | 1990 | Amendment, evntid 1428 | Acts 343, 432 and 1056 change executive appointment, presidential selection and parliamentary committees; Acts 1221–1224 change Chancellor/Ombudsman oversight and parliamentary legal review. | S1, S2, S14 |
| RC-FIN-27 | 1991 | Amendment, evntid 2260 | Acts 1074–1078 create direct two-round presidential election, two consecutive terms, constrained dissolution and new budget/checking rules; Act 1080 replaces emergency authority and immediate parliamentary review; Act 548 changes treaty checking. | S1, S2, S15 |
| RC-FIN-28 | 1992 | Amendment, evntid 1572 | Acts 101, 205, 818 and 1418 change constitutional legislative deferral, Finance Committee approval and national appointment rules. | S1, S2, S16 |
| RC-FIN-29 | 1993 | Amendment, evntid 2261 | Acts 1116–1119 create parliamentary participation in international/EU preparation, Grand Committee checking and new executive decision allocation. | S1, S2, S17 |
| RC-FIN-30 | 1994 | Amendment excluded; separate statute accepted | Act 128 is Åland-only. Act 1551 independently creates advance EU information, committee consideration and parliamentary position/checking rules. | S1, S2, S17, S30 |
| RC-FIN-31 | 1995 | Amendment; qualifying components separately identified | Acts 270–271 require ministerial interest disclosure and parliamentary debate; Acts 579, 580 and 970 change presidential prosecution, member removal and constitutional review; Acts 272 and 1642 change European/national selection and franchise. Act 969's rights content alone is not needed. | S1, S2, S18 |
| RC-FIN-32 | 1997 | Amendment, evntid 2264 | Act 198 changes national prosecution and Chancellor authority; Act 647 changes judicial appointment; Act 1113 creates two Deputy Ombudsmen and changes High Court accountability. | S1, S2, S19 |
| RC-FIN-33 | 1998 | Amendment; separate statutes also qualify | Election Act 714 replaces national electoral selection and review; Act 1069 changes national-member tenure during European service. Act 480 is not needed to establish the annual event. | S1, S2, S19 |
| RC-FIN-34 | 1999 | New, evntid 395 | Constitution 731/1999 replaces the constitutional order, national selection/tenure, executive-legislative authority, checking and judicial rules. Formal year is promulgation, 1999; commencement is 2000. | S1, S2, S20, S31 |
| RC-FIN-35 | 2000 | Non-event | Act 193 reorganizes Chancellor legality checking; Act 414 creates candidate election-finance disclosure; the State Auditors' instruction and parliamentary rules implement substantive checking. | S1, S20 |
| RC-FIN-36 | 2002 | Non-event | Act 197 replaces the Parliamentary Ombudsman's general complaint, own-initiative, inspection, information, prosecution and reporting powers. | S1, S21 |
| RC-FIN-37 | 2007 | Amendment, evntid 3889 | Act 596 strengthens Audit Committee/National Audit Office checking and information access; Act 802 creates a Deputy Ombudsman substitute rule in addition to rights content. Decision 609 supplies implementing parliamentary audit rules. | S1, S2, S22 |
| RC-FIN-38 | 2009 | Non-event | Act 273 replaces candidate campaign-finance rules with general restrictions, donor identification and disclosure obligations in national elections. | S1, S23 |
| RC-FIN-39 | 2010 | Non-event | Act 680 sets party-board residence eligibility; Act 683 creates general party/affiliate support, public-grant, accounting, disclosure and audit rules. | S1, S23 |
| RC-FIN-40 | 2011 | Amendment, evntid 3890 | Act 1112 creates citizens' initiative access and changes EU, emergency and institutional checks; Act 1552 replaces the Emergency Powers Act and its parliamentary/judicial controls. | S1, S2, S24 |
| RC-FIN-41 | 2012 | Non-event | Act 12 supplies the operative general citizens'-initiative mechanism; Act 372 changes party-registration supporters and removal rules. | S1, S24 |
| RC-FIN-42 | 2013 | Non-event | Act 495 creates the national preventive mechanism with inspection, confidential-interview, information and recommendation powers; Act 1213 changes European electoral eligibility. | S1, S25, S32 |
| RC-FIN-43 | 2014 | Non-event | Acts 674 and 675 create judicial review of Ombudsman/Chancellor findings that include criminal guilt, a direct accountability/checking rule. | S1, S25 |
| RC-FIN-44 | 2015 | Non-event | Acts 1688 and 1196 change party registration/removal, support reporting and mandatory audit; Act 374 adds disability-convention monitoring to the Ombudsman's national checking functions. | S1, S25, S32 |
| RC-FIN-45 | 2017 | Non-event | Act 939 creates a general postal-voting channel for citizens abroad and other voters remaining abroad throughout advance voting and election day. | S1, S26 |
| RC-FIN-46 | 2019 | Non-event | Act 436 changes the general national citizens'-initiative mechanism, including five responsible persons, support collection and approved electronic systems. | S1, S26 |

All other years have `regime_change = 0`.

## 5. Complete CCP-event disposition

| CCP year/event | Disposition |
|---|---|
| 1947 amendment, evntid 390 | **Accepted — RC-FIN-01:** national appointment authority. |
| 1948 amendment, evntid 391 | **Accepted — RC-FIN-02:** written ministerial questions; pension/Library components excluded. |
| 1954 amendment, evntid 2244 | **Accepted — RC-FIN-05:** four-year parliamentary term. |
| 1955 amendment, evntid 392 | **Accepted — RC-FIN-06:** national voting by citizens abroad; remuneration Act 209 excluded. |
| 1956 amendment, evntid 393 | **Accepted — RC-FIN-07:** presidential incapacity and succession. |
| 1957 amendment, evntid 394 | **Accepted — RC-FIN-08:** Ombudsman selection and checking. |
| 1964 amendment, evntid 2245 | **Excluded:** Act 534 changes speaking order and short replies, routine parliamentary procedure without a new substantive checking capacity. |
| 1966 amendment, evntid 2246 | **Accepted — RC-FIN-09:** new oral ministerial questions. |
| 1967 amendment, evntid 2247 | **Excluded formally:** Act 518 concerns citizenship by descent. The initial 1967 party appropriation is operative evidence for PS-FIN-01, not a new general formal act. |
| 1969 amendment, evntid 2248 | **Accepted — RC-FIN-10:** party registration/finance, franchise, member tenure, electoral and parliamentary rules. |
| 1970 amendment, evntid 2249 | **Accepted — RC-FIN-11:** parliamentary agreement approval and Pay Commission. |
| 1971 amendment, evntid 2250 | **Accepted — RC-FIN-12:** Deputy Ombudsman and candidacy. |
| 1972 amendment, evntid 1425 | **CCP labour content excluded; separate Act 357 accepted — RC-FIN-13.** |
| 1976 amendment, evntid 2251 | **CCP municipal/Nordic content excluded; separate Act 455 accepted — RC-FIN-16.** |
| 1977 amendment, evntid 2252 | **Accepted — RC-FIN-17:** presidential elector/runoff selection. |
| 1979 amendment, evntid 2253 | **Excluded:** Act 105 concerns Supreme Court quorum and Act 237 updates employment-contract terminology; neither supplies a new national political rule. |
| 1980 amendment, evntid 2254 | **Excluded:** Act 607 supplies publication/default-commencement mechanics, not substantive national access or authority. |
| 1981 amendment, evntid 1427 | **Accepted — RC-FIN-19:** electoral-college composition; arithmetic excluded from structural coding. |
| 1983 amendment, evntid 2255 | **Accepted — RC-FIN-20:** parliamentary and presidential authority. |
| 1985 amendment, evntid 2256 | **Accepted — RC-FIN-21:** annual government reporting. |
| 1986 amendment, evntid 2257 | **Accepted — RC-FIN-22:** judicial governance and parliamentary approval. |
| 1987 amendment, evntid 2258 | **Accepted — RC-FIN-23:** multiple national access, selection and authority reforms. |
| 1989 amendment, evntid 2259 | **Accepted — RC-FIN-25:** parliamentary question hour and national-office eligibility. |
| 1990 amendment, evntid 1428 | **Accepted — RC-FIN-26:** presidential/executive selection and legality checking. |
| 1991 amendment, evntid 2260 | **Accepted — RC-FIN-27:** direct presidential selection, term limit, budget and emergency checking. |
| 1992 amendment, evntid 1572 | **Accepted — RC-FIN-28:** legislative, Finance Committee and appointment rules. |
| 1993 amendment, evntid 2261 | **Accepted — RC-FIN-29:** international/EU parliamentary checking and executive allocation. |
| 1994 amendment, evntid 2262 | **CCP Act 128 is Åland-only; separate Act 1551 accepted — RC-FIN-30.** |
| 1995 amendment, evntid 1429 | **Accepted — RC-FIN-31:** national checking, electoral and accountability components; rights alone in Act 969 not needed. |
| 1996 amendment, evntid 2263 | **Excluded:** Act 167 only extends the application period of a temporary parliamentary commencement rule. |
| 1997 amendment, evntid 2264 | **Accepted — RC-FIN-32:** prosecution, judicial appointment and Ombudsman/High Court accountability. |
| 1998 amendment, evntid 2265 | **Accepted — RC-FIN-33:** replacement Election Act and national-member tenure independently qualify; Act 480 is not needed. |
| 1999 new, evntid 395 | **Accepted — RC-FIN-34:** promulgated 1999, effective 1 March 2000. |
| 2007 amendment, evntid 3889 | **Accepted — RC-FIN-37:** audit checking and Deputy Ombudsman substitute; rights-only content not needed. |
| 2011 amendment, evntid 3890 | **Accepted — RC-FIN-40:** citizens' initiative and national institutional checks. |
| 2018 amendment, evntid 10202, imputed content | **Excluded:** Act 817 changes privacy and communications-secrecy rules without direct national access or checking change. |

The **23 covered non-event years remaining zero** are 1945–1946, 1950, 1952–1953, 1958–1963, 1965, 1968, 1974, 1982, 1984, 2001, 2003–2006, 2008, and 2016. Sixteen other non-event years are positive through the acts in the ledger.

## 6. Additional non-CCP candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1945–1946 elections and government formation | Operation of existing rules and individual alternation; no qualifying new general rule identified. |
| 1948 Acts 619 and 626 | Pension and Library administration, excluded; Act 775 supplies the qualifying year. |
| 1949 Ombudsman instruction 773 | Pay and leave only, excluded; Act 804 supplies judicial-governance content. |
| 1950–1953 Bank and administrative instruments | Routine administration; only the 1951 State Auditors' general checking instruction qualifies. |
| 1965 Act 54 | Supreme Court leave-panel quorum and ordinary judicial procedure, excluded. |
| 1967 initial party appropriation | Annual appropriation is not treated as a general formal act. Its actual recurring operation is considered separately under structural dimension (c). |
| 1973 Act 808 | Constituency-boundary maintenance, excluded; party-grant Act 1 and Decree 27 qualify independently. |
| 1975 Act 319 | Accepted through candidate selection and review, not its extensive polling-place/register administration. |
| 1978 Act 967 | Advance-voting dates and places, technical administration; the Ombudsman reporting rule qualifies independently. |
| 1979–1980 CCP amendments | Court quorum, terminology and publication mechanics, excluded as detailed above. |
| 1984 instruction 440 | Staffing, report timing and internal audit organization without a demonstrated new general checking authority, excluded. |
| 1988 Act 80 | Accepted as a new general home-voting access channel; Act 630 independently qualifies through audit authority. |
| 1994 Act 128 and Act 578 | Åland-only autonomy excluded. The one-off EU referendum applies the existing 1987 consultative mechanism and is not a new general rule; Act 1551 qualifies through EU checking. |
| 1995 Acts 969 and 973 | Fundamental rights and Sámi cultural autonomy alone excluded; the year qualifies through national electoral, accountability and checking acts. |
| 1996 Act 169 | Temporary parliamentary-election administration excluded; Act 167 is also excluded. The 1996 European election is operative evidence only. |
| 2001 candidate-finance and judicial-service amendments | Amount/service-condition adjustments without a new general political mechanism, excluded. |
| 2003 Government Act 175 | Ministry inventory and constitutional restatement, including the existing EU-coordination rule, excluded as routine administration/implementation. |
| 2004–2006 electoral and Supreme Court measures | Constituency/register administration, technical changes and ordinary court organization/procedure excluded; Act 665/2005 does not create a new national checking allocation. |
| 2008–2010 candidate/party finance | 2008 amount/form changes excluded. The 2009 replacement candidate-finance regime and 2010 general party-support/accounting regime qualify. |
| 2013 electoral Acts 271 and 496 | Constituency and polling administration excluded; Act 495 and the substantive eligibility change in Act 1213 qualify. |
| 2014–2015 Ombudsman/Chancellor measures | The 2014 judicial-review rule and 2015 disability-monitoring mandate qualify; routine commencement/administration do not independently qualify. |
| 2016 electoral and judicial amendments | Polling/register administration and ordinary judicial organization, excluded. |
| 2018 Acts 817 and 1223 | Privacy/communications rights and electoral-register administration excluded; no separate qualifying national political act established. |
| 2019 Acts 1132 and 1276 | Technical electoral and European-initiative consequential amendments excluded; Act 436 independently changes the national initiative mechanism. |
| Ordinary elections, appointments, judgments, government formation and failed proposals throughout | Operate existing rules or never enact a rule. They are used only as expressly identified operative evidence. |

## 7. Accepted StructuralChange episodes

### PS-FIN-01 — process [1966,1969], principal year 1967

**Effective pair: (a) 1966 + (c) 1967. Confidence: medium. Direction: new parliamentary questioning alongside durable multiparty integration into public finance.**

- **(a) Parliamentary checking — anchor:** Act 117/1966 creates oral questions to ministers, mandatory answers and supplementary questions (S6).
- **Effective evidence:** the new general capacity commenced on **1 May 1966**, immediately authorizing a form of parliamentary checking distinct from the existing written-question rule (S6).
- **(c) Permanent party–state finance — anchor:** Parliament's 1967 budget decision introduced direct support for continuing party organizations and parliamentary groups; Act 10/1969 section 9 and Decree 97/1969 then supplied the general statutory/administrative rule (S7, S27).
- **Effective evidence:** official proposal HE 8/2000 records that the 1967 appropriation produced the new support, and Government records establish annual subsidies for parties' ordinary political activities. Beneficiaries were continuing organizations, support concerned recurring activity, the mechanism endured through the 1969 statute/decree, and actual budget operation began in 1967 (S27).
- **Window:** `1967-1966 = 1`.

**Review alternative:** if dimension (c) is dated only when the general statute commenced in 1969, it cannot pair with 1966 and this episode fails. The retained code uses the documented initial 1967 appropriation and operation, while the annual appropriation remains excluded from RegimeChange.

### PS-FIN-02 — process [1973,1975], principal year 1975

**Effective pair: (c) 1973 + (b) 1975. Confidence: medium-high. Direction: changed recurring party finance alongside greater member control over national candidates.**

- **(c) Party–state financing — anchor:** Act 1/1973 requires recurring grant shares to be recalculated after qualifying parliamentary defections; Decree 27/1973 replaces application, payment, reporting and audit rules (S9).
- **Effective evidence:** the Act commenced on **8 January 1973** and the Decree created an operating payment and audit cycle. This is a durable change in the relationship between continuing parties, their parliamentary representatives and public support, not a one-off campaign grant (S9, S27).
- **(b) Candidate independence — anchor:** Act 319/1975 requires secret and equal party-member ballots, candidate selection by vote order, and limits party boards' override to one-quarter of nominees (S9).
- **Effective evidence:** the Act commenced on **1 June 1975** and governed candidate selection for the **21–22 September 1975** national election (S28). The rule changes representatives' dependence on party leadership, not seat totals or party shares.
- **Window:** `1975-1973 = 2`.

**Review sensitivity:** treating the 1973 defection-recalculation rule as only an amount revision would remove dimension (c) and defeat the episode. The retained interpretation rests on its general, durable reallocation rule and operating payment/audit mechanism.

### PS-FIN-03 — process [1987,1988], principal year 1988

**Effective pair: (a) 1987 + (d) 1988. Confidence: high. Direction: stronger parliamentary authority and new direct electoral control over presidential continuity.**

- **(a) Legislative checking — anchor:** Act 575/1987 allows Parliament to make a law effective without presidential confirmation by reapproval, and changes confidence, dissolution and conditional-budget authority (S12).
- **Effective evidence:** these self-executing parliamentary capacities commenced on **1 July 1987**, changing the legal allocation between President and Parliament (S12).
- **(d) Electoral control of the executive — anchor:** Act 573/1987 introduces a direct popular presidential vote alongside election of the electoral college; a majority in the direct vote elects the President without the former elector-only process (S12).
- **Effective evidence:** the **1988** presidential election actually used the mixed direct/elector system, as documented by Statistics Finland (S29).
- **Window:** `1988-1987 = 1`.

**Alternative endpoint 1987:** immediate legal commencement of Act 573 would support 1987. The principal year uses demonstrated operation in the 1988 election.

### PS-FIN-04 — process [1991,1994], principal year 1992

**Effective pair: (d) 1991 + (a) 1992. Confidence: high. Direction: direct electoral control and a new presidential term limit followed by effective parliamentary budget/emergency checking.**

- **(d) Control of rulers — anchor:** Act 1074/1991 replaces the mixed system with direct two-round presidential election, bars more than two consecutive terms, and requires a reasoned Prime Ministerial initiative for dissolution (S15).
- **Effective evidence:** the Act commenced on **1 October 1991**; the term limit immediately changed legal capacity, and the direct two-round rule was actually used in **1994** (S15, S29).
- **(a) Parliamentary checking — anchor:** Acts 1077/1991 and 1078/1991 replace state-finance and parliamentary budget/Finance Committee rules; Act 1080/1991 separately requires emergency decrees to be submitted immediately to Parliament and permits parliamentary termination (S15).
- **Effective evidence:** the budget rules commenced on **1 March 1992** and governed the operating budget cycle; the emergency framework created an immediately available checking allocation (S15).
- **Window:** `1992-1991 = 1`.

**Alternative endpoint 1994:** requiring first direct-election operation would move the second dimension to 1994, still satisfying `1994-1992 = 2`. The principal year uses the term limit's self-executing 1991 commencement and the 1992 budget change.

### PS-FIN-05 — process [1994,1996], principal year 1996

**Effective pair: (a) 1995 + (b) 1996. Confidence: medium-high. Direction: operative EU parliamentary checking and a new direct channel of European representation.**

- **(a) EU parliamentary checking — anchor:** Act 1551/1994 requires advance EU information, committee consideration and positions, with continuing consideration until EU decision (S17).
- **Effective evidence:** the Act commenced on **1 January 1995** upon EU membership; Parliament's institutional history records the Grand Committee's evolution into its EU committee, and its official function confirms operation of this checking capacity (S30).
- **(b) Direct representative channel — anchor:** Act 272/1995 establishes direct national selection of Finland's European Parliament delegation, including party/candidate access and preference choice (S18).
- **Effective evidence:** Finnish voters directly elected the delegation for the first time in **1996**, documented by Statistics Finland (S30).
- **Window:** `1996-1995 = 1`.

**Review alternative:** if the European Parliament is not treated as an independent representative channel, dimension (b) and the episode fail. The code rests on the new direct representative relationship, not delegation size or party shares.

### PS-FIN-06 — process [1999,2000], principal year 2000

**Effective pair: (a) 2000 + (d) 2000. Confidence: medium. Direction: constrained executive lawmaking alongside parliamentary selection/control of the executive.**

- **(a) Executive-legislative allocation — anchor:** Constitution 731/1999 sections 3 and 77–80 replace the prior presidential residual decree authority with a rule-of-law allocation in which Parliament legislates and presidential/government/ministerial decrees require constitutional or statutory authority with a precisely limited scope (S20).
- **Effective evidence:** section 130 brought this self-executing allocation into operation on **1 March 2000**; the official parliamentary history confirms the new Constitution's enhanced parliamentary role (S31). This is a changed lawmaking capacity, not the later routine use of section 106.
- **(d) Control of rulers — anchor:** sections 60–68 provide for Parliament's election of the Prime Minister, government confidence and parliamentary participation in government formation, and constrain dissolution through a reasoned Prime Ministerial proposal; these replace the President's former discretion in executive selection and dissolution (S20).
- **Effective evidence:** the new rules became operative on **1 March 2000** and immediately governed executive continuity; Parliament's institutional account and the OECD institutional review document the operative shift to parliamentary government (S31).
- **Window:** `2000-2000 = 0`.

**Review alternative:** if the decree allocation and executive-selection changes are treated as two descriptions of one parliamentary transformation, or if (a) is required to have separate post-commencement organizational evidence, the episode fails. The first Supreme Court application of section 106 in **KKO 2004:26** cannot rescue the pair because `2004-2000 = 4` (S31).

## 8. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1957 | Judicial appointment, audit, parliamentary terms, citizens abroad, presidential succession, Ombudsman | Predominantly dimension (a). Franchise expansion alone is not (b), and general succession is not a new capacity to control rulers. No two-dimension pair. |
| 1964–1972 as a rolling sequence | Speaking procedure, oral questions, party subsidies, Party Act, voting age, Pay Commission | PS-FIN-01 uses (a) 1966 + (c) 1967. The 1969 statute consolidates rather than restarts that transformation; voting-age expansion is not (b), and other checking remains (a). |
| 1973–1975 as finance-only arithmetic | Defection-based grant recalculation and member candidate ballots | PS-FIN-02 is retained only because the finance rule is durable and the candidate rule changes party dependence. Amount or seat arithmetic alone would fail. |
| 1976–1983 | Candidacy age, elector/runoff procedure, Ombudsman reporting, 301 electors, parliamentary reform | Access and selection refinements do not independently establish (b); elector arithmetic is excluded; checking changes remain (a). PS-FIN-02 is not recycled. |
| 1984–1990 | Government reporting, judicial appointments, referendum, direct presidential vote, audit, question hour | PS-FIN-03 uses (a) 1987 + (d) 1988. Referendum access is not relabelled as another dimension, and repeated checking is not used for another episode. |
| 1991–1994 alternative dating | Direct election, term limit, budget and emergency checking | PS-FIN-04 uses (d) 1991 + (a) 1992. Election-first interpretation supports the stated 1994 alternative, not an additional event. |
| 1993–1998 | EEA/EU checking, Åland autonomy, 1994 election, prosecution/Ombudsman changes, MEP tenure | PS-FIN-05 uses (a) 1995 + (b) 1996. Åland is subnational; 1994 presidential operation belongs to the prior transformation; prosecution/Ombudsman changes repeat (a); MEP tenure does not independently change representative independence. |
| 1999–2004 | New Constitution, candidate disclosure, Ombudsman replacement, first section 106 case | PS-FIN-06 uses two independently effective 2000 changes. Candidate disclosure is not durable public finance; Ombudsman changes repeat (a); the 2004 court case is four years after 2000 and supplies no new episode. |
| 2005–2010 | Supreme Court replacement, audit reform, candidate and party finance | Court organization is excluded; audit remains (a); disclosure/accounting does not establish new durable public financing under (c). No pair. |
| 2011–2015 | Emergency Act, citizens' initiative, party registration, preventive monitoring, judicial review | Emergency and monitoring are (a). Initiative access is not a change in representatives' independence under (b), and party registration/accounting does not establish new party–state financing under (c). No valid pair. |
| 2016–2019 | Electoral administration, postal voting, privacy, initiative amendments | Franchise/access channels alone do not supply (b), privacy is excluded, and no different new effective dimension is demonstrated. |

All remaining windows have at most one supported new dimension, repeated dimension (a), access without changed representative independence, excluded local/policy content, delayed operation outside the permitted window, or persistence of an earlier transformation.

## 9. Annual-file construction and interpretation

`data_clean/regime_structural.csv` contains the FIN rows with exactly the six required columns in order: `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.

- 75 ordered FIN rows, 1945–2019, with no duplicates;
- `regime_change = 1` for RC-FIN-01 through RC-FIN-46, otherwise 0;
- `structural_change = 1` only for PS-FIN-01 through PS-FIN-06 in their principal years;
- formal and structural IDs are sequential and blank in corresponding zero rows;
- multiple acts in a year collapse into one annual formal ID;
- structural effective pairs satisfy `end-start <= 2`.

Formal one marks a new national rule. Structural one marks the second effective dimension of a specific episode, not promulgation or later persistence. In particular, 1967 and 1996 have `regime_change = 0` and `structural_change = 1`; the 1999 Constitution is a formal event in 1999 but its structural assessment uses 2000.

### Review-sensitive judgments

1. **PS-FIN-01 (1967):** the initial appropriation's actual recurring operation supplies (c), while the general 1969 statute supplies subsequent legal consolidation. Dating (c) only to 1969 defeats the episode. Formal coding remains zero in 1967 because the appropriation is not a general act.
2. **PS-FIN-02 (1975):** the 1973 defection-recalculation rule is treated as a durable party-finance change rather than an amount revision; the 1975 member-ballot rule changes party dependence and operated in that year's election.
3. **PS-FIN-03 (1988):** the principal year uses actual mixed direct/elector operation; immediate 1987 legal commencement is the alternative.
4. **PS-FIN-04 (1992):** the two-term limit is self-executing in 1991 and budget/checking reform is effective in 1992. First direct-election operation supports a 1994 alternative, not an extra event.
5. **PS-FIN-05 (1996):** the first direct European delegation is treated as an independent representative channel paired with operative EU checking. Rejecting that channel defeats the episode.
6. **PS-FIN-06 (2000):** constrained executive decree/lawmaking and parliamentary executive selection/control are treated as independent effects. The alternative that they are one relabelled parliamentary effect defeats the episode; 2004 judicial review is outside the window.
7. **Formal-only sensitivities:** 1947 is accepted as national appointment allocation; 1964, 1979 and 1980 are excluded as routine procedure/administration; 1972, 1976 and 1994 qualify through separate national statutes despite excluded CCP content; 1981 is formal composition but structural arithmetic; 1996 is only a temporary extension; 2007 qualifies through checking as well as rights content; and 2018 remains zero.

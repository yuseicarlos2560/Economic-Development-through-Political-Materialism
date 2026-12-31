# Norway (NOR) Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel. CCP supplies candidates only. Inclusion rests on official constitutional and statutory texts, parliamentary instruments, and operative institutional evidence, not on CCP labels, economic outcomes, V-Dem, Polity, or CHISOLS. Elections, payments, and institutional operation are used as implementation evidence, not as independent formal events.

## 1. Continuity and result

Norway is one continuous country under the Constitution of 17 May 1814, as revised on 4 November 1814 and subsequently amended. The wartime occupation and the 1942 Quisling proclamation did not create a new lawful constitutional order for this panel. Lawful governmental and parliamentary operation resumed in 1945; that restoration is not redated as a new constitution or a new general rule. The 1814 order, including the established parliamentary monarchy and pre-1945 electoral and checking rules, is therefore the baseline for every panel year (S3, S4).

**Counts:** 75 annual rows; **46 RegimeChange years** and **4 StructuralChange episodes**. Formal IDs are RC-NOR-01 through RC-NOR-46. Structural IDs are PS-NOR-01 through PS-NOR-04.

- `regime_change = 1` in **1946, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1956, 1959, 1962, 1966, 1967, 1968, 1969, 1971, 1972, 1973, 1976, 1978, 1980, 1981, 1984, 1985, 1987, 1988, 1989, 1990, 1992, 1995, 1996, 1998, 2001, 2002, 2003, 2004, 2005, 2007, 2009, 2010, 2012, 2013, 2014, 2015, 2017, and 2018**.
- `structural_change = 1` only in **1952, 1970, 1989, and 2006**.
- All 75 chronology rows have `ccp_coverage = True`. CCP records **32 amendments and 43 non-events**. Twenty-three CCP amendments are accepted directly, three event years qualify through separate statutes (1956, 2004, and 2018), and six are excluded (1964, 1975, 1986, 1994, 2006, and 2016). Twenty non-event years qualify through official instruments. The other **23 non-event years remain zero**, giving 29 formal-zero years overall.
- The structural episodes pair: (i) permanent parliamentary question time in 1950 and county-based territorial representation in 1952; (ii) the Ombudsman's expanded operative jurisdiction in 1968 and recurring national party-organization subsidies in 1970; (iii) the new national election board and the first directly elected nationwide Sameting in 1989; and (iv) the replacement legislative-audit framework effective in 2004 and the replacement statutory party-finance framework effective in 2006.

## 2. Named source register

S1–S2 are the original CCP sources. S3–S4 establish continuity, the amendment inventory, and Norwegian constitutional dating. S5 onward supply legal texts, parliamentary instruments, and operative evidence. Contemporary legal reviews are used to clarify repealed electoral statutes; they do not replace the named enactments.

- **S1 — Comparative Constitutions Project, Chronology v6, Norway rows:** original raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). COW code 385, 75 covered years.
- **S2 — Comparative Constitutions Project, Content v3, Norway's 32 event rows:** original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). All rows were checked with `pandas.read_stata(..., convert_categoricals=False)`; coded and imputation fields are navigation aids only.
- **S3 — Constitutional continuity and parliamentary baseline:** [Storting, milestones in Norway's democratic history, including the 1814 Constitution and the established practice of parliamentarism](https://www.stortinget.no/no/english/About-the-Storting/historical-highlights/milestones-in-norways-democratic-history); [Storting's historical proceedings archive](https://www.stortinget.no/no/Saker-og-publikasjoner/Stortingsforhandlinger/).
- **S4 — Complete constitutional amendment inventory and dating:** [Lovdata, amendments to the Constitution adopted 4 November 1814, with adoption/promulgation dates and the rule that amendments take effect on adoption unless otherwise specified](https://lovdata.no/artikkel/endringer_i_grunnloven/1383); [current Constitution and its amendment notes](https://lovdata.no/dokument/NL/lov/1814-05-17). The inventory covers the amendment years through 2012; original texts and current amendment notes cover the later events.
- **S5 — 1946 and 1948 original texts:** [Norsk Lovtidend 1946, including the §50 franchise amendment](https://urlausnir.is/skrar/Norsk%20Lovtidende/1946/1946%20-%20Afdeling%201-23.pdf); [Norsk Lovtidend 1948, original candidacy-age text](https://urlausnir.is/skrar/Norsk%20Lovtidende/1948/1948%20-%20Afdeling%202%20Nr.%201.pdf); [Storting's 1948 annual record](https://stortinget.no/no/saker-og-publikasjoner/stortingsforhandlinger/lesevisning/?did=DIVL1254&p=1948&paid=8&pgid=a_1508&psid=DIVL810&vt=a&wid=a&s=False). The original 1948 instrument establishes §61, despite S4's list saying §62.
- **S6 — 1949 electoral reform:** [Norsk Lovtidend 1949, original electoral legislation](https://urlausnir.is/skrar/Norsk%20Lovtidende/1949/1949%20-%20Afdeling%202%20Nr.%202.pdf); [Stein Rognlien, contemporary legal review recording abolition of list alliances](https://svjt.se/svjt/1950/377).
- **S7 — 1950 emergency and parliamentary checking:** [Act 7 of 15 December 1950 on special measures in war, threat of war, and similar circumstances](https://lovdata.no/dokument/NL/lov/1950-12-15-7), especially §§1–5 and parliamentary notice/review; [Storting, question time tried in 1949 and made permanent in 1950](https://www.stortinget.no/no/stortinget-og-demokratiet/arbeidet/sporreinstituttene/); [Storting's standing orders with official commentary and historical references](https://www.stortinget.no/globalassets/pdf/forretningsorden/2023/kommentarutgave-forretningsordenen-2023.pdf); [Storting research account citing St.tid. 1950, pp. 55–61](https://www.stortinget.no/globalassets/pdf/utredningsseksjonen/perspektiv/perspektiv-03-2013.pdf).
- **S8 — 1952 electoral reform and operation:** [Storting's 1952 amendment case on §§56–59, 61, and 63, including Innst. S. 299 and 339 and the 26 November decision](https://www.stortinget.no/no/Saker-og-publikasjoner/Stortingsforhandlinger/Saksside/?pid=1945-1954&mtid=41&vt=a&did=DIVL54985); [Statistics Norway, official history of franchise and electoral rules](https://www.ssb.no/valg/artikler-og-publikasjoner/stemmeberettigede-valgordninger-og-valgdeltakelse-siden-1815), recording counties as constituencies, joint urban/rural selection, modified Sainte-Laguë allocation from the 1953 election, and leveling seats from 1989.
- **S9 — 1953 and 1956 emergency authority:** [Act 9 of 17 July 1953 on Civil Defence](https://lovdata.no/lov/1953-07-17-9), including emergency organization, compulsory service, information, requisition, and evacuation powers; [Act 7 of 14 December 1956 on supply and emergency measures](https://lovdata.no/lov/1956-12-14-7), including delegated crisis rules, requisitions, information powers, and notice to the Storting.
- **S10 — Parliamentary Ombudsman, 1962 and 1968:** [Act 8 of 22 June 1962 on the Storting's Ombudsman for Public Administration](https://lovdata.no/lov/1962-06-22-8); [Act 1 of 22 March 1968 amending the Ombudsman Act](https://lovdata.no/lov/1968-03-22-1); [contemporary legal review of the 1968 expansion to municipal administration](https://svjt.se/svjt/1969/806).
- **S11 — 1966 parliamentary standing-order reform:** Storting decisions of 21 April 1966 based on **Innst. S. 65 and 133 (1965–66)**, identified in the [official standing-order commentary](https://www.stortinget.no/globalassets/pdf/forretningsorden/2023/kommentarutgave-forretningsordenen-2023.pdf); [Storting's later institutional account discussing the 1966 hearing and checking rules](https://www.stortinget.no/no/Saker-og-publikasjoner/Publikasjoner/Innstillinger/Stortinget/1996-1997/inns-199697-192/?lvl=0).
- **S12 — Electoral access in 1969, 1971, and 1973:** Act 18 of 6 June 1969, [Lovdata legal identifier](https://lovdata.no/dokument/NL/lov/1969-06-06-18) and [contemporary review](https://svjt.se/svjt/1970/492); Act 48 of 21 May 1971, [Lovdata legal identifier](https://lovdata.no/dokument/NL/lov/1971-05-21-48) and [contemporary review](https://svjt.se/svjt/1972/702); Act 22 of 11 May 1973, [Lovdata legal identifier](https://lovdata.no/dokument/NL/lov/1973-05-11-22) and [contemporary review](https://svjt.se/svjt/1974/717). The reviews distinguish national changes from local-only innovations and record overseas, institutional, sick, and disabled voting access.
- **S13 — 1981 Children's Ombudsman:** [Act 5 of 6 March 1981 on the Children's Ombudsman](https://lovdata.no/LTI/lov/1981-03-06-5); [official contemporary legal review](https://svjt.se/svjt/1982/755), recording its information/access powers and operation from **1 September 1981**.
- **S14 — Electoral and Sami institutional reforms, 1985–1989:** [Act 3 of 1 March 1985, replacement Election Act](https://lovdata.no/LTI/lov/1985-03-01-3); [Act 56 of 12 June 1987 on the Sameting and other Sami legal matters](https://lovdata.no/LTI/lov/1987-06-12-56), especially §§1-2 and 2-3; [constitutional text 455/1988 introducing leveling seats and the four-percent threshold](https://lovdata.no/LTI/forskrift/1988-06-10-455); [Act 15 of 14 April 1989 creating the Riksvalgstyre and assigning it the national leveling-seat allocation](https://lovdata.no/LTI/lov/1989-04-14-15); [Sameting, first election and official opening on 9 October 1989](https://sametinget.no/om-sametinget/); S8 for operation of the 1989 electoral rules.
- **S15 — 1990 succession and 1992 tenure:** [constitutional text 550/1990, equal primogeniture and general succession rules](https://lovdata.no/LTI/forskrift/1990-07-13-550); [constitutional text 317/1992, §§22 and 63](https://lovdata.no/LTI/forskrift/1992-05-08-317).
- **S16 — Checking reforms, 1995–1996:** [constitutional text 567/1995, §75 and the constitutional Ombudsman](https://lovdata.no/LTI/forskrift/1995-06-23-567); [Act 7 of 3 February 1995 establishing parliamentary EOS control](https://lovdata.no/LTI/lov/1995-02-03-7); [Act 13 of 15 March 1996 expanding the Ombudsman's own-initiative capacity](https://lovdata.no/LTI/lov/1996-03-15-13); [Innst. 211 S (1995–96), parliamentary question and interpellation reform](https://www.stortinget.no/no/Saker-og-publikasjoner/Publikasjoner/Innstillinger/Stortinget/1995-1996/inns-199596-211/?lvl=0); S7 for the institutional chronology of oral question time.
- **S17 — 1998 party-income reporting:** [Act 30 of 22 May 1998 on publication of political parties' income](https://lovdata.no/LTI/lov/1998-05-22-30).
- **S18 — 2001 judicial governance:** [Act 62 of 15 June 2001 amending the Courts of Justice Act](https://lovdata.no/LTI/lov/2001-06-15-62), creating the Court Administration, Judicial Appointment Council, and judicial disciplinary body and transferring general administrative and appointment functions.
- **S19 — 2002 replacement Election Act:** [Act 57 of 28 June 2002 on elections to the Storting, county councils, and municipal councils](https://lovdata.no/LTI/lov/2002-06-28-57).
- **S20 — 2003 constitutional electoral package:** original texts for [§50, 765](https://lovdata.no/LTI/forskrift/2003-06-27-765), [§53, 766](https://lovdata.no/LTI/forskrift/2003-06-27-766), [§57, 767](https://lovdata.no/LTI/forskrift/2003-06-27-767), [§58, 768](https://lovdata.no/LTI/forskrift/2003-06-27-768), [§59, 769](https://lovdata.no/LTI/forskrift/2003-06-27-769), [§61, 770](https://lovdata.no/LTI/forskrift/2003-06-27-770), [§62, 771](https://lovdata.no/LTI/forskrift/2003-06-27-771), and [§63, 772](https://lovdata.no/LTI/forskrift/2003-06-27-772).
- **S21 — 2004 legislative audit:** [Act 21 of 7 May 2004 on Riksrevisjonen](https://lovdata.no/LTI/lov/2004-05-07-21), especially §§1–3, 9, 11–14, and the **1 July 2004** commencement in §20.
- **S22 — 2005 Political Parties Act and 2006 operation:** [original Act 102 of 17 June 2005](https://lovdata.no/LTI/lov/2005-06-17-102), replacing the 1998 disclosure act and creating general registration, public-support, contribution, reporting, and appeals rules; [commencement regulation 635/2005](https://lovdata.no/forskrift/2005-06-17-635), bringing the registration/finance chapters into force on **1 January 2006**; [government implementation text](https://www.regjeringen.no/no/dokumenter/lov-om-visse-forhold-vedrorende-politisk/id91442/); [official 2006 payment circular](https://www.regjeringen.no/no/dokumenter/statsbudsjettet-2006-statlig-stotte-til-/id109574/) and [2006 local/regional payment instructions expressly applying the new Act](https://www.regjeringen.no/nb/dep/fad/dok/Rundskriv/rundskriv/Statstilskudd-til-de-politiske-partiene-i-kommuner-og-fylker-2006.html?id=438525).
- **S23 — 2007 parliamentarism and impeachment:** [constitutional text 364/2007, including new §15 and amendments to §§20, 30, 86, and 87](https://lovdata.no/LTI/forskrift/2007-03-30-364); [constitutional text 365/2007, parliamentary information, legislative, and commencement rules](https://lovdata.no/LTI/forskrift/2007-03-30-365); S3 for the prior customary status of parliamentarism.
- **S24 — 2009 EOS reform:** [Act 87 of 19 June 2009 amending the EOS control legislation](https://lovdata.no/LTI/lov/2009-06-19-87).
- **S25 — 2010 responsibility and civil protection:** [constitutional text 823/2010, §30 ministerial responsibility](https://lovdata.no/LTI/forskrift/2010-06-18-823); [Act 45 of 25 June 2010 on Civil Protection](https://lovdata.no/LTI/lov/2010-06-25-45). The same year's §61 restatement and rights provisions are not needed.
- **S26 — 2012 church/state and government-interests rules:** [constitutional text 522/2012](https://lovdata.no/LTI/forskrift/2012-06-15-522); [Act 70 of 30 November 2012 on public registration of government members' interests](https://lovdata.no/LTI/lov/2012-11-30-70).
- **S27 — 2013 party-finance enforcement:** [Act 6 of 1 February 2013 amending the Political Parties Act](https://lovdata.no/LTI/lov/2013-02-01-6), including independent checking, sanctions, and related authority.
- **S28 — 2014 elections and rights package:** [constitutional text 628/2014](https://lovdata.no/LTI/forskrift/2014-05-14-628), including the express rule that Storting representatives are chosen through free and secret elections; its general-rights components are separately screened.
- **S29 — 2015 judicial review, quarantine, and national human-rights monitoring:** [constitutional text 623/2015, express constitutional judicial review](https://lovdata.no/LTI/forskrift/2015-06-12-623); [Act 70 of 19 June 2015 on quarantine after leaving senior public office](https://lovdata.no/LTI/lov/2015-06-19-70); [Act 33 of 22 May 2015 on the National Human Rights Institution](https://lovdata.no/dokument/NL/lov/2015-05-22-33).
- **S30 — 2016 exclusions:** [constitutional text 615/2016 on the central bank](https://lovdata.no/LTI/forskrift/2016-06-10-615); S4's current constitutional notes for the separate local-government wording. Neither supplies the required national political component.
- **S31 — 2017 EOS replacement:** [Act 95 of 21 June 2017 replacing the EOS control framework](https://lovdata.no/LTI/lov/2017-06-21-95), including inspection, information, complaint, and parliamentary-reporting authority.
- **S32 — 2018 separate electoral act:** [Act 39 of 15 June 2018 amending the Election Act](https://lovdata.no/LTI/lov/2018-06-15-39), including party-list signature/access and election-invalidation rules. The CCP constitutional amendment is linguistic only; S4 supplies the constitutional control.
- **S33 — Party finance in 1970:** [St.prp. 108 (1969–70), general support to political parties' organizations, with the Party Finance Committee report](https://www.stortinget.no/no/Saker-og-publikasjoner/Stortingsforhandlinger/Lesevisning/?p=1969-70&paid=2&wid=a&psid=DIVL1177&pgid=a_1027); [NOU 2004:25, official party-finance history, parliamentary adoption, and annual payment table beginning in 1970](https://www.regjeringen.no/no/dokumenter/nou-2004-25/id388330/?ch=5).
- **S34 — Annual non-event screen and formal controls:** [Lovdata annual statute registers, example 1946](https://lovdata.no/register/love/1946), with corresponding years through 2019 screened for constitutional, electoral, party, judicial-governance, ombudsman, audit, emergency, and parliamentary instruments; S3's Storting archive and S4's amendment inventory were used for repealed acts absent from the current register. Additional controls include the [one-off 1994 EU referendum Act 42](https://lovdata.no/LTI/lov/1994-06-24-42), [1999 Human Rights Act 30](https://lovdata.no/LTI/lov/1999-05-21-30), and [2006 Freedom of Information Act 16](https://lovdata.no/LTI/lov/2006-05-19-16).

## 3. National-scope application and dating

RegimeChange requires a new general rule directly governing national political access or authority. Accepted components are national voting and candidacy, electoral selection and constituency rules, party registration and finance, general succession, national emergency/delegated authority, substantive parliamentary checking, national ombudsman and audit institutions, judicial governance, and express constitutional adjudication. Local government alone, general rights or policy alone, routine court organization, technical election administration, constituency arithmetic without a changed selection relationship, individual appointments/successions, annual appropriations without a new general mechanism, and failed proposals are excluded. A mixed act qualifies only through an independently qualifying national component.

Constitutional amendments use adoption year under Norway's rule of immediate effect unless the instrument says otherwise. Statutes and parliamentary instruments use their formal adoption/promulgation year. Formal dates remain separate from operative dates. Thus the §12 amendment adopted in 1972 but not published until 1975 collapses into RC-NOR-17 in 1972; the 2004 Audit Act is formal in 2004 but structurally effective on 1 July 2004; and the 2005 Political Parties Act is formal in 2005 while its registration and public-finance framework becomes effective on 1 January 2006.

National institutional reforms can include nationwide bodies serving a defined national constituency. The Sameting qualifies because Act 56/1987 creates a nationwide directly elected representative organ, not because of cultural or rights policy. The Ombudsman's extension to municipal government qualifies as an expansion of a national checking institution, while direct county elections alone do not. General royal-succession legislation qualifies formally; individual accessions do not, and succession is not relabelled as a new capacity to control rulers under dimension (d).

## 4. Accepted formal-event ledger

“Non-event” means CCP records no constitutional event; the listed official act independently supplies the national rule. Multiple acts in one year collapse into one annual ID.

| ID | Year | CCP status | Qualifying act(s) and national content | Sources |
|---|---:|---|---|---|
| RC-NOR-01 | 1946 | Amendment, evntid 2712 | §50 lowers the national voting age to 21 and removes the former five-year residence formulation. The §112 language-rule amendment is not needed. | S1, S2, S4, S5 |
| RC-NOR-02 | 1948 | Amendment, evntid 2713 | The original §61 amendment lowers the national parliamentary candidacy age from 30 to 21. S4's §62 label is corrected against the primary text. | S1, S2, S4, S5 |
| RC-NOR-03 | 1949 | Non-event | The Election Act amendment abolishes electoral list alliances, directly changing national party/list competition and mandate selection. | S1, S6 |
| RC-NOR-04 | 1950 | Non-event | Act 7/1950 creates general emergency legislative and delegated authority subject to parliamentary notice, convening, repeal, and later bill review. The Storting also makes the 1949 question-time trial a permanent substantive checking rule in 1950. | S1, S7 |
| RC-NOR-05 | 1951 | Amendment, evntid 2714 | Repeal of §47's former royal-minority/education rule changes the general succession and minority framework, rather than recording an individual accession. | S1, S2, S4 |
| RC-NOR-06 | 1952 | Amendment, evntid 2715 | Amendments to §§57, 58, 61, and 63 replace separate urban/rural selection with nationwide county constituencies, change allocation and eligibility, and abolish the “farmers' clause” and residence restriction. The separate §92 amendment is not needed. | S1, S2, S4, S8 |
| RC-NOR-07 | 1953 | Non-event | Act 9/1953 replaces the Civil Defence framework with general national emergency organization, compulsory service, information, requisition, and evacuation authority. | S1, S9 |
| RC-NOR-08 | 1954 | Amendment, evntid 2716 | Repeal of §52 and amendment of §53 substantially narrow loss and suspension of national voting rights. The new §110 labour provision is excluded as rights/policy content. | S1, S2, S4, S8 |
| RC-NOR-09 | 1956 | CCP religious clause excluded; separate statute accepted | CCP's §2 amendment concerns admission of Jesuits and monastic orders. Act 7/1956 independently creates general supply/emergency delegation, coercive requisition and information powers, and parliamentary notice. | S1, S2, S4, S9 |
| RC-NOR-10 | 1959 | Amendment, evntid 2718 | The §53 amendment removes the nationality/marriage-based voting exclusion affecting women; related §§54, 68, and 75 change parliamentary assembly and checking rules. | S1, S2, S4, S8 |
| RC-NOR-11 | 1962 | Amendment, evntid 2719 | New §93 creates a special three-fourths parliamentary rule for transferring constitutional authority to international organizations. Act 8/1962 independently creates the Parliamentary Ombudsman with complaint, investigation, information, and reporting powers. | S1, S2, S4, S10 |
| RC-NOR-12 | 1966 | Non-event | The 21 April standing-order reform, based on Innst. S. 65 and 133, replaces general committee, hearing, information, and parliamentary checking rules; the qualifying content is substantive checking capacity rather than scheduling. | S1, S11 |
| RC-NOR-13 | 1967 | Amendment, evntid 1540 | §§50 and 61 lower national voting and candidacy ages from 21 to 20; the §75 parliamentary amendment is additional institutional content. | S1, S2, S4, S8 |
| RC-NOR-14 | 1968 | Non-event | Act 1/1968 extends the national Parliamentary Ombudsman's operative jurisdiction to municipal administration, materially widening a general checking institution. Technical electoral edits in the year are not needed. | S1, S10 |
| RC-NOR-15 | 1969 | Non-event | Act 18/1969 facilitates national advance voting for sick and disabled voters, including patients in treatment/care institutions and persons in penal institutions. | S1, S12 |
| RC-NOR-16 | 1971 | Non-event | Act 48/1971 amends the parliamentary and municipal election statutes' voting-access rules for sick and disabled voters. The national parliamentary component qualifies; the initially local-only ambulatory innovation is not needed. | S1, S12 |
| RC-NOR-17 | 1972 | Amendment, evntid 2720 | Amendments to §§50 and 57–59 change national voting, constituency, apportionment, and allocation rules; repeal of §56 changes the associated electoral rule. The §12 ministerial-eligibility amendment adopted in 1972 but published in 1975 is date-corrected and collapsed here. | S1, S2, S4, S8 |
| RC-NOR-18 | 1973 | Non-event | Act 22/1973 expands national voting by citizens abroad using a ten-year prior-registration rule and extends advance voting at their location to sick and disabled voters. | S1, S12 |
| RC-NOR-19 | 1976 | Amendment, evntid 2721 | Amendments to §§14, 22, 23, and 62 establish state-secretary eligibility/incompatibility and their participation and answerability in parliamentary proceedings. | S1, S2, S4 |
| RC-NOR-20 | 1978 | Amendment, evntid 2722 | §50 lowers national voting age from 20 to 18 by the end of the election year. | S1, S2, S4, S8 |
| RC-NOR-21 | 1980 | Amendment, evntid 2723 | §§50 and 53 revise national franchise/residence and exclusion rules. The §21 oath wording and §110 environmental provision are not qualifying components. | S1, S2, S4, S8 |
| RC-NOR-22 | 1981 | Non-event | Act 5/1981 creates the national Children's Ombudsman with own-initiative monitoring and information/access powers; operation began on 1 September 1981. Technical election amendments in the same year are not needed. | S1, S13 |
| RC-NOR-23 | 1984 | Amendment, evntid 2724 | §§57, 58, and 63 change the Storting's composition/apportionment and members' duties and refusal rules. Seat arithmetic alone is not used structurally. | S1, S2, S4 |
| RC-NOR-24 | 1985 | Non-event | Act 3/1985 replaces the general Election Act, including national voting access, nomination/list selection, allocation, electoral authority, and review rules. | S1, S14 |
| RC-NOR-25 | 1987 | Non-event | Act 56/1987 creates a nationwide Sameting elected directly by and among Sami voters, establishes its representative and initiative authority, and supplies franchise, candidacy, list, constituency, and tenure rules. | S1, S14 |
| RC-NOR-26 | 1988 | Amendment, evntid 2726 | §§57–59 create eight leveling seats and a four-percent national threshold for access to those mandates. The new §110a Sami-policy clause is not needed. | S1, S2, S4, S14 |
| RC-NOR-27 | 1989 | Non-event | Act 15/1989 creates the national Riksvalgstyre and gives it general authority to conduct the national leveling-seat allocation, issue credentials, and support electoral review. It took effect immediately and operated in the 1989 election. | S1, S14 |
| RC-NOR-28 | 1990 | Amendment, evntid 1649 | The succession package replaces male-preference with equal primogeniture for those born after 1990 and revises general royal succession/minority rules. Linguistic modernization elsewhere in the package is not needed. | S1, S2, S4, S15 |
| RC-NOR-29 | 1992 | Amendment, evntid 1855 | §§22 and 63 change tenure/removal arrangements for national officials and the duty and grounds for elected representatives to accept or refuse parliamentary election. | S1, S2, S4, S15 |
| RC-NOR-30 | 1995 | Amendment, evntid 4275 | §75 gives the Parliamentary Ombudsman express constitutional status and a statutory mandate. Act 7/1995 separately creates a Storting-elected EOS committee with complaint, own-initiative, access, testimony, and annual-report powers. | S1, S2, S4, S16 |
| RC-NOR-31 | 1996 | Non-event | Act 13/1996 permits the Ombudsman to investigate specified local-council decisions on its own initiative. Innst. 211 S creates oral question time and revises question/interpellation rules, adding a substantive recurring checking channel. | S1, S16 |
| RC-NOR-32 | 1998 | Non-event | Act 30/1998 creates a general national regime for reporting and publicly disclosing political parties' income. Disclosure is not treated as new durable public financing. | S1, S17, S33 |
| RC-NOR-33 | 2001 | Non-event | Act 62/2001 transfers general court administration to a new Court Administration, creates a Judicial Appointment Council with recommendation powers, and establishes a judicial disciplinary body. | S1, S18 |
| RC-NOR-34 | 2002 | Non-event | Act 57/2002 replaces the national electoral framework, including franchise, party/list access, candidate selection, constituency allocation, electoral organs, complaints, and review. | S1, S19 |
| RC-NOR-35 | 2003 | Amendment, evntid 2728 | The §§50, 53, 57–59, and 61–63 package changes national voting/exclusion, parliamentary composition, allocation, eligibility, and acceptance/refusal rules. | S1, S2, S4, S20 |
| RC-NOR-36 | 2004 | CCP rights amendment excluded; separate statute accepted | CCP's §100 amendment concerns freedom of expression. Act 21/2004 independently replaces legislative audit: Riksrevisjonen is expressly Parliament's independent audit/control organ with direct budget, reporting, information, company-control, and performance-audit powers. | S1, S2, S4, S21 |
| RC-NOR-37 | 2005 | Non-event | Act 102/2005 replaces the 1998 disclosure act and creates a general Party Register, exclusive registered-name list access, rule-based recurring national/regional/local support, contribution restrictions, annual reporting, and independent appeals. | S1, S22 |
| RC-NOR-38 | 2007 | Amendment, evntid 3472 | Texts 364 and 365 constitutionalize parliamentary confidence and government selection/continuity, ministerial information duties, impeachment, and related legislative rules. Prior customary parliamentarism is relevant to structural analysis but does not defeat the new formal rule. | S1, S2, S3, S4, S23 |
| RC-NOR-39 | 2009 | Non-event | Act 87/2009 materially revises EOS oversight, including continuing inspection, access, complaint, and parliamentary-reporting arrangements. | S1, S24 |
| RC-NOR-40 | 2010 | CCP amendment; separate statute also qualifies | §30 changes ministers' duty and constitutional responsibility. Act 45/2010 separately replaces the civil-protection/emergency framework and its delegated coercive powers. The §61 restatement and §100 rights content are not needed. | S1, S2, S4, S25 |
| RC-NOR-41 | 2012 | Amendment, evntid 3913 | Text 522 replaces the established-church framework and changes royal/ministerial religious qualifications and national church appointment authority. Act 70/2012 independently creates general public registration and checking of government members' interests. | S1, S2, S4, S26 |
| RC-NOR-42 | 2013 | Non-event | Act 6/2013 strengthens party-finance enforcement through independent checking, documentation, administrative sanctions, forfeiture, and judicial review. | S1, S27 |
| RC-NOR-43 | 2014 | Amendment, evntid 4146 | Text 628 expressly provides that Storting representatives are chosen through free and secret elections, a direct national selection rule. The extensive rights provisions are separately excluded as insufficient by themselves. | S1, S2, S28 |
| RC-NOR-44 | 2015 | Amendment, evntid 4383 | Text 623 expressly constitutionalizes courts' power and duty to review legislation against the Constitution. Act 70/2015 creates general post-office quarantine rules for senior officials; Act 33/2015 creates the National Human Rights Institution with independent monitoring and parliamentary reporting. | S1, S2, S29 |
| RC-NOR-45 | 2017 | Non-event | Act 95/2017 replaces the EOS framework with detailed continuing inspections, binding information access, complaint handling, crisis controls, and annual/special reporting to the Storting. | S1, S31 |
| RC-NOR-46 | 2018 | CCP linguistic amendment excluded; separate statute accepted | The constitutional amendment is linguistic only. Act 39/2018 independently changes national party-list signature/access rules, candidates' electoral roles, and the general grounds and procedure for invalidating national election results. | S1, S2, S4, S32 |

All other years have `regime_change = 0`.

## 5. Complete CCP-event disposition

| CCP year/event | Disposition |
|---|---|
| 1946 amendment, evntid 2712 | **Accepted — RC-NOR-01:** §50 franchise; §112 language content excluded. |
| 1948 amendment, evntid 2713 | **Accepted — RC-NOR-02:** national candidacy age. Primary text establishes §61 and corrects S4's §62 label. |
| 1951 amendment, evntid 2714 | **Accepted — RC-NOR-05:** general royal-minority/succession rule. |
| 1952 amendment, evntid 2715 | **Accepted — RC-NOR-06:** national territorial/electoral rules; §92 not needed. |
| 1954 amendment, evntid 2716 | **Accepted — RC-NOR-08:** voting exclusions; §110 rights content excluded. |
| 1956 amendment, evntid 2717 | **CCP religious-admission clause excluded; separate Act 7/1956 accepted — RC-NOR-09.** |
| 1959 amendment, evntid 2718 | **Accepted — RC-NOR-10:** franchise exclusion and parliamentary rules. |
| 1962 amendment, evntid 2719 | **Accepted — RC-NOR-11:** sovereignty-transfer rule and separate Ombudsman Act. |
| 1964 amendment, evntid 748 | **Excluded:** §2 establishes religious freedom without a direct national access, selection, or checking allocation. |
| 1967 amendment, evntid 1540 | **Accepted — RC-NOR-13:** voting and candidacy age 20. |
| 1972 amendment, evntid 2720 | **Accepted — RC-NOR-17:** national electoral rules. The §12 amendment published in 1975 is also assigned to its 1972 adoption. |
| 1975 amendment, evntid 4269 | **Excluded as a separate annual event/date-corrected to 1972:** it is delayed publication of the §12 rule adopted 15 April 1972. Immediate-effect dating and annual collapse leave 1975 at zero; no qualifying separate 1975 act is established. |
| 1976 amendment, evntid 2721 | **Accepted — RC-NOR-19:** state-secretary eligibility, incompatibility, and parliamentary answerability. |
| 1978 amendment, evntid 2722 | **Accepted — RC-NOR-20:** voting age 18. |
| 1980 amendment, evntid 2723 | **Accepted — RC-NOR-21:** franchise and exclusions; oath/environment content excluded. |
| 1984 amendment, evntid 2724 | **Accepted — RC-NOR-23:** parliamentary composition/apportionment and mandate rules; arithmetic excluded structurally. |
| 1986 amendment, evntid 2725 | **Excluded:** §65 concerns representative remuneration/indexation, not political access, tenure, or institutional authority. |
| 1988 amendment, evntid 2726 | **Accepted — RC-NOR-26:** leveling seats and four-percent exclusion threshold; §110a rights/policy content excluded. |
| 1990 amendment, evntid 1649 | **Accepted — RC-NOR-28:** equal primogeniture and general succession; linguistic edits not needed. |
| 1992 amendment, evntid 1855 | **Accepted — RC-NOR-29:** national-office tenure and parliamentary acceptance/refusal rules. |
| 1994 amendment, evntid 2727 | **Excluded:** new §110c is a general human-rights clause without a direct national political access or checking change. The one-off EU referendum Act 42/1994 applies an ad hoc instrument and supplies no general new rule. |
| 1995 amendment, evntid 4275 | **Accepted — RC-NOR-30:** constitutional Ombudsman; separate EOS Act also qualifies. |
| 2003 amendment, evntid 2728 | **Accepted — RC-NOR-35:** national electoral and mandate package. |
| 2004 amendment, evntid 2729 | **CCP §100 rights content excluded; separate Audit Act accepted — RC-NOR-36.** |
| 2006 amendment, evntid 3787 | **Excluded:** linguistic modernization and general-rights provisions, including §100, do not supply the required direct national political component. The general Freedom of Information Act is also excluded because it does not itself create a direct national political checking allocation. |
| 2007 amendment, evntid 3472 | **Accepted — RC-NOR-38:** parliamentarism, information duties, and impeachment. |
| 2010 amendment, evntid 3912 | **Accepted — RC-NOR-40:** §30 ministerial responsibility; §61 restatement and rights content not needed. Civil Protection Act independently qualifies. |
| 2012 amendment, evntid 3913 | **Accepted — RC-NOR-41:** church/state and national appointment/qualification rules; separate interests Act also qualifies. |
| 2014 amendment, evntid 4146 | **Accepted — RC-NOR-43:** express free and secret national elections; rights-only components excluded. |
| 2015 amendment, evntid 4383 | **Accepted — RC-NOR-44:** express constitutional judicial review; quarantine and NIM Acts also qualify. |
| 2016 amendment, evntid 10012 | **Excluded:** central-bank governance is specialized economic administration, and the separate local-government wording is local-only. No qualifying separate national act is established. |
| 2018 amendment, evntid 10183 | **CCP linguistic amendment excluded; separate Election Act 39/2018 accepted — RC-NOR-46.** |

The **23 covered non-event years remaining zero** are 1945, 1947, 1955, 1957, 1958, 1960, 1961, 1963, 1965, 1970, 1974, 1977, 1979, 1982, 1983, 1991, 1993, 1997, 1999, 2000, 2008, 2011, and 2019. The other 20 non-event years are positive through the instruments in the ledger. All 32 events and 43 non-events are therefore dispositioned.

## 6. Additional non-CCP candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1945 liberation, restoration of lawful government, election, and government formation | Restoration and operation of the pre-existing 1814 order; no new general rule and no new panel country. |
| 1947 administrative and temporary civil-defence instruments | Routine administration or temporary organization without a demonstrated new general national political allocation. |
| 1949–1950 parliamentary question time | Included as a parliamentary checking instrument. The 1949 trial and the permanent 1950 rule are not counted as elections or government operation; 1950 supplies the retained permanent rule. |
| 1955 voluntary party-income disclosure initiative | No enacted general statutory mechanism; the later 1998 Act supplies the formal event. |
| 1957 and 1961 electoral amendments | Register, penalty, and technical administration without a demonstrated substantive national access or selection change. |
| 1958 foreign-service and remuneration instruments | Routine foreign/public administration and remuneration, not a new national political rule. |
| 1960 and 1963 annual legislation | No qualifying general national political act identified in the legal/institutional screen. |
| 1965 electoral amendments | Register, polling-day, and related technical administration. |
| 1968 electoral amendments | Technical electoral wording is excluded; the separate Ombudsman expansion supplies RC-NOR-14. |
| 1970 party-organization appropriation | Annual appropriation is not treated as a new general formal act. Its first durable operation is assessed separately under structural dimension (c). |
| 1972 EC referendum and related operation | A one-off referendum and ordinary implementation do not add a separate event to the constitutional electoral amendments. |
| 1974 direct county elections and national electoral edits | Direct local elections are subnational; remaining national edits are minor technical administration. The nomination changes do not establish a demonstrated new national party-dependence rule. |
| 1975 local electoral/party-support extensions | Local-only changes and persistence of existing support; the CCP §12 event is date-corrected to 1972. |
| 1977, 1979, and 1981 electoral amendments | Technical register, constituency, and administrative changes. The 1981 Children's Ombudsman independently qualifies. |
| 1982–1983 electoral measures | Temporary and technical electoral administration without a new substantive selection/access mechanism. |
| 1986 remuneration amendment | CCP event excluded as stated above; no qualifying separate general act established. |
| 1991, 1993, 1997, and 1999 electoral measures | Computing, register, filing, and other technical electoral administration; no new general access or representative-independence rule demonstrated. |
| 1994 rights amendment and EU referendum | Rights alone and a one-off referendum are excluded; no qualifying separate national act established. |
| 1999 Human Rights Act | General rights incorporation without a new adjudicative organ, standing allocation, or direct national checking rule. Technical electoral measures remain excluded. |
| 2000 annual legislation | No qualifying general national political act identified. |
| 2001–2002 parliamentary and electoral instruments | The 2001 judicial-governance Act and 2002 replacement Election Act qualify; routine implementation and commencement are not additional events. |
| 2006 language/rights amendments and Freedom of Information Act | General linguistic, rights, and information-access provisions lack the required direct national political allocation. Structural party finance in 2006 arises from the 2005 Party Act's commencement, not a new 2006 formal event. |
| 2008 administrative measures | Routine administration without a new national political rule. |
| 2011 pension and administrative instruments | Routine remuneration/administration, not national political access or authority. |
| 2016 central-bank and local-government amendments | Specialized economic administration and local-only content, excluded. |
| 2019 ad hoc inquiry committees | Particular investigations operate existing inquiry authority; no new general national checking mechanism. |
| Failed constitutional/electoral proposals, ordinary elections, judgments, government formation, and individual succession throughout | Failed proposals never enact a rule; the other occurrences operate existing rules. Judgments and elections are used only where expressly identified as operative evidence. |

## 7. Accepted StructuralChange episodes

### PS-NOR-01 — process [1950,1953], principal year 1952

**Effective pair: (a) 1950 + (b) 1952. Confidence: medium-high. Direction: durable parliamentary questioning alongside a nationwide change in territorial representation.**

- **(a) Permanent parliamentary checking — anchor:** the Storting converted the 1949 question-time trial into a permanent standing-order arrangement in 1950, giving representatives a recurring direct channel for ministers to answer on current administration and policy (S7).
- **Effective evidence:** the official Storting history dates permanent operation to **1950**, and the official standing-order commentary and research account identify the governing parliamentary rule and the 1950 proceedings. This was an operative checking capacity, not a later election or government alternation (S7).
- **(b) Form of territorial representation — anchor:** the 1952 amendments to §§57–59, 61, and 63 abolished separate urban/rural selection and made counties the national electoral districts, with joint territorial selection and a new allocation rule (S4, S8).
- **Effective evidence:** the constitutional rule was effective on adoption in **1952**. Statistics Norway independently records that the **1953** election was the first in which urban and rural areas voted together in county districts under modified Sainte-Laguë allocation (S8). The operative dimension is the changed representative relationship, not the number of seats or parties' gains.
- **Window:** `1952-1950 = 2`.

**Alternative endpoint 1953:** if first-election operation rather than immediate constitutional effectiveness is required, the principal year becomes 1953. That alternative fails the protocol because `1953-1950 = 3`. The retained 1952 code therefore rests on the amendment's immediate legal effectiveness, with 1953 as corroboration.

### PS-NOR-02 — process [1968,1970], principal year 1970

**Effective pair: (a) 1968 + (c) 1970. Confidence: medium-high. Direction: broader national ombudsman checking alongside durable multiparty organizational integration into public finance.**

- **(a) Expanded national Ombudsman jurisdiction — anchor:** Act 1/1968 extends the Parliamentary Ombudsman's mandate to municipal administration (S10).
- **Effective evidence:** the 1968 Act created the expanded legal capacity in **1968**, and the contemporary legal review records the enacted extension. A particular later complaint is unnecessary to establish the new general investigative authority (S10).
- **(c) Permanent party–state financing — anchor:** St.prp. 108 (1969–70) proposes general support to continuing political-party organizations, and Parliament adopted the new arrangement by 108 votes to 13 (S33).
- **Effective evidence:** NOU 2004:25 records support to parties' central organizations beginning in **1970** and supplies an annual appropriation/payment series. The beneficiaries were continuing organizations, support concerned ordinary organizational activity, and the mechanism recurred durably. The initial annual appropriation remains excluded from RegimeChange because it did not itself enact a general statute (S33).
- **Window:** `1970-1968 = 2`.

The 1966 parliamentary reform is also dimension (a), but `1970-1966 = 4`, so it cannot substitute for 1968. The 1975 expansion to local party organizations is persistence/extension of the existing financing relationship and is not used to manufacture another episode.

### PS-NOR-03 — process [1987,1989], principal year 1989

**Effective pair: (a) 1989 + (b) 1989. Confidence: medium-high. Direction: new national electoral administrative authority alongside a new directly elected nationwide representative channel.**

- **(a) National electoral authority — anchor:** Act 15/1989 creates the Riksvalgstyre, requires county boards to report to it, and assigns it the national leveling-seat calculation, designation of representatives and substitutes, credentials, records, and related review functions (S14).
- **Effective evidence:** the Act took effect immediately, and the board exercised its new national allocation function in the **1989** election. Statistics Norway records that eight leveling seats and the four-percent threshold first operated in that election (S8, S14). The code concerns the new general institutional authority, not electoral outcomes.
- **(b) Direct nationwide Sami representation — anchor:** Act 56/1987 §§1-2 and 2-3 creates a nationwide Sameting chosen by direct election, with representative initiative and authority in matters affecting the Sami population (S14).
- **Effective evidence:** the first Sameting election occurred in autumn **1989**, and the first official Sameting opened in Karasjok on **9 October 1989**, documented by the Sameting itself (S14). This is a new direct representative channel, not a seat-total or cultural-policy effect.
- **Window:** `1989-1989 = 0`.

**Review alternative:** if the Riksvalgstyre is treated as routine election administration rather than a new general institutional authority, dimension (a) and the episode fail. The 1988 threshold cannot rescue the pair because both threshold access and the new Sameting are dimension (b). Confidence is medium-high because the protocol expressly permits newly created general national electoral authority and the board actually operated in 1989.

### PS-NOR-04 — process [2004,2006], principal year 2006

**Effective pair: (a) 2004 + (c) 2006. Confidence: medium-high. Direction: strengthened independent legislative audit alongside statutory, durable multiparty public financing.**

- **(a) Replacement legislative-audit framework — anchor:** Act 21/2004 defines Riksrevisjonen as Parliament's independent audit/control organ, replaces the 1918 statute, and supplies direct budget, reporting, performance-audit, company-control, information, and inspection authority (S21).
- **Effective evidence:** §20 commenced the replacement on **1 July 2004**. Its general powers immediately governed the operating audit institution; delayed changes to particular outside accounts are not needed for the central checking reform (S21).
- **(c) Replacement durable party financing — anchor:** Act 102/2005 replaces the prior disclosure statute and creates a comprehensive general framework for continuing party organizations, including recurring vote/basic support at national, regional, and local levels, application across the electoral period, registration, contribution rules, reporting, and independent appeals (S22).
- **Effective evidence:** regulation 635/2005 commenced the registration and public-finance provisions on **1 January 2006**. Government circulars specify rates and payment instructions for **2006** under the new Act, establishing actual operation. Beneficiaries, recurring ordinary support, durable legal rules, and payments are all established (S22).
- **Window:** `2006-2004 = 2`.

**Review alternative:** if Act 102/2005 is regarded as merely codifying the continuing 1970 mechanism rather than replacing it with a new general statutory party–state framework, dimension (c) and the episode fail. The 2001 judicial-governance reform cannot substitute for 2004 audit because `2006-2001 = 5`. The formal event remains in 2005; the structural principal year is commencement and payment operation in 2006.

## 8. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1949–1950 | Abolition of list alliances, question-time trial/permanent rule, Emergency Act | List-alliance reform is formal selection content but is not automatically changed representative independence under (b). Question time and emergency allocation are both (a), and no second effective dimension is established. |
| 1950–1953 alternative dating | Permanent question time, 1952 county constituencies, first 1953 election | PS-NOR-01 retains (a) 1950 + (b) 1952 based on immediate legal effect. Requiring first-election operation would move the endpoint to 1953 and fail the permitted two-year difference. |
| 1953–1962 | Civil Defence, supply/emergency authority, franchise, sovereignty transfer, Ombudsman | Emergency and Ombudsman changes remain (a); sovereignty transfer is an allocation within (a); franchise expansion alone is not (b). No valid different-dimension pair. |
| 1962–1967 | Ombudsman, parliamentary standing orders, voting/candidacy age | New checking changes repeat (a); electoral-age expansion is access alone. No (b), (c), or (d) dimension. |
| 1966–1970 alternative anchor | 1966 checking, 1968 Ombudsman expansion, 1970 subsidies | PS-NOR-02 uses 1968 + 1970. The 1966 anchor is four years from 1970 and fails; no later persistence is used. |
| 1970–1973 | Party subsidies, 1972 Bergen/Hordaland merger and seat changes, overseas/disabled voting | PS-NOR-02 already pairs the new 1970 subsidy with 1968 checking. Reusing its persistence for a 1972 episode would be rolling persistence. The one-district merger/seat increase is constituency maintenance without a demonstrated new general representative relationship; voting access alone is not (b). |
| 1974 direct county elections | New direct local representative channel | Subnational change outside the national structural variable; no national episode. |
| 1974–1976 | Nomination amendments and state-secretary parliamentary rules | No demonstrated national candidate-choice change altering representatives' party dependence; state-secretary rules remain (a). No pair. |
| 1978–1985 | Voting age, franchise exclusions, Ombudsman, apportionment, replacement Election Act | Franchise expansion alone is not (b); Ombudsman is (a); seat/apportionment changes are arithmetic; no durable new (c) or control-of-rulers (d) change. |
| 1987–1989 | Sameting, four-percent threshold, national election board | PS-NOR-03 pairs board (a) and Sameting (b), both effective in 1989. The threshold and Sameting are both (b) and cannot be paired with each other; first-election outcomes are not dimensions. |
| 1990–1994 | Equal succession, tenure/refusal rules, rights and referendum | General succession is not a new capacity to control rulers under (d); tenure changes do not create an operative constituency-removal mechanism; rights and one-off referendum are excluded. |
| 1995–1999 | Constitutional Ombudsman, EOS control, oral questions, party-income disclosure, Human Rights Act | Repeated checking remains (a). Disclosure is not durable public financing under (c), and rights incorporation supplies no new dimension. |
| 2001–2005 | Judicial governance, replacement Election Act, Audit Act, Political Parties Act | Judicial governance and audit are (a). No operative new (b) dimension is demonstrated in the electoral replacements. Judicial governance in 2001 cannot pair with party finance effective in 2006 because the gap is five years. |
| 2004–2007 alternative construction | Audit, Party Act, 2007 parliamentarism | PS-NOR-04 uses audit effective 2004 + statutory finance effective 2006. The 2007 constitutional text codifies established parliamentary practice and is not treated as an independently operative new dimension; it is neither needed nor an extra episode. |
| 2009–2012 | EOS revisions, civil protection, responsibility, church/state, interests registration | These are repeated checking/authority changes under (a) or excluded institutional/religious content; no new representation, party-finance, or control-of-rulers dimension. |
| 2013–2018 | Party enforcement, free/secret elections, judicial review, quarantine, NIM, EOS, electoral access | Checking and enforcement remain (a); express electoral principles and signature/access changes alone are not changed representative independence under (b). No second dimension and no rolling use of party finance. |

All remaining windows have at most one supported new dimension, repeated dimension (a), franchise/access alone, seat arithmetic, subnational content, routine administration, ineffective or failed proposals, dates outside the permitted window, or persistence of an earlier transformation.

## 9. Annual-file construction and interpretation

`data_clean/regime_structural.csv` contains the NOR rows with exactly the six columns in the required order: `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.

- 75 ordered NOR rows, one for each year 1945–2019;
- `regime_change = 1` for RC-NOR-01 through RC-NOR-46, otherwise 0;
- `structural_change = 1` only for PS-NOR-01 through PS-NOR-04 in **1952, 1970, 1989, and 2006**;
- formal and structural IDs are sequential and blank in corresponding zero rows;
- multiple formal acts in one year collapse into one annual ID;
- structural effective pairs satisfy `end-start <= 2`: 1950+1952, 1968+1970, 1989+1989, and 2004+2006.

A formal one marks a new qualifying national rule. A structural one marks the year the second different effective dimension became operative. Thus 1970 and 2006 have `regime_change = 0` but `structural_change = 1`; the 2005 Party Act is formal in 2005 and structurally operative in 2006; and the delayed 1975 publication creates no additional formal event.

### Review-sensitive judgments

1. **1948 article discrepancy:** the original legal text establishes §61, while Lovdata's inventory says §62. The primary text controls.
2. **1975 dating:** CCP's event is delayed publication of a rule adopted in 1972. It is date-corrected and collapsed into RC-NOR-17, leaving 1975 at zero.
3. **PS-NOR-01 (1952):** county constituencies are dimension (b) because they replace the territorial representative relationship nationwide. Immediate 1952 effectiveness controls; first-election dating in 1953 would fail against the 1950 checking anchor.
4. **PS-NOR-02 (1970):** actual recurring subsidies meet all four permanent-integration tests, but the initial appropriation remains formal zero. The 1968 Ombudsman expansion supplies the within-window (a) anchor; 1966 does not.
5. **PS-NOR-03 (1989):** the Riksvalgstyre is accepted as new general national electoral authority and actually administered the first leveling-seat allocation. Rejecting that institutional interpretation defeats the episode because the threshold and Sameting are both (b).
6. **PS-NOR-04 (2006):** Act 102/2005 is treated as a comprehensive statutory replacement of party registration, recurring public support, and finance governance, with actual 2006 payments. Treating it only as persistence of the 1970 subsidy defeats the episode; the 2001 judicial reform is outside the window.
7. **Formal mixed acts:** 1956, 2004, and 2018 qualify through separate statutes despite excluded CCP content. The 2014 rights package qualifies only through its express free-and-secret-election rule. The 2016 central-bank/local provisions remain zero.
8. **Formal versus structural scope:** general royal succession qualifies formally but is not dimension (d); electoral composition qualifies formally but seat arithmetic is excluded structurally; party disclosure qualifies formally but is not durable financing under (c).
9. **Parliamentary instruments:** substantive standing-order changes in 1950, 1966, and 1996 qualify. Routine scheduling, remuneration, local-only reforms, technical election administration, and ad hoc inquiries do not.

# Belgium (BEL) Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel. CCP supplies candidates only. Inclusion is decided from legal texts and operative evidence, not from CCP labels, economic outcomes, V-Dem, Polity, or CHISOLS. Elections and court decisions corroborate operation only where expressly identified; they do not independently create a formal event or a structural dimension.

## 1. Continuity and result

Belgium is one continuous country and one continuous national constitutional order throughout 1945–2019. The starting baseline is the 1831 Constitution as amended before 1945, including bicameral parliamentary monarchy, direct election of the Chamber of Representatives, and proportional representation. Constitutional revision, coordination, and federalization change that order without creating a new panel country. Community, regional, provincial, and municipal reforms are assessed separately from national political rules.

**Counts:** 75 annual rows; **30 RegimeChange years** and **7 StructuralChange episodes**. Formal IDs are RC-BEL-01 through RC-BEL-30. Structural IDs are PS-BEL-01 through PS-BEL-07.

- `regime_change = 1` in **1945, 1946, 1948, 1952, 1961, 1968, 1970, 1971, 1980, 1981, 1983, 1984, 1985, 1987, 1988, 1989, 1991, 1993, 1994, 1995, 1996, 1997, 1998, 2000, 2002, 2003, 2004, 2012, 2013, and 2014**.
- `structural_change = 1` in **1985, 1988, 1991, 1996, 2000, 2003, and 2014**.
- All 75 chronology rows have `ccp_coverage = True`. CCP records **30 amendment events**. Twenty-one CCP-event years are positive here; 1969, 1999, 2001, 2005, 2007, 2008, 2017, and 2019 are excluded, while CCP 2003 is accepted through the separate 2003 Court statute and its Article 157 content is dated to promulgation in 2002. Nine CCP non-event years qualify through separate official acts: 1945, 1946, 1948, 1952, 1961, 1987, 1995, 2000, and 2013.
- The structural sequence deliberately avoids reusing the Court's 1988 expansion as persistence to manufacture a second episode. Instead, 1988 pairs territorial-candidate representation with expanded adjudication, and 1991 pairs the new permanent party-finance mechanism with the new eligibility rule. No dimension is recycled merely because it remains in force.

## 2. Named source register

S1 and S2 are the original raw CCP sources. The supplied 75-year chronology and all 30 content rows were checked. S3 is a primary-text lineage used to read the actual revised provisions; the official current text and parliamentary/institutional records supply corroboration. Later official acts and institutional operation are separately identified.

- **S1 — Comparative Constitutions Project, Chronology v6, Belgium rows:** original raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). COW code 211, 75 covered years.
- **S2 — Comparative Constitutions Project, Content v3, Belgium rows:** original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). All 30 event rows, including sparse and non-imputed rows.
- **S3 — Historical constitutional text and revision lineage:** [La Constitution belge, complete revision index and dated primary-text versions](https://www.laconstitution.be/fr/revisions); [House of Representatives, official coordinated Constitution and post-1994 revision list](https://www.dekamer.be/kvvcr/pdf_sections/publications/constitution/grondwetfr.pdf). Individual versions used include [1968](https://www.laconstitution.be/fr/texte/1968-01-15), [1969](https://www.laconstitution.be/fr/texte/1969-06-30), [1970](https://www.laconstitution.be/fr/texte/1970-12-24), [1971](https://www.laconstitution.be/fr/texte/1971-07-28), [1980](https://www.laconstitution.be/fr/texte/1980-07-30), [1981](https://www.laconstitution.be/fr/texte/1981-08-01), [1983](https://www.laconstitution.be/fr/texte/1983-06-10), [1984](https://www.laconstitution.be/fr/texte/1984-08-10), [1985](https://www.laconstitution.be/fr/texte/1985-07-05), [1988](https://www.laconstitution.be/fr/texte/1988-07-19), [1989](https://www.laconstitution.be/fr/texte/1988-07-20), [1991](https://www.laconstitution.be/fr/texte/1991-07-10), [1993](https://www.laconstitution.be/fr/texte/1993-06-29), [1994](https://www.laconstitution.be/fr/texte/1994-02-17), [1996](https://www.laconstitution.be/fr/texte/1996-04-19), [1997](https://www.laconstitution.be/fr/texte/1997-03-01), [1998](https://www.laconstitution.be/fr/texte/1998-11-24), [2000](https://www.laconstitution.be/fr/texte/2000-05-27), [2002](https://www.laconstitution.be/fr/texte/2002-02-26), [2003](https://www.laconstitution.be/fr/texte/2003-01-31), [2004](https://www.laconstitution.be/fr/texte/2004-06-11), [2012](https://www.laconstitution.be/fr/texte/2012-08-22), and [2014](https://www.laconstitution.be/fr/texte/2014-01-31).
- **S4 — Civic-purge and early institutional texts/operation:** [Belgian Senate, 1947 civic-purge bill](https://www.dekamer.be/FLWB/PDF/digidoc/DPS/S0706/S07060878/S07060878.pdf); [ECtHR, *De Becker v. Belgium*, reproduction of the 1961 civic-purge law and its treatment of political rights](https://hudoc.echr.coe.int/fre?i=001-61991); [Council of State, history of the Law of 23 December 1946](https://www.raadvst-consetat.be/fr/le-conseil-detat/histoire/); [Council of State, installation on 9 October 1948](https://www.raadvst-consetat.be/fr/le-conseil-detat/qui-sommes-nous/); [IPU, Law of 27 March 1948 on equal national voting rights and first exercise in 1949](https://data.ipu.org/parliament/BE/BE-LC01/elections/historical-data-on-women); [Belgian Senate record discussing the 1948 franchise and civic-purge provisions](https://www.dekamer.be/digidoc/DPS/S0710/S07101277/S07101277.pdf).
- **S5 — Court of Arbitration/Constitutional Court:** [House of Representatives, constitutional and legal basis, including the Law of 28 June 1983](https://www.lachambre.be/kvvcr/pdf_sections/jurid/cour_constitutionnelle.pdf); [Constitutional Court, official history: inauguration on 1 October 1984, first judgment on 5 April 1985, and subsequent expansions](https://en.const-court.be/court/presentation/history-of-the-court); [Constitutional Court, jurisdiction](https://en.const-court.be/court/presentation/jurisdiction).
- **S6 — 1987 territorial-candidate legislation:** [Belgian Senate record identifying the Law of 13 April 1987 on list grouping in Brabant](https://www.senate.be/www/?MIval=publications/viewPubDoc&TID=67109002&LANG=fr); [House amendment history leading to that act](https://www.lachambre.be/FLWB/pdf/51/1808/51K1808001.pdf).
- **S7 — Permanent party finance:** [House of Representatives, statutory basis of party grants under Chapter III of the Act of 4 July 1989](https://www.lachambre.be/kvvcr/pdf_sections/depute/dotation.pdf); [Senate, operation of the legal financing procedure](https://www.senate.be/www/?MIval=publications/viewPub.html&COLL=S&LEG=3&NR=0515&VOLGNR=3&LANG=fr); [institutional review recording total grants of 152 million francs in 1989 and recurring grants thereafter](https://www.cairn.info/article.php?ID_ARTICLE=CRIS_1607_0001).
- **S8 — 1993–1996 parliamentary and candidate reforms:** [Belgian Senate, official parliamentary history: 1993 reallocation of confidence and public-finance control to the House and changed Senate role](https://www.senate.be/english/federal_parliament_en); [IPU, 1995 Senate election](https://data.ipu.org/election-summary/HTML/2030_95.htm); [official equality portal and text of the Law of 24 May 1994 on balanced candidate lists](https://igvm-iefh.belgium.be/sites/default/files/media/documents/06%20Loi%20Smet-Tobback.pdf).
- **S9 — Federal Ombudsman and 1995 eligibility rules:** [Federal Ombudsman, establishment by the Act of 22 March 1995, first officeholders in 1997, and new integrity mission in 2013](https://www.federaalombudsman.be/en/about-us/25-years-at-the-service-of-citizens-and-the-federal-parliament); [IOI primary-text reproduction of the Federal Ombudsmen Act](https://www.theioi.org/downloads/7muur/The%20Federal%20Ombudsmen%20Act.pdf); [Unia, 1995 anti-genocide legislation](https://www.unia.be/fr/lois-f%C3%A9d%C3%A9rales-antidiscrimination-en-d%C3%A9tail/loi-sur-le-n%C3%A9gationnisme-en-d%C3%A9tail); [official-law reference for the associated political-eligibility deprivation](https://www.dekamer.be/flwb/html/49/49/F/49K1934.html).
- **S10 — Parliamentary inquiry:** [House of Representatives, official judicial review describing the Law of 30 June 1996 on parliamentary inquiries](https://www.lachambre.be/kvvcr/pdf_sections/jurid/ECPRD_UK.pdf); [House committee report applying the amended inquiry statute](https://www.dekamer.be/kvvcr/pdf_sections/comm/dutroux/49k0713006.pdf).
- **S11 — Judicial governance and expatriate voting:** [High Council of Justice, official history: constitutional anchoring in 1998 and first assembly in 2000](https://csj.be/fr/presentation/historique); [High Council, nomination and presentation functions](https://csj.be/fr/carriere-des-magistrats); [House of Representatives, Law of 18 December 1998 on voting by Belgians abroad](https://www.lachambre.be/FLWB/pdf/49/2005/49K2005001.pdf).
- **S12 — Candidate-choice and electoral reforms:** [House of Representatives, electoral-system note explaining the Act of 27 December 2000 and the reduced devolutive effect of list votes](https://www.lachambre.be/kvvcr/pdf_sections/pri/fiche/fr_00_37.pdf); [House report on the Acts of 13 December 2002, including the 5% threshold and provincial constituencies](https://www.dekamer.be/FLWB/PDF/52/0037/52K0037006.pdf); [House bill containing the candidate-choice, threshold, and party-accounting reforms](https://www.lachambre.be/FLWB/pdf/50/1806/50K1806001.pdf).
- **S13 — 2003 expanded adjudication and electoral operation:** [Constitutional Court, official history](https://en.const-court.be/court/presentation/history-of-the-court); [Constitutional Court, Judgment 84/2003](https://en.const-court.be/a/84/2003); [IPU, 18 May 2003 House election](https://data.ipu.org/parliament/BE/BE-LC01/election/BE-LC01-E20030518); [VRT, operation of the 5% threshold since 2003](https://www.vrt.be/vrtnws/en/2019/05/08/elections-2019-the-5-electoral-threshold/).
- **S14 — 2012 Brussels electoral and constitutional package:** [Belgian Senate, official Moniteur text of 22 August 2012](https://www.senate.be/actueel/homepage/Staatshervorming/Moniteur_%20du_22-08-2012.pdf); [Belgium.be, Sixth State Reform and its staged implementation](https://www.belgium.be/fr/la_belgique/connaitre_le_pays/histoire/la_belgique_a_partir_de_1830/constitution_de_l_etat_federal/sixieme_reforme_etat).
- **S15 — 2013 integrity checking:** [Federal Ombudsman, new professional-integrity mandate effective 15 September 2013](https://www.federaalombudsman.be/en/about-us/25-years-at-the-service-of-citizens-and-the-federal-parliament); [Belgian Justice/GRECO, Act of 15 September 2013 on reporting suspected integrity breaches](https://justitie.belgium.be/sites/default/files/downloads/2020-01_grecoeval5rep3-en-belgium.pdf).
- **S16 — 2014 Senate, tenure, and checking reforms:** [Belgian Senate, official Moniteur text of 31 January 2014](https://www.senate.be/actueel/homepage/Staatshervorming/Moniteur_%20du_31-01-2014.pdf); [official Constitution, Articles 46, 63–69, 74–82, and 167](https://www.dekamer.be/kvvcr/pdf_sections/publications/constitution/grondwetfr.pdf).
- **S17 — Emergency and excluded-activity cross-check:** [Venice Commission, Belgian emergency-law framework](https://www.venice.coe.int/files/EmergencyPowersObservatory/BEL-E.htm); [Council of State, coordinated-laws history](https://www.wipo.int/wipolex/en/legislation/details/389); [Belgium.be, third and fourth state reforms](https://www.belgium.be/en/about_belgium/country/history/belgium_from_1830/formation_federal_state/third_and_fourth_reform_of_state).

## 3. National-scope application and dating

RegimeChange requires a new general rule directly governing national political access or authority. Accepted components are national voting/candidacy and eligibility, party finance, selection/composition/succession of national officers, constitutional adjudication, judicial governance, parliamentary inquiry and confidence, ministerial responsibility, ombudsman checking, and substantive national electoral-selection rules. Devolution and local offices alone, rights and policy alone, economic administration, ordinary judicial/criminal procedure, technical electoral administration, routine parliamentary scheduling, individual royal succession, annual appropriations, and failed proposals are excluded. A mixed constitutional revision is accepted only through an independently qualifying national component.

Formal events use the act's promulgation year, with implementation dates kept separate. The promulgated 2002 Article 157 is therefore included in 2002 despite CCP's 2003 publication-year row; the independent Special Act of 9 March 2003 is coded in 2003. The five acts promulgated on 30 December 1992 are assessed on content and do not create a positive 1992 row. The coordinated Constitution of 17 February 1994 does not duplicate the substantive 1993 reform.

StructuralChange uses effective rather than promulgation years, requires different dimensions with `end-start <= 2`, and treats seat arithmetic, franchise expansion without a changed representative relationship, and persistence as insufficient. Candidate-choice and exclusion rules qualify under dimension (b) only where they alter exclusion, territorial representation, or dependence on party leadership. Party finance under dimension (c) requires a continuing organization, recurring ordinary support, a durable rule, and actual operation. Overlapping possible pairs are resolved without reusing an earlier dimension as a rolling justification.

## 4. Accepted formal-event ledger

“Non-event” means CCP records no constitutional event; the listed act independently establishes the qualifying national rule.

| ID | Year | CCP status | Qualifying act(s) and national content | Sources |
|---|---:|---|---|---|
| RC-BEL-01 | 1945 | Non-event | Decree-law of 19 September on civic purge: general deprivation of civil and political rights, including national electoral eligibility, for collaboration categories. | S1, S2, S4 |
| RC-BEL-02 | 1946 | Non-event | Law of 23 December creating the Council of State as a national administrative adjudication and advisory institution. | S1, S2, S4 |
| RC-BEL-03 | 1948 | Non-event | Law of 27 March granting women national voting and candidacy rights on equal terms with men; Law of 14 June revising the general civic-purge rules and restoration of political rights. | S1, S2, S4 |
| RC-BEL-04 | 1952 | Non-event | Law of 29 February modifying the 1948 civic-purge framework and the general recovery/deprivation of political rights. | S1, S2, S4 |
| RC-BEL-05 | 1961 | Non-event | Law of 30 June on civic purge: replacement of the 1948/1952 framework and general termination or continuation of political-rights deprivations. | S1, S2, S4 |
| RC-BEL-06 | 1968 | Amendment, evntid 2008 | Article 131bis barred constitutional revision in wartime or when the chambers cannot meet freely on national territory, a substantive national emergency/constitutional-authority rule. | S1, S2, S3 |
| RC-BEL-07 | 1970 | Amendment, evntid 87 | The 24 December revision created parliamentary linguistic groups and the alarm-bell suspension/review procedure (Articles 32bis and 38bis), plus executive linguistic parity (86bis). These are national checking rules, independent of devolution. | S1, S2, S3 |
| RC-BEL-08 | 1971 | Amendment, evntid 1311 | Article 49 fixed the Chamber at 212 members and its apportionment rule; the 14 June repeal of Article 139 changed national ministerial/judicial responsibility. Seat arithmetic is not used for StructuralChange. | S1, S2, S3 |
| RC-BEL-09 | 1980 | Amendment, evntid 2010 | Article 107ter created the nationwide Court of Arbitration and its jurisdiction over law/decree conflicts; Senate eligibility rules also changed. | S1, S2, S3, S5 |
| RC-BEL-10 | 1981 | Amendment, evntid 2011 | Article 47 lowered national voting age to 18; Article 100 constitutionalized judicial lifetime appointment, retirement, removal, and consent to transfer. | S1, S2, S3 |
| RC-BEL-11 | 1983 | Amendment excluded; separate statute accepted | The Article 59ter amendment concerns the German-speaking Community. The Law of 28 June organized the national Court of Arbitration's composition, jurisdiction, and operation and independently qualifies. | S1, S2, S3, S5 |
| RC-BEL-12 | 1984 | Amendment, evntid 2013 | Article 39 required secret ballots for elections and candidate presentations in the chambers; Article 84 constrained constitutional changes to royal powers and related provisions during regency. | S1, S2, S3 |
| RC-BEL-13 | 1985 | Amendment, evntid 2014 | Repeal of Article 56bis eliminated the 21 special occupational, property, educational, and other eligibility categories for directly elected senators, leaving the general age/residence/nationality framework. | S1, S2, S3 |
| RC-BEL-14 | 1987 | Non-event | Law of 13 April changed Brabant list-grouping and the territorial/language relationship of national candidates and mandates. | S1, S2, S6 |
| RC-BEL-15 | 1988 | Amendment, evntid 1312 | Article 107ter expanded the Court of Arbitration to review Articles 6, 6bis, and 17 and other constitutionally designated provisions, and allowed designated authorities, interested persons, and referring courts to invoke review. | S1, S2, S3, S5 |
| RC-BEL-16 | 1989 | Amendment excluded; separate statutes accepted | The constitutional amendment concerns Community competences. The Act of 4 July created campaign-finance controls and recurring grants to continuing parties; the Special Act of 6 January reorganized and expanded the Court's operation. | S1, S2, S3, S5, S7 |
| RC-BEL-17 | 1991 | Amendment, evntid 2016 | Article 50 lowered Chamber eligibility to 21; Articles 60–61 changed hereditary royal succession to ordinary primogeniture without male-only exclusion. Other language/devolution provisions are not needed. | S1, S2, S3 |
| RC-BEL-18 | 1993 | Amendment, evntid 88 | The 5 May reform changed Senate composition and selection, differentiated bicameral authority, and assigned confidence and public-finance control to the House. Article 107quinquies constitutionalized the Council of State's composition and administrative adjudication/advisory authority. | S1, S2, S3, S8 |
| RC-BEL-19 | 1994 | Amendment, evntid 89 | Law of 24 May required candidate lists to limit same-sex overrepresentation and supplied invalidity consequences, directly governing national candidacy; the coordinated Constitution retains the new bicameral rules without another event. | S1, S2, S3, S8 |
| RC-BEL-20 | 1995 | Non-event | Law of 22 March created the independent Federal Ombudsman to investigate complaints and report to the House; Law of 23 March added political-eligibility deprivation for specified genocide-related convictions. | S1, S2, S9 |
| RC-BEL-21 | 1996 | Amendment, evntid 2017 | Article 59 changed parliamentary immunity, judicial coercion, and chamber authorization; Law of 30 June amended the general parliamentary-inquiry powers, evidence, publicity, and confidentiality rules. | S1, S2, S3, S10 |
| RC-BEL-22 | 1997 | Amendment, evntid 1313 | The 28 February revision again changed Article 59 on prosecution and coercive measures against members and chamber involvement, a direct national tenure/checking rule. Other local-government amendments are excluded. | S1, S2, S3 |
| RC-BEL-23 | 1998 | Amendment, evntid 2018 | Article 103 established ministerial responsibility and prosecution through the Court of Appeal with House authorization; Article 151 created the High Council of Justice. The 18 December electoral act created voting rights for Belgians abroad. | S1, S2, S3, S11 |
| RC-BEL-24 | 2000 | Amendment excluded; separate statute accepted | Article 147 concerns Court of Cassation jurisdiction and is not needed. The Act of 27 December halved the devolutive effect of list votes and abolished the titular/substitute distinction, changing candidate choice and succession in national elections. | S1, S2, S3, S12 |
| RC-BEL-25 | 2002 | Amendments, evntid 90 and date-corrected 4040 | Articles 10 and 11bis guaranteed equal access by women and men to elective mandates and required sex-differentiated governments. Article 157 governed military courts in wartime. The 13 December electoral acts introduced provincial constituencies, a 5% exclusion threshold, and changed candidate/party accounting. | S1, S2, S3, S12 |
| RC-BEL-26 | 2003 | Amendment excluded; separate statute accepted | Article 157 is included in 2002 by promulgation. The Special Act of 9 March expanded the Court of Arbitration's jurisdiction to Articles 10, 11, and 24 and entered into force on 21 April 2003. | S1, S2, S5, S13 |
| RC-BEL-27 | 2004 | Amendment, evntid 2020 | Article 67 specified when Community senators who cease to hold their Community mandate nevertheless retain their Senate mandate, directly governing national-officer tenure. | S1, S2, S3 |
| RC-BEL-28 | 2012 | Amendment, evntid 3925 | Article 63 added special modalities protecting Dutch- and French-speakers in former Brabant and entrenched changes to those modalities by special majority, directly changing national territorial electoral selection. Other devolution and judicial-administration provisions are not needed. | S1, S2, S3, S14 |
| RC-BEL-29 | 2013 | Non-event | Act of 15 September gave the Federal Ombudsman a general professional-integrity reporting, investigation, and whistleblower-protection function within federal public authorities, operative from that date. | S1, S2, S15 |
| RC-BEL-30 | 2014 | Amendment, evntid 4272 | The Sixth Reform replaced direct election of senators with 60 designated/co-opted senators, set five-year Chamber terms, lowered eligibility to 18, changed dissolution/confidence, treaty-consent, and House/Senate authority. | S1, S2, S3, S16 |

All other years have `regime_change = 0`. Multiple qualifying acts in one year collapse into the one annual ID.

## 5. Complete CCP disposition

| CCP year/event | Disposition |
|---|---|
| 1968, evntid 2008 | **Accepted — RC-BEL-06:** Article 131bis establishes a national emergency/constitutional-revision rule. |
| 1969, evntid 2009 | **Excluded:** Article 70 concerns annual session timing and minimum duration, routine parliamentary administration without a demonstrated new substantive access, selection, or checking capacity. |
| 1970, evntid 87 | **Accepted — RC-BEL-07:** national parliamentary linguistic groups, alarm-bell review, and executive parity. |
| 1971, evntid 1311 | **Accepted — RC-BEL-08:** Chamber composition and ministerial responsibility; the seat total alone supplies no structural dimension. |
| 1980, evntid 2010 | **Accepted — RC-BEL-09:** creation of the national Court of Arbitration and national adjudication. |
| 1981, evntid 2011 | **Accepted — RC-BEL-10:** national franchise and judicial tenure. |
| 1983, evntid 2012 | **CCP content excluded; separate statute accepted — RC-BEL-11:** Article 59ter is devolution; the Court statute independently qualifies. |
| 1984, evntid 2013 | **Accepted — RC-BEL-12:** secret selection ballots and regency constraints. |
| 1985, evntid 2014 | **Accepted — RC-BEL-13:** elimination of special Senate eligibility categories. |
| 1988, evntid 1312 | **Accepted — RC-BEL-15:** expanded constitutional adjudication and standing. |
| 1989, evntid 2015 | **CCP content excluded; separate statutes accepted — RC-BEL-16:** devolution is not needed; permanent party finance and the Court statute qualify. |
| 1991, evntid 2016 | **Accepted — RC-BEL-17:** eligibility and hereditary succession. |
| 1993, evntid 88 | **Accepted — RC-BEL-18:** national bicameral selection/authority and the Council of State. |
| 1994, evntid 89 | **Accepted — RC-BEL-19:** statutory candidate-list access rules; the constitutional coordination is not a duplicate. |
| 1996, evntid 2017 | **Accepted — RC-BEL-21:** Article 59 and the independent inquiry statute. |
| 1997, evntid 1313 | **Accepted — RC-BEL-22:** Article 59 parliamentary prosecution/checking. |
| 1998, evntid 2018 | **Accepted — RC-BEL-23:** ministerial responsibility, High Council of Justice, and expatriate voting. |
| 1999, evntid 2019 | **Excluded:** Article 150 concerns juries and Article 41 local/provincial consultation, not national political access or authority. |
| 2000, evntid 1314 | **CCP content excluded; separate statute accepted — RC-BEL-24:** Article 147 is ordinary court jurisdiction; the candidate-choice statute independently qualifies. |
| 2001, evntid 1315 | **Excluded:** Article 184 concerns integrated-police organization, not a new general political access or checking rule. |
| 2002, evntid 90 | **Accepted — RC-BEL-25:** equal access to elective mandates; independent electoral and wartime-court rules also qualify. |
| 2003, evntid 4040 | **CCP Article 157 date-corrected to 2002; separate statute accepted — RC-BEL-26:** expanded Court jurisdiction is the 2003 qualifying act. |
| 2004, evntid 2020 | **Accepted — RC-BEL-27:** Senate tenure. |
| 2005, evntid 91 | **Excluded:** death-penalty abolition, terminology, local/provincial popular consultation, and transitional implementation, with no qualifying national political component. |
| 2007, evntid 3737 | **Excluded:** sustainable-development policy and renaming of the Court, without a new national access or checking rule. |
| 2008, evntid 3738 | **Excluded:** Article 22bis children's rights without a direct national access or checking change. |
| 2012, evntid 3925 | **Accepted — RC-BEL-28:** special national electoral-selection modalities for former Brabant. |
| 2014, evntid 4272 | **Accepted — RC-BEL-30:** indirect Senate selection, terms, eligibility, dissolution, and bicameral authority. |
| 2017, evntid 10215 | **Excluded:** Article 12 changes detention from 24 to 48 hours, a general criminal-procedure/rights provision rather than a national political access or checking rule. |
| 2019, evntid 10216 | **Excluded:** Article 149 concerns publication of judgments and ordinary judicial administration, not a new national political rule. |

The **45 CCP non-event years** are 1945–1967, 1969, 1972–1979, 1982, 1986–1987, 1990, 1992, 1995, 2000–2001, 2006, 2009–2011, 2013, 2015–2016, and 2018. Nine become positive through separate official acts. The other **36 non-event years remain zero**. Together with the eight fully excluded CCP-event years, there are 44 zero years and 30 formal positive years. CCP 2003 is positive through a separate act and does not alter that partition.

## 6. Additional non-CCP candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1945 ordinary election and postwar administration | Existing rules operate; RC-BEL-01 rests specifically on civic-purge political exclusions, not on alternation or postwar administration. |
| 1947 civic-purge bill | Proposal is screened, not independently coded; the general 1948 and 1952 enacted revisions control. |
| 1948 Council of State installation | Operative evidence, not a second formal event; RC-BEL-02 uses promulgation in 1946. |
| 1950 consultative Royal Question referendum and 1951 royal succession | One-off consultation and individual abdication/succession under existing rules, not a durable general national access mechanism or a second structural dimension. |
| 1961 special economic powers and administrative measures | Economic/delegated administration, excluded; RC-BEL-05 rests on the civic-purge act. |
| 1967 Judicial Code and 1973 coordinated Council of State laws | Ordinary judicial organization and coordination, with no demonstrated new general national checking rule. |
| 1969 Article 70 session rule | Routine parliamentary scheduling, rejected as noted above. |
| 1975 enterprise accounting | Business accounting, not permanent party integration; later 1989 party-specific mechanisms control. |
| 1990 royal inability and government formation | Individual circumstance and operation of existing rules, not a new general rule. |
| 1992 five acts promulgated on 30 December | Devolution, territorial/institutional implementation, and transitional provisions establish no qualifying national access or checking rule; no positive 1992 event. |
| 1994 coordinated Constitution | Coordination without an additional substantive change beyond the 1993 reform; 1994 instead rests on the candidate-list statute. |
| 1999 Article 150 jury rule and local consultation | Ordinary criminal adjudication and subnational government, excluded. |
| 2000 Article 147 Court of Cassation | Ordinary judicial jurisdiction; the separate candidate-choice act supplies the positive year. |
| 2001 Article 184 integrated police | Public administration and transitional personnel implementation, excluded. |
| 2005 death penalty, terminology, and local consultation | Rights/policy, terminology, and local rules, excluded. |
| 2006 party-finance amount adjustments | Existing grant amounts and implementation, not a new general financing mechanism. |
| 2007 sustainable development and Court renaming | Policy and renaming, excluded. |
| 2008 children's rights | Rights alone, excluded. |
| 2009–2011 BHV negotiations and government formation | Proposals, government alternation, and unresolved negotiations; only the enacted 2012 text qualifies. |
| 2013 Ombudsman integrity centre | Accepted independently as a new checking mandate, not as routine administration. |
| 2015–2016 electoral administration and routine judicial measures | Technical administration, out-of-country procedures, and ordinary judicial measures, excluded. |
| 2017 detention rule | General criminal procedure, excluded. |
| 2018 municipal/constituency maintenance and judicial administration | Technical electoral and judicial administration, excluded. |
| 2019 electronic publication of judgments | Ordinary judicial administration, excluded. |
| Ordinary elections, individual appointments, successions, and judgments throughout | Operate existing rules; they are used only as implementation evidence where expressly stated. |

## 7. Accepted StructuralChange episodes

### PS-BEL-01 — process [1983,1985], principal year 1985

**Effective pair: (a) 1984 + (b) 1985. Confidence: medium-high. Direction: new constitutional adjudication alongside less restrictive national representation.**

- **(a) Constitutional adjudication — anchor:** Article 107ter and the Law of 28 June 1983 organized the Court of Arbitration's composition, jurisdiction, and operation (S3, S5).
- **Effective evidence:** the Court was inaugurated on **1 October 1984** and delivered its first judgment on **5 April 1985**, demonstrating actual exercise of the new review capacity (S5).
- **(b) Independence/form of representation — anchor:** repeal of Article 56bis eliminated 21 special occupational, property, educational, and status qualifications for directly elected senators (S3).
- **Effective evidence:** the general eligibility rule replaced the special categories in 1985. This changes who can represent the nation and removes corporatist/property-style dependence, rather than merely expanding the electorate (S3).
- **Window:** `1985-1984 = 1`.

**Review alternative:** if special-eligibility repeal is treated as access alone with no changed representative relationship, the episode fails; simple voting-age expansion is not used as (b).

### PS-BEL-02 — process [1987,1988], principal year 1988

**Effective pair: (b) 1987 + (a) 1988. Confidence: high. Direction: altered territorial/language representation and stronger constitutional checking.**

- **(b) Territorial representation and candidate dependence — anchor:** the Law of 13 April 1987 changed Brabant list grouping and the territorial/language selection of national representatives (S6).
- **Effective evidence:** the new rule governed the December 1987 national election, directly changing the candidate/constituency relationship (S6).
- **(a) Constitutional adjudication — anchor:** the July 1988 Article 107ter expansion added review of equality and education provisions, designated additional constitutional provisions, and broadened access to the Court (S3).
- **Effective evidence:** the expanded jurisdiction entered force in 1988 and was organized by the Special Act of 6 January 1989, after which the Court exercised the wider review authority (S3, S5).
- **Window:** `1988-1987 = 1`.

This is the earliest valid use of the expanded Court dimension. It is not reused to justify a separate 1989 threshold.

### PS-BEL-03 — process [1989,1991], principal year 1991

**Effective pair: (c) 1989 + (b) 1991. Confidence: high. Direction: durable multiparty integration into public finance and broader national candidacy.**

- **(c) Permanent party–state finance — anchor:** the Act of 4 July 1989 established recurring parliamentary grants to continuing political parties, with accounting and audit requirements (S7).
- **Effective evidence:** institutional records report **152 million francs in grants in 1989**, followed by recurring annual grants and reporting. Beneficiaries were continuing parties, support concerned ordinary organization, entitlement was rule-based, and payments/audit actually operated (S7).
- **(b) Candidacy/representative relationship — anchor:** Article 50 lowered Chamber eligibility from 25 to 21, changing the eligible national representative pool (S3).
- **Effective evidence:** the rule governed subsequent national selection and was not a seat-count or party-share inference (S3).
- **Window:** `1991-1989 = 2`.

This episode uses the new 1989 financing change once; it does not recycle the Court expansion used in PS-BEL-02.

### PS-BEL-04 — process [1993,1996], principal year 1996

**Effective pair: (a) 1995 + (b) 1996. Confidence: medium-high. Direction: differentiated bicameral checking and enforceable gender-balanced candidacy.**

- **(a) Bicameral authority and control of rulers — anchor:** the 1993 reform assigned confidence and public-finance control to the House, redefined Senate authority, and created a mixed directly elected/community/co-opted Senate (S8). The changed dissolution/confidence relationship also bears on dimension (d), but is not needed separately.
- **Effective evidence:** the new Senate was directly elected on **21 May 1995**, and the reallocated authority operated in the new legislature (S8).
- **(b) Candidate-choice and access — anchor:** the Law of 24 May 1994 limited same-sex overrepresentation on candidate lists and made noncompliant lists invalid (S8).
- **Effective evidence:** the rule applied from the 1996 electoral cycle, changing actual candidate-list formation and access to mandates (S8).
- **Window:** `1996-1995 = 1`.

**Alternative endpoint 1995:** available only if the 1994 statute is treated as self-executing immediately; the principal coding uses actual 1996 application and does not infer structural change from eventual female seat shares.

### PS-BEL-05 — process [1998,2000], principal year 2000

**Effective pair: (a) 2000 + (b) 2000. Confidence: high. Direction: objective judicial-governance selection and greater candidate-choice independence.**

- **(a) Judicial-governance appointment capacity — anchor:** Article 151 and the Law of 22 December 1998 created the High Council of Justice and its role in nomination, presentation, and judicial administration (S3, S11).
- **Effective evidence:** the Council held its **first assembly in 2000** and thereafter exercised nomination/presentation functions, transferring practical appointment preparation away from unilateral executive control (S11).
- **(b) Candidate-choice/party dependence — anchor:** the Act of 27 December 2000 halved the devolutive effect of list votes and abolished the titular/substitute distinction, changing the weight of individual preference and succession (S12).
- **Effective evidence:** the new preference and succession rule was legally operative in 2000 and administered in the 2003 national election; the election corroborates implementation but does not supply the dimension (S12, S13).
- **Window:** `2000-2000 = 0`.

### PS-BEL-06 — process [2002,2003], principal year 2003

**Effective pair: (a) 2003 + (b) 2003. Confidence: high. Direction: broader constitutional review and formal exclusion of sub-threshold lists from mandates.**

- **(a) Constitutional adjudication — anchor:** the Special Act of 9 March 2003 expanded review to Articles 10, 11, and 24, effective **21 April 2003** (S5, S13).
- **Effective evidence:** the Court issued decisions in 2003 under the expanded framework, including Judgment 84/2003 (S13).
- **(b) Exclusion from representative mandates — anchor:** the Acts of 13 December 2002 introduced a **5% constituency threshold** and provincial constituencies (S12).
- **Effective evidence:** the threshold governed the **18 May 2003** national election, directly determining which lists could receive mandates; the resulting winners are not the basis of the code (S12, S13).
- **Window:** `2003-2003 = 0`.

The earlier 2002 promulgation supplies the formal event; the 2003 election supplies the effective representation year.

### PS-BEL-07 — process [2012,2014], principal year 2014

**Effective pair: (a) 2013 + (b) 2014. Confidence: high. Direction: new integrity checking and replacement of direct with indirect Senate representation. Additional (d) dissolution/confidence changes occur in 2014 but are not needed for the pair.**

- **(a) Ombudsman integrity checking — anchor:** the Act of 15 September 2013 gave the Federal Ombudsman a new professional-integrity reporting and investigation function and whistleblower-protection role (S15).
- **Effective evidence:** the Integrity Centre began operating on **15 September 2013**, receiving and investigating reports within federal public authorities (S15).
- **(b) Form of national representation — anchor:** the 2014 constitutional reform replaced direct election of 40 senators with a 60-member body designated by Community/Regional Parliaments and co-opted members, with a two-thirds same-sex cap (S16).
- **Effective evidence:** the new Senate was constituted after the **25 May 2014** elections, ending direct Senate election and changing representatives' dependence and selection channel (S16).
- **Window:** `2014-2013 = 1`.
- **Additional 2014 control-of-rulers evidence:** Article 46 restricted dissolution to specified confidence/no-confidence conditions and five-year terms were introduced (S16). This supports dimension (d) but is not relabelled as a separate episode.

The 2012 Brabant modalities are formal background and operative electoral context, not an extra rolling dimension.

## 8. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1948 | Civic-purge exclusion (b) in 1945; Council of State created in 1946 and installed in 1948 (a) | The earliest operative Court year is 1948, so `1948-1945 = 3`, outside the permitted window. The 1948 franchise expansion is not automatically dimension (b); women's voting does not rescue the pair. |
| 1952–1961 | General recovery/deprivation of political rights | Repeated access/representation changes remain (b); no new different dimension demonstrated. |
| 1968–1971 | Emergency revision rule, alarm bell, Chamber arithmetic, ministerial responsibility | Checking changes remain (a); the Chamber seat total is arithmetic, and franchise alone is not (b). |
| 1972–1979 | Coordinated laws, administration, and elections | Coordination and operation of existing rules; no new two-dimensional transformation. |
| 1980–1984 | Voting age, judicial tenure, Court creation | Voting-age expansion alone is not (b); judicial tenure and adjudication remain (a). The operative Court begins only in 1984, so 1981 → 1984 exceeds two years. |
| 1987–1991 as alternative rolling construction | 1987 territorial candidates, 1988 Court expansion, 1989 party finance, 1991 eligibility | PS-BEL-02 uses (b) 1987 + (a) 1988 and PS-BEL-03 uses (c) 1989 + (b) 1991. Pairing 1989 finance back to the already used Court dimension would recycle persistence and is rejected. |
| 1993–1996 as alternative endpoint | 1993 parliamentary reform, 1994 candidate quotas, 1995 new Senate | PS-BEL-04 uses (a) 1995 + (b) 1996. Treating quotas as immediately effective would support principal year 1995, but the principal coding uses the observed 1996 cycle. |
| 1995–1999 | Ombudsman, inquiry, parliamentary immunity, High Council, expatriate voting | These are predominantly repeated checking dimension (a). The 1998/1999 judicial changes are not paired with a new representation or party–state change; no episode. |
| 1999–2002 | Jury rule, police organization, equal access, candidate-choice reform | Jury and police are excluded. Equal access is (b), while High Council and preference reform are retained separately in PS-BEL-05; no extra rolling event. |
| 2000–2003 as one repeated sequence | High Council, preference reform, equal access, threshold, expanded Court | PS-BEL-05 uses (a)+(b) 2000. PS-BEL-06 uses new (a) 2003 + new (b) 2003 threshold. The 2000 preference rule is not reused as the threshold's justification. |
| 2004–2008 | Senate tenure, death penalty, terminology, policy, Court renaming | At most checking/tenure continuity or excluded rights/policy; no new distinct effective pair. |
| 2009–2011 | Failed BHV proposals and government formation | No enacted new dimension; no structural event. |
| 2012–2014 as multiple rolling episodes | Brabant modalities, integrity checking, indirect Senate, dissolution | Only one episode is retained. Brabant is representation context; integrity checking (a) pairs with indirect Senate (b). Dissolution is additional (d), not another episode. |
| 2015–2019 | Technical electoral administration, detention, publication of judgments | No new qualifying dimension; ordinary administration and rights/procedure are excluded. |

All remaining windows have at most one supported new dimension, the same dimension relabelled, devolution only, routine administration, or persistence of an earlier transformation.

## 9. Annual-file construction and interpretation

The BEL rows in `data_clean/regime_structural.csv` have exactly the six columns in the required order: `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.

- 75 ordered BEL rows, one for each year 1945–2019;
- `regime_change = 1` for RC-BEL-01 through RC-BEL-30, otherwise 0;
- `structural_change = 1` only in the seven principal years;
- formal IDs are sequential and empty in formal-zero years;
- structural IDs are sequential and empty outside principal years;
- corresponding zero rows have blank IDs;
- multiple acts in a year collapse into one annual ID.

Consequently, 1987 has a formal event without a structural event; 1988 crosses the representation/checking threshold; 1989 has permanent party finance without a new episode because the Court dimension had already been used; and 1991 crosses the party-finance/eligibility threshold. Formal change and structural transformation are event series, not democracy scores or claims of institutional completion.

### Review-sensitive judgments

1. **PS-BEL-01:** repeal of the special Senate eligibility categories is treated as changed representative independence, not as mere franchise expansion. Rejecting that interpretation removes the episode.
2. **PS-BEL-02:** the 1987 Brabant rule is treated as territorial/candidate representation and actually operating in the December election. The 1988 Court dimension is used only once.
3. **PS-BEL-03:** the 1989 grants satisfy all four permanent-integration tests: continuing party beneficiaries, ordinary recurring support, durable rule, and actual payments/audit. Candidate reimbursement alone would not qualify. The alternative of reusing the 1988 Court dimension to create a 1989 event is rejected as rolling persistence.
4. **PS-BEL-04:** 1996 is the principal year because the candidate-list rules actually apply then; 1995 is the stated alternative if immediate self-execution is preferred. No inference is drawn from female seat totals.
5. **PS-BEL-05:** the first High Council assembly and the new preference rule both occur in 2000. The 2003 election is corroboration and is not used to move the threshold to 2003.
6. **PS-BEL-06:** the 5% threshold is dimension (b) because it governs exclusion from national mandates and actually operated in 2003. Seat shares alone are not evidence.
7. **PS-BEL-07:** 2013 integrity checking and 2014 indirect Senate selection supply the pair. The 2014 dissolution/confidence reform is additional dimension (d), not another event.
8. **Formal-only sensitivities:** 1968 is accepted as an emergency/constitutional-authority rule, while 1969 is rejected as routine session administration. The 1998 expatriate-vote act, 2000 preference rule, and 2013 integrity mandate are included independently of sparse CCP content.

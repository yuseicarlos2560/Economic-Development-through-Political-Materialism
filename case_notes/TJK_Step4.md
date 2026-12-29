# Tajikistan Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The coding applies `docs/Coding_Protocol.md` §§3–4.1 and `docs/STEP4_CODING_WORKFLOW.md` §§1–15 and §17. The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used. Elections and succession are used as operative corroboration only, not as independent structural dimensions.

## Result

- `RegimeChange = 1` in **31 country-years**: **1959, 1961, 1978, 1980, 1981, 1989, 1990, 1991, 1994, 1995, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2007, 2008, 2009, 2010, 2011, 2012, 2014, 2015, 2016, 2017, 2018, and 2019**.
- `StructuralChange = 1` in **1990, 1991, 1996, 2000, and 2016 only**, for **PS-TJK-01 [1989,1990]**, **PS-TJK-02 [1991,1991]**, **PS-TJK-03 [1994,1996]**, **PS-TJK-04 [1997,2000]**, and **PS-TJK-05 [2016,2016]**. Their effective pairs are 1990–1990, 1991–1991, 1994–1996, 1999–2000, and 2016–2016, respectively.
- CCP chronology has explicit coverage in **1991–2019** and four events: **1994 new, evntid 977; 1999 amendment, evntid 978; 2003 amendment, evntid 979; and 2016 amendment, evntid 10060**. The content extract has the same four rows. All four qualify on official legal content. Blank pre-1991 rows are missing coverage, not CCP non-events.
- Review is particularly requested on the separation of the overlapping 1990 and 1991 episodes, the use of actual constitutional-review operation in 1996 rather than the 1994 constitutional date or 1995 Court formation, consolidation of the peace process into one 2000 episode, and the rejection of a separate 2001–2003 judicial/tenure episode. The 2016 episode rests on two independent effects: removal of the incumbent's term-limit constraint and exclusion of religious/atheistic parties.

## Source register

S1 and S2 are candidate sources only. Their supplied TJK extracts were used without reloading the full CCP files. The original raw paths, rather than the temporary extracts, are cited here. Official legal texts decide content and formal dates; institutional records decide effectiveness. CCP's repeated or imputed baseline fields do not independently prove an amendment's content.

- **S1 — Comparative Constitutions Project, Chronology v6:** original raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/). The supplied chronology retains all 75 years and an explicit `ccp_coverage` flag.
- **S2 — Comparative Constitutions Project, Content v3:** original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with categorical conversion disabled for the supplied event extract; [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/). It contains four TJK event rows matching the chronology. The 2016 row has `coding_available = 0`, `coding_imputed = 1`, and points back to 2003; it is navigation, not proof of the 2016 content.
- **S3 — Tajik SSR constitutional baselines:** Presidential Library, [1937 Constitution, adopted 1 March 1937](https://www.prlib.ru/item/1416029), [1978 Constitution, adopted 14 April 1978](https://www.prlib.ru/item/1416052), and [1978 bilingual official edition](https://www.prlib.ru/item/1417607). The 1937 Supreme Soviet, Presidium, Council of Ministers, franchise, candidacy, judicial and procuracy arrangements are the pre-period baseline.
- **S4 — Soviet-era recall and judicial legislation:** Tajikistan's official legal portal, [implementation record identifying the 25 November 1959 Supreme Soviet recall law and its 25 March 1980 revised edition](http://portali-huquqi.tj/publicadliya/view_qonunhoview.php?showdetail=&asosi_id=664); judicial-history research identifying the [5 January 1961 judicial-organization law](https://cheloveknauka.com/istoriya-formirovaniya-novoy-sudebnoy-sistemy-respubliki-tadzhikistan) and the [11 December 1981 replacement](https://lawtheses.com/razvitie-sudebnoy-sistemy-v-tadzhikistane). The separate 1979 local-deputy recall law is subnational and excluded.
- **S5 — 1989 constitutional and national electoral reform:** Presidential Library, [official edition of the 24 November 1989 Tajik SSR Election Law](https://www.prlib.ru/item/1416170); Z. Alizoda, [legal analysis identifying the 23 September constitutional amendment and 24 November national election law and describing their operation](https://cyberleninka.ru/article/n/nekotorye-voprosy-formirovaniya-novogo-zakonodatelstva-o-vyborah-parlamenta-respubliki-tadzhikistan); Garant, [nationally relevant all-Union constitutional redesign of 1 December 1988](https://constitution.garant.ru/history/ussr-rsfsr/1977/zakony/185466/). The 1989 local-election and language acts were screened separately.
- **S6 — 1990 sovereignty, checking, presidency and associations:** primary-text reproduction of the [24 August 1990 Declaration of Sovereignty](https://continent-online.com/Document/?doc_id=39471738); official ADLIA record of [27 August 1990 commencement of constitutional supervision](http://mmih.tj/Search/DocumentView?DocumentId=12609) and [the Constitutional Supervision Law](http://www.portali-huquqi.tj/publicadliya/view_qonunhoview.php?showdetail=&asosi_id=537); official legal-portal identification of [the 29 November 1990 presidency act](http://portali-huquqi.tj/publicadliya/view_qonunhoview.php?showdetail=&asosi_id=2243); National Information Agency of Tajikistan, [institutional history of the presidency](https://khovar.tj/rus/2022/11/organizatsionno-pravovye-osnovy-provedeniya-dnya-prezidenta-respubliki-tadzhikistan/); official portal record identifying [the 12 December 1990 Public Associations Law](http://portali-huquqi.tj/publicadliya/view_qonunhoview.php?showdetail=&asosi_id=2244).
- **S7 — 1991 independence, direct presidential selection and party–state separation:** Supreme Soviet [Resolution 392 of 9 September 1991, primary-text reproduction](https://ru.wikisource.org/wiki/%D0%9F%D0%BE%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5_%D0%92%D0%A1_%D0%A0%D0%B5%D1%81%D0%BF%D1%83%D0%B1%D0%BB%D0%B8%D0%BA%D0%B8_%D0%A2%D0%B0%D0%B4%D0%B6%D0%B8%D0%BA%D0%B8%D1%81%D1%82%D0%B0%D0%BD_%D0%BE%D1%82_09.09.1991_%E2%84%96_392); National Information Agency, [official constitutional/independence history](https://khovar.tj/rus/istoriya/); official portal record identifying [Law 398 of 10 September 1991 on Presidential Elections](http://www.portali-huquqi.tj/publicadliya/view_qonunhoview.php?showdetail=&asosi_id=15879); Gorbachev Foundation archive, [contemporaneous record of President Mahkamov's August 1991 departization decision for law-enforcement and the presidential apparatus](https://www.gorby.ru/archival/vnutrpolitika/post_2615); I. Abdulloev, [institutional account of departization and the party transition](https://cyberleninka.ru/article/n/iz-istorii-reformirovaniya-politicheskoy-sistemy-v-tadzhikistane).
- **S8 — 1994 constitutional and electoral package:** National Centre of Legislation under the President, [Law 974 of 20 July 1994 on constitutional reform](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=35&language=ru), [Constitutional Law 1042 of 21 July 1994 on Presidential Elections](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=7&language=ru), and [Constitution adopted by referendum on 6 November 1994](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=1&language=ru); [primary English text](https://natlex.ilo.org/dyn/natlex2/natlex2/files/download/39988/TJK-39988.pdf); the 1999 election statute's [repeal clause identifying the 1 December 1994 Majlisi Oli Election Law](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=6&language=ru).
- **S9 — 1995 implementing statutes:** National Centre of Legislation, [Constitutional Law 94 of 3 November 1995 on the Emergency Regime](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=9&language=ru), [Constitutional Law 106 of 4 November 1995 on Referendum](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=10&language=ru), [2001 Government Act and repeal of the 3 November 1995 predecessor](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=17&language=ru), and [2014 Courts Act identifying the earlier judicial statutes](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=20&language=ru); [primary-source inventory of the 1995 Majlisi Oli, deputy, government, Constitutional Court, Supreme Court, judicial-organization, judges, economic-court and referendum statutes](https://www.dissercat.com/content/stanovlenie-i-razvitie-instituta-parlamenta-v-respublike-tadzhikistan-konstitutsionno-pravov); [Constitutional Court Law 84 of 3 November 1995](https://base.spinform.ru/show_doc.fwx?rgn=5872).
- **S10 — Constitutional Court constitution and operation:** Constitutional Court of Tajikistan, [official institutional history](https://constcourt.tj/ru/o-ks-rt/) and [history of the Court](https://constcourt.tj/ru/o-konstituczionnom-sude-respubliki-tadzhikistan/); [judgment of 23 May 1996 exercising constitutional review](https://base.spinform.ru/show_doc.fwx?rgn=15344); judicial-history account recording that the [seven-member Court began work in February 1996](https://cheloveknauka.com/istoriya-formirovaniya-novoy-sudebnoy-sistemy-respubliki-tadzhikistan).
- **S11 — 1997 constitutional review, emergency law and peace instruments:** [1995 Constitutional Court Law with the 15 May 1997 amendment](http://www.portali-huquqi.tj/publicadliya/view_qonunhoview.php?showdetail=&asosi_id=7457); S9's emergency text and amendment history; UN Peacemaker, [General Agreement on the Establishment of Peace and National Accord, 27 June 1997](https://peacemaker.un.org/en/node/9402), and [Protocol on the Commission on National Reconciliation, 23 December 1996](https://peacemaker.un.org/en/node/9404).
- **S12 — 1998 associations and parties:** National Centre of Legislation, [Law 680 of 13 November 1998 on Political Parties](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=58&language=ru); S7's institutional account identifies the 23 May associations act, the initial veto of the party bill, and enactment of the final act; [2007 replacement Public Associations Law](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=173&language=ru).
- **S13 — 1999 constitutional and implementing reforms:** S8's official consolidated Constitution, presidential-election text and parliamentary-election text; National Information Agency, [official history specifying bicameralism, the five-to-seven-year presidential term and the Council of Justice](https://khovar.tj/rus/istoriya/); judicial-history record identifying [Presidential Decree 48 of 18 December 1999 creating the Council of Justice](https://cheloveknauka.com/istoriya-formirovaniya-novoy-sudebnoy-sistemy-respubliki-tadzhikistan).
- **S14 — Operative bicameral representation in 2000:** Inter-Parliamentary Union, [23 March 2000 Majlisi Milliy selection and presidential appointment record](http://archive.ipu.org/parline-e/reports/arc/2366_00.htm); IPU, [Majlisi Namoyandagon institutional record](https://data.ipu.org/parliament/TJ/TJ-LC01/); National Centre of Legislation, [Constitutional Law 1 of 19 April 2000 on Majlisi Oli](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=16&language=ru).
- **S15 — 2001 national institutional replacements:** National Centre of Legislation, [Constitutional Law 28 of 12 May 2001 on Government](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=17&language=ru), [Constitutional Law 43 of 6 August 2001 on parliamentarians' legal status](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=12&language=ru), [Referendum Law and its 2001 amendments](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=10&language=ru), and [2014 Courts Act's repeal history](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=20&language=ru).
- **S16 — 2002 and 2005 emergency, presidential and procuracy rules:** S9's emergency text identifies the substantive 10 May 2002 and 28 December 2005 amendments; S8's presidential-election text identifies the 28 December 2005 amendment; National Centre of Legislation, [Constitutional Law 107 of 25 July 2005 on the Procuracy](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=18&language=ru).
- **S17 — 2003 and 2004 constitutional, governmental, parliamentary and electoral changes:** S8's Constitution; S15's Government and status texts; S14's Majlisi Oli text; S8's [parliamentary-election text identifying Constitutional Law 44 of 15 July 2004](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=6&language=ru). The 2003 referendum's change from one to two seven-year presidential terms is also documented by [the contemporaneous institutional account](https://www.thenewhumanitarian.org/feature/2003/06/26/focus-constitutional-referendum).
- **S18 — 2007 and 2008 electoral, association, emergency, referendum and Ombudsman rules:** S8's parliamentary-election text; S12's Public Associations Law; S9's emergency text; S15's Referendum Law; National Centre of Legislation, [Law 372 of 20 March 2008 establishing the Human Rights Ombudsman](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=188&language=ru).
- **S19 — 2009 and 2010 legal authority and parliamentary checking:** National Centre of Legislation, [Law 506 of 26 March 2009 on Normative Legal Acts](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=201&language=ru); S14's Majlisi Oli text identifies Law 654 of 29 December 2010, including legislative hearing of executive reports for budget-execution control; S15's Government and S16's Procuracy texts; S12's association-registration amendments.
- **S20 — 2011 and 2012 representative status, electoral, procuracy and Ombudsman rules:** S15's status text identifies Constitutional Law 796 of 26 December 2011, including national-deputy immunity rules; S16's Procuracy text; S18's Ombudsman text identifies the substantive 16 April 2012 expansion of attendance, information, inspection and judicial-access powers; S8's parliamentary-election amendment history.
- **S21 — 2014 and 2015 judicial, electoral and party reforms:** National Centre of Legislation, [Constitutional Law 1083 of 26 July 2014 on the Constitutional Court](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=19&language=ru), [Constitutional Law 1084 of 26 July 2014 on Courts](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=20&language=ru), S9's emergency text, S8's electoral text, S12's Party Law and S18's Ombudsman text. The 2015 Court amendment extends the consequences of unconstitutional provisions; the 2015 party amendments change party prohibitions, organizational reporting and financial control.
- **S22 — 2016 constitutional and Leader-of-the-Nation package:** S8's official consolidated Constitution, especially Articles 8 and 65 and Transitional Provision 3; National Centre of Legislation, [Constitutional Law 1356 of 14 November 2016 on the Founder of Peace and National Unity—Leader of the Nation](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=13&language=ru); S14's Majlisi Oli and S15's Government implementing texts; IFES, [2016 referendum legal and institutional review](https://www.ifes.org/sites/default/files/migrate/2016_ifes_tajikistan_constitutional_referendum_faqs.pdf); [CEC final-results report](https://tj.sputniknews.ru/20160601/1019779239.html).
- **S23 — 2017 and 2018 electoral, legal-act, referendum and judicial reforms:** National Centre of Legislation, [Law 1414 of 30 May 2017 on Normative Legal Acts](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=356&language=ru); S8's presidential and parliamentary texts identify the 21 February 2018 amendments; S15's Referendum Law identifies Constitutional Law 1542 of 3 August 2018; S21's judicial texts and S14–S16's parliamentary/government/procuracy amendment histories.
- **S24 — 2019 CEC, electoral, party and legal-act reforms:** National Centre of Legislation, [Law 1642 of 19 July 2019 on the Central Commission for Elections and Referendums](http://base.mmk.tj/view_sanadhoview.php?showdetail=&sanadID=617&language=ru); S8's presidential and parliamentary texts; S12's Party Law and associations text; S16's Procuracy and S23's normative-acts text. The CEC Act changes the Commission's durable composition, seven-year tenure, appointment/recall, independence, review and budget rules while retaining presidential nomination and lower-chamber election.
- **S25 — Party-finance and operative-party review:** S12's Party Law, especially Articles 12–17, authorizes dues, donations, economic activity, state-media access and electoral participation, but not recurring budget support for permanent ordinary party activity. S7's account documents actual registration and competition. Candidate/election funds in S8's electoral statute and financial-reporting amendments in S21 were screened separately.

## 1. Continuity, national scope and formal dating

TJK is one continuous panel country covering the Tajik SSR's operative order, sovereignty in 1990, independence in 1991, civil-war institutional orders, the 1994 Constitution and later revisions. The 1937 Constitution supplies the pre-period baseline and is not redated to 1945. The 1978 replacement is a formal event within the same series. The 1994 Constitution is another replacement, not a new panel country (S3, S8).

USSR-to-Tajikistan succession is distinct from RUS. The 1977 USSR Constitution and 1988–1990 all-Union reforms supply superior-order context. Measures reorganizing only central USSR organs are not TJK events because Tajik delegates participated. The nationally relevant 1988 all-Union redesign is assessed through the Tajik SSR's own 23 September and 24 November 1989 instruments and the 1990 republican election, not substituted for them. The 1990 Declaration asserted republican supremacy, national allocation of authority and separation of powers; the 9 September 1991 acts established independence and constitutional continuity. Thereafter the panel follows Tajikistan, not USSR/RUS (S3–S8).

Civil-war leadership changes, rival authorities and coercive reorganization are not automatically formal regime events. The 1992 departure of Nabiev, election of Rahmon as Supreme Soviet chairman, creation of armed forces, and emergency implementation do not by themselves establish a new general rule of national access or authority. Only an enacted general national rule qualifies. The 1997 peace instruments are institutional process anchors; the constitutional and statutory changes they generated are assessed separately.

A formal event requires a new general rule directly governing national political access or authority. Local offices and self-government, territorial rules, rights or policy without a national access/checking component, ordinary criminal/civil procedure, technical administration, individual succession and failed proposals are excluded. National party registration and competition, national selection and tenure, executive-legislative authority, emergency/decree powers, constitutional adjudication, ombudsman and substantive parliamentary checking qualify. Formal promulgation or official entry into force controls the annual code; operative implementation separately controls StructuralChange.

## 2. Accepted formal-event ledger

“Non-event” means CCP records no constitutional event in a covered year. “No CCP coverage” is used before 1991. Multiple qualifying acts collapse into one annual ID.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-TJK-01 | 1959 | No CCP coverage | The 25 November law supplied a general procedure for recalling Tajik SSR Supreme Soviet deputies | S4 |
| RC-TJK-02 | 1961 | No CCP coverage | The 5 January judicial-organization law supplied general court organization, judicial selection and authority rules | S4 |
| RC-TJK-03 | 1978 | No CCP coverage | Replacement Tajik SSR Constitution recast republican franchise, candidacy, Supreme Soviet selection/authority, executive composition, judicial selection, procuracy and amendment rules | S3 |
| RC-TJK-04 | 1980 | No CCP coverage | The 25 March revised edition replaced the general national Supreme Soviet deputy-recall procedure; the separately screened parliamentary regulation is not the qualifying component | S4 |
| RC-TJK-05 | 1981 | No CCP coverage | The 11 December judicial-organization statute replaced general court organization, judicial selection/tenure and related authority | S4 |
| RC-TJK-06 | 1989 | No CCP coverage | The 23 September constitutional amendment and 24 November election law changed Supreme Soviet nomination, alternative candidacy, representative selection, commissions and electoral review | S5 |
| RC-TJK-07 | 1990 | No CCP coverage | The sovereignty Declaration allocated legal/institutional authority to the republic; Law 136 created constitutional supervision; the 29 November act created the presidency and its selection; the 12 December associations act supplied national party/association access and competition | S6 |
| RC-TJK-08 | 1991 | CCP non-event | Independence acquired constitutional status; the September constitutional amendments recast national authority; Law 398 supplied direct presidential selection; operative departization changed party–state organization | S1, S2, S7 |
| RC-TJK-09 | 1994 | New, evntid 977 | The constitutional-reform and presidential-election acts supplied general transition and selection rules; the replacement Constitution recast presidential tenure/succession, legislative authority, parties, emergency/decree powers and constitutional adjudication; the 1 December act supplied Majlisi Oli selection rules | S1, S2, S8 |
| RC-TJK-10 | 1995 | CCP non-event | General Majlisi Oli, deputy-status, Government, Constitutional Court, Supreme Court, judicial-organization, judges, economic-court, referendum and emergency statutes supplied national selection, tenure, authority and checking rules | S1, S2, S9 |
| RC-TJK-11 | 1997 | CCP non-event | The 15 May amendment changed Constitutional Court standing, procedure and review; the emergency-law revision changed emergency institutional authority. Peace instruments are retained as process context rather than treated as proof of general law | S1, S2, S11 |
| RC-TJK-12 | 1998 | CCP non-event | The Public Associations Act and final Party Act replaced national formation, registration, permanent organization, electoral participation, support, suspension and dissolution rules | S1, S2, S12 |
| RC-TJK-13 | 1999 | Amendment, evntid 978 | The 26 September referendum created bicameral selection, a seven-year presidential term, executive and judicial changes; presidential and parliamentary election amendments supplied implementing selection rules; Decree 48 established the Council of Justice | S1, S2, S13 |
| RC-TJK-14 | 2000 | CCP non-event | Constitutional Law 1 replaced Majlisi Oli composition, chambers, authority, checking and procedure; related judicial-status amendments supplied general tenure rules | S1, S2, S14 |
| RC-TJK-15 | 2001 | CCP non-event | Replacement Government, Courts, parliamentarian-status and referendum acts supplied general executive-legislative, judicial, representative tenure and direct-lawmaking rules | S1, S2, S15 |
| RC-TJK-16 | 2002 | CCP non-event | Law 33 of 10 May changed emergency approval, separate chamber voting and emergency institutional authority | S1, S2, S16 |
| RC-TJK-17 | 2003 | Amendment, evntid 979 | The 22 June referendum changed presidential eligibility/tenure, including two seven-year terms and the transition rule, and recast related national institutional rules; Government and representative-status amendments supplied implementing rules | S1, S2, S17 |
| RC-TJK-18 | 2004 | CCP non-event | Constitutional Law 44 changed national candidacy, party-list competition, commissions, observation, campaign resources and electoral adjudication; related Majlisi Oli/status acts changed parliamentary authority and tenure | S1, S2, S17 |
| RC-TJK-19 | 2005 | CCP non-event | Presidential-election and emergency amendments changed national selection and special governing authority; the replacement Procuracy Act supplied general national supervision, appointment, organization and checking authority | S1, S2, S16 |
| RC-TJK-20 | 2007 | CCP non-event | Electoral amendments changed national candidacy/access; the replacement Public Associations Act supplied general formation/registration/termination rules; related parliamentary/procuracy amendments changed national institutional authority | S1, S2, S18 |
| RC-TJK-21 | 2008 | CCP non-event | Law 372 created a national Ombudsman with appointment, inquiry, information, inspection and remedial authority; electoral, referendum, emergency and government amendments changed national access and institutional checks | S1, S2, S18 |
| RC-TJK-22 | 2009 | CCP non-event | Law 506 established the hierarchy and legal effect of constitutional laws, statutes, presidential decrees and other national acts; government/procuracy amendments supplied related authority rules | S1, S2, S19 |
| RC-TJK-23 | 2010 | CCP non-event | Law 654 changed Majlisi Oli sessions, national appointments and executive-report/budget-execution oversight; related association-registration and national-institutional amendments were screened for scope | S1, S2, S19 |
| RC-TJK-24 | 2011 | CCP non-event | Constitutional Law 796 changed national-deputy immunity and related tenure/checking rules; procuracy and Ombudsman amendments changed national institutional authority and appointment | S1, S2, S20 |
| RC-TJK-25 | 2012 | CCP non-event | Electoral amendments changed national election administration/access; Law 811 of 16 April expanded the Ombudsman's attendance, information, inspection and judicial-access powers | S1, S2, S20 |
| RC-TJK-26 | 2014 | CCP non-event | Constitutional Laws 1083/1084 replaced Constitutional Court and general judicial selection, tenure, jurisdiction and governance; electoral, emergency and Ombudsman amendments changed national access and checks | S1, S2, S21 |
| RC-TJK-27 | 2015 | CCP non-event | Party amendments changed national party prohibition, organizational reporting and financial control; Constitutional Court amendments expanded the consequences of review; association amendments changed general registration/operation | S1, S2, S21 |
| RC-TJK-28 | 2016 | Amendment, evntid 10060 | The 22 May referendum changed presidential eligibility and the term-limit application, party access, judicial governance and national institutions; the Leader-of-the-Nation and implementing parliamentary/government statutes supplied corresponding rules | S1, S2, S22 |
| RC-TJK-29 | 2017 | CCP non-event | Law 1414 replaced the hierarchy, adoption, publication, effect and suspension rules for national executive/legislative acts; Constitutional Court, electoral, parliamentary, government and procuracy amendments changed national authority | S1, S2, S23 |
| RC-TJK-30 | 2018 | CCP non-event | Constitutional Laws 1507/1508 changed presidential and parliamentary eligibility, selection, administration and review; Law 1542 changed referendum rules; judicial amendments changed national selection/authority | S1, S2, S23 |
| RC-TJK-31 | 2019 | CCP non-event | Law 1642 replaced the CEC's durable composition, tenure, appointment/recall, authority and budget; presidential/parliamentary, party, association, procuracy and legal-act amendments changed national access and institutional authority | S1, S2, S24 |

All other years have `regime_change = 0`.

## 3. Complete CCP disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1994 new, evntid 977 | **Accepted — RC-TJK-09:** replacement national access, selection, tenure, authority and checking rules. The 1994 content row supplies substantive baseline coding, while the official text controls. |
| 1999 amendment, evntid 978 | **Accepted — RC-TJK-13:** bicameral representative selection, presidential tenure, executive/judicial authority and implementing electoral rules directly changed. |
| 2003 amendment, evntid 979 | **Accepted — RC-TJK-17:** presidential eligibility and the general/transition tenure rules directly changed. Rights and other non-political components are not the qualifying basis. |
| 2016 amendment, evntid 10060 | **Accepted — RC-TJK-28:** official Article 65 and Transitional Provision 3 change presidential continuity; Article 8 changes party access; judicial and institutional provisions also qualify. S2's imputed 2003 fields are not used as content evidence. |

This accounts for all four chronology events and all four content rows. Every covered non-event year was screened for national electoral, party/party-finance, constitutional/judicial, emergency and parliamentary-checking instruments. The 1945–1990 blank rows were researched as missing coverage.

## 4. Additional non-CCP candidates and rejected formal acts

| Candidate/year(s) | Decision |
|---|---|
| 1937 Tajik SSR Constitution | Pre-period baseline; not redated into 1945 (S3). |
| 1945–1958 all-Union changes | Central USSR reorganizations were not copied. No separate qualifying Tajik SSR act was established before the 1959 recall rule (S3–S4). |
| 1960–1961 codes | Ordinary criminal/criminal-procedure content is excluded; the 1961 general judicial-organization act qualifies separately (S4). |
| 1977 USSR Constitution and 1988–1990 all-Union reforms | Superior-order context, not RUS events imported into TJK. The separate 1978, 1989 and 1990 republican instruments are assessed on their own text and operation (S3–S6). |
| 1979 local-deputy recall | Subnational-only; the 1959 national act and 1980 national revision are accepted separately (S4). |
| 1980 Supreme Soviet regulation | General parliamentary procedure was screened but is not the basis for RC-TJK-04; the national recall revision supplies the qualifying rule (S4). |
| 1989 language and local-election laws | Language/public policy and subnational selection do not directly change national access or authority; the separate constitutional/national electoral reform qualifies (S5). |
| 1990 press, religion and economic acts | Policy/rights content alone is excluded. Sovereignty, constitutional supervision, presidency and public-association acts qualify independently (S6). |
| Mahkamov's 1990 indirect and Nabiev's 1991 direct personal elections | Personal succession under existing rules is not a separate event. The 1990 office-creation and 1991 general selection statute are the formal acts (S6–S7). |
| 1991 Law 378 changing the republic's name | Renaming alone is excluded; independence, general constitutional and selection changes qualify separately (S7). |
| 1992–1993 leadership, emergency and armed-forces measures | Individual succession, emergency operation and coercive-apparatus creation do not by themselves supply a new general national political rule. No separate formal year was established (S7, S13). |
| 1994 draft constitutions and unsuccessful parliamentary alternative | Failed/unadopted proposals are excluded. The 20/21 July general acts, adopted Constitution and December election act are accepted (S8). |
| 1995 local-election and routine procedural acts | Subnational selection and procedure alone are excluded; national institutional statutes qualify (S9). |
| 1996 local-deputy status and Court judgments | Local status is outside scope. Court judgments operating existing authority are not new formal rules; they supply operative evidence (S9–S10). |
| 1997 amnesty, privatization and similar acts | Policy/criminal clemency without national access/checking content is excluded. Court and emergency amendments qualify (S11). |
| 1998 initial party bill and presidential veto | The vetoed bill was not enacted and is excluded. The final 13 November Party Act is accepted (S12). |
| 1999 local-election Law 858 and annual budget | Local selection and annual implementation are excluded. National constitutional/electoral/judicial changes qualify (S13). |
| 2000 elections and first chamber sittings | Operation of existing/new representative rules supplies structural corroboration, not another formal event (S14). |
| 2002 State Financial Control Act | Executive financial administration without a new parliamentary audit/checking transfer is excluded; the emergency amendment independently qualifies (S16). |
| Annual budgets, including any party-related appropriations | Annual implementation is not a new general rule; no durable permanent-party budget mechanism was established in the reviewed acts (S25). |
| 2006 presidential symbols, military oath and remuneration amendments | Individual/ceremonial status and routine remuneration/administration are excluded (S14–S16). |
| 2010 association registration | Included only as context; the accepted national component is Majlisi Oli's substantive appointment and budget-execution oversight (S19). |
| 2013 territorial, oath and criminal/procuracy-procedure amendments | Territorial administration, oath and routine procedure do not establish an additional qualifying national rule on the reviewed record (S14, S16, S20). |
| 2015 IRPT prohibition | A court judgment under existing law is not a new general rule. The separate party/Court legislation is accepted (S21). |
| 2016 Leader-of-the-Nation status | Individual status alone would be excluded. The annual event rests independently on the referendum's general tenure, eligibility, party-access and judicial rules (S22). |
| 2017–2019 proposals and routine implementation | Unadopted proposals and annual/technical implementation are excluded; the accepted national acts are separately identified (S23–S24). |

Party finance was specifically tested rather than inferred. The 1998 Act's dues, donations and economic-activity rules, state-media access, candidate/election funds, and the 2015 reporting/control amendments do not establish rule-based recurring public support for permanent parties' ordinary organization. No structural dimension (c) is based on party finance (S12, S21, S25).

## 5. Accepted StructuralChange episodes

### PS-TJK-01 — process interval [1989,1990], effective pair 1990–1990, principal year 1990

**Confidence: medium-high. Direction: expanded representative competition and institutional separation, with continuing Communist Party dominance.**

#### Dimension (a): separation/checking — presidency and constitutional supervision operating

- **Legal anchors:** Law 136 of 27 August 1990 created the Constitutional Supervision Committee; the 29 November presidency act created the republican presidency and allocated national executive authority; the sovereignty Declaration supplied the separation-of-powers framework (S6).
- **Effective date:** **1990**, including constitutional supervision from 27 August and the presidency's constitution on 30 November.
- **Operative evidence:** the commencement resolution expressly brought the Committee regime into force and provided selection/tenure arrangements; the Supreme Soviet actually elected the President, who began exercising the new office. These institutional acts, not the personal incumbent, establish operation (S6).

#### Dimension (b): independence of representation — competitive national nomination and selection

- **Legal anchor:** the 24 November 1989 Tajik SSR election law supplied broader nomination, alternative candidacy, self-nomination and representative-selection rules, assessed with the nationally relevant all-Union redesign (S5).
- **Effective date:** **25 February 1990**, when the new Supreme Soviet was selected.
- **Operative evidence:** the election was actually conducted under those rules; the legal/institutional account documents independent candidacy and competition. Winners and Communist seat shares do not supply the dimension (S5).

The effective years satisfy `1990 - 1990 = 0`. The process interval retains the 1989 legal anchor. No inference is drawn from the later civil war or from personal continuity.

### PS-TJK-02 — process interval [1991,1991], effective pair 1991–1991, principal year 1991

**Confidence: medium-high. Direction: party–state separation and direct electoral control, without a claim of durable pluralism.**

#### Dimension (c): party–state relationship — operative departization

- **Legal/institutional anchor:** President Mahkamov's August 1991 decision ordered departization of law-enforcement organs and the presidential apparatus; the subsequent institutional record documents extension through the state apparatus (S7).
- **Effective date:** **August 1991**, on the presidential decision.
- **Operative evidence:** the contemporaneous archive records the actual organizational decision and its covered institutions; the later institutional account confirms implementation. The short-lived attempt to ban the Communist Party is not relabelled as a permanent party monopoly change (S7).

#### Dimension (d): control of rulers — direct national presidential selection

- **Legal anchor:** Law 398 of 10 September 1991 replaced selection solely by the Supreme Soviet with direct nationwide selection (S7).
- **Effective date:** **24 November 1991**, when direct election became operative.
- **Operative evidence:** the presidential election was actually held under that rule. Nabiev's personal victory is not a separate dimension (S7).

The effective years satisfy `1991 - 1991 = 0`. The 1990 presidency and election are not reused as rolling dimensions.

### PS-TJK-03 — process interval [1994,1996], effective pair 1994–1996, principal year 1996

**Confidence: medium-high. Direction: operative constitutional checking combined with a constraint on presidential continuity.**

#### Dimension (d): control of rulers — two-consecutive-term rule

- **Legal anchor:** the 6 November 1994 Constitution prohibited one person from serving more than two consecutive presidential terms (S8).
- **Effective date:** **6 November 1994**, on adoption and commencement of the replacement Constitution.
- **Operative evidence:** the self-executing prohibition immediately changed legal capacity for presidential continuity. No later electoral defeat or alternation is required (S8).

#### Dimension (a): separation/checking — Constitutional Court constituted and exercising review

- **Legal anchors:** the 1994 Constitution supplied review of legislative and executive acts; Law 84 of 3 November 1995 supplied jurisdiction, appointment, standing and decision rules (S8–S10).
- **Effective date:** **1996**, when the seven-member Court began work and issued constitutional-review decisions.
- **Operative evidence:** official institutional history records judicial selection and organization; the 23 May 1996 judgment demonstrates actual exercise of the new review capacity. The 1995 promulgation alone does not supply effectiveness (S10).

The effective years satisfy `1996 - 1994 = 2`; **1996** is the second-dimension year. **Alternative endpoint:** if institution formation rather than demonstrated adjudication were used, 1995 would be a less conservative endpoint; the annual file uses 1996 because the protocol requires operative change.

### PS-TJK-04 — process interval [1997,2000], effective pair 1999–2000, principal year 2000

**Confidence: high. Direction: mixed—weakened tenure control and changed direct/indirect/party-linked representation within the peace settlement.**

#### Dimension (d): control of rulers — presidential term extended

- **Legal anchor:** the 26 September 1999 constitutional referendum extended the general presidential term from five to seven years and recast its continuity rule (S8, S13).
- **Effective date:** **26 September 1999**, after the referendum results and official publication under the constitutional transition rule.
- **Operative evidence:** the term rule was self-executing and immediately changed legally available presidential continuity. Rahmon's personal continuation is corroboration only (S13).

#### Dimension (b): independence/form of representation — indirect/appointed upper chamber and national party-list channel

- **Legal anchors:** the 1999 amendments and Constitutional Law 856 of 10 December replaced the unicameral arrangement with a directly elected lower chamber and an indirectly elected/presidentially appointed Majlisi Milli, while supplying a separate national party-list relationship in the lower chamber (S8, S13–S14).
- **Effective date:** **February–March 2000**, when the new representative channels operated nationally.
- **Operative evidence:** local representative authorities actually elected 25 upper-chamber members and the President appointed eight; lower-chamber deputies were selected through territorial and national party-list channels. The independent change is the representative relationship, not seat totals or resulting party shares (S14).

The effective years satisfy `2000 - 1999 = 1`; **2000** is the second-dimension year. The 1997 General Agreement, Commission on National Reconciliation and 1998 Party Act supply process and party-access context, but no duplicate episode is coded for 1997–1999.

### PS-TJK-05 — process interval [2016,2016], effective pair 2016–2016, principal year 2016

**Confidence: high. Direction: weakened control of the incumbent and narrower party access.**

#### Dimension (d): control of rulers — incumbent removed from the existing term-limit constraint

- **Legal anchors:** revised Article 65 and Transitional Provision 3 restarted the two-consecutive-term count only after the current President's term; the Leader-of-the-Nation package supplied the corresponding special application (S22).
- **Effective date:** **22 May 2016**, upon the referendum result and official publication.
- **Operative evidence:** the referendum was administered and its final results announced; the transition rule immediately changed the incumbent's legal capacity to seek further terms. Later candidacy is not needed to prove that legal change (S22).

#### Dimension (b): independence/access of representation — religious/atheistic party exclusion

- **Legal anchor:** revised Articles 8 and 30 prohibited national/religious party formation and removed the prior constitutional permission to create religious and atheistic parties, preventing re-entry through those channels (S8, S22).
- **Effective date:** **22 May 2016**, with the constitutional amendment.
- **Operative evidence:** the prohibition was self-executing as to party-formation capacity; IFES documents its operation in preventing reformation of the banned Islamic Renaissance Party. The 2015 Supreme Court prohibition under existing law is not itself the 2016 dimension (S22).

The effective years satisfy `2016 - 2016 = 0`. Abolition of the Council of Justice supplies additional (a) context, not a relabelled second dimension. No inference rests on Rahmon's personal longevity or electoral vote share.

## 6. Rejected StructuralChange windows

| Window/candidate | Reason |
|---|---|
| 1945–1958 Soviet baseline | No two different effective dimensions were established; routine institutional operation does not create an episode. |
| 1959–1961 recall and judicial rules | Formal national rules exist, but no supported two-dimension effective transformation was established. |
| 1978–1981 replacement, recall and judicial legislation | Formal replacement is established, but party–state or representative change cannot be inferred from the new text alone. |
| 1992–1993 civil-war institutional orders | Leadership replacement, emergency operation and armed-forces creation do not establish two general effective political-power dimensions. |
| 1994–1995 Constitution and Court formation | The Constitution supplies (d), but the Court's actual review begins in 1996. PS-TJK-03 uses that operative date; no 1994 structural flag is inferred from adoption alone. |
| 1996–1998 party and peace instruments | Court operation and party/peace activity do not by themselves supply a new pair. The 1998 Party Act is context for the later peace-settlement transformation. |
| 1997–2000 peace settlement | Consolidated as PS-TJK-04. The 1997 Commission and 1998 party reforms do not create separate rolling episodes; the accepted pair is 1999 tenure plus 2000 representative operation. |
| 2001–2003 judicial/government legislation and presidential tenure | The 2001 judicial/government replacements principally consolidated existing institutions, including the Court and recently created Council of Justice; no new independent operative checking capacity was demonstrated. The 2003 term change therefore remains one supported dimension (d). This is a review-sensitive rejection. |
| 2004–2007 electoral, association and party rules | Access/administration changes are not automatically independent representation; the Public Associations Act excludes parties from its general regime. No permanent-party financing or second dimension was established. |
| 2008–2012 Ombudsman, parliamentary oversight and electoral amendments | Ombudsman and budget/executive-report oversight are repeated dimension (a). Candidacy/administration adjustments do not establish (b), and annual budgets do not create (c). |
| 2014–2015 Court replacement and party regulation | Judicial reform is (a). The party amendments and IRPT's prohibition under existing law do not independently prove a new operative exclusion rule within this window; no (b)+(a) episode is accepted. |
| 2016 constitutional package | Accepted as PS-TJK-05 using (d)+(b). Judicial-governance changes remain (a) and are not used to manufacture another episode. |
| 2017–2019 CEC, electoral, referendum and legal-act reforms | CEC and parliamentary/legal-act reforms remain (a) or formal access rules. The 2019 CEC retained presidential nomination and lower-chamber election/recall, so no operative transfer out of executive control was established. No new (b), (c) or (d) pair exists. |
| Later elections and incumbent continuity | Routine operation, personal continuity and persistence of earlier transformations do not create new episodes. |

## 7. Annual-file construction and interpretation

The TJK rows in `data_clean/regime_structural.csv` have the exact schema `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`. It contains one TJK row for every ordered year 1945–2019. Formal positive years carry sequential `RC-TJK-01` through `RC-TJK-31`, matching the ledger; zero formal rows have empty formal IDs. Structural ones appear only in 1990, 1991, 1996, 2000 and 2016 and carry sequential `PS-TJK-01` through `PS-TJK-05`, linked to the accepted episodes above. All other structural rows are zero with empty structural IDs.

Formal dates do not migrate to operative years: the 1994 Constitution is a formal event although PS-TJK-03 uses the Court's 1996 operation; the 1999 amendment is a formal event although the representative dimension becomes operative in 2000. A structural one identifies the second dimension's principal year, not every process or persistence year.

## 8. Validation

A local `python3` assertion check on the deliverables passed: exact six-column schema; 75 ordered TJK rows for 1945–2019 with no duplicate country-year; binary flags; empty IDs on corresponding zero rows; 31 formal events with sequential ledger-matching IDs; five structural principal years with sequential note-linked IDs; all four CCP event IDs disposed; and all five effective pairs satisfy `end-start <= 2`. The note's formal/structural counts were checked against the annual rows, and source-link syntax was checked. No canonical merge was performed.

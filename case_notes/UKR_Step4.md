# Ukraine Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. The coding applies
`docs/Coding_Protocol.md` §§3–4.1 and `docs/STEP4_CODING_WORKFLOW.md` §§1–15 and
§17. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **35 country-years**: 1959–1960, 1978–1979, 1981,
  1989–1997, 1999–2019.
- `StructuralChange = 1` in **1990, 1991, 1998, 2006, 2012, and 2016 only**, for
  **PS-UKR-01 [1989,1990]**, **PS-UKR-02 [1990,1991]**,
  **PS-UKR-03 [1996,1998]**, **PS-UKR-04 [2004,2006]**,
  **PS-UKR-05 [2010,2012]**, and **PS-UKR-06 [2014,2016]**.
- CCP has explicit chronology coverage only in 1991–2019 and records 13 events:
  1991–1996, 2004, 2010–2011, 2013–2014, 2016, and 2019. The content file has
  those 13 plus 1978, 1989, and 1990. All 16 are adjudicated below. Empty pre-1991
  chronology rows are missing coverage, not CCP non-events.
- The six structural episodes respectively concern competitive republican
  institutions, a directly elected presidency and party-state separation, operative
  constitutional review plus national-list exclusion, parliamentary government plus
  fully proportional representation, restoration of presidential authority plus
  restored territorial constituencies, and restored parliamentary government plus
  durable public financing of permanent parties.

## Source register

S1 and S2 are candidate sources only. Official legal texts decide formal content;
official institutional records and actual administrative or electoral operation
decide effectiveness.

- **S1 — Comparative Constitutions Project, Chronology v6:** local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; coverage begins in 1991, so earlier
  years are outside coverage rather than CCP non-events;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — Comparative Constitutions Project, Content v3:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with
  `pandas.read_stata(..., convert_categoricals=False)`; all 16 content event rows
  were screened, including content-only 1978, 1989, and 1990;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  Rows 1978–1996 are unimputed; 2010–2011 and 2013–2019 are marked imputed from
  the 2004 event. Imputed repetitions supply no independent legal-content proof.
- **S3 — Ukrainian SSR Constitution of 30 January 1937:** Institute of History of
  Ukraine, [official historical record and text](https://resource.history.org.ua/cgi-bin/eiu/history.exe?Z21ID=&I21DBN=EIu&P21DBN=EIU&S21STN=1&S21REF=10&S21FMT=eiu_all&C21COM=S&S21CNR=20&S21P01=0&S21P02=0&S21P03=TRN=&S21COLORTERMS=0&S21STR=Konstitutsiya_Ursr_1937);
  [Internet Encyclopedia of Ukraine, USSR constitutional development and the 1944
  foreign-affairs amendment](https://www.encyclopediaofukraine.com/display.asp?linkpath=pages%5CC%5CO%5CConstitutionoftheUkrainianSovietSocialistRepublic.htm).
- **S4 — Verkhovna Rada, 20 November 1959 deputy-recall statute and its later
  amendments:** [official 1979 consolidated act 4833-IX](https://zakon.rada.gov.ua/laws/show/4833-09);
  [Institute of History, adoption of the 1959 act](https://history.org.ua/uk/chronology?amp%3Bpage=1&page=20).
- **S5 — Verkhovna Rada, Law on the Judicial Organization of the Ukrainian SSR of
  30 June 1960:** [1960 text](https://zakon.rada.gov.ua/laws/show/2022-10/ed19600630);
  [official 1981 repeal register confirming the 1960 act](https://zakon.rada.gov.ua/laws/show/2199-10).
- **S6 — Constitution of the Ukrainian SSR of 20 April 1978:** [official Rada text
  888-IX](https://zakon.rada.gov.ua/laws/show/888-09);
  [official consolidated text with amendments through 1995](http://static.rada.gov.ua/site/const/istoriya/1978-plus.html).
- **S7 — 1979 deputy-recall amendments, Law 4833-IX:** [official text](https://zakon.rada.gov.ua/laws/show/4833-09).
- **S8 — Law on the Judicial Organization of the Ukrainian SSR of 5 June 1981,
  2022-X:** [official text](https://zakon.rada.gov.ua/laws/show/2022-10/ed19810605);
  [Institute of History, adoption record](https://history.org.ua/uk/chronology/8536).
- **S9 — 27 October 1989 constitutional and electoral reform:** [Constitutional
  Amendments 8303-XI](https://zakon.rada.gov.ua/laws/show/8303-11);
  [Election Law 8304-XI](https://zakon.rada.gov.ua/laws/show/8304-11);
  [official transcript of the newly elected Supreme Council's first sitting,
  15 May 1990](https://static.rada.gov.ua/zakon/skl1/BUL11/150590_01.htm).
- **S10 — 1990 sovereignty and pluralism instruments:** [Declaration on State
  Sovereignty 55-XII, 16 July 1990](https://zakon.rada.gov.ua/laws/show/55-12);
  [Constitutional Amendments 404-XII, 24 October 1990](https://zakon.rada.gov.ua/laws/show/404-12);
  S6; [Internet Encyclopedia of Ukraine, constitutional history](https://www.encyclopediaofukraine.com/display.asp?linkpath=pages%5CC%5CO%5CConstitutionofUkraine.htm).
- **S11 — 1991 independence, presidency, referendum, and Communist Party acts:**
  [Presidency established by Constitutional Amendments 1293-XII](https://zakon.rada.gov.ua/laws/show/1293-12);
  [Law on the President 1295-XII](https://zakon.rada.gov.ua/laws/show/1295-12);
  [Presidential-election law 1297-XII](https://zakon.rada.gov.ua/laws/show/1297-12);
  [Law on All-Ukrainian and Local Referendums 1286-XII](https://zakon.rada.gov.ua/laws/show/1286-12);
  [Act of Independence 1427-XII](https://zakon.rada.gov.ua/laws/show/1427-12);
  [Communist Party suspension 1435-XII](https://zakon.rada.gov.ua/laws/show/1435-12);
  [Communist Party prohibition 1468-XII](https://zakon.rada.gov.ua/laws/show/1468-12);
  [Constitutional Court decision 19-rp/2001 on those measures](https://zakon.rada.gov.ua/go/v009p710-01);
  [Ukrainian Institute of National Memory, 1 December referendum and presidential
  election](https://uinp.gov.ua/istorychnyy-kalendar/gruden/1/1991-vseukrayinskyy-referendum-ta-vybory-prezydenta-ukrayiny).
- **S12 — 1992 constitutional and judicial acts:** [Law 2113-XII on constitutional
  foreign relations and state symbols](https://zakon.rada.gov.ua/laws/show/2113-12);
  [Law 2400-XII on the Constitutional Court](https://zakon.rada.gov.ua/laws/show/2400-12);
  [Law 2735-XII on constitutional voting requirements and delegated authority](https://zakon.rada.gov.ua/laws/show/2735-12);
  S6 and S10.
- **S13 — 1993 constitutional decree authority and parliamentary elections:**
  [Constitutional supplement 3224-XII](https://zakon.rada.gov.ua/laws/show/3224-12);
  [Parliamentary Election Law 3623-XII](https://zakon.rada.gov.ua/laws/show/3623-12);
  S6.
- **S14 — 1994 acts:** [Constitutional Amendments 171/94-VR, principally Crimea](https://zakon.rada.gov.ua/laws/show/171/94-%D0%B2%D1%80);
  [Presidential-election amendments 3997-XII](https://zakon.rada.gov.ua/laws/show/3997-12);
  [Judicial-organization amendments 4017-XII](https://zakon.rada.gov.ua/laws/show/4017-12);
  [related judicial amendments 4018-XII](https://zakon.rada.gov.ua/laws/show/4018-12).
- **S15 — 1995 Constitutional Agreement and recall:** [Constitutional Agreement
  1k/95-VR, 8 June 1995](https://zakon.rada.gov.ua/laws/show/1%D0%BA/95-%D0%B2%D1%80);
  [Law on Recall of a People's Deputy 396/95-VR](https://zakon.rada.gov.ua/laws/show/396/95-%D0%B2%D1%80);
  [Constitutional Court decision 4-rp/1997 on the Agreement](https://zakon.rada.gov.ua/laws/show/v004p710-97);
  [OPORA, later parliamentary-status review confirming that the recall law was not
  used](https://oporaua.org/parliament/status-narodnogo-deputata-reforma-zupinena-viinoiu-24459).
- **S16 — 1996 Constitution and Constitutional Court:** [Constitution 254k/96-VR,
  adopted and entering into force 28 June 1996](https://zakon.rada.gov.ua/laws/show/254%D0%BA/96-%D0%B2%D1%80);
  [Constitutional Court Law 422/96-VR](https://zakon.rada.gov.ua/laws/show/422/96-%D0%B2%D1%80);
  [Constitutional Court institutional history: activity from 16 October 1996 and
  first decision 13 May 1997](https://ccu.gov.ua/novyna/konstytuciynyy-sud-ukrayiny-10);
  [first decision 1-zp/1997](https://ccu.gov.ua/docs/371).
- **S17 — 1997 electoral administration and representation:** [Parliamentary
  Election Law 541/97-VR](https://zakon.rada.gov.ua/laws/show/541/97-%D0%B2%D1%80);
  [Central Election Commission Law 733/97-VR](https://zakon.rada.gov.ua/laws/show/733/97-%D0%B2%D1%80);
  [Inter-Parliamentary Union, 1998 election record](https://data.ipu.org/election-summary/HTML/2331_98.htm);
  [OSCE/ODIHR 1998 final report](https://odihr.osce.org/odihr/elections/ukraine/15030).
- **S18 — 1999 presidential-election law 474-XIV:** [official text](https://zakon.rada.gov.ua/laws/show/474-14/ed19991019).
- **S19 — 2000 emergency and referendum records:** [Emergency Situations Law
  1550-III](https://zakon.rada.gov.ua/laws/show/1550-14);
  [Martial Law Law 1647-III](https://zakon.rada.gov.ua/laws/show/1647-14);
  [Constitutional Court decision 3-rp/2000](https://zakon.rada.gov.ua/cgi-bin/laws/main.cgi?nreg=v003p710%2D00);
  [Rada resolutions on draft amendments resulting from the referendum](https://zakon.rada.gov.ua/laws/main/k11s4/page2);
  [Venice Commission, Constitutional Referendum in Ukraine](https://www.coe.int/en/web/venice-commission/-/opinion-114);
  [Venice Commission, implementation of the referendum](https://www.coe.int/en/web/venice-commission/-/implementation-of-the-constitutional-referendum-in-ukraine-1).
- **S20 — 2001 party and electoral statutes:** [Law on Political Parties 2365-III](https://zakon.rada.gov.ua/laws/show/2365-14);
  [Parliamentary Election Law 2766-III](https://zakon.rada.gov.ua/laws/show/2766-14);
  [OSCE/ODIHR review of the 2001 law](https://www.osce.org/odihr/elections/legal?page=19).
- **S21 — Law on the Judicial System and Status of Judges 2298-IV, 7 February
  2002:** [official text](https://zakon.rada.gov.ua/laws/show/2298-15).
- **S22 — 2003 party-finance and reporting amendments 1349-IV:** [official text](https://zakon.rada.gov.ua/laws/show/1349-15).
- **S23 — 2004 constitutional and electoral acts:** [Constitutional Amendments
  2222-IV](https://zakon.rada.gov.ua/laws/show/2222-15);
  [Parliamentary Election Law 1665-IV](https://zakon.rada.gov.ua/laws/show/1665-15);
  [Central Election Commission Law 1932-IV](https://zakon.rada.gov.ua/laws/show/1932-15);
  S18; [US State Department institutional record noting effect from 1 January 2006](https://2009-2017.state.gov/outofdate/bgn/ukraine/142300.htm).
- **S24 — 2005 electoral and party amendments:** [Election amendments 2777-IV](https://zakon.rada.gov.ua/laws/show/2777-15);
  [Party amendments 2748-IV](https://www.president.gov.ua/documents/2748-iv-2918);
  [Inter-Parliamentary Union, proportional 2006 election](https://data.ipu.org/election-summary/HTML/2331_06.htm);
  [OSCE/ODIHR 2006 mission](https://odihr.osce.org/odihr/elections/ukraine/eoms/parliamentary_2006).
- **S25 — 2006 Cabinet and electoral/party amendments:** [Cabinet of Ministers Law
  514-V, adopted 21 December 2006](https://zakon.rada.gov.ua/laws/show/514-16);
  [State Budget/party/CEC amendments 489-V](https://zakon.rada.gov.ua/laws/show/489-16).
- **S26 — 2007 electoral and party-finance changes:** [Election amendments 1114-V](https://www.president.gov.ua/documents/1114-v-5947);
  [State Budget/party-finance amendments 107-VI](https://zakon.rada.gov.ua/laws/show/107-17).
- **S27 — replacement Cabinet of Ministers Law 279-VIII, 16 May 2008:**
  [official text](https://zakon.rada.gov.ua/laws/show/279-17).
- **S28 — 2009 presidential-election amendments:** [Law 474-XIV with 2009 changes](https://zakon.rada.gov.ua/laws/show/474-14/ed20100205).
- **S29 — 2010 restoration and institutional statutes:** [Constitutional Court
  decision 20-rp/2010, 30 September 2010](https://ccu.gov.ua/docs/616);
  [Cabinet of Ministers Law 2591-VI](https://zakon.rada.gov.ua/laws/show/2591-17);
  [Judicial System and Status of Judges Law 2453-VI](https://zakon.rada.gov.ua/laws/show/2453-17);
  [Verkhovna Rada Rules 1861-VI](https://zakon.rada.gov.ua/laws/show/1861-17).
- **S30 — 2011 constitutional and electoral acts:** [Constitutional Amendments
  2952-VI](https://zakon.rada.gov.ua/laws/show/2952-17);
  [Parliamentary Election Law 4061-VI](https://zakon.rada.gov.ua/laws/show/4061-17);
  [OSCE/ODIHR 2012 final report](https://odihr.osce.org/odihr/98578);
  [Inter-Parliamentary Union, 2012 election](https://data.ipu.org/parliament/UA/UA-LC01/election/UA-LC01-E20121028).
- **S31 — Law on the National Referendum 5475-VI, 6 November 2012:**
  [official text](https://zakon.rada.gov.ua/laws/show/5475-17);
  [Constitutional Court's later 2018 judgment](https://zakon.rada.gov.ua/laws/show/nb04d710-18).
- **S32 — 2013 constitutional audit and party/election amendments:**
  [Constitutional Amendment 586-VII on Article 98 and Accounting Chamber powers](https://zakon.rada.gov.ua/laws/show/586-18);
  [Election/party-statute amendments 709-VII](https://zakon.rada.gov.ua/laws/show/709-18);
  [Accounting Chamber history](https://old.rp.gov.ua/About/History/).
- **S33 — 2014 restoration and Cabinet:** [Law 742-VII restoring provisions of the
  1996 Constitution as amended in 2004, 2011, and 2013](https://zakon.rada.gov.ua/laws/show/742-18);
  [Cabinet of Ministers Law 794-VII](https://zakon.rada.gov.ua/laws/show/794-18);
  [Rada appointment of Yatsenyuk, 2 December 2014](https://zakon.rada.gov.ua/laws/show/10-18).
- **S34 — 2015–2016 permanent-party financing:** [Anti-political-corruption
  amendments 731-VIII](https://zakon.rada.gov.ua/laws/show/731-19);
  [Political Parties Law, 1 January 2016 edition](https://zakon.rada.gov.ua/laws/show/2365-14/ed20160101);
  [National Institute for Strategic Studies, statutory-activity financing and the
  2016 budget](https://niss.gov.ua/doslidzhennya/politika/derzhavne-finansuvannya-statutnoi-diyalnosti-politichnikh-partiy-dosvid-es-i);
  [Government EU-integration implementation report recording UAH 391 million in
  the 2016 budget](https://eu-ua.kmu.gov.ua/wp-content/uploads/aa_goei_report_5_m_2016_final_060616.pdf);
  [contemporaneous payment report, 22 September 2016](https://www.pravda.com.ua/news/2016/09/22/7121475/).
- **S35 — 2016 judicial reform:** [Constitutional Amendments 1401-VIII](https://zakon.rada.gov.ua/laws/show/1401-19);
  [Judicial System and Status of Judges Law 1402-VIII](https://zakon.rada.gov.ua/laws/show/1402-19);
  [High Council of Justice Law 1798-VIII](https://zakon.rada.gov.ua/laws/show/1798-19).
- **S36 — replacement Constitutional Court Law 2136-VIII, 13 July 2017:**
  [official text](https://zakon.rada.gov.ua/laws/show/2136-19).
- **S37 — 2018 judicial and electoral-administration acts:** [High Anti-Corruption
  Court Law 2447-VIII](https://zakon.rada.gov.ua/laws/show/2447-19);
  [Central Election Commission amendment 2550-VIII](https://zakon.rada.gov.ua/laws/show/2550-19);
  [Rada resolution commencing the Anti-Corruption Court's work in 2019](https://zakon.rada.gov.ua/rada/show/vr006790-19).
- **S38 — 2019 constitutional amendments and Electoral Code:** [EU/NATO amendment
  2680-VIII](https://zakon.rada.gov.ua/laws/show/2680-19);
  [Parliamentary-immunity amendment 27-IX](https://zakon.rada.gov.ua/laws/show/27-20);
  [President, signature of the immunity amendment](https://www.president.gov.ua/en/news/volodimir-zelenskij-pidpisav-zakon-pro-skasuvannya-deputatsk-57181);
  [Electoral Code 396-IX](https://zakon.rada.gov.ua/laws/show/396-20);
  [President, signature on 28 December 2019](https://www.president.gov.ua/news/volodimir-zelenskij-pidpisav-viborchij-kodeks-ukrayini-ta-ni-59125).
- **S39 — 2006 coalition and government formation:** [Inter-Parliamentary Union,
  2006 election and coalition record](https://data.ipu.org/election-summary/HTML/2331_06.htm);
  [Rada appointment of Yanukovych, 4 August 2006](https://zakon.rada.gov.ua/laws/show/88-16);
  [Rada debate recording the anti-crisis coalition](https://reglament.rada.gov.ua/news/tr/72629.html).

## 1. Continuity and national-scope convention

UKR is one continuous panel country covering the Ukrainian SSR's operative legal
order, the 1990 sovereignty declaration, 1991 independence, the 1996 Constitution,
and later constitutional orders. The 1937 Constitution supplies the pre-period
baseline; it is not redated into 1945. The 1944 amendment granting the Ukrainian
SSR direct foreign relations and armed forces is also baseline, not a 1947 event.
The 1978 Constitution replaces the 1937 order within the same series (S3, S6).

USSR-to-Ukraine succession requires separate treatment from USSR/RUS. All-Union
constitutional acts were screened but were not copied mechanically. Acts that only
reorganized central USSR institutions are not UKR events merely because Ukrainian
SSR deputies participated. Ukrainian SSR constitutional, electoral, judicial,
recall, sovereignty and party acts enter when they directly alter the republic's
own access to or organization of political power. The 1977 USSR Constitution and
1988–1990 all-Union reforms are therefore context for, not substitutes for, the
operative 1978, 1989, 1990 and 1991 Ukrainian instruments. The 1990 sovereignty
declaration and 1991 independence act make the republic's own legal supremacy
nationally controlling; thereafter the panel follows Ukraine, not the USSR's or
Russia's event series (S9–S11).

A formal event requires a new general rule directly governing national political
access or authority. Rights, economic/social policy, local government, technical
administration, individual succession, routine judicial organization or procedure,
and failed proposals are excluded. Formal promulgation or entry into force controls
the annual formal code. Structural coding separately requires two different
effective dimensions, each with a legal anchor and operative evidence, within
`end_year - start_year <= 2`.

## 2. Accepted formal-event ledger

“Non-event” below means CCP records no constitutional event. Multiple acts in a
year collapse to one annual ID.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-UKR-01 | 1959 | No CCP coverage | Law on recall of a Ukrainian SSR Supreme Council deputy supplied a general national removal mechanism and initiative/procedure rules | S4 |
| RC-UKR-02 | 1960 | No CCP coverage | Replacement judicial-organization law supplied general judicial organization, selection and authority rules for the republic's courts | S5 |
| RC-UKR-03 | 1978 | Content-only new, evntid 3288 | Replacement Ukrainian SSR Constitution supplied national franchise, candidacy, Supreme Council selection and authority, executive composition, judicial selection, recall and amendment rules | S2, S6 |
| RC-UKR-04 | 1979 | No CCP coverage | Amendments to the 1959 recall statute changed general initiation and removal rules for the national legislature | S4, S7 |
| RC-UKR-05 | 1981 | No CCP coverage | Replacement judicial-organization statute supplied general court organization, judicial eligibility, selection, tenure and removal rules | S8 |
| RC-UKR-06 | 1989 | Content-only amendment, evntid 3289 | Constitutional and electoral reform changed Supreme Council authority and operation, Presidium constraints, nomination and multi-candidate competition, and national judicial tenure | S2, S6, S9 |
| RC-UKR-07 | 1990 | Content-only amendment, evntid 3290 | Sovereignty declaration allocated constitutional authority to the republic; 24 October amendments removed the Communist Party's exclusive leading role and supplied multiparty participation and competition rules | S2, S6, S10 |
| RC-UKR-08 | 1991 | Amendment, evntid 3107 | Presidency and direct selection/tenure/succession rules; referendum rules; independence; suspension/prohibition of Communist Party activity directly changed national party competition and the party-state relationship | S1, S2, S11 |
| RC-UKR-09 | 1992 | Amendment, evntid 3108 | Constitutional foreign-relations/executive and voting changes; 2735-XII altered constitutional voting and delegated authority; Constitutional Court Law 2400-XII created general constitutional jurisdiction, standing and review rules | S1, S2, S6, S12 |
| RC-UKR-10 | 1993 | Amendment, evntid 4370 | 3224-XII restored presidential decree authority; replacement parliamentary-election law supplied general national selection, nomination, candidacy and voting rules | S1, S2, S6, S13 |
| RC-UKR-11 | 1994 | CCP amendment excluded; accepted through separate statute | Presidential-election amendments changed general national selection rules; judicial amendments changed general judicial selection and tenure. The CCP constitutional amendment itself is principally Crimea/local-court content and is excluded | S1, S2, S14 |
| RC-UKR-12 | 1995 | Amendment, evntid 3291 | Constitutional Agreement supplied interim allocation of executive and legislative authority; replacement recall statute changed national-deputy initiation and constituency-removal rules | S1, S2, S15 |
| RC-UKR-13 | 1996 | New, evntid 1026 | Replacement Constitution supplied national executive/legislative selection, tenure, succession and removal, party competition, emergency/decree powers and checks; implementing Constitutional Court Law supplied general jurisdiction and standing | S1, S2, S16 |
| RC-UKR-14 | 1997 | CCP non-event | Election Law 541/97 introduced mixed selection and a four-percent party-list exclusion threshold; Central Election Commission Law 733/97 supplied the permanent body's general composition, appointment and electoral authority | S17 |
| RC-UKR-15 | 1999 | CCP non-event | Replacement presidential-election law supplied general national candidacy, nomination, selection, campaign-finance and dispute rules | S18 |
| RC-UKR-16 | 2000 | CCP non-event | Emergency Situations Law 1550-III and Martial Law Law 1647-III supplied general declaration, confirmation, administration and allocation of emergency authority; the separate constitutional referendum remains rejected | S19 |
| RC-UKR-17 | 2001 | CCP non-event | Political Parties Law supplied national party establishment, all-Ukrainian status, registration, membership, financing, suspension and liquidation rules; replacement parliamentary-election law supplied selection and the four-percent list threshold | S20 |
| RC-UKR-18 | 2002 | CCP non-event | Judicial System and Status of Judges Law supplied general court organization, judicial appointment, tenure, qualification and removal rules | S21 |
| RC-UKR-19 | 2003 | CCP non-event | Party amendments revised national party financial reporting, property and donation rules; these are formal finance rules, not evidence of durable permanent-party state integration | S22 |
| RC-UKR-20 | 2004 | Amendment, evntid 3109 | Constitutional amendments reallocated government formation, presidential/parliamentary appointment, confidence, dissolution and checking authority; replacement parliamentary-election and CEC acts supplied general selection and administration rules | S1, S2, S18, S23 |
| RC-UKR-21 | 2005 | CCP non-event | 2777-IV supplied the fully proportional nationwide party-list election and three-percent exclusion rule; 2748-IV changed party registration and membership restrictions | S24 |
| RC-UKR-22 | 2006 | CCP non-event | Cabinet of Ministers Law 514-V supplied general executive formation, authority and accountability; 489-V changed party-finance and CEC rules | S25 |
| RC-UKR-23 | 2007 | CCP non-event | 1114-V changed parliamentary-election administration and candidacy rules; 107-VI changed party-finance/reporting rules | S26 |
| RC-UKR-24 | 2008 | CCP non-event | Replacement Cabinet of Ministers Law 279-VIII supplied general executive formation, authority and accountability | S27 |
| RC-UKR-25 | 2009 | CCP non-event | Presidential-election amendments changed general national candidacy, nomination, campaign and finance rules | S28 |
| RC-UKR-26 | 2010 | Amendment, evntid 4096; content imputed | Constitutional Court decision 20-rp/2010 invalidated the 2004 amendments and restored the prior national allocation of authority; new Cabinet and judicial statutes supplied general executive and judicial-governance rules; new Rada Rules supplied parliamentary authority and checking | S1, S2, S29 |
| RC-UKR-27 | 2011 | Amendment, evntid 4097; content imputed | Constitutional Amendments 2952-VI changed election timing and tenure; replacement parliamentary-election law restored mixed nationwide-list and single-member territorial selection | S1, S2, S30 |
| RC-UKR-28 | 2012 | CCP non-event | National Referendum Law supplied general initiative, signature, calling and decision rules for nationwide constitutional and other referendums | S31 |
| RC-UKR-29 | 2013 | Amendment, evntid 4098; content imputed | 586-VII amended Article 98 to define parliamentary control of budget execution and Accounting Chamber powers; 709-VII changed national party-statute/election rules | S1, S2, S32 |
| RC-UKR-30 | 2014 | Amendment, evntid 4099; content imputed | 742-VII restored the 2004 constitutional allocation of government formation and checking; replacement Cabinet of Ministers Law 794-VII supplied general executive formation and accountability | S1, S2, S33 |
| RC-UKR-31 | 2015 | CCP non-event | 731-VIII created rule-based state financing of continuing parties' statutory activity, eligibility, calculation, reporting, audit and suspension rules | S34 |
| RC-UKR-32 | 2016 | Amendment, evntid 10042; content imputed | 1401-VIII changed constitutional judicial appointment, tenure, governance and review; implementing Judicial System and High Council of Justice statutes supplied general judicial selection and disciplinary authority | S1, S2, S35 |
| RC-UKR-33 | 2017 | CCP non-event | Replacement Constitutional Court Law 2136-VIII supplied general jurisdiction, standing, procedure and implementation rules | S36 |
| RC-UKR-34 | 2018 | CCP non-event | High Anti-Corruption Court Law 2447-VIII created a specialized national court for senior-official corruption with appointment and checking authority; 2550-VIII changed CEC membership and operation | S37 |
| RC-UKR-35 | 2019 | Amendment, evntid 10264; content imputed | 2680-VIII allocated the EU/NATO strategic-course implementation roles of Rada, President and Cabinet; 27-IX removed parliamentary criminal immunity, changing national checking and accountability rules | S1, S2, S38 |

All other years have `regime_change = 0`.

## 3. Complete CCP-event disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1978 content-only new, evntid 3288 | **Accepted — RC-UKR-03:** replacement republican constitution with national access, selection, executive, judicial, recall and amendment rules. Missing chronology coverage is preserved rather than converted to a non-event |
| 1989 content-only amendment, evntid 3289 | **Accepted — RC-UKR-06:** operative Ukrainian SSR constitutional/electoral reform; not a mechanical copy of the 1988 all-Union reform |
| 1990 content-only amendment, evntid 3290 | **Accepted — RC-UKR-07:** sovereignty and multiparty amendments directly changed republican authority and party competition |
| 1991 amendment, evntid 3107 | **Accepted — RC-UKR-08:** presidency, referendum, independence and Communist Party suspension/prohibition |
| 1992 amendment, evntid 3108 | **Accepted — RC-UKR-09:** foreign-relations, executive/voting and delegated-authority changes plus the Constitutional Court statute |
| 1993 amendment, evntid 4370 | **Accepted — RC-UKR-10:** presidential decree authority and the replacement parliamentary-election law |
| 1994 amendment, evntid 4371 | **CCP amendment excluded; annual accepted through separate statute — RC-UKR-11:** 171/94-VR and related 3851-XII/4013-XII are labor, Crimea/autonomy and local-court content. Presidential-election and general judicial amendments independently qualify |
| 1995 amendment, evntid 3291 | **Accepted — RC-UKR-12:** Constitutional Agreement and replacement national recall law |
| 1996 new, evntid 1026 | **Accepted — RC-UKR-13:** replacement national constitution and implementing Constitutional Court statute |
| 2004 amendment, evntid 3109 | **Accepted — RC-UKR-20:** government formation, appointment, confidence, dissolution and checking changes plus electoral statutes |
| 2010 amendment, evntid 4096, imputed from 2004 | **Accepted — RC-UKR-26:** the official 20-rp/2010 restoration decision supplies legal content independently of the imputed row; Cabinet, judicial and Rada-rule changes collapse into the same year |
| 2011 amendment, evntid 4097, imputed from 2004 | **Accepted — RC-UKR-27:** actual 2952-VI election-timing/tenure amendment and replacement mixed electoral law; imputation was not relied on |
| 2013 amendment, evntid 4098, imputed from 2004 | **Accepted — RC-UKR-29:** actual 586-VII on Article 98, parliamentary budget control and Accounting Chamber powers; party/election changes collapse into the same year |
| 2014 amendment, evntid 4099, imputed from 2004 | **Accepted — RC-UKR-30:** actual 742-VII restoration and replacement Cabinet statute; imputation was not relied on |
| 2016 amendment, evntid 10042, imputed from 2004 | **Accepted — RC-UKR-32:** actual 1401-VIII judicial constitutional reform and implementing governance statutes |
| 2019 amendment, evntid 10264, imputed from 2004 | **Accepted — RC-UKR-35:** actual 2680-VIII institutional strategic-course allocation and 27-IX immunity amendment; two acts collapse into one annual ID |

This accounts for all 13 chronology events and the three content-only events. Every
CCP non-event year was separately screened for national electoral, party/party-
finance, constitutional/judicial, emergency and parliamentary-checking statutes.

## 4. Pre-1991 and other screened candidates rejected

| Act/window | Determination |
|---|---|
| 1937 Ukrainian SSR Constitution and 1944 foreign-relations/armed-forces amendment | Pre-period baseline, recorded rather than redated into 1945 (S3) |
| 1947 consolidated Ukrainian SSR Constitution | Screened as a consolidation. No additional qualifying national rule was established beyond the baseline; the direct foreign-relations change belongs to 1944, not 1947 |
| 1945–1977 all-Union constitutional amendments and central reorganizations | Central USSR institutional changes alone are not imported into UKR. Ukrainian SSR acts are assessed separately; no additional qualifying republican event was established on the sources reviewed |
| 1962 economic-district reforms and local council reorganization | Territorial/subnational administration, excluded; they do not create a new national political access or authority rule |
| 1963, 1964, 1973, 1975 and 1977 judicial-procedure amendments | Routine judicial organization and criminal/civil procedure, excluded where they do not establish a new general national check. The general 1960 and 1981 organization statutes are assessed separately |
| 1977 USSR Constitution and 1988–1990 all-Union reforms | Union-level context, not copied from RUS. UKR codes the operative 1978, 1989 and 1990 republican instruments independently |
| 1990 local councils and regional self-government statute | Subnational devolution and local offices, excluded |
| 1992 draft new constitution | Draft and public discussion, not an enacted replacement; binding amendments and statutes are coded separately (S10) |
| 1993 40-hour working-week constitutional amendment | Labor policy, not national political access or authority |
| 1994 171/94-VR and related Crimea/autonomy amendments | Principally territorial/autonomy and local-court content, excluded from the CCP event disposition; separate national presidential-election and judicial-selection acts qualify |
| 1995 24/95-VR and 405/95-VR | Crimea/autonomy and territorial implementation, not a separate national political rule; the Constitutional Agreement and recall statute qualify instead |
| 1998 constitutional-drafting and technical electoral/local-government amendments | Drafting proposals and technical/local administration, excluded; local-election and local self-government acts do not qualify by themselves |
| 2000 constitutional referendum | Voters approved four questions, but the required constitutional amendment was not enacted. CEC/Rada and Venice records show implementation failure, so no new formal rule is coded (S19). No structural flag |
| 2001 failed constitutional/parliamentary proposals | Failed proposals and vetoes, excluded; enacted party and electoral statutes qualify independently |
| 2005 administrative-courts code | Judicial procedure and review machinery, not automatically a new constitutional check on rulers; electoral and party changes are assessed separately |
| 2006–2008 constitutional-reform proposals and Constitutional Assembly | Drafting process, not a new general operative rule; enacted Cabinet, electoral and party statutes qualify separately |
| 2008 Constitutional Court decisions on party finance | Decisions applying existing constitutional authority are not automatically new formal rules; the underlying statutes and later reforms are assessed on their own dates |
| 2010 other Constitutional Court judgments | Routine interpretation/application of existing authority, not additional formal events beyond the specific 20-rp/2010 restoration decision |
| 2012 state-language and education legislation | Language/education policy without a direct national political-access or checking change, excluded |
| 2014 special status for parts of Donetsk/Luhansk | Subnational autonomy and local offices, excluded |
| 2015 decentralization drafts and civil-service reform | Failed constitutional proposals and public administration, excluded |
| 2017 education legislation | Education policy, excluded |
| 2019 Electoral Code 396-IX | Adopted 19 December and signed 28 December 2019 but officially published in 2020 and implemented later; no 2019 operative or promulgated general rule is added beyond the two constitutional amendments (S38) |

## 5. Accepted StructuralChange episodes

### PS-UKR-01 — process interval [1989,1990], effective pair 1990–1990, principal year 1990

**Confidence: medium-high. Direction: toward separation of powers and more
independent representation, with continuing party-state entanglement and corporate
public-organization nomination routes.** The two dimensions were independently
implemented by the 1990 Supreme Council and competitive electoral process.

#### Dimension (a): separation/checking — reconstituted Supreme Council operating

- **Legal anchor:** the 27 October 1989 constitutional reform altered the Supreme
  Council's authority and operation, constrained its Presidium, and changed judicial
  tenure and checking arrangements (S6, S9).
- **Effective date:** **1990**, when the new Supreme Council was elected and began
  operating under the reformed allocation of authority (S9).
- **Operative evidence:** the 4 March election and the 15 May first sitting are in
  the official transcript. The presiding Central Election Commission chair describes
  the new body and its alternative-candidate mandate (S9).

#### Dimension (b): independence of representation — actual alternative competition

- **Legal anchor:** the 1989 election law and constitutional changes broadened
  nomination by labor collectives, public organizations, voter meetings, educational
  collectives and military units, and allowed alternative candidacies (S9).
- **Effective date:** **1990**, when the new rules governed the Supreme Council
  election.
- **Operative evidence:** more than 3,000 candidates contested 450 mandates under
  the new rules, according to the official first-sitting record. Alternative
  platforms and candidacies actually operated (S9). The rule, not seat shares,
  supplies (b); electoral competition only corroborates implementation.

Both dimensions were operative in 1990, hence `1990 - 1990 = 0`. The October 1990
removal of the Communist Party monopoly provides independent party-state evidence
but is not relabelled as a third dimension or used to move the threshold.
**Alternative:** the same-year `(a)+(c)` pairing also satisfies the calendar rule,
but it does not change the principal year or justify a duplicate episode.

### PS-UKR-02 — process interval [1990,1991], effective pair 1991–1991, principal year 1991

**Confidence: medium-high. Direction: republican institutional separation and
party-state separation, with the later court finding on the party measures retained
as a limitation rather than erased.** The directly elected presidency is a new 1991
institutional change, not persistence of the 1990 legislature.

#### Dimension (a): separation/allocation of authority — presidency operating

- **Legal anchors:** Constitutional Amendments 1293-XII and the Law on the President
  created the office and its appointment, succession and removal rules; the
  presidential-election statute supplied direct selection (S11).
- **Effective date:** **December 1991**, when the first President was directly
  elected and inaugurated (S11).
- **Operative evidence:** the 1 December direct election and assumption of the new
  office are documented in the national institutional record. This was creation and
  exercise of a new national executive authority, not succession under the old
  Supreme Council chairmanship (S11).

#### Dimension (c): party–state relationship — Communist Party suspension/prohibition

- **Legal/institutional anchors:** the 26 August suspension 1435-XII and 30 August
  prohibition 1468-XII (S11).
- **Effective date:** **August 1991**, the second qualifying dimension.
- **Operative evidence:** actual suspension of the incumbent ruling party's activity
  and subsequent nationalization measures, not merely amended constitutional text
  or electoral alternation (S11). The 2001 Constitutional Court decision and the
  later reconstitution are preserved as legal limitations; they do not change the
  fact of the 1991 organizational intervention (S11).

The effective pair satisfies `1991 - 1991 = 0`. The episode does not assert that
pluralism or party-state separation became complete or permanent.
**Alternative:** sovereignty from 1990 plus party suspension in 1991 would meet the
window, but that would reuse the earlier transformation. The annual file instead
uses the new directly elected presidency, avoiding a persistence-based episode.

### PS-UKR-03 — process interval [1996,1998], effective pair 1997–1998, principal year 1998

**Confidence: high. Direction: new constitutional checking and changed party-list
access.** Constitutional review and party-list exclusion are substantively distinct.

#### Dimension (a): separation/checking — Constitutional Court exercising review

- **Legal anchors:** the 1996 Constitution created the Constitutional Court and its
  appointment, jurisdiction and standing rules; Law 422/96-VR supplied implementing
  procedure (S16).
- **Effective date:** **1997**, when the Court accepted petitions and issued its
  first decision on 13 May (S16).
- **Operative evidence:** the Court's official institutional history records activity
  from 16 October 1996 and its first decision on 13 May 1997. The decision itself is
  preserved (S16). This is a new institution exercising review, not a routine court
  judgment under an old authority.

#### Dimension (b): independence of representation — four-percent list exclusion operating

- **Legal anchor:** Law 541/97-VR introduced the mixed system and the four-percent
  threshold for party/list access to nationwide proportional mandates (S17).
- **Effective date:** **29 March 1998**, when the threshold first operated in a
  national election.
- **Operative evidence:** 225 district and 225 list mandates were allocated under
  the modified law, and the list threshold governed which parties could receive
  proportional seats (S17). The threshold's exclusionary rule supplies (b); the
  addition of PR seats alone would be arithmetic and is not relied on.

The effective pair satisfies `1998 - 1997 = 1`. Using the Court's October 1996
administrative start instead of its 1997 decision does not change the principal
year and remains within the window.

### PS-UKR-04 — process interval [2004,2006], effective pair 2006–2006, principal year 2006

**Confidence: high. Direction: stronger parliamentary government and changed
representative form.** The new government-formation capacity and the removal of
single-member territorial constituencies are independent effects.

#### Dimension (a): separation/checking — coalition-based government operating

- **Legal anchors:** Constitutional Amendments 2222-IV shifted prime-minister and
  government formation toward a parliamentary coalition and reallocated appointment,
  confidence, dissolution and checking authority (S23).
- **Effective date:** **1 January 2006** for the principal reallocation; coalition
  government operated after the March election (S23, S24).
- **Operative evidence:** a parliamentary coalition formed in July, and on 4 August
  271 deputies elected the new Prime Minister. These acts exercised the new
  coalition-based appointment capacity rather than merely confirming an election
  winner (S24, S39).

#### Dimension (b): independence/form of representation — fully proportional nationwide list

- **Legal anchor:** the 2005 amendments supplied a fully proportional system in one
  nationwide district and a three-percent exclusion threshold, replacing the mixed
  system with 225 single-member territorial constituencies (S24).
- **Effective date:** **26 March 2006**, when the new system governed the election.
- **Operative evidence:** all 450 seats were elected by nationwide party lists;
  the previous 225 territorial constituencies were abolished (S24). This is a direct
  change in the representative relationship, not a claim based on resulting party
  shares.

The effective pair satisfies `2006 - 2006 = 0`. **Alternative:** using the 2005
promulgation of the proportional rule would not change the principal year because
its operative electoral implementation occurred in 2006; no midpoint is required.

### PS-UKR-05 — process interval [2010,2012], effective pair 2010–2012, principal year 2012

**Confidence: medium-high. Direction: executive concentration plus restoration of
direct territorial representation.** The Constitutional Court's contested restoration
is assessed by actual institutional operation, not by its political desirability.

#### Dimension (a): concentration of authority — restored presidential allocation operating

- **Legal anchor:** decision 20-rp/2010 invalidated Law 2222-IV for violation of
  the constitutional amendment procedure and restored the pre-2004 allocation of
  presidential, parliamentary and Cabinet authority (S29).
- **Effective date:** **30 September 2010**, when the restored order governed
  appointments and administration.
- **Operative evidence:** the President and Cabinet subsequently operated under the
  restored presidential-parliamentary allocation, supplemented by the new Cabinet
  statute 2591-VI and Rada Rules 1861-VI (S29). The formal code and structural code
  are separated: the decision supplies the legal anchor; subsequent operation
  demonstrates changed authority in practice.

#### Dimension (b): independence/form of representation — territorial districts restored

- **Legal anchor:** Law 4061-VI restored a mixed system with 225 single-member
  territorial constituencies and 225 nationwide-list seats (S30).
- **Effective date:** **2012**, when the replacement law became operative and was
  used for the October election.
- **Operative evidence:** the 2012 election returned to 225 district and 225 list
  mandates (S30). Restoring direct territorial representation supplies (b), not the
  identity of winners or party seat shares.

The effective pair satisfies `2012 - 2010 = 2`. The annual file uses 2012, not the
2011 promulgation year, because the structural test uses operative years.
**Alternative:** if the 2010 restoration were treated as mere continuation of the
pre-2004 order rather than a new operative concentration, this episode would fail;
it is accepted because the actual 2010 allocation replaced the then-operating
parliamentary-presidential arrangement before territorial representation changed.

### PS-UKR-06 — process interval [2014,2016], effective pair 2014–2016, principal year 2016

**Confidence: medium-high. Direction: restored parliamentary government plus mixed
party–state integration.** Rule-based financing of several permanent parties can
reduce discretionary private capture while integrating those organizations into
public finance; the direction is therefore mixed, not simple party–state separation.

#### Dimension (a): separation/checking — restored coalition-based government operating

- **Legal anchors:** Law 742-VII restored the 2004 constitutional allocation;
  Cabinet Law 794-VII supplied the general formation and accountability rules (S33).
- **Effective date:** **2014**, when the restored parliamentary allocation operated.
- **Operative evidence:** the restored coalition-based institutions formed and
  maintained government, including the December 2014 reappointment of Yatsenyuk
  (S33). The December record corroborates operation but is not itself a dimension
  of turnover.

#### Dimension (c): party–state relationship — permanent statutory-activity financing operating

- **Legal anchors:** 731-VIII amended the Political Parties Law to provide recurring
  state budget financing of eligible continuing parties' statutory activities,
  with eligibility, formula, quarterly distribution, reporting, external audit and
  suspension rules (S34).
- **Effective date:** **2016**, when the mechanism entered its operative budget and
  payment cycle.
- **Operative evidence:** the 2016 budget allocated UAH 391 million for statutory
  party activity; the National Agency approved allocations in September 2016 and
  further third/fourth-quarter funding followed. These are recurring payments to
  continuing organizations for ordinary statutory activity, not candidate-specific
  reimbursement or a one-off campaign grant (S34).

The effective pair satisfies `2016 - 2014 = 2`. If actual statutory-activity
payments were not demonstrated, this dimension and episode would fail rather than
move to another year; the documented 2016 allocation resolves that issue.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1977 | USSR/SSR constitutional changes and central institutional reorganization | No demonstrated new second effective dimension under the continuing party-state monopoly and Soviet institutional order; all-Union events are not imported mechanically |
| 1959–1960 | Deputy recall and judicial organization | Each is a formal national rule, but the record does not establish a different second effective dimension. Recall's formal presence alone is insufficient for a structural episode |
| 1978–1981 | Constitutional replacement, recall amendments and replacement judicial law | The replacement largely constitutionalized existing party-state and representative arrangements; recall/judicial changes do not supply an independent second effective dimension |
| 1989–1990 `(a)+(c)` alternative | Reconstituted legislature, competitive election and removal of Communist Party monopoly | PS-UKR-01 is accepted on independently demonstrated `(a)+(b)`. The monopoly change corroborates the transformation but does not create a duplicate threshold |
| 1991–1993 | Presidency, referendum, decree delegation, Constitutional Court Law and 1993 election law | The Constitutional Court did not operate until after the 1996 replacement law. Decree/checking changes supply at most (a); direct territorial majoritarian representation already existed. No different effective pair |
| 1994–1996 | Crimea/local amendments, Constitutional Agreement, recall law, 1996 Constitution and Constitutional Court | Constitutional Agreement supplies (a), but no operative national-deputy recall was demonstrated; the recall law was not used and was repealed in 2001. The 1996 Constitution/Court supplies (a). The 1991 presidential two-term rule already existed, so 1996 is not a new (d) episode |
| 1997–2001 | Constitutional Court, new CEC, 1999 presidential-election law, 2000 emergency statutes and referendum, and 2001 party law | PS-UKR-03 uses the new 1997 checking and 1998 threshold. Party registration, candidate finance and emergency-rule changes do not establish a different effective dimension. The 2000 constitutional referendum never became an enacted general rule |
| 2001–2003 | Political Parties Law, judicial reform and party-finance reporting | Financial reporting and candidate/election-fund regulation do not show durable permanent-party integration. Judicial change is (a), with no independently effective different dimension |
| 2004–2006 before consummation | Constitutional reform and proportional election | PS-UKR-04 is completed in 2006. No separate flag in 2004 or 2005 because the proportional rule had not yet operated and coalition government had not yet formed |
| 2006–2009 | Cabinet replacements, party-finance amendments, CEC changes and presidential-election amendments | Repeated executive/checking changes remain (a). Candidate/campaign finance lacks durable permanent-party integration, and direct presidential election is not a new control mechanism. No different effective pair |
| 2010–2012 before threshold | Restoration decision, new Cabinet, judicial and parliamentary rules, 2011 election law | PS-UKR-05 uses the actual 2010 concentration and the 2012 territorial restoration. Formal 2011 enactment alone is not moved backward into the structural series |
| 2012–2014 | National Referendum Law, Accounting Chamber amendment and 2014 restoration | Referendum access supplies no second structural dimension by itself; audit/checking remains (a). PS-UKR-06 requires the distinct 2016 party-finance dimension |
| 2014–2016 before statutory payments | Restored coalition government and 2015 party-finance law | Formal party-finance enactment without payments does not complete (c). The episode is accepted only in 2016 when budgeted recurring support operated |
| 2016–2019 | Judicial governance, replacement Constitutional Court Law, Anti-Corruption Court, CEC amendment and 2019 constitutional changes | Repeated judicial/checking changes remain (a); continued party financing is persistence, not a new episode. The 2019 immunity change is another checking change, and EU/NATO implementation supplies no different effective dimension |

## 7. Annual-file construction and interpretation

The UKR rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows from 1945 through 2019:

- `regime_change = 1` for the 35 ledger years, otherwise 0;
- `structural_change = 1` only in 1990, 1991, 1998, 2006, 2012 and 2016;
- `regime_event_id` carries the sequential annual RC-UKR ID and is empty in formal
  zero years;
- `structural_episode_id` appears only in each episode's principal threshold year
  and is empty elsewhere.

A formal one records a new general national rule, not democratic completion.
A structural one records the second effective dimension of a specific episode.
Later persistence, elections, court decisions and officeholder succession do not
create additional annual events.

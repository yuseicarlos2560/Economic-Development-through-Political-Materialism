# Estonia Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. No economic outcome,
V-Dem, Polity, or CHISOLS evidence was used. Elections and alternation are used only
as operative corroboration where expressly identified.

## Result

- `RegimeChange = 1` in **28 country-years**: **1978, 1988–1996, 1998–2003,
  2005–2007, 2009–2011, 2013–2017, and 2019**.
- `StructuralChange = 1` in **1990 and 1993**, for **PS-EST-01 [1990,1990]** and
  **PS-EST-02 [1992,1993]**.
- CCP covers only **1991–2019**. Its five event rows are: 1992 new; 2003, 2007,
  2011 and 2015 amendments. The 1992, 2003 and 2011 events are accepted. The 2007
  amendment is excluded because it changed only the preamble; 2007 is nevertheless
  positive through the separate Status of Members of the Riigikogu Act. The 2015
  amendment is excluded because it concerns local voting age; 2015 is nevertheless
  positive through the separate National Defence Act.
- The two structural episodes are distinct. PS-EST-01 joins an effective end to the
  constitutional party monopoly with competitive, candidate-centred territorial
  representation in 1990. PS-EST-02 joins the new party-list/exclusion-threshold
  representative relationship operated in 1992 with constitutional adjudication
  operating in 1993. Later party-finance and checking reforms do not supply another
  two-dimension episode under the effective-window and no-rolling-persistence rules.

## Named source register

S1 and S2 supply candidates only. The 1945–1990 entries in S1 are explicitly outside
CCP coverage and are not treated as CCP non-events. Legal texts decide inclusion;
institutional records decide operation.

- **S1 — CCP Chronology v6, Estonia:** local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; coverage begins in 1991, so 1945–1990
  is outside coverage rather than a CCP non-event series;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — CCP Content v3, the five Estonian event rows:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with
  `pandas.read_stata(..., convert_categoricals=False)`;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  The 2007, 2011 and 2015 content rows are imputed/carried forward and are not legal
  proof of amendment content.
- **S3 — 1938 Constitution of the Republic of Estonia:** official Riigi Teataja
  publication of 3 September 1937, no. 71, art. 590,
  https://www.riigiteataja.ee/failid/1937.html ; President's official constitutional
  history and legal-continuity account,
  https://president.ee/en/official-duties/speeches/46997-president-republic-history-conference-dedicated-85th-anniversary-republic-estonia-21-november
- **S4 — Estonian SSR constitutional baseline and archive:** 1978 Constitution,
  adopted 13 April 1978, page-faithful primary-text reproduction,
  https://et.wikisource.org/wiki/Eesti_N%C3%B5ukogude_Sotsialistliku_Vabariigi_konstitutsioon_(1978) ;
  National Library of Estonia/DIGAR catalogue and ENSV Supreme Soviet gazette records,
  https://www.digar.ee/arhiiv/ru/nlib-digar:943115 and
  https://www.digar.ee/arhiiv/ru/%D0%BF%D0%B5%D1%80%D0%B8%D0%BE%D0%B4%D0%B8%D0%BA%D0%B0/60594
- **S5 — 1988 sovereignty and constitutional amendments:** Declaration on the
  Sovereignty of the Estonian SSR, 16 November 1988,
  https://www.riigiteataja.ee/akt/27849 ; Act amending and supplementing the Estonian
  SSR Constitution, 16 November 1988 (judicial protection of constitutional rights,
  registration and possible suspension of all-Union acts, and social movements),
  https://www.riigiteataja.ee/akt/27851
- **S6 — 1989 Estonian SSR national acts:** constitutional/electoral amendment of
  8 August, https://www.riigiteataja.ee/akt/28058 ; Citizens' Associations Act of
  18 May, https://www.riigiteataja.ee/akt/30670 ; Supreme Soviet Election Act of
  17 November (direct, equal, secret, territorial, preference/STV selection and broad
  nomination), https://www.riigiteataja.ee/akt/28117 ; Government Act of 6 December
  (formation, accountability and no-confidence), https://www.riigiteataja.ee/akt/30683 ;
  economic self-management act screened but excluded from RegimeChange,
  https://www.riigiteataja.ee/akt/24003
- **S7 — 1990 restoration and party-competition instruments:** amendment of
  constitutional §§6–7, 23 February, replacing the Communist Party's leading role with
  plural parties and associations, primary publication reproduced at
  https://et.wikisource.org/wiki/Eesti_NSV_Teataja_1990_nr_6_art_101 ; Presidium
  decree registering political organizations, 14 March, https://www.riigiteataja.ee/akt/28267 ;
  Fundamentals of Temporary Government, 16 May (ending subordination to USSR organs),
  https://www.riigiteataja.ee/akt/24030 ; State Audit Office Act, 6 June,
  https://www.riigiteataja.ee/akt/28327 ; symbols act screened separately,
  https://www.riigiteataja.ee/akt/24029 ; Riigikogu's official account of the competitive
  18 March election and multiparty Supreme Council,
  https://www.riigikogu.ee/en/introduction-and-history/history-riigikogu/supreme-soviet-essr-supreme-council-republic-estonia/
- **S8 — 1991 restoration and national institutions:** Resolution on National
  Independence, 20 August, https://www.riigiteataja.ee/akt/13071519 ; Courts Act and
  judicial-status instruments of 28 October, https://www.riigiteataja.ee/akt/30362 ;
  Constitutional Assembly continuation, 5 December,
  https://www.riigiteataja.ee/akt/13075164 ; official Constitutional Assembly history,
  https://www.riigikogu.ee/en/introduction-and-history/history-riigikogu/constitutional-assembly/introduction/
- **S9 — 1992 Constitution and implementation:** official text, adopted 28 June and
  effective 3 July, https://www.riigiteataja.ee/en/akt/530102013003 ; Implementation
  Act (including the exceptional first direct presidential selection and candidacy
  declarations), https://www.riigiteataja.ee/akt/PSRS ; official English implementation
  text, https://www.riigiteataja.ee/en/eli/530102013012/consolide ; official record of
  the 20 September election and the Seventh Riigikogu,
  https://www.riigikogu.ee/en/introduction-and-history/history-riigikogu/7th-riigikogu/
- **S10 — 1993 constitutional review:** Constitutional Review Court Procedure Act of
  5 May, https://www.riigiteataja.ee/akt/24452 ; current official act and amendment
  history, https://www.riigiteataja.ee/akt/12849846
- **S11 — 1994 political statutes:** Political Parties Act of 11 May,
  https://www.riigiteataja.ee/akt/938807 ; Riigikogu Election Act of 7 June,
  https://www.riigiteataja.ee/akt/22288 ; Riigikogu Internal Rules Act of 15 November,
  https://www.riigiteataja.ee/akt/22305
- **S12 — 1995 executive, audit and immunity statutes:** Government of the Republic
  Act of 13 December, https://www.riigiteataja.ee/en/eli/503012019005/consolide ;
  National Audit Office Act of 25 January, https://www.riigiteataja.ee/akt/22451 ;
  Act of 18 October on criminal responsibility of members of the Riigikogu, Auditor
  General, Chancellor of Justice and judges,
  https://www.riigiteataja.ee/akt/22343
- **S13 — 1996 statutes and first party-funding budget cycle:** State of Emergency
  Act and Emergency Situation Act of 10 January,
  https://www.riigiteataja.ee/en/eli/523032023010/consolide and
  https://www.riigiteataja.ee/akt/184875 ; President of the Republic Election Act of
  10 April, https://www.riigiteataja.ee/en/akt/516032026001?leiaKehtiv ; 1996 State
  Budget Act's operative EEK 5,000,000 line “Allocations to political parties,”
  https://www.riigiteataja.ee/akt/28475
- **S14 — 1998 electoral amendments:** Act of 27 October amending national and related
  election statutes (including prisoner voting and external voting),
  https://www.riigiteataja.ee/akt/76379 ; Act of 17 November changing campaign-finance
  and election provisions, https://www.riigiteataja.ee/akt/76486 ; consolidated 1994 Act
  showing the changes, https://www.riigiteataja.ee/akt/897963
- **S15 — 1999 Chancellor of Justice Act:** passed 25 February, effective 1 June,
  https://www.riigiteataja.ee/en/eli/528052020006/consolide
- **S16 — 2000 Emergency Preparedness Act:** passed 22 November, effective
  1 January 2001, https://www.riigiteataja.ee/akt/694544
- **S17 — 2001 checking and succession statutes:** Security Authorities Act,
  including the Riigikogu Security Authorities Surveillance Committee,
  https://www.riigiteataja.ee/en/eli/525062014010/consolide ; President of the Republic
  Work Procedure Act, including incapacity and succession procedure,
  https://www.riigiteataja.ee/en/eli/512112013005/consolide
- **S18 — 2002 national statutes:** National Audit Office Act,
  https://www.riigiteataja.ee/en/eli/530062021004/consolide ; Constitutional Review
  Court Procedure Act, https://www.riigiteataja.ee/en/eli/521012014004/consolide ;
  Riigikogu Election Act and amendment history, https://www.riigiteataja.ee/en/eli/527102016003 ;
  Referendum Act, https://www.riigiteataja.ee/en/eli/514112016003/consolide ;
  Political Parties Act amendment of 7 May, https://www.riigiteataja.ee/akt/95275 ;
  Courts Act screened for judicial governance, https://www.riigiteataja.ee/en/akt/515062026001
- **S19 — 2003 constitutional and political acts:** Constitution Amendment Act
  approved by referendum 14 September, https://www.riigiteataja.ee/akt/631119 and
  official English text, https://www.riigiteataja.ee/en/eli/530102013005/consolide ;
  Riigikogu Rules of Procedure and Internal Rules Act,
  https://www.riigiteataja.ee/akt/1003568 ; European Parliament Election Act,
  https://www.riigiteataja.ee/akt/13207876 ; consolidated Constitution recording the
  separate 25 February monetary amendment screened for content,
  https://www.riigiteataja.ee/en/eli/530122020003/consolide
- **S20 — 2005 EU-review and party-finance reforms:** Act of 8 December creating the
  Riigikogu's power to seek a Supreme Court opinion on interpreting the Constitution
  in conjunction with EU law, primary text at
  https://estlex.ee/oigusakt/pohiseaduslikkuse-jarelevalve-kohtumenetluse-seaduse-ja-riigikogu-kodukorra-seaduse-muutmise-seadus ;
  official consolidated act, https://www.riigiteataja.ee/akt/107032019004 ;
  Political Parties Act amendment of 28 June adding recurring non-threshold-party
  budget allocations and financial disclosure, recorded with the legal text at
  https://www.riigiteataja.ee/akt/938807
- **S21 — 2006 Political Parties Act amendments:** EU citizens' party membership and
  campaign/organizational financing changes, official consolidated text and amendment
  marker RT I 2006, 52, 384, https://www.riigiteataja.ee/akt/112072014039
- **S22 — 2007 Status of Members of the Riigikogu Act:** mandate commencement,
  suspension, termination, substitution and Supreme Court review,
  https://www.riigiteataja.ee/akt/12846051 ; 2007 preamble-only constitutional
  amendment screened separately, https://www.riigiteataja.ee/akt/12820316
- **S23 — 2009 Emergency Act:** crisis authorities, permanent Government Crisis
  Committee, declaration and direction of an emergency situation, and special powers,
  original text RT I 2009, 39, 262, https://www.riigiteataja.ee/akt/13201475
- **S24 — 2010 Political Parties Act amendment:** recurring revenue/expenditure
  reporting, candidate accounts, funding restrictions and the new Political Party
  Funding Supervision Committee, https://www.riigiteataja.ee/akt/110122010001 ;
  Transparency International Estonia's institutional review and evidence of actual
  committee/report operation, https://www.transparency.ee/files/files/political_parties_financing_in_estonia.pdf
- **S25 — 2011 constitutional amendment:** text changing judicial/central-bank and
  audit appointments, parliamentary questioning, and presidential emergency powers,
  https://estlex.ee/oigusakt/eesti-vabariigi-pohiseaduse-muutmise-seadus-126396 ;
  official consolidated Constitution and effective date,
  https://www.riigiteataja.ee/en/eli/530122020003/consolide ; Courts Act and the later
  Council for Administration of Courts screened structurally,
  https://www.riigiteataja.ee/en/akt/515062026001
- **S26 — 2013 Political Parties Act amendment:** single-candidate funding sources,
  accounts and campaign-finance rules, primary text at
  https://estlex.ee/oigusakt/erakonnaseaduse-muutmise-seadus-132624 ; official
  promulgation record, https://president.ee/uudised/242-erakonnaseaduse-muutmise-seadus
- **S27 — 2014 Political Parties Act amendment:** reduction of registration threshold
  from 1,000 to 500 members, recurring non-parliamentary-party funding tiers and
  campaign-finance rules, https://www.riigiteataja.ee/akt/105022014001
- **S28 — 2015 National Defence Act:** unified peace/war organisation, National Defence
  Council, Government tasks and emergency/mobilisation authority, original text RT I,
  12.03.2015, 1, https://www.riigiteataja.ee/akt/112032015001 ; CCP's local-voting-age
  amendment screened through the Riigikogu's official account,
  https://www.riigikogu.ee/en/pressiteated/riigikogu-made-amendments-to-constitution-and-lowered-voting-age-for-local-elections/
- **S29 — 2016 electoral-administration amendment:** replacement chapter on National
  Electoral Committee powers, composition and authority, and uniform election-manager
  institutions, https://www.riigiteataja.ee/akt/106052016001
- **S30 — 2017 constitutional-review amendment:** Supreme Court authority to request
  an advisory opinion of the European Court of Human Rights under Protocol No. 16,
  recorded in the official act at https://www.riigiteataja.ee/akt/107032019004
- **S31 — 2019 constitutional-review amendment:** expanded standing of members,
  substitute members and factions to challenge specified Riigikogu Board decisions,
  official text and amendment marker RT I, 07.03.2019, 1,
  https://www.riigiteataja.ee/akt/107032019004
- **S32 — Supreme Court institutional operation:** official history, first public
  session 27 May 1993, https://www.riigikohus.ee/en/about-supreme-court/history-supreme-court ;
  first Constitutional Review Chamber judgment III-4/A-1 of 22 June 1993,
  https://www.riigikohus.ee/en/constitutional-judgment-iii-4a-1
- **S33 — Soviet-era administrative/territorial rejection:** National Archives,
  *The Era of Districts: Reorganisations in the Administrative Division of the
  Estonian SSR*, documenting the 1950 territorial/administrative changes,
  https://tuna.ra.ee/rajoonide-aeg-umberkorraldused-eesti-nsv-haldusjaotuses/

## 1. Continuity, legal status and national scope

**EST is one continuous panel country.** Its legal-continuity baseline is the Republic
of Estonia and the **1938 Constitution** (S3). Soviet and German occupation did not
extinguish the Republic de jure, but the Estonian SSR constitution and legislation were
the operative political rules on the territory. This note therefore records nationally
relevant Estonian SSR acts without treating annexation as legally valid or pretending
that the interwar constitution governed in practice (S3, S4).

The **1940 Estonian SSR Constitution is a pre-window baseline**, not a 1945 event.
Ministry inventories, territorial reorganisation, and all-Union acts are not copied
into EST. An all-Union act becomes relevant only where it directly supplies or changes
Estonia's own national political rules; a union-republic restatement is likewise not
doubled with the corresponding USSR act. The **1978 Estonian SSR Constitution** is
accepted because it directly replaced the republic's own rules on the Supreme Soviet,
Presidium, government, courts, elections and the Communist Party's formal position
(S4). By contrast, the 1950 district reform is administrative/territorial and the 1961
criminal-code and administrative measures are ordinary administration/procedure (S4,
S33). CCP's absence before 1991 supplies no continuity evidence either way.

On **30 March 1990** the Supreme Soviet declared Soviet state power illegal and opened
a transition to restoration. The 8 May acts restored the Republic's name and selected
provisions of the 1938 Constitution, rather than mechanically restoring the entire
interwar institutional package. The 16 May Fundamentals of Temporary Government ended
subordination of Estonian state, government, court and prosecution organs to USSR
organs (S7). On **20 August 1991**, the Supreme Council confirmed restored national
independence and began the process leading to a new constitution (S8). The **1992
Constitution**, adopted by referendum and effective 3 July, expressly invokes §1 of the
1938 Constitution and supplies the present order (S9). These are successive legal
orders in the same EST series, not separate panel countries.

Only direct national political access, party competition/finance, national officer
selection/tenure, interbranch or emergency authority, constitutional adjudication,
national electoral administration, ombudsman/audit, or substantive parliamentary
checking qualifies. Local elections and devolution, symbols, economic self-management,
ordinary judicial/criminal procedure, annual appropriations, technical election
administration, individual appointments and routine government formation are excluded
unless a separable national component qualifies.

## 2. Accepted formal-event ledger

“Outside coverage” means exactly that; it is not a CCP non-event. For later non-event
rows, S1 records no CCP constitutional event and the cited national statute supplies
the independent basis. Multiple acts in one year collapse to one annual ID.

| Event | Year | CCP status | Qualifying act and direct national content | Sources |
|---|---:|---|---|---|
| RC-EST-01 | 1978 | Outside coverage | Estonian SSR Constitution replaced national legislative, Presidium, governmental, judicial and electoral rules, including the constitutional party-state position | S1, S4 |
| RC-EST-02 | 1988 | Outside coverage | Sovereignty declaration and constitutional amendments created judicial protection of constitutional rights, national control over application of all-Union acts, and recognition of social movements | S1, S5 |
| RC-EST-03 | 1989 | Outside coverage | Constitutional electoral amendments; Citizens' Associations Act; new direct/preference Supreme Soviet election statute and permanent electoral administration; Government Act's formation, accountability and no-confidence rules | S1, S6 |
| RC-EST-04 | 1990 | Outside coverage | Constitutional §§6–7 ended the Communist Party monopoly; political-organization registration; Fundamentals of Temporary Government ended USSR-organ subordination; State Audit Office Act supplied national audit checking | S1, S7 |
| RC-EST-05 | 1991 | Non-event | Resolution restored independence and directed a new constitutional settlement/elections; Courts Act recast national judicial organization and tenure; Constitutional Assembly supplied constitution-making machinery | S1, S8 |
| RC-EST-06 | 1992 | **New, evntid 377** | New Constitution and Implementation Act replaced national access, presidential/legislative selection and tenure, governmental authority, emergency powers, audit, and constitutional adjudication | S1, S2, S9 |
| RC-EST-07 | 1993 | Non-event | Constitutional Review Court Procedure Act established standing, Supreme Court review, invalidation and related national officer-removal procedures | S1, S10, S32 |
| RC-EST-08 | 1994 | Non-event | Political Parties Act supplied registration, competition, organization and finance; Riigikogu Election Act replaced national selection/access/administration; Internal Rules Act supplied parliamentary organization and checking | S1, S11 |
| RC-EST-09 | 1995 | Non-event | Government of the Republic Act recast executive formation/authority; National Audit Office Act recast independent national audit; criminal-responsibility act changed national officers' immunity and consent procedure | S1, S12 |
| RC-EST-10 | 1996 | Non-event | State of Emergency Act and Emergency Situation Act allocated national declaration, decree, command and review authority; President of the Republic Election Act replaced presidential nomination and selection procedure | S1, S13 |
| RC-EST-11 | 1998 | Non-event | National election amendments changed prisoner/external voting access and campaign-finance/competition rules | S1, S14 |
| RC-EST-12 | 1999 | Non-event | Chancellor of Justice Act recast national constitutional-legality review, ombudsman and reporting/checking authority | S1, S15 |
| RC-EST-13 | 2000 | Non-event | Emergency Preparedness Act created a general national crisis-command and emergency-preparation authority | S1, S16 |
| RC-EST-14 | 2001 | Non-event | Security Authorities Act created/empowered the Riigikogu's security-services surveillance committee; President's Work Procedure Act supplied incapacity and succession rules | S1, S17 |
| RC-EST-15 | 2002 | Non-event | New National Audit Office, Constitutional Review, Riigikogu Election, Referendum and party statutes recast national checking, adjudication, selection, access and competition | S1, S18 |
| RC-EST-16 | 2003 | **Amendment, evntid 3284** | Referendum Amendment Act permitted EU membership under the Constitution and allocated constitutional authority accordingly; new Riigikogu Rules and European Parliament Election Act also qualify | S1, S2, S19 |
| RC-EST-17 | 2005 | Non-event | New Riigikogu-initiated Supreme Court advisory jurisdiction on Constitution/EU-law interpretation; recurring state-budget allocations and disclosure for non-threshold parties | S1, S20 |
| RC-EST-18 | 2006 | Non-event | Political Parties Act admitted EU citizens to party membership and changed national party/campaign organizational financing | S1, S21 |
| RC-EST-19 | 2007 | **CCP amendment excluded; separate statute accepted** | Status of Members of the Riigikogu Act recast national mandate commencement, suspension, termination, substitution and judicial review | S1, S2, S22 |
| RC-EST-20 | 2009 | Non-event | Emergency Act created permanent crisis institutions, national declaration/command authority and special emergency powers | S1, S23 |
| RC-EST-21 | 2010 | Non-event | Political Parties Act amendment created recurring party/candidate financial reporting, funding restrictions and the national Party Funding Supervision Committee | S1, S24 |
| RC-EST-22 | 2011 | **Amendment, evntid 4137** | Constitutional amendment changed senior judicial/central-bank/audit appointment rules, parliamentary questioning and presidential emergency authority | S1, S2, S25 |
| RC-EST-23 | 2013 | Non-event | Political Parties Act amendment supplied general single-candidate funding, accounts and campaign-finance rules | S1, S26 |
| RC-EST-24 | 2014 | Non-event | Party registration threshold reduced from 1,000 to 500; recurring non-parliamentary-party funding tiers and campaign-finance rules changed | S1, S27 |
| RC-EST-25 | 2015 | **CCP amendment excluded; separate statute accepted** | National Defence Act unified peace/war organization and changed National Defence Council, Government and mobilisation/emergency authority | S1, S2, S28 |
| RC-EST-26 | 2016 | Non-event | Electoral amendment replaced National Electoral Committee powers, composition and review authority and unified election-manager institutions | S1, S29 |
| RC-EST-27 | 2017 | Non-event | Constitutional-review amendment authorized the Supreme Court to seek Protocol No. 16 advisory opinions from the European Court of Human Rights | S1, S30 |
| RC-EST-28 | 2019 | Non-event | Constitutional-review amendment expanded members', substitutes' and factions' standing to challenge specified Riigikogu Board decisions | S1, S31 |

All other years are formal zero. In particular, 1945–1977, 1987, 1997, 2004, 2008,
2012 and 2018 have no accepted qualifying act after screening.

## 3. Complete CCP-event disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1992 new, evntid 377 | **Accepted — RC-EST-06.** The official Constitution and Implementation Act replace national political access and institutional authority (S1, S2, S9). |
| 2003 amendment, evntid 3284 | **Accepted — RC-EST-16.** The referendum Amendment Act changes constitutional authority for EU membership; separate parliamentary and European-election statutes collapse into the same annual event (S1, S2, S19). |
| 2007 amendment, evntid 4136 | **CCP amendment excluded; annual positive through separate statute — RC-EST-19.** The constitutional act changes only the preamble's language/culture wording and does not alter national access or authority. The separate Status of Members Act directly changes national mandate tenure and review (S2, S22). |
| 2011 amendment, evntid 4137 | **Accepted — RC-EST-22.** The enacted text changes appointments, parliamentary questioning and presidential emergency authority. The imputed CCP content row is not relied on (S2, S25). |
| 2015 amendment, evntid 10009 | **CCP amendment excluded; annual positive through separate statute — RC-EST-25.** The amendment lowers voting age from 18 to 16 for **local government council** elections only, outside the national-scope rule. The National Defence Act independently changes national emergency and interbranch authority (S2, S28). |

The other 24 covered chronology rows are CCP non-events. They are positive only where
the accepted ledger identifies a separate national act.

## 4. Additional pre-1991 and non-CCP candidates/rejections

| Year/window | Candidate | Determination and sources |
|---|---|---|
| 1938–1945 baseline | 1938 Constitution; 1940 Estonian SSR Constitution | Pre-window baselines. The 1938 order supplies legal continuity; the Estonian SSR order supplies the operative baseline. Neither is redated into 1945 (S3, S4). |
| 1945–1977 | All-Union amendments and routine Estonian SSR governmental measures | Not copied mechanically into EST. Only nationally relevant Estonian SSR acts qualify; no accepted act before the 1978 replacement (S1, S4). |
| 1950 | District/administrative-territorial reform | Territorial administration, not national political access or checking (S33). |
| 1961 | Criminal-code and administrative/constitutional implementation measures | Ordinary criminal/administrative content, not a new national political rule (S4). |
| 1978 | 1978 Estonian SSR Supreme Soviet election statute | National electoral implementation under the replacement order, collapsed into RC-EST-01 rather than treated as a second constitution (S4). |
| 1989 | Estonian SSR economic self-management act | Economic/fiscal policy, excluded; association, electoral and government acts qualify separately (S6). |
| 1990 | National name and symbols act | Renaming/symbols alone excluded; party, temporary-government and audit acts supply RC-EST-04 (S7). |
| 1991 | Restoration declaration standing alone | Statehood/legal-continuity instrument included with the year's direct judicial and constitution-making changes; it does not create a separate annual ID or an automatic structural dimension (S8). |
| 1993–1994 | Local-government organization and local-election statutes | Subnational selection and devolution excluded; national constitutional review, party, election and internal-rules acts qualify (S10, S11). |
| 1995 | Annual party-budget appropriation | Implementation of an existing mechanism, not an independent new general rule; retained as operative party-finance evidence (S13). |
| 1996 | Local Government Council Election Act | Local suffrage and local offices excluded; national emergency and presidential-election acts qualify (S13). |
| 1997 | Routine governmental/electoral administration | No new general national political rule identified after the 1996 statutes and before the 1998 amendments (S1, S13, S14). |
| 2000 | Security Authorities Act | Passed in 2000 but published and effective in 2001; coded in 2001, not backdated (S17). |
| 2002 | Courts Act | Routine court organization/procedure is not an independent RegimeChange ground; the Constitutional Review Act and the other national statutes qualify. Judicial governance is considered separately for structure (S18). |
| 2003 | Separate 25 February constitutional monetary amendment | Monetary/central-bank policy content does not itself meet the national political-access/checking test; the EU amendment supplies the CCP event's qualifying component (S19). |
| 2004 | EU-accession implementation, election-technical and ordinary constitutional-procedure amendments | Implementation of existing rules and procedural/technical change only; no additional annual event (S18, S19). |
| 2004–2005 | Local electronic-voting implementation | Local election operation is corroboration, not a separate national event. The 2005 EU-advisory and party-financing rules qualify independently (S20). |
| 2007 | Constitutional preamble amendment | Language/culture wording only, expressly excluded; Status of Members Act supplies the positive year (S22). |
| 2008 | Electoral and party administrative amendments | No independently demonstrated substantive new national access, representation or checking rule (S1, S18, S20). |
| 2009 | State of Emergency Act's criminal/misdemeanour procedure revisions | Ordinary criminal procedure excluded; the new Emergency Act supplies the national emergency-power event (S23). |
| 2010 | Constitutional-review publication procedures | Publication mechanics excluded; the party-finance/supervision amendment supplies the event (S24). |
| 2011 | Routine court-organization amendments | Not used as an independent formal ground; the constitutional amendment qualifies. Judicial-governance operation is considered only as possible dimension (a) (S25). |
| 2012 | Electronic-voting administration, committee remuneration and asset-declaration consolidation | Technical administration/remuneration and existing accountability implementation, not a new general national political rule (S1, S24). |
| 2013 | Constitutional-review translation/procedure amendments | Procedure only; single-candidate and party-financing rules supply the positive year (S26, S30). |
| 2014 | Routine court-organization and member-remuneration amendments | Administration/remuneration excluded; the 500-member registration threshold and recurring party-finance rules qualify (S27). |
| 2015 | Local-voting-age constitutional amendment | Explicitly local and excluded. The National Defence Act is the separate qualifying act; its 2016 effective date is used only for structure, not backdated (S28). |
| 2016 | Repeal of Riigikogu member-remuneration provision | Compensation is excluded; the National Electoral Committee's general authority supplies the event (S29). |
| 2017 | Local-government administrative reform | Territorial/local organization excluded; Protocol No. 16 advisory jurisdiction supplies the event (S30). |
| 2018 | Security-surveillance committee formation under existing law | An institution operating under existing authority is not a new formal rule; it can corroborate operation only (S17). |
| 2019 | Routine election administration and individual substitutions | Existing rules and individual mandates excluded; the expanded Riigikogu Board review standing supplies the event (S31). |

## 5. Accepted StructuralChange episodes

### PS-EST-01 — plural party–state and competitive representation, principal year **1990**

- **Process interval:** 17 November 1989 (Supreme Soviet Election Act) through
  18 March 1990 (election under plural party rules); the temporary-government reform
  followed on 16 May and confirms the direction but is not needed for the pair.
- **Dimension (c), party–state relationship:** the 23 February 1990 amendment of
  constitutional §§6–7 replaced the Communist Party's constitutionally leading role
  with plural parties, public organizations and movements. The 14 March registration
  decree supplied general political-organization registration. These were operative:
  multiple independent political organizations and movements actually participated in
  the March Supreme Council election (S6, S7).
- **Dimension (b), independence/form of representation:** the 17 November 1989 Act
  introduced direct, equal, secret territorial selection, individual candidate
  preferences/STV and nomination by citizens, movements, organizations and work
  collectives. It actually operated in the 18 March 1990 election with competing
  non-communist candidates and movements (S6, S7).
- **Effective pair and dating:** (c) effective February–March 1990; (b) effective
  18 March 1990. `1990-1990 = 0 <= 2`, so the principal panel year is **1990**.
  The election corroborates both rules but does not itself supply a dimension.
- **Direction/confidence:** positive; **high**. Ending the formal party monopoly and
  changing representative selection are distinct substantive effects, not two labels
  for one election result. A supporting alternative using the 16 May separation of
  state organs as dimension (a) still yields 1990 and is not counted as another episode.
- **Why 1991 is not another episode:** the 20 August restoration and subsequent court
  implementation consolidate statehood and separation. They do not create a second new
  dimension within the allowed window independent of the 1990 (b)+(c) transformation.

### PS-EST-02 — party-list representation and operative constitutional review, principal year **1993**

- **Process interval:** 28 June 1992 Constitution through the first constitutional-review
  judgment on 22 June 1993.
- **Dimension (b), independence/form of representation:** the 1992 Constitution and
  electoral framework replaced the 1989 candidate-centred territorial STV model with
  proportional party-list mandates, candidate preference and a 5% party exclusion
  threshold. This changed both party access to national mandates and representatives'
  organizational dependence on parties; it is more than seat arithmetic. The rules
  actually operated in the 20 September 1992 election and the Seventh Riigikogu convened
  on 30 September (S9).
- **Dimension (a), separation/checking in practice:** Constitution §§149–152 and the
  1993 Constitutional Review Court Procedure Act created concrete Supreme Court review
  and invalidation authority with presidential, Chancellor of Justice and judicial
  initiation. The re-established Supreme Court held its first public session on
  27 May 1993 and the Constitutional Review Chamber actually decided III-4/A-1 on
  22 June 1993, including the separation-of-powers issue (S9, S10, S32).
- **Effective pair and dating:** (b) effective September 1992; (a) effective June 1993.
  `1993-1992 = 1 <= 2`, so the principal panel year is **1993**. Using the Court's
  27 May first session instead of the 22 June first judgment leaves the year unchanged.
- **Direction/confidence:** positive; **high**. The new representative mechanism and
  the new court check are independently demonstrated. This is a new constitutional
  settlement, not persistence of PS-EST-01 being rolled forward.
- **Robustness:** no different annual endpoint is required. A formal-date-only
  alternative of 1992 is rejected because the constitutional-review dimension was not
  yet operative then.

## 6. Rejected structural windows

| Window | Rejection reason and sources |
|---|---|
| 1945–1977 | The Soviet constitutional replacement and administrative reforms did not demonstrate two different effective dimensions. One-party representation and formal party–state position cannot be relabelled as independent new dimensions (S4, S33). |
| 1988–1989 | Sovereignty/judicial protection and the new electoral rule supply candidates for (a) and (b), but the end of the party monopoly became effective only in 1990. No separate 1989 threshold is coded; PS-EST-01 uses the operative 1990 pair (S5–S7). |
| 1990–1991 restoration after the March election | Independence restoration and court restructuring are dimension (a) consolidation, not a second new episode. The party–state and representation transformation had already crossed the threshold in 1990 (S7, S8). |
| 1994–1996 original party finance | The 1994 Act established the principle, and the 1996 budget actually funded permanent parliamentary parties: a serious dimension (c) candidate with mixed direction. But the 1993 constitutional-review change is three years before 1996 (`1996-1993 = 3`), the State Audit Office already existed under the 1990 Act, and no emergency was shown to operate. Only one timely independent dimension is established (S7, S10, S12, S13). |
| 1998–1999 electoral and Chancellor of Justice reforms | National legality review is (a). Prisoner/external-voting access and campaign administration do not independently show changed representative independence, opposition exclusion or party dependence (S14, S15). |
| 2000–2003 emergency, security oversight and electoral statutes | New emergency/parliamentary checks are (a). Referendum access and continued open-list rules do not supply (b), and party financial regulation does not establish a first or replacement permanent-party integration mechanism with a demonstrated distinct transformation (S16–S19). |
| 2004–2007 party finance and checking | Recurring non-threshold allocations can support (c) only with durable organizational integration and actual operation. They are nevertheless an expansion/adjustment of the mechanism already operating in 1996, not a demonstrated replacement party–state relationship. The 2005 EU-advisory jurisdiction did not have timely operative use within the window; 2007 mandate review operated under the existing 2002 review architecture. No qualifying different pair (S13, S18, S20–S22). |
| 2009–2011 emergency, judicial governance, party supervision and constitutional amendment | The new crisis machinery and party-finance supervision are checking/administration (a), with no independent (b), (c) or (d). No wartime exercise is assumed. The 2010 committee began operating in 2011, but repeated checking changes remain one dimension; the constitutional amendment does not add a second dimension (S23–S25). |
| 2012–2014 candidate/registration and party-finance reforms | The 500-member threshold eases party access, but amount/tier revisions and candidate-finance regulation do not create a new permanent party–state integration of the kind required by (c). Later national-defence enactment is not proof of operative emergency change. No second effective dimension (S26–S28). |
| 2015–2017 National Defence, electoral administration and Protocol No. 16 | National Defence's emergency powers were not shown to operate in a crisis. Electoral administration and advisory-review jurisdiction are both (a), not separate dimensions. The local voting-age amendment is outside national scope (S28–S30). |
| 2018–2019 surveillance and expanded review standing | Committee operation under the existing Security Authorities Act and new review standing are dimension (a) only. There is no distinct second effective dimension (S17, S31). |

## 7. Annual-file construction and interpretation

The EST rows in `data_clean/regime_structural.csv` use exactly
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.
It has 75 ordered rows, 1945–2019. Formal IDs are sequential RC-EST-01 through
RC-EST-28 and appear only in positive formal years. `PS-EST-01` appears only in 1990
and `PS-EST-02` only in 1993. All corresponding IDs are empty on zero rows; structural
IDs are not repeated during persistence. The 2007 and 2015 positive formal years must
not be read as acceptance of their excluded CCP amendments: each rests on the separate
statute identified above.

Validation performed on the deliverable checks schema, row order, one ISO3, binary
indicators, sequential IDs, zero-row empty IDs, count agreement, all five CCP
dispositions, source keys on every accepted row, and both effective pairs satisfying
`end-start <= 2`.

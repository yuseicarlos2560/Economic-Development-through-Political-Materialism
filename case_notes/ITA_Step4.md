# Italy Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status:** full-period coding; calibration pending user review. Annual rows are
merged into `data_clean/regime_structural.csv`. `StructuralChange` is the
episode-level label for the panel's `power_structure` variable. No economic outcome,
V-Dem, Polity, or CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **34 country-years**.
- `StructuralChange = 1` in **1948, 1993, and 2016 only**, for episodes
  **PS-ITA-01 [1946,1948]**, **PS-ITA-02 [1991,1993]**, and
  **PS-ITA-03 [2013,2016]**.
- CCP records the 1947 replacement and 13 amendment years. The replacement and ten
  amendment years qualify; **1999, 2007, and 2012** are excluded as CCP amendment
  years. Separate national party-finance statutes nevertheless qualify in 1999 and
  2012.
- CCP's 2001 entry is mixed: Constitutional Law 1/2001 on overseas parliamentary
  representation qualifies; Constitutional Law 3/2001 on Title V territorial
  devolution does not.
- Elections, government formation, and alternation are used only to corroborate
  operation. They do not supply a dimension or move a structural threshold date.

## Named source register

All CCP-candidate rows use **S1** for the event year and **S2** and the indicated
case-specific source for legal content. For a non-CCP act, S1's `non-event` entry is
reported explicitly in the ledger; the official act, rather than CCP silence,
decides. CCP content data were inspected in addition to the chronology.

- **S1 — Comparative Constitutions Project, Italy chronology and content:**
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv` and
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, Italy rows, 1945–2019. The chronology
  uses country name `Italy/Sardinia`; content uses `Italy`.
- **S2 — Senato della Repubblica, official constitutional amendment notes:**
  https://www.senato.it/istituzione/la-costituzione/note-alla-costituzione
- **S3 — Senato della Repubblica, Constitution, official text:**
  https://www.senato.it/istituzione/la-costituzione
- **S4 — Normattiva, transition decrees:** D.L.L. 1 February 1945, no. 23,
  extension of voting rights to women,
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo.luogotenenziale:1945-02-01;23 ;
  D.L.L. 16 March 1946, no. 98, institutional referendum, Constituent Assembly, and
  provisional legislative arrangements,
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo.luogotenenziale:1946-03-16;98
- **S5 — Gazzetta Ufficiale, 1948 national institutional and electoral acts:**
  Constitutional Law 9 February 1948, no. 1, constitutional review and Court
  independence, https://www.gazzettaufficiale.it/eli/id/1948/02/20/048C0001/sg ;
  D.P.R. 5 February 1948, no. 26, Chamber electoral code,
  https://www.gazzettaufficiale.it/eli/id/1948/02/06/048U0026/sg ; Law 6 February
  1948, no. 29, Senate election, official text via
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1948-02-06;29
- **S6 — 1953 electoral and Constitutional Court statutes:** Law 31 March 1953,
  no. 148, Chamber apportionment and majority premium,
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1953-03-31;148 ;
  Law 11 March 1953, no. 87, Court constitution and operation,
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1953-03-11;87
- **S7 — Law 16 May 1956, no. 493, Chamber election, eligibility, lists, and seat
  allocation:** https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1956-05-16;493
- **S8 — 1958 Senate and judicial-governance statutes:** Law 27 February 1958,
  no. 64, Senate election,
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1958-02-27;64 ;
  Law 24 March 1958, no. 195, composition and operation of the Consiglio superiore
  della magistratura, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1958-03-24;195
- **S9 — Law 9 February 1963, no. 66, admission of women to public offices and
  professions:** https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1963-02-09;66
- **S10 — Law 25 May 1970, no. 352, national referendums and popular legislative
  initiative:** https://www.gazzettaufficiale.it/eli/id/1970/06/15/070U0352/sg
- **S11 — Law 2 May 1974, no. 195, state financing of political parties:**
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1974-05-02;195
- **S12 — Law 8 March 1975, no. 39, age of majority and voting rights, including
  Articles 14–20:** https://www.gazzettaufficiale.it/eli/id/1975/03/10/075U0039/sg
- **S13 — Law 16 January 1978, no. 11, eligibility of political formations for
  party funding:** https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1978-01-16;11
- **S14 — Law 18 November 1981, no. 659, national party financing, contributions,
  reporting, and controls:** https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1981-11-18;659
- **S15 — Law 23 August 1988, no. 400, Government activity and organization of the
  Presidency of the Council:**
  https://www.gazzettaufficiale.it/atto/serie_generale/caricaDettaglioAtto/originario?atto.dataPubblicazioneGazzetta=1988-09-12&atto.codiceRedazionale=088G0458&elenco30giorni=false
- **S16 — Camera dei deputati, official history of national electoral legislation,
  including the 1991 preference referendum and 1993 reform:**
  https://documenti.camera.it/leg17/dossier/Testi/ac0176.htm and
  https://conoscere.camera.it/norme-essenziali/il-sistema-elettorale/precedente-legislazione-elettorale/il-passaggio-ad-un-sistema-misto-maggioritarioproporzionale-1994-2005
- **S17 — 1993 party-finance referendum record:** Corte di Cassazione, question and
  result for repeal of Articles 3 and 9 of Law 195/1974,
  https://www.cortedicassazione.it/it/dettaglio_referendum.page?contentId=REF14679 ;
  D.P.R. 5 June 1993, no. 173, formal repeal effective the day after publication,
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1993-06-05;173
- **S18 — 1993 parliamentary electoral reform:** Law 4 August 1993, no. 276,
  Senate, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1993-08-04;276 ;
  Law 4 August 1993, no. 277, Chamber,
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1993-08-04;277
- **S19 — Law 10 December 1993, no. 515, national election campaigns, equal media
  access, candidate expenditure, and electoral guarantees:**
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1993-12-10;515
- **S20 — Law 2 January 1997, no. 2, voluntary contributions to national political
  movements and parties:** https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1997-01-02;2
- **S21 — Law 3 June 1999, no. 157, election and referendum expense reimbursement
  and repeal of the 1997 voluntary-contribution regime:**
  https://www.gazzettaufficiale.it/eli/id/1999/06/04/099G0238/sg
- **S22 — Law 27 December 2001, no. 459, exercise of voting rights by Italians
  resident abroad:** https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2001-12-27;459
- **S23 — Law 21 December 2005, no. 270, replacement of the parliamentary electoral
  system:** https://www.gazzettaufficiale.it/eli/id/2005/12/30/005G0284/sg
- **S24 — D.L. 3 January 2006, no. 1, converted by Law 27 January 2006, no. 22,
  domiciliary national voting and election observation:**
  https://www.parlamento.it/parlam/leggi/06022l.htm
- **S25 — Law 7 May 2009, no. 46, expansion of domiciliary voting to voters whose
  severe infirmity makes leaving home impossible:**
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2009-05-07;46
- **S26 — Law 6 July 2012, no. 96, reduction of public party contributions,
  transparency, financial controls, and sanctions:**
  https://www.gazzettaufficiale.it/eli/id/2012/07/09/012G0120/sg
- **S27 — D.L. 28 December 2013, no. 149, abolition of direct public financing,
  party registration and democratic-statute requirements, voluntary and indirect
  contributions:** https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2013-12-28;149
- **S28 — Law 21 February 2014, no. 13, conversion with modifications of D.L.
  149/2013:** https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-02-21;13
- **S29 — Constitutional Court, Judgment 1/2014, invalidation of central provisions
  of the 2005 national electoral system:**
  https://www.cortecostituzionale.it/actionSchedaPronuncia.do?anno=2014&numero=1
- **S30 — Law 6 May 2015, no. 52, Chamber election; Article 1(c), (g), and (i)
  supplies preferences, preference-based selection, and applicability from 1 July
  2016:** https://www.gazzettaufficiale.it/eli/id/2015/05/08/15G00066/sg and
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2015-05-06;52~art1
- **S31 — Legislative Decree 7 August 2015, no. 122, operative delimitation of the
  Chamber's electoral districts:** https://www.gazzettaufficiale.it/eli/id/2015/08/11/15G00142/sg
- **S32 — Constitutional Court, Judgment 35/2017, modification and immediate
  applicability of the 2015 electoral regime:**
  https://www.cortecostituzionale.it/scheda-pronuncia/2017/35 and official operative
  notice https://www.cortecostituzionale.it/documenti/comunicatistampa/CC_CS_20170125174754.pdf
- **S33 — Law 3 November 2017, no. 165, mixed single-member/multi-member electoral
  system for both chambers:** https://www.gazzettaufficiale.it/eli/id/2017/11/11/17G00175/sg
- **S34 — Law 9 January 2019, no. 3, transparency of political parties and
  movements, including national donation and financial-control rules:**
  https://www.gazzettaufficiale.it/eli/id/2019/01/16/18G00170/sg
- **S35 — Constitutional Court, Judgment 1 of 5 June 1956, actual exercise of
  constitutional review:** https://www.cortecostituzionale.it/actionSchedaPronuncia.do?param_ecli=ECLI:IT:COST:1956:1
- **S36 — Camera dei deputati, official 1946 referendum and Constituent Assembly
  record:** https://comunicazione.camera.it/eventi/80-costituente/il-referendum-istituzionale
  and https://conoscere.camera.it/norme-essenziali/la-costituzione/assemblea-costituente-nelle-carte-dellarchivio-storico
- **S37 — Official operation of the constitutional parliamentary order:** Senate,
  first legislature beginning 8 May 1948, https://www.senato.it/leg1/home ; Quirinale,
  Einaudi's election on 11 May 1948,
  https://presidenti.quirinale.it/page/2/ein-elezione.html ; Camera, De Gasperi V
  appointed 23 May 1948,
  https://conoscere.camera.it/il-ruolo-della-camera/il-rapporto-fiduciario-con-il-governo/i-presidenti-del-consiglio/dal-1948-oggi
- **S38 — Camera dei deputati, parliamentary documentation on D.L. 149/2013 and the
  history of permanent versus election-only party finance:**
  https://documenti.camera.it/leg17/dossier/Testi/d13149.htm
- **S39 — Agenzia delle Entrate, Resolution 27/E of 17 March 2015, parties eligible
  for taxpayer-designated 2-per-mille financing for 2014 income:**
  https://www.agenziaentrate.gov.it/portale/documents/20143/303532/Risoluzione+n+27+del+17+marzo+2015_Risoluzione+partiti+politici+20150317.pdf/a385424e-d830-03a2-2624-665f1c03c754
- **S40 — Gazzetta Ufficiale, party-registration implementation:** national registry
  statutes published in 2015,
  https://www.gazzettaufficiale.it/atto/serie_generale/caricaDettaglioAtto/originario?atto.dataPubblicazioneGazzetta=2015-10-20&atto.codiceRedazionale=15A07619 ;
  official record that a party was registered on 17 October 2014,
  https://www.gazzettaufficiale.it/atto/serie_generale/caricaDettaglioAtto/originario?atto.dataPubblicazioneGazzetta=2019-11-30&atto.codiceRedazionale=19A07452&elenco30giorni=true
- **S41 — Ministero dell'Interno, official national referendum results, 1946–2016:**
  https://dait.interno.gov.it/documenti/referendum_risultati_complessivi_1946_2016_0.pdf
- **S42 — Ministero dell'Interno, Eligendo historical election archive:**
  https://elezionistorico.interno.gov.it/

## 1. Revised Mexico rule applied to Italy

A formal act is coded only when its content directly changes national voting or
candidacy, national party competition, selection/composition/tenure/removal of the
national executive or legislature, national emergency/decree authority, or checks
among national institutions. National constitutional-review and judicial-governance
rules qualify. Party-finance and campaign-competition rules qualify formally; the
more demanding durable-organizational-integration test applies only when they are
used for StructuralChange dimension (c).

Subnational statutes and offices, territorial boundaries, rights or social/economic
policy, ordinary civil/criminal procedure, routine public administration, technical
corrections, consolidations, and transitional implementation do not qualify by
themselves. A mixed act qualifies through a substantive national component. Multiple
acts collapse to one annual indicator.

StructuralChange separately requires two **different effective dimensions**, with
`effective_end_year - effective_start_year <= 2`. Formal promulgation alone cannot
supply a dimension. Seat arithmetic alone is not dimension (b); franchise expansion
is access, not automatically independent representation. Elections and alternation
only corroborate operation.

## 2. Accepted formal-event ledger

`CCP non-event` below means that the annual positive code rests on the cited
non-CCP national act, not on an amendment label.

| Event | Year | CCP status | Qualifying national legal content | Official/primary support |
|---|---:|---|---|---|
| RC-ITA-01 | 1945 | non-event | D.L.L. 23/1945 extends voting rights to women, changing national political access | S1, S4 |
| RC-ITA-02 | 1946 | non-event | D.L.L. 98/1946 creates the national institutional referendum, directly elected Constituent Assembly, and provisional legislative authority | S1, S4, S36 |
| RC-ITA-03 | 1947 | new, evntid 569 | Republican Constitution replaces the formal order: national suffrage and parties, bicameral Parliament, President, confidence-based Government, and constitutional adjudication | S1, S2, S3 |
| RC-ITA-04 | 1948 | non-event | Constitutional Law 1/1948 establishes incidental constitutional review and Court independence; D.P.R. 26/1948 and Law 29/1948 select the Chamber and Senate | S1, S5 |
| RC-ITA-05 | 1953 | non-event | Law 148/1953 changes Chamber apportionment and adds a conditional majority premium; Law 87/1953 implements the Constitutional Court's composition, review, and conflicts jurisdiction | S1, S6 |
| RC-ITA-06 | 1956 | non-event | Law 493/1956 comprehensively changes Chamber eligibility, competing lists, voting, and proportional allocation | S1, S7 |
| RC-ITA-07 | 1958 | non-event | Law 64/1958 changes Senate election/eligibility; Law 195/1958 implements the national judicial self-governing council's composition and authority | S1, S8 |
| RC-ITA-08 | 1963 | amendment, evntid 1454 | Constitutional Law 2/1963 fixes Chamber/Senate size and tenure (Articles 56, 57, 60); Constitutional Law 3/1963 also changes Article 57; Law 66/1963 opens public offices and professions to women | S1, S2, S9 |
| RC-ITA-09 | 1967 | amendment, evntid 1589 | Constitutional Law 2/1967 changes Constitutional Court judges' tenure and reappointment under Article 135 | S1, S2 |
| RC-ITA-10 | 1970 | non-event | Law 352/1970 creates operative national abrogative-referendum and popular-legislative-initiative procedures, including national judicial administration and admissibility checks | S1, S10 |
| RC-ITA-11 | 1974 | non-event | Law 195/1974 establishes statutory state support for national political parties, including permanent organizational activity and election costs | S1, S11, S38 |
| RC-ITA-12 | 1975 | non-event | Law 39/1975 lowers national voting age through the age-of-majority and electoral-list provisions | S1, S12 |
| RC-ITA-13 | 1978 | non-event | Law 11/1978 changes which parties and political formations can receive statutory national party funding | S1, S13 |
| RC-ITA-14 | 1981 | non-event | Law 659/1981 substantively revises national party contributions, financing, disclosure, accounting, and controls | S1, S14 |
| RC-ITA-15 | 1988 | non-event | Law 400/1988 reorganizes national Government and Prime Ministerial authority, Cabinet deliberation, delegated legislation, and decree procedures | S1, S15 |
| RC-ITA-16 | 1989 | amendment, evntid 1456 | Constitutional Law 1/1989 changes ministerial criminal responsibility and the Constitutional Court's jurisdiction/composition (Articles 96, 134, 135) | S1, S2 |
| RC-ITA-17 | 1991 | amendment, evntid 1457 | Constitutional Law 1/1991 restricts dissolution of Parliament during the President's final six months (Article 88); the successful national referendum establishes the single preference for Chamber elections | S1, S2, S16, S41 |
| RC-ITA-18 | 1992 | amendment, evntid 1458 | Constitutional Law 1/1992 raises Parliament's threshold for authorizing amnesty and pardon, changing executive-legislative authority (Article 79) | S1, S2 |
| RC-ITA-19 | 1993 | amendment, evntid 1459 | Constitutional Law 3/1993 changes parliamentary immunity (Article 68); referendums change Senate selection and repeal permanent party funding; Laws 276/277 replace both electoral systems; Law 515 regulates national campaigns and guarantees | S1, S2, S16–S19 |
| RC-ITA-20 | 1997 | non-event | Law 2/1997 creates a general national regime for voluntary contributions to political parties and movements | S1, S20 |
| RC-ITA-21 | 1999 | amendment entries excluded; non-CCP act accepted | Law 157/1999 replaces national party voluntary-contribution rules with election/referendum reimbursement rules | S1, S21 |
| RC-ITA-22 | 2000 | amendment, evntid 1569 | Constitutional Law 1/2000 creates the overseas constituency and voting arrangements (Article 48) | S1, S2 |
| RC-ITA-23 | 2001 | amendment, evntid 571; mixed content | Constitutional Law 1/2001 assigns overseas seats in Articles 56 and 57; Law 459/2001 implements overseas national voting and candidacy. Title V devolution in Constitutional Law 3/2001 is excluded | S1, S2, S22 |
| RC-ITA-24 | 2002 | amendment, evntid 1568 | Constitutional Law 1/2002 ends transitional Article XIII, removing Savoy-family ineligibility for national/public elective office as well as entry restrictions | S1, S2 |
| RC-ITA-25 | 2003 | amendment, evntid 572 | Constitutional Law 1/2003 adds equal-opportunity access for women and men to elective offices (Article 51) | S1, S2 |
| RC-ITA-26 | 2005 | non-event | Law 270/2005 replaces single-member/mixed selection with national/regional list PR, coalition majority premiums, ordered lists, and new party-access thresholds | S1, S23 |
| RC-ITA-27 | 2006 | non-event | D.L. 1/2006, converted by Law 22/2006, creates domiciliary voting for qualifying severely infirm voters in national elections and referendums | S1, S24 |
| RC-ITA-28 | 2009 | non-event | Law 46/2009 expands national domiciliary voting to voters unable to leave home even with assistance | S1, S25 |
| RC-ITA-29 | 2012 | CCP amendment excluded; non-CCP act accepted | Law 96/2012 changes national party public contributions, financial transparency, independent controls, and sanctions | S1, S26 |
| RC-ITA-30 | 2013 | non-event | D.L. 149/2013 abolishes direct public party financing and creates national party registration, democratic-statute, transparency, and contribution rules | S1, S27, S38 |
| RC-ITA-31 | 2014 | non-event | Law 13/2014 substantively converts and modifies the party-finance regime; Constitutional Court Judgment 1/2014 directly changes national electoral selection by invalidating the majority premium and thresholds | S1, S28, S29 |
| RC-ITA-32 | 2015 | non-event | Law 52/2015 replaces Chamber selection, list access, ordered candidacies, preference voting, and majority allocation | S1, S30, S31 |
| RC-ITA-33 | 2017 | non-event | Constitutional Court Judgment 35/2017 changes and makes immediately applicable the Chamber rules; Law 165/2017 replaces both chambers' systems with territorial single-member and multi-member components | S1, S32, S33 |
| RC-ITA-34 | 2019 | non-event | Law 3/2019 changes national party/movement financing, donations, transparency, and financial-control rules | S1, S34 |

All other years have `regime_change = 0`.

## 3. CCP coverage: every amendment/new year accepted or excluded

| CCP year/event | Determination |
|---|---|
| 1947 new | Accepted: wholesale replacement of national political-access and authority rules (RC-ITA-03) |
| 1963 amendment | Accepted: Articles 56, 57, and 60 national legislative composition/tenure. Molise/territorial content is not the basis (RC-ITA-08) |
| 1967 amendment | Accepted: Article 135 national Constitutional Court tenure (RC-ITA-09) |
| 1989 amendment | Accepted: Articles 96, 134, and 135 national ministerial accountability and constitutional adjudication (RC-ITA-16) |
| 1991 amendment | Accepted: Article 88 presidential dissolution power (RC-ITA-17) |
| 1992 amendment | Accepted: Article 79 interbranch amnesty/pardon authority (RC-ITA-18) |
| 1993 amendment | Accepted: Article 68 national parliamentary immunity (RC-ITA-19) |
| 1999 amendments | **Excluded as CCP content:** Constitutional Law 1/1999 concerns regional presidents and regional statutory autonomy; Constitutional Law 2/1999 inserts fair-trial procedure in Article 111 without a demonstrated new national political check. Law 157/1999 independently qualifies (RC-ITA-21) |
| 2000 amendment | Accepted: Article 48 overseas national voting constituency (RC-ITA-22) |
| 2001 amendment | **Accepted in mixed part only:** Constitutional Law 1/2001 overseas seats qualifies; Constitutional Law 3/2001 Title V subnational devolution is excluded (RC-ITA-23) |
| 2002 amendment | Accepted: removal of national/public office ineligibility in transitional Article XIII (RC-ITA-24) |
| 2003 amendment | Accepted: Article 51 equal access to elective office (RC-ITA-25) |
| 2007 amendment | **Excluded:** Article 27 abolition of the death penalty is rights/criminal content, with no national political-access or authority change |
| 2012 amendment | **Excluded as CCP content:** balanced-budget changes to Articles 81, 97, and 119 are fiscal/economic rules and subnational finance, not a demonstrated national selection/check change. Law 96/2012 independently qualifies (RC-ITA-29) |

This accounts for all **14 CCP events** in the period: 11 accepted event years and
three excluded amendment years. CCP has no other new/suspension/interim/replacement
entries for Italy in 1945–2019.

## 4. Relevant non-CCP acts and scope exclusions

| Act/window | Treatment |
|---|---|
| 1948 special regional statutes (Constitutional Laws 2–5/1948) | Subnational autonomy only; excluded. Constitutional Law 1/1948 and the national electoral statutes are accepted separately |
| D.P.R. 30 March 1957, no. 361 | Consolidation of existing Chamber electoral legislation; no new general rule demonstrated, so no separate 1957 event |
| D.P.R. 20 March 1967, no. 223 | Electoral-roll administration and consolidation; ordinary/technical implementation, no separate event beyond the accepted 1967 constitutional amendment |
| Law 27 January 1982, no. 22 | Changes only the professional certification requirement for party accounts; technical audit implementation, excluded |
| Laws on signature authentication, ballot presentation, polling administration, and reimbursement installments | Ordinary electoral procedure or technical/amount adjustments excluded unless a substantive national access/selection rule is identified; the major substantive exceptions are in the accepted ledger |
| Law 25 March 1993, no. 81; Law 23 February 1995, no. 43 | Direct election of mayors and regional/local electoral rules; subnational-only, excluded |
| 1997–1999 administrative decentralization (Laws 59/1997, 127/1997 and Legislative Decree 300/1999) | Public administration and ministerial organization without a demonstrated new national political rule; excluded |
| 2005 constitutional revision and 2006 referendum | Proposed bicameral/executive/territorial revision was rejected in 2006 and never entered into force; no formal event. Law 270/2005 is accepted separately |
| Law 7 April 2014, no. 56 | Metropolitan cities, provinces, and municipal unions; subnational-only, excluded |
| 2016 constitutional revision and referendum | Rejected at the referendum and never entered into force; no RegimeChange event |
| Failed electoral referendums (including 2000 and 2009) | No legal change where the proposal failed; no event |
| Ordinary court judgments applying existing constitutional review | Operation of an existing check, not automatically a new formal event. Judgments 1/2014 and 35/2017 are included because their operative provisions directly rewrite national electoral selection rules |

## 5. Accepted StructuralChange episodes

### PS-ITA-01 — interval [1946,1948], principal panel year 1948

**Confidence: high.** Effective dimension years are **1946 (b)** and **1948 (a)**;
`1948 - 1946 = 2`. This records reconstruction of effective parliamentary and
representative authority, not a claim of completed separation or representation.

#### Dimension (b): independent national representation

- **Legal anchors:** D.L.L. 98/1946 calls a directly elected Constituent Assembly
  alongside the institutional referendum (S4). D.L.L. 23/1945 supplies broader
  access, but female suffrage alone is not the dimension.
- **Effective date:** **1946**, when competing national parties and candidates
  sought direct election to the Assembly.
- **Operative evidence:** the 2 June 1946 election seated a multiparty Constituent
  Assembly chosen by women and men; the official parliamentary record documents the
  vote and Assembly (S36, S42). The substantive change is direct competitive
  representation replacing the prior controlled order, not the number of seats.

#### Dimension (a): separation and checking in practice

- **Legal anchor:** the 1947 Constitution, effective 1 January 1948, separates the
  elected chambers, President, and confidence-dependent Government (especially
  Articles 55–61, 83–94) and establishes constitutional checks (S3).
- **Effective date:** **1948**, when the constitutional parliamentary institutions
  began operating. The unimplemented judicial-review design is not needed for this
  dimension.
- **Operative evidence:** the first republican Senate began on 8 May, Einaudi was
  elected by Parliament on 11 May, and De Gasperi V was appointed on 23 May and
  operated through the confidence relationship (S37).

The second dimension became effective in **1948**. The Constitutional Court did not
begin deciding cases until 1956; that later implementation neither moves nor
retroactively creates this episode.

### PS-ITA-02 — interval [1991,1993], principal panel year 1993

**Confidence: medium-high.** Effective dimension years are **1991 (b)** and
**1993 (c)**; `1993 - 1991 = 2`. Direction is mixed: voter autonomy from party
apparatus increased and territorial/direct representation expanded, while permanent
ordinary party financing was withdrawn but election-cost support continued.

#### Dimension (b): independence of representation

- **Legal anchor:** the successful 9 June 1991 referendum reduced Chamber preference
  voting to a single preference, changing representatives' dependence on party
  organizations (S16, S41).
- **Effective date:** **1991**, upon the referendum's operative abrogation.
- **Operative evidence:** the official electoral history records the referendum and
  incorporation of the single preference into national selection (S16). Its use in
  1992 corroborates operation but does not move the date.
- **Same-dimension strengthening:** the 1993 Senate referendum and Laws 276/277
  assigned three quarters of seats to territorial single-member districts, adding
  direct candidate selection (S16, S18). This is additional (b), not a second
  dimension and not seat arithmetic alone. District implementation and the 1994
  election corroborate the reform; they do not postpone the threshold.

#### Dimension (c): durable party–state relationship

- **Legal anchor:** D.P.R. 173/1993, following the April referendum, repealed
  Articles 3 and 9 of Law 195/1974 and their amendments. Article 2 makes repeal
  effective the day after publication (S17).
- **Effective date:** **6 June 1993**.
- **Durable-integration finding:** the repealed provisions funded parties' continuing
  ordinary organization, not just candidates or campaigns. Their repeal therefore
  changed durable party–state integration (S17, S38).
- **Operative evidence:** parliamentary documentation records that the referendum
  abolished funding for ordinary party functioning; Law 515/1993 continued campaign
  rules and election-related support rather than restoring the repealed permanent
  annual contribution (S19, S38). Election reimbursement is not used as a separate
  (c) dimension.

The second dimension became effective in **1993**, which is the principal year.
The 1994 and 1996 elections and alternation are corroboration only.

### PS-ITA-03 — interval [2013,2016], principal panel year 2016

**Confidence: medium.** Effective dimension years are **2015 (c)** and **2016 (b)**;
`2016 - 2015 = 1`. The direction is mixed: automatic direct reimbursement was phased
out, while permanent parties became durably integrated into a rule-based,
taxpayer-designated public contribution regime.

#### Dimension (c): durable party–state relationship

- **Legal anchors:** D.L. 149/2013 and Law 13/2014 replace direct public financing
  with voluntary donations and indirect state contributions through the 2-per-mille
  income-tax designation. Access depends on a national party registry, democratic
  statutes, continuing accounts, and transparency (S27, S28).
- **Effective date:** **2015**, when eligible parties and taxpayer choices operated
  under the new regime. Registration had begun in 2014, but the coding uses the
  demonstrated full financing operation rather than the decree's promulgation.
- **Durable-integration finding:** support attaches to registered permanent party
  organizations under general rules, not solely to a candidate or one campaign.
  This satisfies the organizational-integration test even though taxpayers choose
  recipients. The 2012 accounting commission and reimbursement changes are part of
  this party-finance complex, not relabelled as an independent separation dimension.
- **Operative evidence:** the national party registry was implemented (S40), and
  Agenzia delle Entrate Resolution 27/E admitted named parties and activated taxpayer
  designations for 2014 income in the 2015 filing cycle (S39). Subsequent annual
  cycles corroborate durability but do not restart the effective date.

#### Dimension (b): independence of representation

- **Legal anchors:** Law 52/2015 Article 1(c) permits up to two preferences for
  non-`capolista` candidates and Article 1(g) selects those candidates by preferences;
  Article 1(i) makes the Chamber rules applicable from **1 July 2016** (S30).
- **Effective date:** **2016**, the statute's express general applicability date.
- **Operative evidence:** Legislative Decree 122/2015 delimited the implementing
  colleges in 2015 (S31), and the preference/list-selection rules became applicable
  in 2016. This changed voters' capacity to select non-leading candidates against
  party ordering after the 2005 closed-list system; it is not seat arithmetic.
  Constitutional Court Judgment 35/2017 confirmed an immediately applicable regime
  while removing other provisions (S32).

The second dimension became effective in **2016**, the principal year. A reviewer
requiring the Court's 2017 immediate-applicability ruling as the endpoint should use
2017 as the robustness endpoint (`2017 - 2015 = 2`), not as an additional episode.
The later 2017 electoral statute and 2018 election do not create another episode or
move the principal date.

## 6. Rejected StructuralChange candidates

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945 | Female suffrage | Formal access expansion; not by itself dimension (b), and no second effective dimension |
| 1948–1956 | Constitutional Court design, 1953 implementation statutes, first judgments in 1956 | Dimension (a) at most. The Court's operative start in 1956 is `1956 - 1953 = 3` from the 1953 electoral act; no qualifying pair |
| 1953–1956 | Conditional majority premium and return to proportional allocation | The 1953 premium did not activate; seat allocation/arithmetic alone is not (b). No effective second dimension for the Court |
| 1956–1958 | Constitutional Court plus Consiglio superiore della magistratura | Both are national checking/judicial-independence changes within (a); Law 493/1956 seat/list arithmetic does not independently establish (b) |
| 1963–1967 | Legislative size/tenure and Constitutional Court judge tenure | Composition numbers and one checking complex; no distinct second dimension; effective endpoints also exceed the window if paired as 1963–1967 |
| 1970–1974 | Operative national referendum machinery and 1974 permanent party financing | Referendum electoral governance can support (a) from 1970 and party finance supports (c) from 1974, but `1974 - 1970 = 4`. The first 1974 referendum is operation of the existing machinery and cannot reset the date |
| 1974–1978 | Permanent party finance, voting-age expansion, funding-eligibility adjustment | Dimension (c) plus formal access; the 1978 act continues/adjusts (c), not a new dimension. Voting age is not (b) |
| 1981–1989 | Party-finance revision, Government organization, ministerial accountability | (c) persists from the 1970s; 1988–1989 changes are at most (a), well outside a two-year gap from 1981. No qualifying pair |
| 1989–1991 | Ministerial accountability plus single preference | (b) is supported in 1991; a new operative checking capacity in 1989 distinct from existing ministerial liability was not established sufficiently to supply (a). Rejected on effective evidence |
| 1992–1993 | Amnesty threshold, parliamentary immunity, and electoral/party-finance reform | Later immunity changes remain checking/accountability; PS-ITA-02 rests on distinct (b)+(c), not relabelling these acts as extra dimensions |
| 1997–2001 | Voluntary contributions, election reimbursement, overseas voting/seats | Candidate/election finance does not automatically satisfy durable (c); overseas voting expands access and adds seats without establishing independent representation (b) |
| 2000–2003 | Overseas constituency and gender-equal candidacy | National access expansion; no second qualifying effective dimension |
| 2005–2009 | Closed lists/elimination of territorial constituencies; domiciliary voting | 2005 can support (b); 2006 and 2009 expand access but do not change independence of representation. Election-cost reimbursement does not establish a new durable (c) |
| 2012–2014 | Party-accounting commission, reduced reimbursements, indirect financing | Party-finance control and integration remain within (c); the commission is not relabelled as a separate interbranch check. PS-ITA-03 begins only when durable financing is demonstrably operating |
| 2014–2017 | Indirect party finance, 2015/2016 preferences, 2017 territorial reform | PS-ITA-03 is triggered in 2016. The 2017 judgment is an endpoint robustness check. Further electoral change and continuing finance do not create a new dimension or restart persistence; no separate 2017 episode |
| 2019 | Party transparency and donation rules | Party-competition regulation within the existing (c) framework; no new second dimension |

## 7. Annual construction and interpretation

`data_clean/regime_structural.csv` contains all 75 years with the required six columns:

- `regime_change`: 1 for the 34 accepted formal-event years, otherwise 0.
- `structural_change`: 1 only in 1948, 1993, and 2016.
- `regime_event_id`: the corresponding sequential RC-ITA ID, empty in zero years.
- `structural_episode_id`: PS-ITA-01 in 1948, PS-ITA-02 in 1993, and PS-ITA-03 in
  2016; empty elsewhere.

Formal changes are therefore much more frequent than effective two-dimension
transformations. Neither variable is a democracy score.

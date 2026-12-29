# Belarus Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. The coding applies
`docs/Coding_Protocol.md` §§3–4.1 and `docs/STEP4_CODING_WORKFLOW.md` §§1–15 and
§17. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **25 country-years**: 1947, 1959, 1978, 1989–1991,
  1993–2000, 2002, 2004–2008, 2010–2011, 2013–2014, and 2018.
- `StructuralChange = 1` in **1990, 1991, 1994, and 1996 only**, for
  **PS-BLR-01 [1989,1990]**, **PS-BLR-02 [1990,1991]**,
  **PS-BLR-03 [1994,1994]**, and **PS-BLR-04 [1996,1996]**.
- CCP has explicit coverage only in 1991–2019 and records three events: the 1994
  new constitution and the 1996 and 2004 amendments. All three are accepted on the
  legal text. Pre-1991 empty rows are missing coverage, not CCP non-events.
- The four structural episodes are direction-mixed: expanded representative and
  party competition in 1990, republican sovereignty and party-state separation in
  1991, a new presidency with a two-term limit in 1994, and presidential
  concentration plus a reset/extension of the incumbent's term in 1996.

## Source register

S1 and S2 are candidate sources only. Legal texts decide formal content; official
institutional records and court/administrative operation decide effectiveness.

- **S1 — Comparative Constitutions Project, Chronology v6:** local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; coverage begins in 1991, so earlier
  years are outside coverage rather than CCP non-events;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  The chronology label is “Belarus (Byelorussia).”
- **S2 — Comparative Constitutions Project, Content v3:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with
  `pandas.read_stata(..., convert_categoricals=False)`; all three content rows have
  `coding_available=1`, `coding_imputed=0`;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  The content label is “Belarus.” Only the country-label difference was reconciled.
- **S3 — National Legal Internet Portal, Constitution of the Belarusian SSR,
  approved 19 February 1937:** https://pravo.by/pravovaya-informatsiya/pomniki-gistoryi-prava-belarusi/kanstytutsyynae-prava-belarusi/kanstytutsyi-belarusi/konstitutsiya-1937-goda/
- **S4 — UN Office of Legal Affairs, Constitution of 23 December 1936 as amended
  in 1947, from the official BSSR publication (Minsk, 1950):**
  https://legal.un.org/legislativeseries/pdfs/chapters/book3/book3_belarus.pdf
- **S5 — Belarusian State University, V.N. Bibilo, *Belarusian Judicial System*,
  the 20 November 1959 judicial-organization statute and judicial selection:**
  https://elib.bsu.by/bitstream/123456789/242885/1/Bibilo2.pdf ; the official
  Electoral Code's repeal list also identifies the 20 November 1959 law on recall
  of a Supreme Council deputy: https://pravo.by/document/?guid=3871&p0=hk0000370
- **S6 — National Legal Internet Portal, Constitution of the Belarusian SSR of
  14 April 1978, with the 1979 and 1989 amendments:**
  https://pravo.by/pravovaya-informatsiya/pomniki-gistoryi-prava-belarusi/kanstytutsyynae-prava-belarusi/kanstytutsyi-belarusi/konstitutsiya-1978-goda-s-izmeneniyami-i-dopolneniyami/
- **S7 — Presidential Library, BSSR Law on Elections of People's Deputies of
  27 October 1989:** https://www.prlib.ru/item/720781 ; National Legal Internet
  Portal's official account of the 1989 institutional reform and 1990 elections:
  https://belarusenc.by/belarus/detail-article.php?ID=393
- **S8 — National Legal Internet Portal, Declaration on State Sovereignty of
  27 July 1990:** https://pravo.by/document/?guid=3871&p0=v09000193 ; primary-text
  reproduction of Constitutional Amendment 212-XII of 28 July 1990:
  http://www.kaznachey.com/doc/5vU6tst1dPL/ ; an English reproduction of the
  Declaration is at https://www.servat.unibe.ch/icl/bo02000_.html
- **S9 — Belarusian Encyclopedia/National Legal Internet Portal, constitutional
  multiparty reform and actual party formation/registration:**
  https://belarusenc.by/belarus/detail-article.php?ID=393
- **S10 — Council of the Republic, parliamentary history: the 1990 sovereignty
  declaration, 1991 constitutional act and referendum law, 1994 presidency, and
  1996 bicameral legislature:** https://sovrep.gov.by/en/a-glimpse-of-the-belarusian-parliamentarism-en/
- **S11 — Law 1017-XII of 25 August 1991 giving the sovereignty declaration
  constitutional status:** https://etalonline.by/document/?regnum=v19101017 ;
  National Legal Internet Portal, Law 1085-XII of 19 September 1991 on the
  republic's name and amendments to the sovereignty declaration and Constitution:
  https://pravo.by/document/?guid=3961&p0=V19101085 ; Library of Congress country
  study recording independence and suspension of Communist Party activity:
  https://countrystudies.us/belarus/39.htm
- **S12 — BSSR/ Republic of Belarus Law 2139-XII of 29 January 1993 on the
  Procuracy:** https://www.legal-tools.org/doc/042d08/pdf/ ; National Legal
  Internet Portal's institutional account: https://pravo.by/pravovaya-informatsiya/pravo-sovremennoy-belarusi-istoki-uroki-dostizheniya-i-perspektivy/deyatelnost-organov-prokuratury-v-usloviyakh-sudebno-pravovoy-reformy/
- **S13 — President of Belarus, Constitution adopted 15 March 1994:**
  https://president.gov.by/en/gosudarstvo/constitution ; original 1994 text:
  https://hrlibrary.umn.edu/research/belarus-constitution.html ; Law 2914-XII of
  30 March 1994 on the Constitutional Court: https://pravo.by/document/?guid=3961&p0=V19402914 ;
  Law 3266-XII of 5 October 1994 on Political Parties:
  https://pravo.by/document/?guid=3871&p0=v19403266 ; the 29 March 1994 presidential
  election statute is identified in the official electoral history:
  https://pravo.by/pravovaya-informatsiya/pravo-sovremennoy-belarusi-istoki-uroki-dostizheniya-i-perspektivy/izbiratelnyy-protsess-v-belarusi-/
- **S14 — Law 3602-XII of 21 February 1995 on the President:**
  https://pravo.by/document/?guid=3871&p0=V19503602
- **S15 — Constitution as revised at the 24 November 1996 referendum:**
  https://pravo.by/pravovaya-informatsiya/pomniki-gistoryi-prava-belarusi/kanstytutsyynae-prava-belarusi/kanstytutsyi-belarusi/konstitutsiya-1994-goda/ ;
  Oxford Constitutional Law records adoption on 24 November and entry into force
  on 27 November 1996: https://oxcon.ouplaw.com/abstract/10.1093/law:ocw/cd716.regGroup.1/law-ocw-cd716?prd=OCW ;
  Venice Commission, CDL-INF(1996)008: https://www.coe.int/en/web/venice-commission/-/opinion-on-the-amendments-and-addenda-to-the-constitution-of-the-republic-of-belarus-as-proposed-by-i-the-president-of-the-republic-ii-the-agrarian-and-communist-groups-of-parliamentarians-1
- **S16 — 1997 presidential and constitutional-court legislation:** Law 52-Z of
  7 July 1997 listed in S14; the 1994 Constitutional Court statute as amended in
  1997 (S13); National Legal Internet Portal, development of constitutional review:
  https://pravo.by/pravovaya-informatsiya/pravo-sovremennoy-belarusi-istoki-uroki-dostizheniya-i-perspektivy/razvitie-konstitutsionnogo-kontrolya-v-respublike-belarus-v-sovremennykh-usloviyakh/
- **S17 — Law 137-Z of 30 April 1998 on the Central Commission for Elections and
  Republican Referendums:** identified in the Central Election Commission's legal
  register, https://www.rec.gov.by/ru/zakonodatelstvo-ru/ ; OSCE/ODIHR records the
  April 1998 law and presidential appointment monopoly:
  https://cdn.osce.org/sites/default/files/f/documents/7/9/14928.pdf
- **S18 — 1999 party-registration amendments (Laws 327-Z and 338-Z), listed in the
  consolidated party statute (S13); Presidential Decree 2 of 26 January 1999 on
  re-registration of parties, trade unions and other public associations:**
  https://legislationline.org/taxonomy/term/19587
- **S19 — Electoral Code 370-Z of 11 February 2000:**
  https://pravo.by/document/?guid=3871&p0=hk0000370 ; Law 361-Z of 10 January 2000
  on normative legal acts: https://pravo.by/document/?guid=3961&p0=H10000361 ;
  2000 presidential amendment listed in S14; official electoral history in S13.
- **S20 — Law 117-Z of 24 June 2002 on State of Emergency:**
  https://pravo.by/document/?guid=3871&p0=H10200117
- **S21 — Constitution with the 1996 and 2004 referendum amendments:**
  https://www.constituteproject.org/constitution/Belarus_2004 ; Venice Commission,
  CDL-AD(2004)029 on the 17 October 2004 referendum:
  https://www.venice.coe.int/webforms/documents/?pdf=CDL-AD(2004)029-e
- **S22 — 2005 political-party revision, Law 35-Z of 19 July 2005:**
  https://pravo.by/document/?guid=3961&p0=H10500035 ; unofficial English text:
  https://legislationline.org/taxonomy/term/13829
- **S23 — Code 139-Z of 29 June 2006 on Judicial System and Status of Judges:**
  https://pravo.by/document/?guid=3961&p0=hk0600139 ; 2006 electoral and
  presidential amendments identified in S19 and S14.
- **S24 — Law 220-Z of 8 May 2007 on the Procuracy:**
  https://pravo.by/document/?guid=3871&p0=H10700220 ; Law 221-Z of the same date
  on political parties/public associations, listed in S13 and identified by ILO:
  https://natlex.ilo.org/dyn/natlex2/natlex2/redirect/fromOld?p_lang=&p_isn=76753
- **S25 — 2008 institutional legislation:** Law 370-Z of 8 July on National
  Assembly, https://etalonline.by/webnpa/text.asp?RN=h10800370 ; Law 424-Z of
  23 July on Council of Ministers, https://pravo.by/document/?guid=11031&p0=h10800424 ;
  Law 421-Z of 23 July on International Treaties,
  https://pravo.by/document/?guid=3871&p0=h10800421 ; Decree 14 of 26 June on
  Constitutional Court reform and the 2008 party/extremism amendments (S13 and S16).
- **S26 — 2010 electoral amendments, Law 99-Z of 4 January, identified in S19;
  official explanation of changed nomination, commission, campaigning and
  candidate-fund rules in S13; Law 142-Z of 1 July 2010 on State Control:**
  https://pravo.by/document/?guid=3871&p0=H11000142
- **S27 — 2011 party/electoral finance restrictions, Law 309-Z of 8 November,
  listed in S13 and S19; Belarusian Helsinki Committee et al., legal analysis:**
  https://belhelcom.org/en/document/analysis-amendments-initiated-be-introduced-legislation-republic-belarus
- **S28 — 2013 party/public-association amendments, Law 71-Z of 4 November:**
  https://www.cis-legislation.com/document.fwx?rgn=64359 ; Electoral Code amendment
  72-Z of 25 November on candidate funds, identified in S19 and explained in S13.
- **S29 — Law 124-Z of 8 January 2014 on Constitutional Proceedings:**
  https://pravo.by/document/?guid=3871&p0=H11400124 ; entry into force 17 April
  2014: https://pravo.by/document/?guid=11031&p0=H11400124 ; the new mandatory
  preliminary review and actual operation are described in S16.
- **S30 — Law 130-Z of 17 July 2018 on Normative Legal Acts:**
  https://pravo.by/document/?guid=3871&p0=H11800130 ; Ministry of Justice legal
  register: https://minjust.gov.by/en/directions/norm_setting_economy/

## 1. Continuity and national-scope convention

BLR is one continuous panel country covering the Belarusian SSR's operative legal
order, independence in 1991, the 1994 Constitution, and subsequent constitutional
orders. The 1937 Constitution supplies the pre-period baseline, so it is not
redated into 1945. Its Supreme Council, executive, judicial, electoral and recall
rules are part of that baseline (S3). The 1978 Constitution is a replacement within
the same panel series (S6).

The USSR-to-Belarus transition requires separate treatment from RUS. All-Union
constitutional acts were screened but were not copied mechanically. Acts that only
reorganized central USSR institutions are not BLR events merely because Belarusian
SSR deputies participated in them. Belarusian SSR constitutional, electoral,
party, judicial, sovereignty and institutional acts enter where they directly alter
the republic's own access to or organization of political power. Thus the 1977 USSR
Constitution and the 1988–1990 all-Union reforms are context for, not substitutes
for, the separately operative 1978, 1989 and 1990 Belarusian SSR rules. The 1990
sovereignty declaration and the 1991 constitutional act make the republic's own
legal supremacy nationally controlling (S8–S11). From then onward the panel follows
the Republic of Belarus, not the USSR's or Russia's event series.

A formal event requires a new general rule directly governing national political
access or authority. Rights, economic/social policy, local government, technical
administration, individual succession, routine judicial procedure and failed
proposals are excluded. Formal promulgation or entry into force controls the annual
formal code. Structural coding separately requires two different effective
dimensions, each with a legal anchor and operative evidence, within
`end_year - start_year <= 2`.

## 2. Accepted formal-event ledger

“Non-event” below means CCP records no constitutional event. Multiple acts in a
year collapse to one annual ID.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-BLR-01 | 1947 | No CCP coverage | BSSR constitutional amendments added Article 16a on direct foreign relations and Article 43(g) on Council of Ministers' foreign-relations authority, directly changing national institutional authority | S3, S4 |
| RC-BLR-02 | 1959 | No CCP coverage | 20 November judicial-organization statute supplied general judicial selection, organization and tenure rules; the companion recall statute changed removal of the national Supreme Council's deputies | S5 |
| RC-BLR-03 | 1978 | No CCP coverage | Replacement Belarusian SSR Constitution: national franchise, candidacy, Supreme Council selection and authority, executive composition, judicial selection, procuracy and amendment rules | S6 |
| RC-BLR-04 | 1989 | No CCP coverage | 27 October constitutional and electoral reform made the Supreme Council a standing body, expanded its authority, limited its Presidium, introduced a constitutional-supervision committee, and allowed unlimited competing candidates and new nomination routes | S6, S7 |
| RC-BLR-05 | 1990 | No CCP coverage | Declaration of State Sovereignty allocated constitutional authority to the republic; 28 July amendments replaced the CPSU's exclusive leading role with participation by political parties, public organizations and mass movements; public-association registration rules operationalized party competition | S8, S9, S10 |
| RC-BLR-06 | 1991 | CCP non-event | Constitutional status for sovereignty/independence and the national referendum statute; September renaming/constitutional revisions; suspension of Communist Party activity directly changed national party competition and the party-state relationship | S10, S11 |
| RC-BLR-07 | 1993 | CCP non-event | Law 2139-XII created a unified national procuracy accountable to the Supreme Council and supplied general legal-supervision authority | S12 |
| RC-BLR-08 | 1994 | New, evntid 81 | Replacement Constitution created the presidency, national electoral/tenure/succession/removal rules, Constitutional Court and emergency/decree/checking rules; implementing presidential-election, Constitutional Court and political-party statutes supplied general selection, registration, suspension and competition rules | S1, S2, S13 |
| RC-BLR-09 | 1995 | CCP non-event | Law 3602-XII supplied the President's legal status, powers, term, succession, removal, emergency and decree authority | S14 |
| RC-BLR-10 | 1996 | Amendment, evntid 82 | Revised Constitution replaced the unicameral Supreme Council with a bicameral National Assembly, expanded presidential decree/dissolution/appointment authority, altered Constitutional Court initiative and reset the incumbent presidential term | S1, S2, S15 |
| RC-BLR-11 | 1997 | CCP non-event | New presidential statute and Constitutional Court amendments changed national appointment, initiative, review and checking authority | S14, S16 |
| RC-BLR-12 | 1998 | CCP non-event | Law 137-Z created the general national Central Commission's composition, appointment and electoral/referendum authority | S17 |
| RC-BLR-13 | 1999 | CCP non-event | Laws 327-Z/338-Z and Decree 2 changed national party registration, re-registration, organizational requirements and operation; the presidential amendment also changed national executive authority | S14, S18 |
| RC-BLR-14 | 2000 | CCP non-event | Electoral Code supplied unified presidential, bicameral-parliament, recall and referendum selection rules; Law 361-Z defined the hierarchy and effect of presidential decrees; presidential amendment altered executive authority | S14, S19 |
| RC-BLR-15 | 2002 | CCP non-event | Law 117-Z supplied general emergency declaration, confirmation, suspension of public authority and party activity, emergency administration and election-suspension rules | S20 |
| RC-BLR-16 | 2004 | Amendment, evntid 2006 | 17 October referendum removed the two-term presidential limit and changed the first President's eligibility/continuity rule | S1, S2, S21 |
| RC-BLR-17 | 2005 | CCP non-event | New party statute revised national party establishment, registration, nationwide organization, operation, financing, suspension and liquidation | S22 |
| RC-BLR-18 | 2006 | CCP non-event | Judicial-system code supplied general court organization, judicial appointment/tenure and qualification rules; related electoral/presidential amendments changed national rules | S14, S19, S23 |
| RC-BLR-19 | 2007 | CCP non-event | Replacement Procuracy statute supplied national supervisory authority and organization; party/public-association amendments changed registration and operation | S13, S24 |
| RC-BLR-20 | 2008 | CCP non-event | National Assembly statute supplied parliamentary composition, authority and checking; Council of Ministers statute supplied executive formation/accountability; treaty statute allocated national treaty authority; Constitutional Court and party/extremism reforms changed review and party competition | S13, S16, S25 |
| RC-BLR-21 | 2010 | CCP non-event | Electoral amendments changed party/candidate nomination, commission composition and candidate-finance rules; State Control Act supplied a national audit institution with authority over execution of presidential, parliamentary and governmental acts | S26 |
| RC-BLR-22 | 2011 | CCP non-event | Law 309-Z changed permanent-party and candidate financing, prohibited specified domestic/foreign-linked donations and supplied confiscation/liquidation consequences | S27 |
| RC-BLR-23 | 2013 | CCP non-event | Party/public-association amendments revised organizational and operating rules; Electoral Code amendment expanded and adjusted candidate election funds | S28 |
| RC-BLR-24 | 2014 | CCP non-event | Law 124-Z supplied general constitutional-proceeding jurisdiction, standing, mandatory preliminary review, decisions and implementation rules | S29 |
| RC-BLR-25 | 2018 | CCP non-event | Replacement normative-act statute re-established the hierarchy and legal effect of laws, presidential decrees and edicts, including conflicts between presidential acts and legislation | S30 |

All other years have `regime_change = 0`.

## 3. Complete CCP-event disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1994 new, evntid 81 | **Accepted — RC-BLR-08:** replacement national executive, legislative, electoral, emergency and checking rules; implementing statutes collapse into the same annual event |
| 1996 amendment, evntid 82 | **Accepted — RC-BLR-10:** bicameral legislature, expanded presidential decree/dissolution/appointment authority, altered constitutional review and reset presidential term |
| 2004 amendment, evntid 2006 | **Accepted — RC-BLR-16:** removal of the two-term presidential limit and associated continuity/eligibility change |

This accounts for all three CCP events. Every CCP non-event year was separately
screened for national electoral, party/party-finance, constitutional/judicial,
emergency and parliamentary-checking statutes.

## 4. Pre-1991 and other screened candidates rejected

| Act/window | Determination |
|---|---|
| 1937 Belarusian SSR Constitution | Pre-period baseline, recorded rather than redated into 1945 (S3) |
| 1947–1977 all-Union constitutional amendments | Screened for direct BLR relevance. Central USSR institutional changes alone are not imported into BLR. The separate BSSR acts in RC-BLR-01/02/03 govern the republican order; no additional qualifying republican amendment was established on the sources reviewed |
| 1977 USSR Constitution and 1988–1990 all-Union reforms | Assessed as union-level context, not copied from RUS. BLR instead codes the operative 1978, 1989 and 1990 Belarusian SSR instruments. The 1990 BSSR party amendment is accepted independently of the all-Union Article 6 reform |
| 1979 Minsk city court amendment to the BSSR Constitution | Local/routine court organization, excluded; it is identified in S6 |
| 1992 Concept of Judicial-Legal Reform | Programmatic direction, not a new general operative rule; later binding statutes are assessed separately |
| 1995 addition to public-association law (3560-XII) | Permits legal entities to be association members through representatives; organizational detail without a demonstrated new national access or checking rule |
| 1995 referendum questions, individual elections and later alternation | Specific votes and officeholders operating existing rules, not new general rules |
| 2001 party/public-association amendment (36-Z) | Adds appeal of a written warning to the Supreme Court; procedural review without a new national access/authority rule |
| 2003 party/public-association amendment (213-Z) | Appellate-procedure supplement, excluded on the same national-content test; Law 248-Z on implementing legislative initiative is routine lawmaking procedure |
| 2009 procuracy, emergency, public-association and budget-relations amendments | Administrative, procedural and budget harmonization; the consolidated acts do not establish a new national political-access or independent checking rule |
| 2010 administrative-procedure amendment (109-Z) | Procedural registration changes, not substantive national political content |
| 2012 routine institutional administration | No new qualifying national political act identified in the screened electoral, party, constitutional-court, emergency and checking families |
| 2015 omnibus Law 268-Z | Accounting, budget and technical amendments; no durable permanent-party integration or new national political-access rule |
| 2016 judicial/procedure and constitutional-proceeding amendments | Routine court organization/procedure and implementation detail rather than a new national political check; ordinary operation of the 2014 law |
| 2017 routine institutional amendments | No new general national political rule established in the screened statute families |
| 2019 military-organization and technical/administrative amendments | Coercive/administrative machinery and technical administration, outside the two variables |

## 5. Accepted StructuralChange episodes

### PS-BLR-01 — process interval [1989,1990], effective pair 1990–1990, principal year 1990

**Confidence: medium-high. Direction: toward separation of powers and more
independent representation, with continuing public-organization/corporate seats
and extensive party-state entanglement.** The two dimensions are independently
implemented by the 1990 Supreme Council and competitive electoral process.

#### Dimension (a): separation/checking — standing Supreme Council operating

- **Legal anchor:** the 27 October 1989 constitutional reform made the Supreme
  Council the republic's highest **standing** organ, expanded its sovereign powers
  and reduced the Presidium's role (S6).
- **Effective date:** **1990**, when the new Supreme Council was elected and began
  operating under the new allocation of authority (S7).
- **Operative evidence:** the 4 March 1990 election and constitution of the new
  council are documented in the official institutional account (S7). The formal
  Constitutional Supervision Committee was never created and supplies no effective
  dimension (S16).

#### Dimension (b): independence of representation — actual multi-candidate competition

- **Legal anchor:** the 1989 election law and revised Articles 84–90 permitted an
  unlimited number of candidates and broadened nomination by labor collectives,
  public organizations, voter meetings and military units (S6, S7).
- **Effective date:** **1990**, when the new rules governed the Supreme Council
  election.
- **Operative evidence:** 1,473 candidates contested the 310 territorial seats;
  Belarusian Popular Front candidates won a minority opposition group (S7 and the
  election record summarized at https://en.wikipedia.org/wiki/1990_Byelorussian_Supreme_Soviet_election).
  The rule, not resulting seat shares, supplies (b); the opposition result merely
  corroborates implementation. Public-organization seats are not treated as an
  unqualified improvement in independence.

Both dimensions were operative in 1990, hence `1990 - 1990 = 0`. The party-law
change later in 1990 reinforces the transformation but is not relabelled as a third
dimension or used to move the principal year.

### PS-BLR-02 — process interval [1990,1991], effective pair 1990–1991, principal year 1991

**Confidence: medium-high. Direction: republican institutional separation and
party-state separation, partly reversed by the Communist Party's later
relegalization.** The 1991 organizational suspension is a new change, not the mere
persistence of the 1990 multiparty reform.

#### Dimension (a): separation/allocation of authority — operative sovereign order

- **Legal anchor:** the 27 July 1990 Declaration vested exclusive authority to act
  for the whole people in the Supreme Council, asserted the supremacy of republican
  constitutional law and separated legislative, executive and judicial power (S8).
  Constitutional status was conferred in August 1991 (S10, S11).
- **Effective date:** the declaration operated in 1990; constitutional status and
  succession were consummated in **1991** (S10, S11).
- **Operative evidence:** the Supreme Council adopted and applied the sovereignty
  instruments, then renamed the republic and amended the Constitution. These were
  national institutional acts, not simply international recognition or USSR/RUS
  events (S10, S11).

#### Dimension (c): party–state relationship — Communist Party organizational suspension

- **Legal/institutional anchor:** on 25 August 1991 the Supreme Council suspended
  Communist Party activity in the republic (S11).
- **Effective date:** **25 August 1991**, the second qualifying dimension.
- **Operative evidence:** the suspension was an actual restriction on the incumbent
  ruling party's organization, not an election outcome or a change in constitutional
  wording alone. The party had already lost its constitutionally exclusive leading
  role in 1990, but this was a new organizational act; later relegalization does not
  erase the effective 1991 change (S11).

The effective pair satisfies `1991 - 1990 = 1`. The episode does not assert that
pluralism or party-state separation became complete or permanent.

### PS-BLR-03 — process interval [1994,1994], effective pair 1994–1994, principal year 1994

**Confidence: high. Direction: a new national executive with formal electoral
control and a term limit.** The new presidential authority and the limit on
continuity are substantively distinct; one is not merely a description of the other.

#### Dimension (a): separation/allocation of authority — presidency operating

- **Legal anchors:** the 15 March Constitution created the presidency and allocated
  appointment, veto, emergency and succession authority; the 29 March presidential
  election statute supplied the selection procedure (S13).
- **Effective date:** **20 July 1994**, when the first President took office (S13
  and the institutional inauguration record at
  https://minpriroda.gov.by/en/news-en/view/the-dictatorship-of-law-is-the-only-dictatorship-possible-in-the-country-belarus-marks-30-years-since-its-5913/).
- **Operative evidence:** the President was inaugurated and then issued appointment
  and administrative decrees, including the 22 July prime-minister appointment and
  creation of the presidential administration. This demonstrates exercise of the new
  authority rather than a routine succession under the old order (the same record).

#### Dimension (d): control of rulers — self-executing two-term limit

- **Legal anchor:** original Article 99 of the 1994 Constitution limited a person to
  no more than two presidential terms (S13).
- **Effective date:** **1994**, when the Constitution and new office became
  operative. The prohibition immediately changed legal capacity for presidential
  continuity and required no later election to establish it.
- **Operative evidence:** the self-executing rule controlled eligibility and tenure;
  the directly elected presidency operated subject to it. Election results are not
  used as a separate dimension.

The effective pair satisfies `1994 - 1994 = 0`. The Constitutional Court's creation
provides additional (a) evidence but is unnecessary to the pair; therefore no 1995
alternative is needed.

### PS-BLR-04 — process interval [1996,1996], effective pair 1996–1996, principal year 1996

**Confidence: medium-high. Direction: concentration of authority and weakened
control over presidential continuity.** The referendum's legality and process were
contested. The formal code uses the officially promulgated text; the structural code
uses actual institutional operation and does not endorse the process (S15).

#### Dimension (a): concentration of authority — decree power and legislative reconstitution

- **Legal anchors:** the revised Constitution authorized presidential decrees with
  the force of law, expanded appointment/dissolution powers, replaced the Supreme
  Council with the bicameral National Assembly and restricted Constitutional Court
  initiative (S15).
- **Effective date:** **27–28 November 1996**, when the revised text entered into
  force and the National Assembly chambers were established (S15 and the official
  chronology at https://www.sb.by/articles/kaleidoscope-of-history-unveiled-27112014.html).
- **Operative evidence:** the chambers were actually established; the first Council
  of the Republic session followed on 13 January 1997 (S10). These acts displaced
  and reconstituted legislative/checking authority rather than merely renaming it.

#### Dimension (d): control of rulers — incumbent term reset/extension

- **Legal anchor:** the revised Constitution's transitional Article 144 assessed the
  incumbent President's powers from the revised Constitution's entry into force,
  replacing the original two-term/five-year calculation with a new start in 1996
  (S15 and the 1996/2004 consolidated text in S21).
- **Effective date:** **27 November 1996**.
- **Operative evidence:** the self-executing reset immediately extended the
  incumbent's legally available continuity beyond the original electoral term. No
  later presidential election is needed to establish this capacity.

The effective pair satisfies `1996 - 1996 = 0`. **Alternative endpoint:** if the
bicameral institution's operation is dated to its first session on 13 January 1997,
the alternative principal year is **1997**, with effective pair 1996–1997; the window
still satisfies `1997 - 1996 = 1`. The annual file uses 1996 because the revised
authority and both chambers were established in November 1996.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1947–1959 | Foreign-relations authority, judicial selection and deputy recall | Formal national changes, but no demonstrated new second dimension under the continuing party-state monopoly and Soviet institutional order |
| 1977–1979 | USSR/BSSR constitutional replacements and Minsk court amendment | The BSSR replacement largely constitutionalized the existing party-state and representative arrangements; a local court amendment and formal text alone do not supply two new effective dimensions |
| 1989–1990 `(a)+(c)` alternative | Standing legislature and 1990 multiparty amendment/registration | Episode is accepted on independently demonstrated `(a)+(b)`. The party amendment is corroboration, not an additional reason to move or duplicate the threshold |
| 1990–1991 before party suspension | Sovereignty, competitive election and new parties | PS-BLR-01 was complete in 1990. PS-BLR-02 rests on the new sovereignty order and a distinct 1991 organizational suspension, not rolling persistence of 1990 pluralization |
| 1992–1993 | Judicial-reform concept and new Procuracy | Programmatic concept supplies no operative dimension; a new procuracy is one checking dimension only and cannot be paired with a vague democratic-transition label |
| 1994–1996 before constitutional revision | Presidency, party law, Constitutional Court, presidential term limit | PS-BLR-03 was complete in 1994. The later 1996 decree/legislative and term changes create PS-BLR-04 as a distinct episode; no midpoint flag is added |
| 1997–2000 | Presidential/Constitutional Court amendments, Central Commission, party re-registration, Electoral Code | The Central Commission remained under presidential appointment control, so formal autonomy does not establish effective (a). Party exclusion supplies at most (b); repeated court/checking changes remain (a), and no independently effective different pair is established |
| 2002–2004 | Emergency statute and removal of presidential term limit | Emergency text supplies a formal anchor, but the record reviewed does not demonstrate an emergency regime actually reallocating authority in operation. The 2004 amendment is a self-executing (d) change only. No structural flag |
| 2005–2008 | Party organization restrictions, judicial code, Procuracy, National Assembly and party/extremism laws | Repeated judicial/checking reforms remain (a); party restrictions are largely formal without sufficiently demonstrated effective exclusion. No operative two-dimension pair. Later elections and seat shares are not used |
| 2008–2010 | Party/extremism restrictions, State Control and electoral liberalization | Electoral commission composition and administration belong to (a); State Control is another audit/checking change. Candidate funds are not permanent party financing, and no distinct effective (b), (c) or (d) is established |
| 2010–2014 | Party/foreign-finance restrictions, candidate funds and constitutional proceedings | Restrictions can affect competition but do not by themselves establish an implemented exclusion episode. Candidate/campaign finance is not durable permanent-party integration. Constitutional proceedings repeats (a), so no different effective pair |
| 2015–2019 | Accounting/budget amendments, routine judicial/procedure changes and 2018 normative-act replacement | Formal activity and continuing operation do not create a new structural episode. No second effective dimension or new non-persistence transformation is demonstrated |

## 7. Annual-file construction and interpretation

The BLR rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows from 1945 through 2019:

- `regime_change = 1` for the 25 ledger years, otherwise 0;
- `structural_change = 1` only in 1990, 1991, 1994 and 1996;
- `regime_event_id` carries the sequential annual RC-BLR ID and is empty in formal
  zero years;
- `structural_episode_id` appears only in each episode's principal threshold year
  and is empty elsewhere.

A formal one records a new general national rule, not democratic completion.
A structural one records the second effective dimension of a specific episode.
Later persistence, elections, court decisions and officeholder succession do not
create additional annual events.

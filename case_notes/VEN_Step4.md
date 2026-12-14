# Venezuela Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** Annual rows are merged into
`data_clean/regime_structural.csv`. `StructuralChange` is the episode-level label
for the panel's `power_structure` variable. No economic outcome, V-Dem, Polity, or
CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **34 country-years**: 1945–1948, 1950–1953, 1957,
  1958, 1961, 1962, 1964, 1973, 1974, 1976, 1983, 1984, 1993, 1994, 1997–2000,
  2002, 2004, 2007, 2009, 2010, 2013, 2015–2017, and 2019.
- `StructuralChange = 1` in **1946, 1948, 1953, 1957, 1959, 1962, 1998, 1999,
  2003, 2009, and 2017 only**, for **PS-VEN-01 through PS-VEN-11**.
- CCP records **75 Venezuela rows**, including **six amendment years, four new
  constitutions, one reinstatement, and one suspension**. All twelve CCP events
  qualify after legal-text review. No CCP amendment/new year is silently omitted.
- The earlier crux statement that the structure was transformed “by 2009 at the
  latest” remains true as an upper bound, but it is not the principal date under
  the revised rule. Operative decree legislation in **2001 (a)** and the PDVSA
  organizational purge in **2003 (c)** satisfy `2003 - 2001 = 2`. The principal
  year of that episode is therefore **2003**, with the 2004 TSJ expansion retained
  as additional dimension-(a) evidence and an alternative 2004 endpoint.
- Elections and alternation corroborate operation only. They do not independently
  supply a dimension or move a threshold date.

The annual output is `data_clean/regime_structural.csv`.

## Source register

S1 and S2 were screened for every year, including all CCP non-events. S2 was read
with `read_stata(..., convert_categoricals=False)`. CCP content rows reproduce the
constitutional order at successive events; they are not a substitute for the text
of each amendment or statute. This matters especially in 1945, 1950, 1952, and
1983. The official/primary instruments below decide legal content. Institutional
records decide operative implementation.

- **S1 — Comparative Constitutions Project, Chronology v6, Venezuela rows:**
  local file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  COW-code 101 has exactly 75 rows for 1945–2019.
- **S2 — Comparative Constitutions Project, Content v3:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, Venezuela event rows;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — Primary constitutional texts, 1945, 1947, and 1953:** CIDEP's reviewed
  reproductions of the Gaceta Oficial texts: [1945](https://cidep.online/files/constituciones/1945.pdf),
  [1947](https://cidep.online/files/constituciones/1947.pdf), and
  [1953](https://cidep.online/files/constituciones/1953.pdf); see also the
  Cervantes Virtual records for [5 May 1945](https://www.cervantesvirtual.com/obra/constitucion-politica-del-estado-de-venezuela-5-de-mayo-de-1945/),
  [5 July 1947](https://www.cervantesvirtual.com/obra/constitucion-politica-del-estado-de-venezuela-5-de-julio-de-1947/), and
  [15 April 1953](https://www.cervantesvirtual.com/obra/constitucion-politica-del-estado-de-venezuela-15-de-abril-de-1953/).
- **S4 — Junta constitutive and succession instruments:** primary-text
  reproductions of the [19 October 1945 Acta](https://www.cervantesvirtual.com/obra-visor/acta-constitutiva-de-la-junta-revolucionaria-de-1945/html/a3753966-78e2-4c34-8f3f-60cfd63c9986_2.html),
  [24 November 1948 Acta](https://www.cervantesvirtual.com/obra-visor/acta-de-constitucion-del-gobierno-provisorio-de-los-estados-unidos-de-venezuela-en-24-de-noviembre-de-1848/html/9f3d8ece-da89-4c16-bb34-e98dc520d5a0_2.html),
  and [27 November 1950 modifying Acta](https://www.cervantesvirtual.com/obra-visor/junta-de-gobierno-de-los-estados-unidos-de-venezuela-acta-por-la-cual-los-representantes-de-las-fuerzas-armadas-nacionales-determinan-la-modificacion-del-acta-de-constitucion-del-gobierno-provisorio-de-fecha-24-de-noviembre-de-1948/html/6fb8f850-1013-453d-ba4c-99d76432212e_2.html).
- **S5 — Electoral and legislative operation, 1945–1959:** Fundación Empresas
  Polar's documentary chronology and institutional histories: [Decree 216 and
  the 1946 universal/direct electoral statute](https://bibliofep.fundacionempresaspolar.org/_custom/static/cronologia_hv/zoom/s20/1946-6.html),
  [Junta Revolucionaria de Gobierno](https://bibliofep.fundacionempresaspolar.org/dhv/entradas/j/junta-revolucionaria-de-gobierno/),
  [Poder Legislativo](https://bibliofep.fundacionempresaspolar.org/dhv/entradas/p/poder-legislativo/),
  and [1948 dissolution of Acción Democrática](https://bibliofep.fundacionempresaspolar.org/_custom/static/cronologia_hv/zoom/s20/1948-24.html).
  These record the decrees, Gaceta numbers, elections, installation dates, and
  actual appointments rather than relying on election outcomes as dimensions.
- **S6 — 1948–1953 decrees, constituent authority, and operative appointments:**
  Pedro Vicente Sosa Llanos, [Procesos políticos en dictadura: la Asamblea
  Constituyente de 1953](http://www.ulpiano.org.ve/revistas/bases/artic/texto/RDUCV/126/UCV_2006_126_138-119.pdf),
  which reproduces the 4 December 1948 dissolution decree, 1951 electoral statute,
  2 December 1952 Acta, 1953 transitional provisions, and Gaceta citations.
- **S7 — Constitutional transition, 1957–1961:** Jesús María Casal,
  [La transición constitucional de 1958–1961](https://revistasenlinea.saber.ucab.edu.ve/rfderecho/article/download/4149/3508/13651),
  reproducing and citing the 23 January 1958 Acta, Decrees 12, 18 and 20, the
  1957 Election Law, the 24 May 1958 Election Law, and the 1959 installation of
  the elected chambers.
- **S8 — 1961 Constitution and the complete 1973/1983 amendment texts:**
  Georgetown Political Database of the Americas, [Constitution of 1961 with
  reforms](https://pdba.georgetown.edu/Constitutions/Venezuela/ven1961.html);
  [original 1961 text](https://data.globalcit.eu/NationalDB/docs/Venezuela_Constitution%201961.pdf).
  The appended amendment texts, not CCP's one changed content variable in 1983,
  determine qualification.
- **S9 — 1962 emergency and party prohibition:** primary-text reproduction of
  [Decree 752, 9 May 1962](https://cedema.org/digital_items/4964), suspending
  PCV/MIR activity and ordering occupation of their premises; primary Gaceta
  reproduction of [Decree 746, 4 May 1962](https://cendoc-paz.cihac-calas.fcs.ucr.ac.cr/es/documents/984/document_pages/83048.pdf),
  suspending guarantees. The two instruments have distinct legal effects.
- **S10 — National party statute:** [Law of Political Parties, Public Meetings
  and Demonstrations](https://pdba.georgetown.edu/Parties/Venezuela/Leyes/LeyPartidos.pdf),
  promulgated 15 December 1964 and published in Gaceta Oficial 27.725 on
  30 April 1965. Articles 2, 9–29 regulate permanent national party formation,
  registration, internal organization, finance, cancellation, and dissolution.
- **S11 — Enabling legislation under the 1961 Constitution:** Rafael Badell
  Madrid and María Amparo Grau, [Separación de poderes y leyes presidenciales en
  Venezuela](https://badellgrau.com/separacion-de-poderes-y-leyes-presidenciales-en-venezuela/),
  including the Supreme Court's legal characterization and the Gaceta record;
  official-issue records for [G.O. 30.412, 31 May 1974](https://www.gacetaoficial.io/gaceta-oficial-30412-31-mayo-1974),
  [G.O. 33.005, 22 June 1984](https://www.gacetaoficial.io/gaceta-oficial-33005-22-junio-1984),
  [G.O. 35.280, 23 August 1993](https://www.gacetaoficial.io/gaceta-oficial-35280-23-agosto-1993),
  and G.O. 35.442, 15 April 1994. The same source accounts for the 1961, 1998,
  and 1999 delegations, collapsed into those annual events.
- **S12 — 1976 Supreme Court framework:** [Ley Orgánica de la Corte Suprema de
  Justicia](https://venezuela.justia.com/estatales/miranda/leyes/ley-organica-de-la-corte-suprema-de-justicia-1976/gdoc/),
  G.O. Extraordinary 1.893, 30 July 1976, including national constitutional
  review, chamber competence, judicial selection, tenure, and accountability.
- **S13 — Electoral administration and durable party finance, 1997–1998:**
  primary [LOSPP, G.O. Extraordinary 5.200, 30 December 1997](https://pdba.georgetown.edu/Parties/Venezuela/Leyes/LeySufragio.pdf)
  and [revised LOSPP, G.O. Extraordinary 5.233, 28 May 1998](https://venezuela.justia.com/federales/leyes-organicas/ley-organica-del-sufragio-y-participacion-politica/gdoc/).
  Articles 49–55 replace the CSE with an autonomous, nonparty CNE; Articles
  201–203 create the finance office and annual ordinary-activity appropriations,
  with direct payment to parties in the first budget quarter.
- **S14 — Operative 1998 electoral/finance framework:** OAS,
  [Observaciones electorales en Venezuela 1998](https://www.oas.org/sap/publications/1998/moe/venezuela/doc/pbl_19_1998_spa.pdf),
  documenting the new CNE, Article 201 finance office, nonparty eligibility and
  autonomy rules, and administration of the November/December 1998 elections;
  Contraloría General de la República, [official CNE fiscal intervention](https://www.cgr.gob.ve/descargar/pdf...informes...especiales...2000...connacelect.pdf/pdf...informes),
  independently recording the finance-office structure, party-organization
  functions, and CNE budget assignments/execution for 1998–2000.
- **S15 — 1999 Constitution:** primary text in [G.O. 36.860, 30 December 1999](https://pdba.georgetown.edu/Constitutions/Venezuela/ven1999.html),
  especially Articles 67, 72, 136, 186–187, 203, 230, 236, 264–265, and 292–296.
  Article 67 ended the pre-existing state financing of permanent party
  organizations; Article 230 changed presidential tenure/reelection; the latter
  is not needed for the accepted 1999 pair.
- **S16 — Operative 1999 constituent displacement:** [ANC record and decree of
  25 August 1999](https://constitutionnet.org/sites/default/files/asamblea_nacional_-_asamblea_contituyente_del_1999-08-25_00_00_00.pdf);
  International Commission of Jurists, [Venezuela: Attacks on Justice 2000](https://www.icj.org/wp-content/uploads/2001/08/venezuela_attacks_justice_2000.pdf);
  Berkeley Law, [Holding the Judiciary Accountable or in Check?](https://www.law.berkeley.edu/research/the-robbins-collection/holding-the-judiciary-accountable-or-in-check-lessons-from-venezuela/),
  recording the ANC's 22 December appointments to the new supreme court.
- **S17 — 2000 electoral/delegation legislation and implementation:**
  [2000 Enabling Law, G.O. 37.076, 13 November 2000](https://venezuela.justia.com/federales/leyes/ley-que-autoriza-al-presidente-de-la-republica-para-dictar-decretos-con-fuerza-de-ley-en-las-materias-que-se-delegan/gdoc/);
  [Estatuto Electoral del Poder Público, G.O. 36.884, 3 February 2000](https://tugacetaoficial.com/leyes/estatuto-electoral-del-poder-publico-gaceta-36884-2000/);
  OAS, [2000 general-election mission](https://www.oas.org/sap/publications/2000/moe/venezuela/pbl_30_2000_spa.pdf).
- **S18 — April 2002 transitional decree:** primary [Acta de Constitución del
  Gobierno de Transición Democrática y Unidad Nacional](https://urru.org/11A/20021412_DecretoCarmona.htm),
  Articles 1 and 3–10, suspending deputies, removing national judicial/electoral/
  citizen-power officeholders, and conferring general transitional decree powers.
- **S19 — 2002 Organic Electoral Power Law:** primary [G.O. 37.573 text](http://www.oas.org/juridico/PDFs/mesicic4_ven_ley_org_pod_elec.pdf),
  regulating national electoral organization, CNE selection/removal, party
  registration, and finance control.
- **S20 — 2004 TSJ restructuring:** primary [Ley Orgánica del Tribunal Supremo
  de Justicia, G.O. 37.942, 20 May 2004](https://www.oas.org/juridico/spanish/mesicic2_ven_anexo_44_sp.pdf).
  Article 2 sets six chambers and 32 justices; Article 8 permits a simple-majority
  appointment after three unsuccessful qualified-majority votes; Article 12
  governs removal; the final provision makes publication the effective date.
- **S21 — TSJ implementation:** IACHR, [Democracy and Human Rights in Venezuela,
  Chapter III](https://cidh.oas.org/countryrep/venezuela2009eng/VE09CHAPIIIENG.htm),
  and [2004 follow-up report](https://cidh.oas.org/annualrep/2004eng/chap.5b.htm),
  documenting the 20-to-32 expansion, appointment rule, and December 2004
  appointments. The annual code rests on the May statute; appointments supply
  operative evidence.
- **S22 — 2007 Enabling Law and actual use:** primary Gaceta reproduction,
  [G.O. 38.617, 1 February 2007](https://tugacetaoficial.com/leyes/ley-habilitante-3a-otorgada-al-presidente-hugo-chavez-gaceta-38617-2007/);
  ILO Committee on Freedom of Association, [Report 348](https://wwwex.ilo.org/dyn/f?p=1000:50002:0::NO:50002:P50002_COMPLAINT_TEXT_ID:2907683),
  recording entry into force and 18 months of presidential legislative authority.
- **S23 — 2009 constitutional amendment:** National Assembly, [Enmienda No. 1,
  G.O. Extraordinary 5.908, 19 February 2009](https://www.asambleanacional.gob.ve/leyes/sancionadas/constitucion-de-la-republica-bolivariana-de-venezuela-enmienda-no-1-de-fecha-15022009-publicada-en-la-gono-5908-de-fecha-19022009);
  [amendment text](https://www.sumate.org/documentos/Marco_Legal_Electoral_Venezuela/ENMIENDA_N_1_DE_LA_CONSTITUCION_DE_LA_REPUBLICA_BOLIVARIANA_DE_VENEZUELA.pdf).
  Article 230 removes the previous one-immediate-reelection limit.
- **S24 — 2009 electoral replacement:** [Ley Orgánica de Procesos Electorales,
  G.O. Extraordinary 5.928, 12 August 2009](https://pdba.georgetown.edu/Electoral/Venezuela/LOPE2009.pdf),
  regulating national selection, candidacy, campaigns, electoral adjudication,
  and organization; it expressly repeals the earlier electoral instruments.
- **S25 — 2010–2015 enabling/party legislation:** [2010 Enabling Law, G.O.
  Extraordinary 6.009, 17 December 2010](https://www.gacetaoficial.org/2010-12-17-gaceta-oficial-venezuela-6009);
  [2010 Party Law, G.O. Extraordinary 6.013, 23 December 2010](https://www.sumate.org/documentos/Marco_Legal_Electoral_Venezuela/Ley_de_Partidos_Politico_2010.pdf);
  [2013 Enabling Law, G.O. Extraordinary 6.112, 19 November 2013](http://www.traviesoevans.com/memos/2013-11-19-6112-ext.pdf);
  [2015 Enabling Law, G.O. Extraordinary 6.178, 15 March 2015](https://upload.wikimedia.org/wikipedia/commons/b/b7/Gaceta_Oficial_de_Venezuela_%28Extraordinaria%29_-_6178.pdf).
  Acceso a la Justicia's [legal chronology](https://accesoalajusticia.org/historia-fraude-como-construyo-toma-poder-absoluto-leyes-habilitantes/)
  cross-checks dates and actual decree-law use.
- **S26 — 2016 national emergency rules:** [G.O. Extraordinary 6.227, Decree
  2.323, 13 May 2016](https://www.gacetaoficial.io/gaceta-oficial-6227-13-mayo-2016),
  declaring a nationwide state of exception/economic emergency and granting the
  extraordinary authority accepted for the formal event.
- **S27 — 2017 Constituent Assembly instruments:** [Decree 2.830, G.O.
  Extraordinary 6.295, 1 May 2017](https://www.gacetaoficial.io/gaceta-oficial-6295-1-mayo-2017);
  [Decree 2.878 electoral bases, G.O. 41.156, 23 May 2017](https://pdba.georgetown.edu/Elecdata/Venezuela/bases.html);
  [ANC Decree for Participation in Electoral Processes, G.O. 41.308,
  27 December 2017](https://www.sumate.org/documentos/41308_DECRETO_DE_LA_ANC.pdf);
  [G.O. 41.224, 29 August 2017](http://www.gacetaoficial.gob.ve/storage/2017/T028700016906-0-41.224_29-08-2017-000.pdf).
- **S28 — Legal content and operative effect of the 2017 ANC:** Council of
  Europe/Venice Commission, [Opinion on Decree 2.878](https://www.coe.int/en/web/venice-commission/-/CDL-PI(2017)004-e),
  identifying the corporatist/sectoral election rules; IACHR,
  [Democratic Institutions, the Rule of Law and Human Rights in Venezuela](https://www.oas.org/en/iachr/reports/pdfs/venezuela2018-en.pdf),
  documenting TSJ Judgments 155/156, the ANC's installation, assumption of
  legislative authority, and displacement of the elected Assembly's authority.
- **S29 — 2019 Transition Statute:** primary text transmitted to the OAS,
  [Estatuto que rige la Transición a la Democracia](https://www.oas.org/es/sla/ddi/docs/a-41_nota_Juan_Guaido_03-7-2019.pdf),
  adopted by the National Assembly on 5 February 2019, with national executive
  succession, institutional appointment, election, and transition rules. Its
  formal event is accepted; general operative implementation is not established.
- **S30 — 2001 decree-law operation and 2002–2003 PDVSA purge:** S11's list of
  the 49 decree-laws and official Gaceta references; IACHR,
  [Venezuela 2003 conclusions, paragraph 568](https://cidh.oas.org/countryrep/venezuela2003eng/conclusions.htm),
  documenting 12,383 PDVSA dismissals without administrative procedure; ILO,
  [Report 334](https://wwwex.ilo.org/dyn/f?p=1000:50002:0::NO:50002:P50002_COMPLAINT_TEXT_ID:2907601),
  reviewing the more-than-18,000-worker allegation and government response;
  PDVSA's own [2004 Form 20-F](https://www.sec.gov/Archives/edgar/data/906424/000114036106016747/form20-f.pdf),
  recording executive appointment of its president/board, state control, and
  litigation arising from approximately 18,000 worker terminations in 2003.

## 1. Revised national-scope rule applied to Venezuela

A formal event requires a new general rule directly governing national political
access or authority. Constitutional replacement/suspension, national voting and
candidacy, party registration/competition, selection/tenure/removal of national
officers, national emergency/decree authority, and checks among national
institutions qualify. Mixed instruments qualify through one such component;
multiple acts collapse into one annual event.

Municipal suffrage, direct election of governors/mayors, territorial allocation,
rights or economic policy, ordinary public administration and judicial procedure,
technical election administration, and failed proposals do not qualify by
themselves. Promulgation or formal publication determines the RegimeChange year.
Later operation is relevant to StructuralChange, not a reason to move the formal
year.

Actual invocations/restorations of pre-existing emergency authority were screened
separately from new enabling or institutional rules. They are excluded where the
record shows only operation of the existing constitutional power. Decree 2.323 in
2016 is accepted because its nationwide operative provisions substantively grant
extraordinary national authority, rather than merely recording an election,
appointment, or routine administration.

## 2. Accepted formal-event ledger

For CCP rows, S1+S2 establish the candidate event and the cited primary legal
source establishes content. For non-CCP additions, S1+S2 confirm the CCP
non-event and the listed official/primary instrument supplies the act.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-VEN-01 | 1945 | Amendment 1080 | Direct national deputy election and removal of the constitutional ideological/party restriction; the October Junta Acta separately replaced national executive authority | S1, S2, S3, S4 |
| RC-VEN-02 | 1946 | Non-event | Decrees 216/217: universal, direct, secret national Constituent Assembly election and general political/party rights | S1, S2, S5 |
| RC-VEN-03 | 1947 | New 1081 | National universal/direct suffrage, bicameral Congress, presidency, emergency controls, constitutional review, tenure and non-immediate-reelection rules; national Electoral Statute collapses here | S1, S2, S3, S5 |
| RC-VEN-04 | 1948 | Reinstated 3113 | Military Junta Acta replaced the 1947 order with the 1936/1945 order and general provisional public-power authority; December decrees dissolved Congress and AD | S1, S2, S4, S5, S6 |
| RC-VEN-05 | 1950 | Amendment 3678 | Modifying Acta supplied a rule for the junta presidency's absolute vacancy, designated a civilian president, and reconstituted the governing junta | S1, S2, S4 |
| RC-VEN-06 | 1951 | Non-event | Decree 11/Electoral Statute governed national Constituent Assembly selection, powers, and government-appointed electoral administration; Decree 120 regulated national party formation | S1, S2, S6 |
| RC-VEN-07 | 1952 | Amendment 3679 | The 2 December Acta transferred all powers of the governing junta to one provisional president, changing national executive organization and concentration | S1, S2, S6 |
| RC-VEN-08 | 1953 | New 1082 | Replacement national constitution; transitional rules appointed the president, Congress, high courts and audit/prosecutorial authorities and conferred emergency/public-order authority | S1, S2, S3, S5, S6 |
| RC-VEN-09 | 1957 | Non-event | The 13 November Election Law replaced the required national electoral contest with a presidential ratification plebiscite and executive single-list selection for deputies | S1, S2, S7 |
| RC-VEN-10 | 1958 | Suspension 3954 | The 23 January Acta concentrated provisional public powers and reorganized national branches; Decrees 12/18/20 dissolved/reconstituted institutions and voided the 1957 plebiscite; the May Election Law restored direct national selection, including the Senate | S1, S2, S7 |
| RC-VEN-11 | 1961 | New 1083 | Replacement national constitution: national suffrage, parties, Congress, presidency, emergency and decree powers, judicial review and removal; the June enabling law collapses here | S1, S2, S8, S11 |
| RC-VEN-12 | 1962 | Non-event | Decree 752 suspended and prohibited PCV/MIR activity and ordered occupation of party premises, directly changing national party competition | S1, S2, S9 |
| RC-VEN-13 | 1964 | Non-event | National permanent-party formation, registration, internal organization, finance prohibition/accounting, cancellation and judicial dissolution rules | S1, S2, S10 |
| RC-VEN-14 | 1973 | Amendment 1834 | Enmienda 1 disqualified persons with specified public-office criminal convictions from the presidency, Congress and Supreme Court and created national Supreme Court appellate review | S1, S2, S8 |
| RC-VEN-15 | 1974 | Non-event | G.O. 30.412 authorized the president for one year to issue extraordinary economic/financial measures with legislative force | S1, S2, S11 |
| RC-VEN-16 | 1976 | Non-event | Organic Supreme Court Law reorganized national constitutional review, court competence, selection, tenure and accountability | S1, S2, S12 |
| RC-VEN-17 | 1983 | Amendment 1835 | Enmienda 2 created a Legislative Commission able to debate/approve delegated bills, changed chamber sessions, legislative procedure and quorum, and shortened national executive/legislative tenure | S1, S2, S8 |
| RC-VEN-18 | 1984 | Non-event | G.O. 33.005 granted one year of delegated presidential legislative authority, including authority to reform organic legislation | S1, S2, S11 |
| RC-VEN-19 | 1993 | Non-event | G.O. 35.280 granted four months of presidential decree-law authority in national economic/fiscal matters | S1, S2, S11 |
| RC-VEN-20 | 1994 | Non-event | G.O. 35.442 granted extraordinary presidential legislative authority; the separate enabling/emergency instruments collapse into one annual event | S1, S2, S11 |
| RC-VEN-21 | 1997 | Non-event | LOSPP replaced CSE with autonomous nonparty CNE, recast national election/candidacy/adjudication and created ordinary and campaign party-finance rules | S1, S2, S13 |
| RC-VEN-22 | 1998 | Non-event | LOSPP revision changed national electoral organization and party/candidacy rules; the separate 45-day enabling law collapses here | S1, S2, S10, S11, S13, S14 |
| RC-VEN-23 | 1999 | New 1085 | Constituent/decrees and new Constitution replaced national legislative/executive/judicial/electoral/citizen-power rules, party finance, presidential tenure/reelection and recall; the April enabling law collapses here | S1, S2, S11, S15, S16 |
| RC-VEN-24 | 2000 | Non-event | Estatuto Electoral supplied national selection rules; G.O. 37.076 authorized presidential decree-laws for one year across national public authority | S1, S2, S17 |
| RC-VEN-25 | 2002 | Non-event | April Acta suspended the National Assembly and removed/reorganized national public powers; the November Organic Electoral Power Law separately regulated CNE, parties and electoral adjudication | S1, S2, S18, S19 |
| RC-VEN-26 | 2004 | Non-event | Organic TSJ Law expanded/reconstituted the supreme court, altered appointment/removal rules and national constitutional jurisdiction | S1, S2, S20, S21 |
| RC-VEN-27 | 2007 | Non-event | G.O. 38.617 delegated national legislative authority to the president for 18 months | S1, S2, S22 |
| RC-VEN-28 | 2009 | Amendment 3900 | Enmienda 1 removed national executive/legislative reelection limits; LOPE replaced national electoral/candidacy/campaign/adjudication rules | S1, S2, S23, S24 |
| RC-VEN-29 | 2010 | Non-event | G.O. 6.009 delegated national legislative authority for 18 months; G.O. 6.013 replaced national party registration/competition rules | S1, S2, S25 |
| RC-VEN-30 | 2013 | Non-event | G.O. 6.112 delegated national decree-law authority to the president for twelve months | S1, S2, S25 |
| RC-VEN-31 | 2015 | Non-event | G.O. 6.178 delegated national decree-law authority to the president | S1, S2, S25 |
| RC-VEN-32 | 2016 | Non-event | Decree 2.323 established nationwide state-of-exception/economic-emergency authority, including extraordinary executive measures | S1, S2, S26 |
| RC-VEN-33 | 2017 | Non-event | TSJ Judgments 155/156 and Decrees 2.830/2.878 altered national legislative/constituent authority and selection; ANC decrees assumed legislative powers and changed national party-electoral participation | S1, S2, S27, S28 |
| RC-VEN-34 | 2019 | Non-event | National Assembly Transition Statute created national executive-succession, institutional appointment, election and transition rules | S1, S2, S29 |

All other years have `regime_change = 0`. The short duration or later reversal of
an act does not erase its formal event; effective transformation is assessed
separately below.

## 3. Complete CCP-event disposition

| CCP year and event | Disposition and legal reason |
|---|---|
| 1945 amendment, evntid 1080 | **Accepted — RC-VEN-01:** direct national legislative election and party-political access; CCP content's lack of a changed variable is not evidence of no legal change |
| 1947 new, evntid 1081 | **Accepted — RC-VEN-03:** replacement national political order |
| 1948 reinstated, evntid 3113 | **Accepted — RC-VEN-04:** displacement of the 1947 Constitution and reinstatement of the 1936/1945 order under military provisional authority |
| 1950 amendment, evntid 3678 | **Accepted — RC-VEN-05:** national executive vacancy/succession and governing-junta composition |
| 1952 amendment, evntid 3679 | **Accepted — RC-VEN-07:** transfer of all junta powers to a single provisional president |
| 1953 new, evntid 1082 | **Accepted — RC-VEN-08:** replacement constitution and operative transitional national-authority rules |
| 1958 suspension, evntid 3954 | **Accepted — RC-VEN-10:** provisional public-power Acta and institutional reorganization |
| 1961 new, evntid 1083 | **Accepted — RC-VEN-11:** replacement national political order |
| 1973 amendment, evntid 1834 | **Accepted — RC-VEN-14:** national officer eligibility and Supreme Court appellate review; the operative text concerns criminal convictions in public office, not merely nationality |
| 1983 amendment, evntid 1835 | **Accepted — RC-VEN-17:** Legislative Commission, chamber procedure/quorum and national tenure. CCP content records only economic-planning change, but the appended legal text independently establishes qualification |
| 1999 new, evntid 1085 | **Accepted — RC-VEN-23:** replacement national political order |
| 2009 amendment, evntid 3900 | **Accepted — RC-VEN-28:** national executive/legislative term-limit removal |

This accounts for all **six CCP amendment years**, all **four new constitutions**,
the **1948 reinstatement**, and the **1958 suspension**. There are no excluded CCP
amendment/new years. CCP non-events with separate national statutes/acts are
accepted in the ledger; other CCP non-events remain zero unless listed there.

## 4. Non-CCP national formal acts and screened exclusions

The non-CCP additions in the accepted ledger are 1946, 1951, 1957, 1962, 1964,
1974, 1976, 1984, 1993, 1994, 1997, 1998, 2000, 2002, 2004, 2007, 2010, 2013,
2015, 2016, 2017, and 2019. Non-CCP acts also collapse into accepted CCP years
1945, 1947, 1948, 1958, 1961, 1999, and 2009. Thus the formal series is not a CCP-
event count.

| Act/window | Determination |
|---|---|
| 1945 municipal female suffrage | Subnational-only component; RC-VEN-01 instead rests on direct national deputy selection and national party access |
| 1959–1960 and other routine guarantee suspensions/restorations under existing rules | Operative emergency history screened; no additional formal year where only pre-existing authority was exercised and no separate national access/institutional rule was identified |
| 1979 direct municipal elections; 1989 direct election of governors/mayors and decentralization | Subnational authority only; excluded unless a separate national rule is present |
| 1989 Caracazo and 1992 coup-period emergency declarations; failed rebel constitutional decrees | Actual emergency operation screened; failed rebel proposals never supplied an operative general order. No separate accepted formal year on the record reviewed |
| 1993 suspension/removal of President Pérez and succession | Institutional control operating under existing constitutional rules; not a new general rule. RC-VEN-19 instead rests on the enabling statute |
| 1994–1995 suspension and restoration of guarantees | Screened separately; 1994 qualifies through the enabling law. The 1995 restoration did not add a new general national political rule |
| Ordinary election dates, district boundaries, voting machinery, deadlines and administrative regulations | Technical/ordinary electoral administration unless a substantive selection, party-access or institutional-authority rule was identified |
| Individual judicial/CNE appointments and ordinary court judgments | Implementation/operation, not automatically new general law. The 2017 judgments are included because their operative provisions directly reallocate national legislative and executive authority |
| 2001 issuance of the 49 decree-laws | Operative evidence for the 2000 enabling law and PS-VEN-09; the mainly economic/substantive decrees do not create another annual formal event by themselves |
| 2002 April restoration after the Carmona interregnum | Operative reversal relevant to structural screening; it does not produce a second annual ID in 2002 |
| 2007 proposed constitutional reform | Rejected at referendum and never entered into force; no RegimeChange event. The 2007 Enabling Law is separately accepted |
| 2008 and 2014 decree-laws issued under prior enabling laws | Implementation of already coded delegations unless a distinct qualifying national rule was identified; no additional annual event inferred from decree counts |
| 2018 operation of the ANC's December 2017 party-participation rules | Operative corroboration of RC-VEN-33 and PS-VEN-11, not a new general act or new structural episode |
| Elections and alternation, including 1968–1969, 1993–1994, 1998–1999, and 2015–2016 | Corroborate operation of existing rules only; no independent formal event or structural dimension |

## 5. Accepted StructuralChange episodes

Each accepted episode has two **different** dimensions, each with a legal or
institutional anchor and operative evidence. Effective years, not promulgation
years alone, determine the `end-start <= 2` test. A repeated change within one
checking dimension is not counted as two dimensions.

### PS-VEN-01 — process interval [1945,1946], principal panel year 1946

**Confidence: medium-high.** Effective pair: **1945 (a), 1946 (b)**;
`1946 - 1945 = 1`.

- **(a) Concentration under the Revolutionary Junta — legal anchor:** the
  19 October 1945 Acta immediately installed a seven-member Junta as national
  executive pending elections and constitutional reform (S4). The elected
  Congress had been displaced in the October rupture (S5).
- **Effective date and operative evidence:** **1945**. The Junta actually assumed
  executive authority and governed through provisional decrees while the prior
  national representative/checking order was not operating (S4, S5).
- **(b) Direct competitive national representation — legal anchor:** Decree 216,
  G.O. 21.970 of 28 March 1946, established universal, direct, secret election of
  Constituent Assembly representatives, replacing the prior second-degree national
  legislative relationship (S5).
- **Effective date and operative evidence:** **27 October/17 December 1946**.
  Competing parties contested the direct election and the Assembly installed on
  17 December. The dimension is the new direct representative relationship, not
  AD's resulting seat share (S5).

The 1947 Constitution and February 1948 elected government consolidate this
process; they do not move the second dimension retroactively.

### PS-VEN-02 — interval [1948,1948], principal panel year 1948

**Confidence: high.** Effective pair: **1948 (a), 1948 (b)**; difference zero.

- **(a) Military concentration and elimination of legislative checking — legal
  anchors:** the 24 November Junta Acta and the 4 December decree dissolving the
  National Congress and Permanent Commission (S4, S6).
- **Operative evidence:** the military Junta immediately assumed national
  authority; Congress ceased operating and its property/records were placed under
  executive custody. This was actual displacement, not merely promulgation (S5, S6).
- **(b) Opposition exclusion from independent national representation — legal
  anchor:** the 7 December decree dissolved Acción Democrática, closed its
  premises, and suppressed its organs/media; PCV was also persecuted/illegalized
  (S5, S6).
- **Operative evidence:** the party organizations were actually closed and their
  capacity to compete for national representation ended. This organizational ban,
  not a calculation of lost seats, supplies (b).

Both dimensions were effective in 1948 through distinct congressional and party
acts.

### PS-VEN-03 — process interval [1952,1953], principal panel year 1953

**Confidence: high.** Effective pair: **1952 (a), 1953 (b)**;
`1953 - 1952 = 1`.

- **(a) Personal concentration — legal anchor:** the 2 December 1952 Acta
  transferred all governing-junta powers to one provisional president (S6).
- **Operative evidence:** Pérez Jiménez immediately exercised those powers; the
  prior junta ceased its governing role. The 1953 Third Transitional Provision
  additionally authorized presidential public-order measures while ordinary
  guarantees legislation remained unissued (S3, S6).
- **(b) Controlled/appointed national representation — legal anchors:** the 1953
  Constitution's transitional rules allowed the Constituent Assembly to designate
  the president, senators, deputies and high-court/audit/prosecutorial officers
  for the constitutional period (S3).
- **Effective date and operative evidence:** **April 1953**. Five days after
  promulgation, the Assembly actually appointed those national institutions. This
  replaced independent electoral selection with controlled appointment; it is not
  a seat-share observation (S5, S6).

The democratic language of the permanent articles does not negate the operative
transitional concentration and appointment rules.

### PS-VEN-04 — interval [1957,1957], principal panel year 1957

**Confidence: high.** Effective pair: **1957 (b), 1957 (d)**; difference zero.

- **(b) Opposition/direct-representation exclusion — legal anchor:** the
  13 November 1957 Election Law replaced the required congressional/presidential
  contest with a plebiscitary system and an executive single list for deputies
  (S7).
- **Effective date and operative evidence:** **15 December 1957**. The plebiscite
  and single-list mechanism actually operated, displacing competitive selection
  of national representatives. This is an exclusion rule and changed
  representative relationship, not arithmetic representation (S7).
- **(d) Removal of electoral control over presidential continuity — legal anchor
  and operative evidence:** the same legal package substituted ratification of
  Pérez Jiménez for the presidential election required before the constitutional
  term expired, and the December plebiscite implemented that continuity (S7).
  This is a new rule of ruler continuity, not an ordinary incumbent victory.

The 1958 Decree 20 declared the plebiscite nonexistent, documenting the specific
formal arrangement later dismantled.

### PS-VEN-05 — process interval [1958,1959], principal panel year 1959

**Confidence: high.** Effective pair: **1958 (b), 1959 (a)**;
`1959 - 1958 = 1`.

- **(b) Restoration of direct national representation — legal anchor:** the
  23/24 May 1958 Election Law made the Senate directly elected as well as the
  Chamber/president and supplied national electoral administration (S7).
- **Effective date and operative evidence:** **7 December 1958**. Voters directly
  elected the national executive and both chambers under the new rules (S5, S7).
- **(a) Operative legislative/executive separation and checking — legal anchors:**
  the January 1958 provisional reorganization followed by the 1958 electoral
  settlement; the elected chambers and president replaced the Junta's combined
  provisional authority (S7).
- **Effective date and operative evidence:** **19 January/13 February 1959**.
  The elected chambers installed on 19 January and Betancourt assumed the elected
  presidency on 13 February. National legislative and executive authority actually
  passed to the separately selected institutions (S5, S7).

The 1961 Constitution constitutionalized and developed the already operating
order. It does not restart or move this effective pair.

### PS-VEN-06 — interval [1962,1962], principal panel year 1962

**Confidence: medium-high.** Effective pair: **1962 (a), 1962 (b)**; difference
zero. Two distinct executive instruments prevent relabelling one act twice.

- **(a) Emergency executive concentration — legal anchor:** Decree 746 of
  4 May 1962 suspended constitutional guarantees and authorized extraordinary
  executive measures (S9).
- **Effective date and operative evidence:** **May 1962**. The government operated
  under that emergency authority; Decree 752 expressly invoked the suspension and
  the executive used it to act directly against political organizations (S9).
- **(b) Opposition exclusion — legal anchor:** Decree 752 of 9 May suspended and
  prohibited PCV and MIR activity and ordered occupation of their premises and
  archives (S9).
- **Effective date and operative evidence:** **9 May 1962**. The organizations
  were actually prohibited and their premises closed/occupied. The finding rests
  on this organizational exclusion from political competition, not on the later
  electoral result (S9).

### PS-VEN-07 — process interval [1997,1998], principal panel year 1998

**Confidence: medium.** Effective pair: **1998 (a), 1998 (c)**; difference zero.
Direction is mixed: less partisan executive/electoral administration together
with durable multiparty integration into public finance.

- **(a) Operative nonparty electoral governance — legal anchors:** LOSPP Articles
  49–55 replaced the CSE with a permanent CNE exercising functional autonomy;
  members could not be party-linked and were selected through a national public
  nomination/qualified-vote process (S13).
- **Effective date and operative evidence:** **1998**. The reconstituted CNE and
  its finance office actually organized and adjudicated the 1998 national
  electoral process. OAS documentation establishes operation; the election itself
  is corroboration, not the dimension (S13, S14).
- **(c) Durable party–state integration — legal anchors:** LOSPP Articles 201–203
  created the national finance office and required an **annual ordinary-activity**
  appropriation for national parties, separate from election-propaganda support;
  the Treasury/CNE paid beneficiaries directly during the first budget quarter
  (S13).
- **Effective date and operative evidence:** **1998**, when the new CNE finance
  office and annual/election budget framework operated in the observed electoral
  cycle (S13, S14).
- **Durable-integration finding:** beneficiaries were permanent national party
  organizations and ordinary party activity, not only candidates or campaign-cost
  reimbursement. Direction is mixed: rule-based support for plural party
  organization and durable integration into the state budget.

The later abolition of this arrangement is a new party–state change in PS-VEN-08;
it does not erase the operative 1998 relationship.

### PS-VEN-08 — interval [1999,1999], principal panel year 1999

**Confidence: medium-high.** Effective pair: **1999 (a), 1999 (c)**; difference
zero.

- **(a) Constituent concentration and displacement of checks — legal anchors:**
  ANC decrees claiming plenipotentiary authority, reorganizing the judiciary and
  restricting/displacing Congress; the December transitional public-power regime
  and supreme-court appointments implemented the new order (S15, S16).
- **Effective date and operative evidence:** **August–December 1999**. The ANC
  actually exercised the asserted authority, Congress's ordinary authority was
  displaced, judicial reorganization proceeded, and the new supreme court was
  appointed on 22 December (S16).
- **(c) Termination of durable ordinary party finance — legal anchor:** 1999
  Constitution Article 67 prohibited financing political associations with state
  funds, replacing the LOSPP Article 203 permanent-organization appropriation
  (S13, S15).
- **Effective date and operative evidence:** **30 December 1999**, when the
  constitutional prohibition became binding and displaced the prior general
  finance rule. Subsequent institutional reviews describe the operating
  prohibition; candidate/election-cost issues are not relabelled as permanent
  party finance (S14, S15).

Article 230's tenure/reelection change and Article 72's recall mechanism are
additional formal content, not needed to complete this episode. The 2000 election
corroborates operation only.

### PS-VEN-09 — process interval [2000,2004], effective pair 2001–2003, principal panel year 2003

**Confidence: medium-high.** Effective pair: **2001 (a), 2003 (c)**;
`2003 - 2001 = 2`. The full process interval retains the 2000 enabling act and
2004 judicial restructuring without using either to postpone the earliest
qualifying effective pair.

- **(a) Operative executive legislation — legal anchor:** G.O. 37.076 of
  13 November 2000 authorized the president for one year to issue decree-laws
  across national public authority (S17).
- **Effective date and operative evidence:** **2001**, when the president actually
  issued the 49 decree-laws under that delegation. Formal delegation alone is not
  the operative endpoint; publication and exercise of legislative capacity are
  the evidence (S11, S30).
- **(c) Ruling-party/state-apparatus integration — institutional anchors:** the
  PDVSA leadership's collective dismissal decisions during/after the 2002–2003
  stoppage and presidential appointment/control of PDVSA's president and board
  (S30).
- **Effective date and operative evidence:** **2003**. IACHR documented 12,383
  dismissals without administrative procedure; ILO reviewed the more-than-18,000
  allegation and government response; PDVSA's own filing records approximately
  18,000 resulting claims and the executive appointment/control framework. This
  was an implemented organizational purge and reconstitution of a central state
  enterprise, not an inference from electoral support (S30).
- **Direction:** toward executive/ruling-project control of the state apparatus.
  The finding does not depend on an economic outcome or on treating every
  dismissed worker as a party member.
- **2004 same-dimension strengthening:** the May TSJ law expanded the court from
  20 to 32 and allowed simple-majority appointment after repeated deadlock;
  December appointments implemented it (S20, S21). This is additional **(a)**,
  not a second new dimension.

**Reconciliation with `case_notes/VEN_2002.md`:** transformation by 2009 is
confirmed, but the exact effective rule dates the first qualifying Chávez-era pair
to **2003**. Pairing 2000 promulgation with 2003 would fail (`3 > 2`) if no 2001
operation were shown; the actual 2001 decree-laws resolve that issue. A reviewer
requiring the judicial reorganization rather than operative enabling authority
would obtain an alternative **2004** endpoint (`2004 - 2003 = 1`), not 2009.

### PS-VEN-10 — process interval [2007,2009], principal panel year 2009

**Confidence: high.** Effective pair: **2007 (a), 2009 (d)**;
`2009 - 2007 = 2`.

- **(a) Renewed operative decree government — legal anchor:** G.O. 38.617 of
  1 February 2007 delegated legislative authority for 18 months (S22).
- **Effective date and operative evidence:** **2007**. The law entered into force
  and the president used the delegated lawmaking authority; subsequent 2008
  decree-laws corroborate the same capacity but do not supply another dimension
  (S22, S25).
- **(d) Removal of presidential term control — legal anchor:** Enmienda 1 revised
  Article 230 by deleting the one-immediate-reelection restriction, published in
  G.O. Extraordinary 5.908 on 19 February 2009 (S23).
- **Effective date and operative evidence:** **19 February 2009**. The amendment
  was self-executing and immediately removed the legal term constraint. No later
  reelection outcome is needed (S23).

The rejected 2007 constitutional-reform proposal is not evidence. The 2010
Enabling Law repeats dimension (a) after this pair is complete and does not move
the principal year to 2010.

### PS-VEN-11 — interval [2017,2017], principal panel year 2017

**Confidence: medium.** Effective pair: **2017 (b), 2017 (a)**; difference zero.
The finding rests on two different acts/effects: corporatist constituent selection
and subsequent assumption of national legislative authority.

- **(b) Displacement of general direct/national representation by sectoral and
  unequal corporate selection — legal anchors:** Decrees 2.830/2.878 and the
  electoral bases established municipal-territorial plus sectoral/corporatist
  constituent selection, with different electorates and sectoral registries
  (S27, S28).
- **Effective date and operative evidence:** **30 July/4 August 2017**. The rules
  were actually used to select and install the body that then exercised national
  constituent/legislative authority. The qualifying feature is the changed
  representative relationship and sectoral dependence, not the number or party
  share of seats (S27, S28).
- **(a) Displacement of the elected legislature and concentration of public
  powers — legal anchors:** TSJ Judgments 155/156, the ANC's installation and
  August decrees assuming national legislative competence (S27, S28).
- **Effective date and operative evidence:** **March–August 2017**. The TSJ
  removed/limited parliamentary authority and immunity; the ANC then operated as
  a plenipotentiary body and assumed legislative functions while the elected
  Assembly's constitutional authority was obstructed. This was actual exercise
  of authority, not only the May convocation (S28).

The December 2017 party-participation decree and its 2018 application further
corroborate representation exclusion, but are not needed as a second dimension
and do not create another episode. Confidence reflects the judgment that the ANC's
actual legislative role makes its corporatist selection a national-representation
change; no flag would be warranted from sectoral seat arithmetic alone.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1947–February 1948 | 1947 Constitution, elected Congress/president | Consolidation/completion of institutions within PS-VEN-01; no new second dimension after the 1946 direct representative change |
| 1950–1952 | Civilian succession and transfer to one provisional president | 1950 changes succession/organization but remains (a); 1952 is the accepted (a) start of PS-VEN-03. No distinct new representation/party/control dimension in 1950–1951 |
| 1953–1956 | Appointed Congress/courts and continuing emergency rule | Persistence of PS-VEN-03; repeated appointments/checking concentration do not create annual episodes |
| 1957 alternative `(a)+(b)` | Single-list plebiscite and executive concentration | Accepted instead on independently identifiable `(b)+(d)` in PS-VEN-04; the same selection rule is not relabelled twice |
| 1958 before elected institutions operate | Junta Acta, dissolution of the appointed Congress and new electoral law | Transitional concentration/dissolution alone does not complete a democratic checking pair. PS-VEN-05 uses direct 1958 representation and operative separated institutions in 1959 |
| 1961 | New Constitution, direct elections, enabling law | Largely constitutionalizes/develops the order operating since 1958–1959. Enabling and institutional organization remain (a); no new distinct effective dimension |
| 1959–1961 emergency decrees | Suspension/restoration of guarantees and enabling authority | Emergency concentration at most (a); no distinct new party/representation/ruler-control dimension established |
| 1964–1969 | Permanent-party regulation/public-subsidy prohibition and later party relegalization | 1964 can support (c), but the 1962 pair was already complete and its persistence cannot be reused. Relegalization around 1969 is outside a qualifying effective window with 1964 |
| 1973–1976 | Public-office conviction disqualification, 1974 enabling and 1976 court law | Candidacy disqualification is access, not automatically (b); enabling and judicial reform repeatedly concern (a). No second dimension |
| 1983–1984 | Legislative Commission and enabling law | Both allocate legislative/checking authority under (a); municipal electoral authorization is subnational and does not supply (b) |
| 1989–1992 | Direct subnational elections, Caracazo/coup-period emergencies | Subnational reforms excluded; emergency/concentration evidence remains (a), with no distinct new national dimension |
| 1993–1996 | Presidential impeachment/succession, 1993/1994 enabling and guarantee suspensions | Presidential removal operated existing checks and is not a new (d) capacity; enabling/emergency rules remain (a). No second effective dimension |
| 1997–1998 seat/quota alternative | Additional PR seats and gender-candidacy quota | Seat arithmetic and candidacy access do not independently establish (b). PS-VEN-07 rests on operative electoral governance `(a)` and permanent-organization finance `(c)` |
| 1999–2000 extension | New Constitution, 2000 election and enabling law | PS-VEN-08 is complete in 1999. The 2000 election corroborates operation; the enabling act begins the later (a) process but is not an immediate second dimension |
| April 2002 | Carmona decree and rapid restoration | Actual temporary concentration/displacement under (a), but no separately implemented new representative/party-finance/ruler-control dimension. Suspension of the legislature is not relabelled as both (a) and (b) |
| 2002–2004 | PDVSA purge, Organic Electoral Power Law, TSJ expansion | **Accepted as PS-VEN-09**, principal 2003. Electoral/court changes remain (a); they do not justify an additional 2004 flag after the `(a)+(c)` threshold |
| 2004–2006 | Operative TSJ, electoral administration and 2005 legislative election | Persistence/strengthening of (a); election results and boycotts do not independently supply (b) or (d) |
| 2007–2009 before amendment | Enabling law and rejected constitutional reform | Only (a) became operative in 2007; the rejected reform supplies nothing. PS-VEN-10 is completed by self-executing 2009 (d) |
| 2009–2010 | Amendment, LOPE and 2010 Enabling Law | PS-VEN-10 already uses 2007 (a)+2009 (d). LOPE/2010 delegation do not generate a new second dimension or another 2010 flag |
| 2010–2015 | Party-law/electoral changes and 2010/2013/2015 enabling laws | Repeated party regulation or decree authority without a newly demonstrated distinct effective `(b)`, `(c)` or `(d)` pair; seat allocations and ordinary party administration are insufficient |
| 2015–2016 | Opposition Assembly, TSJ appointments/decisions and emergency decrees | The election/alternation is corroboration only. Judicial and emergency displacement repeatedly concern (a); no new separate effective dimension |
| 2017 corporate-seat-only alternative | Number of territorial/sectoral ANC seats | Rejected as a basis by itself. PS-VEN-11 depends on actual corporatist representative selection **plus** separate assumption of national legislative power |
| 2018–2019 | Party exclusions/election and Transition Statute | 2018 implements/corroborates the 2017 representation order. The 2019 statute is a formal event but lacked general operative implementation sufficient for a new two-dimension episode |
| Elections/alternation throughout | Electoral victories, legislative majorities and government replacement | Operate or corroborate existing institutions; never an independent dimension and never a reason to move the effective date |

All remaining windows have at most one newly supported dimension, lack operative
implementation, repeat persistence, or fail `effective_end_year - effective_start_year <= 2`.

## 7. Annual construction and interpretation

`data_clean/regime_structural.csv` contains exactly 75 rows, 1945–2019 inclusive:

- `regime_change`: 1 for RC-VEN-01 through RC-VEN-34, otherwise 0;
- `structural_change`: 1 only in the eleven principal years listed above;
- `regime_event_id`: the sequential annual RC-VEN ID, empty in zero years;
- `structural_episode_id`: PS-VEN-01 through PS-VEN-11 only in each episode's
  principal threshold year, empty elsewhere.

The positive structural years are **1946, 1948, 1953, 1957, 1959, 1962, 1998,
1999, 2003, 2009, and 2017**. Formal amendment frequency, effective structural
transformation, and electoral persistence remain separate measurements. The
episodes identify direction-mixed changes in authority and organization; they are
not democracy scores.

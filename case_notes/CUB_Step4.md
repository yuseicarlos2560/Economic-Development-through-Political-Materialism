# Cuba Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** Annual rows are merged into
`data_clean/regime_structural.csv`. `StructuralChange` is the episode-level label for
the panel's `power_structure` variable. No economic outcome, V-Dem, Polity, or CHISOLS
evidence was used.

CUB is one continuous country. The pre-period legal baseline is the **1940
Constitution**, promulgated on 5 July 1940 and operative from 10 October 1940. The
panel subsequently records the 1952 provisional constitutional statutes, the 1953
transition legislation, the revolutionary order and Fundamental Law of 1959, the
1976 socialist Constitution, and the 2019 Constitution. A coup, constitutional
replacement, or party reorganization changes the legal order of the same panel
country; none creates a new ISO unit. The 1940 baseline is not redated into 1945.

## Result

- `RegimeChange = 1` in **19 country-years**: **1946, 1949, 1952, 1953, 1959,
  1960, 1961, 1973, 1976, 1977, 1982, 1990, 1991, 1992, 1997, 1999, 2002,
  2009, and 2019**.
- `StructuralChange = 1` in **1952, 1959, 1961, 1976, 1993, and 2019 only**, for
  **PS-CUB-01 through PS-CUB-06**.
- CCP has exactly **75 CUB chronology rows** for 1945–2019 and **11 in-window
  events**: six amendments, four new constitutions/orders, and one reinstatement.
  Nine event years are accepted and two are excluded after legal review. The 1940
  new-constitution row was also inspected as the baseline.
- CCP's 1953 `reinstated` label is retained as a candidate, not read as immediate
  operative restoration. Decree-Law 1133 and the 1953 electoral code created the
  binding election/restoration rules; the 1940 Constitution actually resumed when
  the elected president took office in 1955.
- Elections and leadership succession are corroboration only. Seat totals and
  seat shares are never used as an independent structural dimension. No durable
  public financing of permanent party organizations was established, so no
  party-finance dimension is inferred.

## Source register

S1 and S2 were screened for every year, including CCP non-events. S2 was read with
`pandas.read_stata(..., convert_categoricals=False)`. The 1960 and 1962 CCP content
rows are imputed and their political fields reproduce the 1959 row; they therefore
supply chronology only. Legal instruments decide content, and institutional records
decide operation.

- **S1 — Comparative Constitutions Project, Chronology v6, Cuba rows:** local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — Comparative Constitutions Project, Content v3:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with categoricals disabled;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — 1940 Constitution and 1946 electoral amendment:** Georgetown/Political
  Database of the Americas, [1940 Constitution](https://pdba.georgetown.edu/Constitutions/Cuba/cuba1940.html);
  UNAM primary-text reproduction of [Law 14 of 18 December 1946](https://archivos.juridicas.unam.mx/www/bjv/libros/5/2141/20.pdf),
  published 20 December, deleting “absolute” from Article 98 and specifying
  election by the candidate with the largest vote.
- **S4 — 1949 constitutional adjudication:** primary-text reproduction of the
  [Organic Law of the Tribunal de Garantías Constitucionales y Sociales](https://movimientoc40.com/ley-organica-del-tribunal-de-garantias-constitucionales-y-sociales-1949/),
  Law 7 of 31 May 1949; FIU's [Gaceta edition bibliographic record](https://ecollections.law.fiu.edu/diaz-cruz-pamphlets/147/)
  records publication and entry into force on 7 June 1949.
- **S5 — 1952 Constitutional Law:** UNAM [primary-text reproduction](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/37.pdf)
  and searchable [full transcription](https://movimientoc40.com/ley-constitucional-para-la-republica-de-cuba-del-4-de-abril-de-1952/).
  Its recitals transfer executive and legislative authority to the revolutionary
  government/Council of Ministers and suspend Congress; Articles 254–256 reset
  the general-election and constitutional-transition rules.
- **S6 — International Commission of Jurists, contemporary legal and institutional
  review:** [*El Imperio de la Ley en Cuba*](https://www.icj.org/wp-content/uploads/1962/12/Cuba-rule-of-law-report-1962-spa.pdf),
  especially the constitutional-law section and chronology. It identifies Decree-Law
  1133 of 30 October 1953, G.O. Extraordinary 90 of 6 November, the scheduled
  restoration of the 1940 Constitution, actual Council of Ministers legislation,
  the July 1959 presidential replacement, and the December 1960/February 1961
  judicial dismissals.
- **S7 — Fundamental Law of 7 February 1959:** Cervantes Virtual [complete primary-text
  reproduction](https://www.cervantesvirtual.com/obra-visor/constitucion-del-7-de-febrero-1959/html/bb8efcc8-8de6-4b44-8be4-7a1f4502bdc9_2.html)
  and [UNAM reproduction](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/38.pdf).
  Articles 119–124 give legislative authority to the Council of Ministers;
  Articles 125–135 recast the presidency; Article 134 gives the Council the
  replacement power; Articles 232–233 give the Council constitutional-revision
  authority.
- **S8 — Revolutionary constitutional reforms of 1960:** UNAM primary reproductions of
  [11 March](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/40.pdf),
  [29 June](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/41.pdf),
  [5 July](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/42.pdf),
  [27 September](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/43.pdf),
  [20 December](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/44.pdf), and
  [30 December](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/45.pdf).
  The qualifying content is concentrated in the June budget powers, July executive
  decree rules, December judicial redesign/tenure suspension, and abolition of the
  Tribunal de Cuentas.
- **S9 — Fundamental Law reforms of 1961–1962:** UNAM primary reproductions of
  [1 August 1961](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/47.pdf),
  [23 August 1961](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/48.pdf),
  [27 April 1962](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/49.pdf), and
  [1 August 1962](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/50.pdf).
  The 1961 succession rule qualifies; the 1962 labor/criminal-jurisdiction and
  vice-ministry provisions do not independently meet the national-content test.
- **S10 — Party organizational acts and operation:** Granma's official party-history
  account of the [PSP's 24 June 1961 dissolution to enter ORI](https://www.granma.cu/cuba/2021-08-18/como-fue-la-fundacion-del-primer-partido-comunista-de-cuba-hace-96-anos-18-08-2021-10-08-56),
  its record of the [3 October 1965 PCC Central Committee](https://www.granma.cu/cuba/2016-10-02/3-de-octubre-de-1965-presentacion-del-comite-central-02-10-2016-17-10-41),
  and S6's contemporary account of ORI organization. These document organizational
  acts; they are not treated as a national statute.
- **S11 — 1973 judicial reorganization:** Supreme People's Court, [official institutional
  history of Law 1250](https://www.tsp.gob.cu/la-participacion-popular-en-la-administracion-de-justicia-en-cuba),
  and Attorney General's Office, [official history](https://www.fgr.gob.cu/historia),
  recording the 23 June 1973 judicial-system law and creation of the Fiscalía General.
- **S12 — 1976 Constitution and implementing electoral order:** UNAM [1976 constitutional
  text](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/51.pdf), especially
  Articles 5 and 69–101; Law 1305 of 7 July 1976 is identified in S15. The original
  Article 69 used municipal-assembly selection of national deputies; Articles 69–91
  created the National Assembly, Council of State, and their authority. Julio César
  Guanche's [institutional history](https://latizzadecuba.org/la-evolucion-del-poder-en-la-revolucion-cubana-1975-1991-ii/)
  records the deputies' 2 December constituent meeting and the first Council of
  State's election on 3 December.
- **S13 — Inter-Parliamentary Union operative election records:** [1976 election record](https://data.ipu.org/parliament/CU/CU-LC01/election/CU-LC01-E19761102)
  and [1993 parliamentary report](http://archive.ipu.org/parline-f/reports/arc/1079_93.htm).
  The 1993 report expressly records the change from indirect municipal-council
  selection to direct universal election and the 24 February 1993 implementation.
- **S14 — Official judicial institutional sequence:** Supreme People's Court,
  [Law of Popular Tribunals history](https://www.tsp.gob.cu/nuestra-historia/ley-de-los-tribunales-populares),
  identifying Law 4 of 10 August 1977, Law 70 of 12 July 1990, and Law 82 of 1997,
  including the transfer of court administration from the Ministry of Justice to
  the Supreme Court's Governing Council.
- **S15 — Electoral statutes and legal chronology:** UNAM/IIDH, [*La ley electoral
  cubana: principales regulaciones y características*](https://archivos.juridicas.unam.mx/www/bjv/libros/4/1992/12.pdf);
  Georgetown/Political Database of the Americas, [complete Law 72 of 29 October 1992](https://pdba.georgetown.edu/Electoral/Cuba/cuba.html),
  whose final provision repeals Law 37 of 15 August 1982; and the documentary study
  of the [1953 electoral register/code](https://dialnet.unirioja.es/descarga/articulo/5466963.pdf),
  identifying Decree-Law 1215.
- **S16 — 1991 transfer from state arbitration to courts:** primary [Gaceta Oficial
  Extraordinary 9, Decree-Law 129, 19 August 1991](https://www.directoriocubano.com/wp-content/uploads/dc-gaceta/archive/pdf/1991/08/extraordinaria/009/gaceta.pdf);
  [WIPO legal reproduction and notes](https://www.wipo.int/wipolex/en/text/492011).
  It extinguished arbitration attached to the Council of Ministers/central agencies
  and created economic chambers in the Supreme and provincial popular courts. The
  Supreme Court's [published economic-chamber bulletin](https://www.tsp.gob.cu/sites/default/files/documentos/boletin-2010_0.pdf)
  independently records the chambers' subsequent exercise of that jurisdiction.
- **S17 — 1997 courts and prosecution statutes:** official [Law 82, Popular Tribunals](https://www.fgr.gob.cu/sites/default/files/2021-04/Ley%20de%20los%20Tribunales%20Populares.pdf)
  and [Law 83, Fiscalía General](https://www.fgr.gob.cu/sites/default/files/2021-04/Ley%2083.pdf),
  both adopted 11 July 1997. Law 82 changes judicial direction, tenure, selection,
  and administrative authority; Law 83 recasts national prosecutorial organization
  and functions.
- **S18 — 1999 recall and judicial-selection rules:** primary [Law 89, recall of elected
  Poder Popular officeholders](https://aceproject.org/ero-en/regions/americas/CU/cuba-ley-89-de-1999-de-revocacion-de-mandato-2008/at_download/file),
  especially Articles 3, 6–7 and 28–56; Supreme People's Court, [official account of
  Decree-Law 195 on lay-judge selection](https://www.tsp.gob.cu/la-participacion-popular-en-la-administracion-de-justicia-en-cuba).
- **S19 — 1978 and 1992 constitutional changes:** UNAM [1976 Constitution with 1992
  reforms](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/52.pdf) and
  [WIPO consolidated text and historical note](https://www.wipo.int/wipolex/en/text/492052).
  The note establishes that 1978 only renamed Isla de Pinos in Article 10(a), while
  the 1992 text directly changed national selection and institutional authority.
- **S20 — 2002 constitutional amendment:** UNAM [Law of Constitutional Reform, 26 June
  2002](https://archivos.juridicas.unam.mx/www/bjv/libros/6/2525/53.pdf), Articles 1–3,
  making the political system irrevocable and excepting it from Article 137's
  amendment power.
- **S21 — 2009 national audit institution:** Comptroller General, [official institutional
  record of Law 107 of 1 August 2009](https://www.contraloria.gob.cu/index.php/audit-and-control-magazine?page=1),
  and [Law 107 reproduction](https://revinfodir.sld.cu/index.php/infodir/article/view/15/18).
  The law created the Comptroller General and its superior public-funds/administrative
  audit authority.
- **S22 — 2019 Constitution:** official Gaceta reproduction, [Constitution of 10 April
  2019](https://www.granma.cu/file/pdf/gaceta/Nueva%20Constituci%C3%B3n%20240%20KB-1.pdf),
  and [English primary-text reproduction](https://www.constituteproject.org/constitution/Cuba_2019).
  Articles 125–141 separate President and Prime Minister; Article 126 imposes two
  consecutive five-year terms; the final provisions repeal the 1976 order and make
  publication the effective date.
- **S23 — Electoral Law 127 of 2019:** official [Gaceta legal record](https://www.gacetaoficial.gob.cu/es/ley-127-de-2019-de-asamblea-nacional-del-poder-popular)
  and [complete legal text](https://dpej.rae.es/eli/cu/l/2019/07/13/127), adopted
  13 July and published 19 August 2019, regulating national deputies, the Council
  of State, President/Vice President, and the National Electoral Council.
- **S24 — Operative 2019 national executive:** National Assembly/Council of State
  [official accountability report](https://www.parlamentocubano.gob.cu/sites/default/files/documento/2022-11/Rendici%C3%B3n%20Cuenta%20CE%20.pdf),
  recording the new Council's constitution on 10 October 2019, and the President's
  [official 21 December 2019 address](https://www.presidencia.gob.cu/es/presidencia/intervenciones/discurso-pronunciado-en-la-clausura-del-iv-periodo-ordinario-de-sesiones-de-la-asamblea-nacional-del-poder-popular-en-su-ix-legislatura-1/),
  recording the first election of the Prime Minister and new Council of Ministers.

## 1. National-scope application

A formal event requires a new general rule directly governing national political
access or authority. National voting/candidacy, party competition, selection,
tenure, succession or removal of national officers, emergency/decree authority,
constitutional adjudication, prosecutorial/judicial governance, and national audit
qualify. A mixed decree qualifies through one such component, and all qualifying
acts in a year collapse into one annual ID.

Economic and social policy, labor/civil/criminal procedure, local government,
territorial names, ministry inventories, individual appointments, and routine
operation of existing institutions do not qualify by themselves. In particular,
the 1960 property/labor provisions and 1962 labor/criminal jurisdiction provisions
are not the basis of a formal code. Formal promulgation/publication determines
RegimeChange; operative dates determine StructuralChange.

## 2. Accepted formal-event ledger

For CCP rows, S1+S2 establish the candidate and the cited primary legal source
establishes content. For non-CCP additions, S1+S2 record a constitutional non-event
and the listed act supplies the qualifying national rule.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-CUB-01 | 1946 | Amendment 3554 | Article 98 replaced absolute-majority election with election by the largest number of valid votes, directly changing national selection | S1, S2, S3 |
| RC-CUB-02 | 1949 | Non-event | Law 7 supplied the general organization, jurisdiction, standing, and operation of constitutional/social adjudication | S1, S2, S4 |
| RC-CUB-03 | 1952 | New 271 | Provisional Constitutional Law replaced the 1940 order, transferred legislative authority to the Council of Ministers, suspended Congress, recast emergency authority, and reset general elections | S1, S2, S5, S6 |
| RC-CUB-04 | 1953 | Reinstated 3555 | Decree-Law 1133 amended Article 256 to restore the 1940 Constitution on the elected president's inauguration; Decree-Law 1215 supplied the new national electoral code. Formal rule year is 1953, not operative restoration year 1955 | S1, S2, S5, S6, S15 |
| RC-CUB-05 | 1959 | New 272 | January constitutional decrees and the 7 February Fundamental Law transferred legislative/constituent power to the Council of Ministers, reorganized the presidency/succession, emergency powers, and judicial/constitutional checks | S1, S2, S6, S7 |
| RC-CUB-06 | 1960 | Amendment 3556; imputed content | June executive budget-credit authority; July decree/refrendo rules; December conversion of constitutional adjudication into a Supreme Court chamber, executive appointment/transfer powers, 45-day tenure suspension and dismissals; abolition of the Tribunal de Cuentas | S1, S2, S8 |
| RC-CUB-07 | 1961 | Non-event | August reforms barred judicial officers from executive/legislative office and changed presidential incapacity/death replacement to a Council designee, with the Prime Minister substituting during foreign absence | S1, S2, S9 |
| RC-CUB-08 | 1973 | Non-event | Constitutional/judicial reorganization and Law 1250 replaced the national court/prosecution structure, unified collegiate professional/lay tribunals, and created the Fiscalía General | S1, S2, S11 |
| RC-CUB-09 | 1976 | New 273 | Replacement Constitution created the National Assembly/Council of State, indirect national selection, PCC leadership, judicial/prosecutorial accountability and emergency/decree rules; Law 1305 collapses here | S1, S2, S12, S13, S15 |
| RC-CUB-10 | 1977 | Non-event | Law 4 replaced the general organization of the national judicial system under the new Constitution; ordinary procedure statutes are not independent grounds | S1, S2, S14 |
| RC-CUB-11 | 1982 | Non-event | Law 37 replaced the general national electoral statute, including nomination, indirect national selection, mandate cessation, and electoral organization | S1, S2, S15 |
| RC-CUB-12 | 1990 | Non-event | Law 70 replaced the Popular Tribunals statute and general judicial organization/selection framework | S1, S2, S14, S17 |
| RC-CUB-13 | 1991 | Non-event | Decree-Law 129 abolished executive-linked state arbitration and transferred its disputes to new economic chambers in the national popular-court system | S1, S2, S16 |
| RC-CUB-14 | 1992 | Amendment 274 | Constitutional reform changed national institutional powers and replaced indirect with direct national/provincial election; Law 72 supplied the implementing general electoral regime and collapses here | S1, S2, S13, S15, S19 |
| RC-CUB-15 | 1997 | Non-event | Laws 82/83 recast national judicial direction, selection, tenure and administration, transferring functions from the Justice Ministry to the Supreme Court, and reorganized the Fiscalía General | S1, S2, S14, S17 |
| RC-CUB-16 | 1999 | Non-event | Law 89 replaced national recall rules for deputies, Assembly officers and Council of State members; Decree-Law 195's national lay-judge selection framework collapses into the same annual event | S1, S2, S18 |
| RC-CUB-17 | 2002 | Amendment 275 | Articles 3 and 137 made the established political system irrevocable and removed it from the constitutional amendment power | S1, S2, S20 |
| RC-CUB-18 | 2009 | Non-event | Law 107 created the Comptroller General as a national superior audit institution with authority over state/government organs and public funds | S1, S2, S21 |
| RC-CUB-19 | 2019 | New 10190 | New Constitution replaced national executive/legislative/judicial/electoral rules, restored President and Prime Minister, imposed tenure limits and created the Comptroller/National Electoral Council framework; Law 127 collapses here | S1, S2, S22, S23, S24 |

All other years have `regime_change = 0`. Multiple instruments in an accepted year
remain one annual event.

## 3. Complete CCP-event disposition

| CCP year/event | Disposition and legal reason |
|---|---|
| 1940 new, evntid 270 | **Baseline only:** the pre-panel Constitution supplies national suffrage, Congress, presidency, emergency and constitutional-review rules; it is not redated to 1945 |
| 1946 amendment, evntid 3554 | **Accepted — RC-CUB-01:** Article 98 national election majority rule; CCP's unchanged content fields do not override the amendment text |
| 1952 new, evntid 271 | **Accepted — RC-CUB-03:** replacement provisional order and allocation of national legislative/executive/electoral authority |
| 1953 reinstated, evntid 3555 | **Accepted — RC-CUB-04, with dating clarification:** Decree-Law 1133 created the binding restoration rule and Decree-Law 1215 the national election rules; actual constitutional restoration occurred on inauguration in 1955 |
| 1959 new, evntid 272 | **Accepted — RC-CUB-05:** Fundamental Law and revolutionary decrees replaced national legislative, executive and checking rules |
| 1960 amendment, evntid 3556 | **Accepted — RC-CUB-06:** actual texts establish national judicial, audit, budget and decree changes; CCP content is imputed and is not relied on |
| 1962 amendment, evntid 2199 | **Excluded:** April concerns labor justice/social-security administration and August concerns vice-ministers plus ordinary/military/revolutionary criminal jurisdiction. These do not establish a new national access rule or independent check on rulers; imputed CCP fields add no evidence |
| 1976 new, evntid 273 | **Accepted — RC-CUB-09:** replacement national socialist constitutional order |
| 1978 amendment, evntid 1391 | **Excluded:** Article 10(a) only changed the name Isla de Pinos to Isla de la Juventud; territorial renaming without a national political rule |
| 1992 amendment, evntid 274 | **Accepted — RC-CUB-14:** direct national/provincial selection and national institutional changes; Law 72 collapses into the same year |
| 2002 amendment, evntid 275 | **Accepted — RC-CUB-17:** political-system entrenchment and a substantive exception to national constitutional amendment authority |
| 2019 new, evntid 10190 | **Accepted — RC-CUB-19:** replacement national Constitution, including President/Prime Minister, tenure, selection, checks and electoral institutions |

This accounts for all **11 in-window CCP events**: nine accepted event years and two
excluded amendments. CCP non-events were separately screened for statutes and
organizational acts; zero non-event years are not listed individually.

## 4. Additional non-CCP candidates and rejected formal acts

The standalone non-CCP additions are **1949, 1961, 1973, 1977, 1982, 1990, 1991,
1997, 1999, and 2009**. Non-CCP instruments also collapse into accepted CCP years
1953, 1959, 1976, 1992, and 2019.

| Act/window | Determination |
|---|---|
| 1953 Decree-Law 1215; 1976 Law 1305; 1992 Law 72; 2019 Law 127 | Qualifying national electoral statutes, collapsed into RC-CUB-04, RC-CUB-09, RC-CUB-14 and RC-CUB-19 respectively |
| 1954 election and 1955 inauguration/restoration | Operation of the 1953 rules; no additional general rule or annual formal ID |
| 1959 individual presidential and prime-ministerial replacements | Individual officeholding is not a separate event; the underlying constitutional rules are coded in RC-CUB-05 and operation is used in PS-CUB-02 |
| 1960 March labor/salary and September political-office classification reforms | Labor/social policy and public-administration classification; excluded as independent grounds. RC-CUB-06 rests on the other national components |
| 1961 ORI and 1965 PCC organizational formation | Relevant to party–state effectiveness, not a national statute creating a general party-registration rule; no standalone RegimeChange year |
| 1962–1968 local experimental popular tribunals | Local experiments and judicial administration; no additional national general rule established before the 1973 national reorganization |
| 1974 Matanzas Poder Popular experiment | Subnational pilot; not itself a national rule. The national constitutional order is coded in 1976 |
| 1977 Laws 5/7 and later civil/criminal procedure revisions | Ordinary judicial procedure; RC-CUB-10 rests only on Law 4's judicial-system authority |
| 1985 Law 54 on Associations and implementing regulations | General civil-association registration screened; no direct new national party-competition or durable party-finance rule was demonstrated, so no additional formal event |
| 1993 direct national election | Operative corroboration for RC-CUB-14 and PS-CUB-05; not a new statute or independent annual formal event |
| 1998 commencement of Laws 82/83 | Effective implementation relevant to structural screening; formal event remains 1997 |
| 1999 Decree-Law 195 | Lay-judge selection framework screened and collapsed into RC-CUB-16; no extra annual ID |
| 2002 Varela Project and other unadopted reform proposals | Petition/proposal, not an enacted general rule; RC-CUB-17 rests on the enacted June amendment |
| 2007 Decree-Law 248 | Identification and electoral-register administration; no demonstrated substantive national selection/access change |
| 2008 and 2018 leadership succession | Replacement of officeholders under existing rules; corroboration only |
| 2009 Comptroller's later audits and 2011 internal-control regulations | Operation/implementation of Law 107, not additional annual formal events |
| 2018 constitutional draft and referendum campaign | Proposal process only; the replacement Constitution is coded on formal entry into force in 2019 |
| Elections, seat totals and party shares throughout | Operate or corroborate legal rules; arithmetic representation and outcomes do not independently create RegimeChange or StructuralChange |

## 5. Accepted StructuralChange episodes

Each episode below pairs **different** dimensions with legal/institutional anchors
and operative evidence. Effective years satisfy `effective_end_year -
effective_start_year <= 2`. No prior dimension is rolled forward to manufacture a
new episode.

### PS-CUB-01 — process interval [1952,1952], principal panel year 1952

**Confidence: high.** Effective pair: **1952 (a), 1952 (d)**; difference zero.
Direction is toward executive concentration and away from electoral control.

- **(a) Legislative displacement/concentration — legal anchor:** the 10 March
  provisional seizure and 4 April Constitutional Law recitals expressly suspended
  Congress and assigned legislative authority to the Council of Ministers (S5).
- **Effective date and operative evidence:** **March–April 1952**. Congress ceased
  performing legislative functions and the Council actually issued the new general
  legal order and decree-laws (S5, S6).
- **(d) Removal of existing electoral control over executive continuity — legal
  anchor:** the coup displaced the elected president before the scheduled 1 June
  general election; Article 254 reset the general election to the third Sunday of
  November 1953 (S5, S6).
- **Effective date and operative evidence:** **1952**. The scheduled election did
  not occur and the provisional executive continued under the new timetable. This
  is a changed rule/capacity of continuity, not an inference from a later election
  result.

The two dimensions are independently identifiable: legislative displacement is not
relabelled as electoral control.

### PS-CUB-02 — process interval [1959,1959], principal panel year 1959

**Confidence: medium-high.** Effective pair: **1959 (a), 1959 (d)**; difference
zero. Direction is toward revolutionary executive concentration.

- **(a) Council of Ministers legislation — legal anchors:** January constitutional
  decrees followed by Fundamental Law Articles 119–124 and 232–233, which gave the
  Council ordinary legislative and constitutional-revision power (S7).
- **Effective date and operative evidence:** **January–February 1959**. The Council
  actually exercised constituent and legislative authority, issuing the repeated
  constitutional reforms and Fundamental Law itself (S6, S7).
- **(d) Displacement of popular electoral control over presidential continuity —
  legal anchors:** the Fundamental Law omitted the 1940 order's regular popular
  presidential-selection mechanism and Article 134 empowered the Council to choose
  a replacement (S7).
- **Effective date and operative evidence:** **July 1959**. After President Urrutia
  left office, Osvaldo Dorticós was installed through the revolutionary governing
  arrangement rather than a national election and continued under Council-centered
  authority (S6). The individual replacement is operative evidence, not a separate
  formal event or dimension.

An interpretation treating the changed capacity as self-executing in February gives
the same principal year. Article 127's remaining reelection restriction does not
restore the removed regular electoral-selection mechanism.

### PS-CUB-03 — process interval [1960,1961], effective pair 1960–1961, principal panel year 1961

**Confidence: medium.** Effective pair: **1960 (a), 1961 (c)**;
`1961 - 1960 = 1`. Direction is toward executive judicial control and unified
ruling-party/state integration.

- **(a) Judicial/checking reorganization and purge — legal anchors:** the 20 December
  1960 reform converted constitutional adjudication into a Supreme Court chamber,
  gave the President/Council appointment and transfer powers, suspended judicial
  tenure for 45 days and authorized free dismissal; the 30 December reform abolished
  the Tribunal de Cuentas (S8).
- **Effective date and operative evidence:** **20–21 December 1960**. Seventeen
  Supreme Court judges were dismissed immediately, with a further 119 judicial
  dismissals in February 1961; the restructured court and audit order operated under
  the new rules (S6, S8). The dismissals demonstrate changed authority rather than
  ordinary judicial decision-making.
- **(c) Unified ruling-party/state organizational integration — institutional
  anchors:** decisions dissolving the component revolutionary organizations and
  constituting the Integrated Revolutionary Organizations (ORI), including the PSP's
  24 June dissolution decision and the July 1961 ORI formation (S10).
- **Effective date and operative evidence:** **July 1961**. The component
  organizations actually dissolved/merged and ORI operated a national directorate
  and organizational apparatus as the governing revolutionary organization (S6,
  S10). This is an organizational establishment of ruling-party/state integration,
  not a public-finance inference or an election outcome.

The episode uses new 1960 judicial changes, not persistence of PS-CUB-02's 1959
legislative concentration. **Alternative endpoint: 1962**, if a reviewer requires
the subsequent PURS reorganization rather than ORI as consolidation; that remains
same-dimension strengthening and would still satisfy `1962 - 1960 = 2`. The 1965
PCC name/central-committee formation is later consolidation and does not create a
rolling episode.

### PS-CUB-04 — process interval [1975,1976], principal panel year 1976

**Confidence: medium-high.** Effective pair: **1976 (b), 1976 (a)**; difference
zero. Direction is mixed: a national legislature with defined authority was
reconstituted, while selection was indirect and PCC leadership was constitutionalized.

- **(b) New indirect national representative relationship — legal anchors:** 1976
  Constitution Article 69 and Law 1305 provided for national deputies selected by
  municipal assemblies under the new Poder Popular framework (S12, S15).
- **Effective date and operative evidence:** **2 November 1976**. The national
  selection process was implemented and deputies were chosen through that indirect
  mechanism (S13). The dimension is the representative relationship, not the number
  of seats or resulting composition.
- **(a) Reconstitution of national legislative/executive institutions — legal
  anchors:** Constitution Articles 69–101 created the National Assembly, Council of
  State and Council of Ministers, assigned legislative/decree and accountability
  powers, and replaced the Council of Ministers' prior monopoly of legislation (S12).
- **Effective date and operative evidence:** **2–3 December 1976**. The elected
  deputies met by right, constituted the National Assembly and selected the first
  Council of State and its president, who assumed the new head-of-state/government
  authority (S12, S13). Authority actually passed to institutions that had not
  operated under the Fundamental Law.

Article 5's PCC leadership is not counted as a second new party–state dimension:
the organizational relationship had already changed in PS-CUB-03 and was further
consolidated in 1965. The episode rests on independently demonstrated representation
and institutional-authority changes.

### PS-CUB-05 — process interval [1991,1993], effective pair 1991–1993, principal panel year 1993

**Confidence: medium-high.** Effective pair: **1991 (a), 1993 (b)**;
`1993 - 1991 = 2`. Direction is toward judicial rather than executive-linked dispute
resolution and direct rather than indirect national representation.

- **(a) Transfer of durable adjudicatory authority — legal anchor:** Decree-Law 129
  extinguished state arbitration attached to the Council of Ministers and central
  administrative agencies, transferred the disputes to popular courts and created
  economic chambers in the Supreme and provincial courts (S16).
- **Effective date and operative evidence:** **1991**. The arbitration bodies were
  abolished and the new chambers acquired and exercised the transferred jurisdiction;
  subsequent Supreme Court economic-chamber decisions and instructions document the
  operating judicial framework (S16). This is an actual interinstitutional transfer,
  not a routine judgment or seat change.
- **(b) Direct national representation — legal anchors:** the July 1992 constitutional
  reform and Law 72 replaced municipal-assembly selection of national deputies with
  free, direct and secret universal election (S15, S19).
- **Effective date and operative evidence:** **24 February 1993**. The IPU record
  documents the national election under the new direct-selection law and the new
  Assembly's subsequent constitution (S13). The legal selection rule supplies (b);
  the election is operative corroboration and the enlarged seat total is excluded.

Using the 1990 court statute alone with 1993 would fail (`3 > 2`). The accepted pair
instead uses the distinct, implemented 1991 arbitration-to-courts transfer.

### PS-CUB-06 — process interval [2019,2019], principal panel year 2019

**Confidence: high.** Effective pair: **2019 (d), 2019 (a)**; difference zero.
Direction is mixed toward more formal differentiation and tenure control within
continuing PCC leadership.

- **(d) Presidential term control — legal anchor:** 2019 Constitution Article 126
  limits the President of the Republic to two consecutive five-year terms and makes
  the President accountable to the National Assembly (S22).
- **Effective date and operative evidence:** **10 April 2019**. The self-executing
  constitutional limit became binding on publication and immediately changed legal
  capacity; the President was then elected under the new order on 10 October (S22,
  S24). No later reelection outcome is needed.
- **(a) Operative differentiation of head of state and head of government — legal
  anchors:** Constitution Articles 125–141 made the President Chief of State,
  restored a Prime Minister as Head of Government, and assigned the Council of
  Ministers/government distinct executive-administrative responsibilities (S22).
- **Effective date and operative evidence:** **21 December 2019**. The National
  Assembly designated Manuel Marrero Cruz as Prime Minister on the President's
  proposal and constituted the new Council of Ministers; the President's official
  closing address expressly records those institutional acts (S24). The office and
  government therefore operated under the differentiated arrangement within the
  coding window.

The National Electoral Council and other checking changes provide additional formal
content but are not needed as a third dimension. The 2018 constitutional draft is
not evidence of effectiveness.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1946–1949 | Plurality election rule and constitutional-guarantees court | 1949 supports (a), but the 1946 majority formula is national access/selection rather than demonstrated independence of representation; no second dimension |
| 1953–1955 | Restoration decree, electoral code, 1954 election and 1955 Congress/inauguration | Formal restoration occurred, but the controlled 1954 process and subordinate restored institutions do not demonstrate two new effective dimensions; no (d) from the mere holding of an election |
| 1956–1958 | Emergency government, controlled elections and guerrilla conflict | Persistence/operation of the 1952 concentration and contested coercion; no new legal two-dimension transformation established |
| 1959 alternative `(a)+(b)` | Congress displaced and national representation ended | Two descriptions of legislative displacement are not independent dimensions. PS-CUB-02 instead uses the separate removal of regular presidential electoral control |
| 1960–1962 judicial/criminal reforms | Judicial purge, Tribunal de Cuentas abolition, revolutionary tribunals | 1960 (a) is used in PS-CUB-03. The 1962 criminal-jurisdiction restoration is same-complex judicial authority, not a new second dimension |
| 1961–1965 party consolidation | ORI, PURS and PCC organizational changes | ORI completes PS-CUB-03; PURS/PCC are continuing party–state integration and cannot be rolled into repeated annual episodes |
| 1965–1973 | PCC formation followed by Law 1250 | Effective dates are far beyond the three-year rule; persistence cannot bridge them |
| 1973–1976 before national implementation | Law 1250/Fiscalía and the 1976 Constitution | 1973 supplies (a), but 1973 to 1976 is `3 > 2`; PS-CUB-04 uses new 1976 (b)+(a), not the 1973 anchor |
| 1974–1976 local Poder Popular pilot | Matanzas experiment | Subnational pilot alone is outside national StructuralChange; only the 1976 national rules and institutions enter |
| 1976 `(a)+(c)` alternative | New Assembly plus constitutional PCC leadership | Rejected as the qualifying pair because party–state integration was not newly established in 1976; accepted pair is independently demonstrated `(b)+(a)` |
| 1977–1982 | Judicial-system law and replacement electoral statute | Repeated judicial administration and continuation of indirect national selection; no new distinct effective representation/party/ruler-control dimension |
| 1985–1988 | Associations Law and later elections | No demonstrated national party-competition or durable permanent-party public-finance change; elections operate existing rules |
| 1990–1993 using only Law 70 | Court reorganization and 1993 direct election | `1993 - 1990 = 3`, outside the rule. PS-CUB-05 uses the separate 1991 adjudicatory transfer |
| 1992 seat-arithmetic alternative | More deputies and changed candidacy/seat totals | Seat totals and party shares do not supply (b). PS-CUB-05 rests on direct replacing indirect representative selection |
| 1997–1999 | Court/prosecution reform plus Law 89 national recall | 1998 supports a possible new (a) operation. Law 89 supplies detailed formal national recall procedures, but no operative national recall/use was established; local recall examples cannot supply the national dimension. Rejected on effective evidence |
| 1999 lay-judge selection | Decree-Law 195 | Judicial selection/administration remains within (a), not an independent representation or ruler-control dimension |
| 2002 | Irrevocable socialist political system | Self-executing entrenchment at most strengthens existing party–state/control arrangements; no distinct second new effective dimension |
| 2007–2011 | Electoral-register decree, leadership succession, Comptroller General | Technical electoral administration and routine succession supply nothing; the Comptroller supports (a) only, with no distinct second dimension |
| 2013–2018 | Elections and succession to Raúl Castro/Díaz-Canel | Operation/alternation under existing rules, not new dimensions and not reasons to move a threshold |
| 2019 before implementation | Constitution, electoral law and later officeholder elections | The formal term limit is immediately effective; the head-of-state/government dimension is dated only when the Prime Minister/Council actually took office in December |
| Party finance throughout | State/party organizational overlap and public administration | No identified rule-based durable financing mechanism for permanent party ordinary activity with operative payments/audit; no finance-based (c) finding |

All remaining serious candidates have at most one newly supported dimension, repeat
an existing dimension, rely on local or arithmetic representation, lack operative
implementation, or fail the effective three-year rule.

## 7. Annual-file construction and interpretation

`data_clean/regime_structural.csv` contains exactly 75 rows, one for every year 1945–2019, with
columns:

```text
iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id
```

- `regime_change = 1` for RC-CUB-01 through RC-CUB-19, otherwise 0;
- `structural_change = 1` only in **1952, 1959, 1961, 1976, 1993 and 2019**;
- `regime_event_id` is sequential and appears only in formal positive years;
- `structural_episode_id` contains PS-CUB-01 through PS-CUB-06 only in each
  episode's principal threshold year;
- IDs are empty in corresponding zero rows. In particular, 1993 has a structural
  ID without a formal ID because the direct-election statute was enacted in 1992.

The formal series records changes in general national political rules. The structural
series records six effective two-dimension transformations. Continued one-party rule,
later elections, leadership succession, and persistence of earlier transformations
are not coded again. These are event series, not democracy scores.

# Uruguay Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. No economic outcome,
V-Dem, Polity, or CHISOLS evidence was used. Elections and alternation corroborate
operation only where expressly stated; they do not independently supply a dimension.

URY is one continuous country throughout the panel. The 1934 and 1942
constitutional orders, the 1952 replacement, the 1966-approved/1967-promulgated
replacement, the 1973–1985 civic-military order, the 1985 restoration, and the
1996 Constitution and later reforms are successive national orders of the same
panel country. They do not create new country identifiers.

## Result

- `RegimeChange = 1` in **31 country-years**: **1946, 1947, 1950, 1952,
  1954, 1957, 1967, 1973, 1976, 1977, 1981, 1982, 1983, 1984, 1985,
  1988, 1989, 1994, 1995, 1996, 1998, 1999, 2003, 2004, 2008, 2009,
  2011, 2014, 2015, 2017, and 2019**.
- `StructuralChange = 1` in **eight principal years**: **1952, 1967, 1973,
  1976, 1982, 1985, 1999, and 2010**.
- CCP covers all 75 years and records **15 events**. Twelve CCP-event years are
  positive here: ten are accepted on their own national political content or
  through a separate statute, 1966 is date-corrected to 1967, and 1989 remains
  positive through separate electoral statutes. CCP 1979, 1980, and 2004 are
  excluded. Nineteen CCP non-event years qualify through separate official acts.
- The 1966-approved Constitution was published on **2 February 1967** and took
  effect on **15 February 1967**. Formal coding therefore uses 1967, not CCP's
  1966 event year. The 1952 Constitution was plebiscited in 1951 but promulgated
  in 1952; there is no duplicate 1951 event. Formal dates remain distinct from
  operative dates used for StructuralChange.

## Named source register

S1 and S2 were supplied as complete country extracts and checked against all 75
chronology years and all 15 content rows. CCP supplies candidates only. Official
legal text determines content and implementation.

- **S1 — Comparative Constitutions Project, Chronology v6, Uruguay rows:** original
  raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
  COW code 165, 75 covered rows.
- **S2 — Comparative Constitutions Project, Content v3, Uruguay rows:** original
  raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`;
  [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
  Fifteen event rows; early military-order fields are sparse and cannot decide content.
- **S3 — Constitutional baseline and replacements:** [Parliament Library,
  constitutional evolution and texts](https://biblioteca.parlamento.gub.uy/constitucion/);
  [IMPO, Law 11,789/1952 Constitution](https://www.impo.com.uy/bases/leyes-originales/11789-1952);
  [IMPO, 1967 Constitution and amendments](https://www.impo.com.uy/bases/constitucion/1967-1967);
  [WIPO record of 15 February 1967 entry into force](https://www.wipo.int/wipolex/es/legislation/details/7541).
- **S4 — Early electoral and party-finance instruments:** [IMPO, Law
  10,789/1946](https://www.impo.com.uy/bases/leyes-originales/10789-1946);
  [Law 11,603/1950](https://www.impo.com.uy/bases/leyes/11603-1950);
  [Law 12,145/1954, fixed electoral grants](https://www.impo.com.uy/bases/leyes/12145-1954);
  [Law 12,561/1958, amount renewal](https://www.impo.com.uy/bases/leyes/12561-1958).
- **S5 — Early checking and Electoral Court instruments:** [IMPO, Law
  10,940/1947, parliamentary access to information and executive reporting](https://www.impo.com.uy/bases/leyes/10940-1947);
  [Law 11,004/1947, Electoral Court party membership and tenure](https://www.impo.com.uy/bases/leyes/11004-1947);
  [Law 12,376/1957, national accounting and financial control](https://www.impo.com.uy/bases/leyes/12376-1957);
  [MEF, Law 10,940 record](https://www.mef.gub.uy/8312/9/areas/ley-10940-de-subsistencias.html).
- **S6 — 1973 institutional rupture:** [IMPO, Decree 464/973 dissolving both
  chambers and creating the Council of State](https://www.impo.com.uy/bases/decretos/464-1973);
  [Ministry of Education and Culture, institutional record of 27 June 1973](https://www.gub.uy/ministerio-educacion-cultura/comunicacion/noticias/27-junio-1973-memoria-para-democracia);
  [IMPO, Decree 465/973 on subnational bodies](https://www.impo.com.uy/bases/decretos/465-1973/1).
- **S7 — 1976–1977 Institutional Acts:** [Act 1/1976, suspension of national
  elections](https://www.impo.com.uy/bases/decreto-constitucional/1-1976);
  [Act 2/1976, Council of the Nation and appointment/removal authority](https://www.impo.com.uy/bases/decreto-constitucional/2-1976);
  [Act 4/1976, political proscriptions](https://www.impo.com.uy/bases/decreto-constitucional/4-1976);
  [Act 5/1976](https://www.impo.com.uy/bases/decreto-constitucional/5-1976/1);
  [Act 6/1977, intervention of electoral institutions](https://www.impo.com.uy/bases/decreto-constitucional/6-1977);
  [Act 7/1977, public employment and political eligibility](https://www.impo.com.uy/bases/decreto-constitucional/7-1977/1);
  [Act 8/1977, judicial subordination to the Executive](https://www.impo.com.uy/bases/decretos-constitucionales-originales/8-1977/1).
- **S8 — 1979–1981 orders:** [Act 9/1979, social security](https://www.impo.com.uy/bases/actos-institucionales-originales/9-1979/1);
  [Act 10/1980, one-off constitutional-ratification threshold](https://www.impo.com.uy/bases/decreto-constitucional/10-1980);
  [Act 11/1981, Council of State, presidential tenure and legislative authority](https://www.impo.com.uy/bases/decreto-constitucional/11-1981);
  [Act 12/1981, restored Supreme Court and judicial independence](https://www.impo.com.uy/bases/decretos-constitucionales-originales/12-1981/1).
- **S9 — 1982–1983 party and eligibility rules:** [Fundamental Law 2/1982,
  Organic Party Law and 28 November internal elections](https://www.impo.com.uy/bases/leyes-fundamentales-originales/2-1982);
  [Act 13/1982, social-security content](https://www.impo.com.uy/bases/actos-institucionales/13-1982);
  [Act 14/1983, political-activity prohibitions](https://www.impo.com.uy/bases/decreto-constitucional/14-1983);
  [Corte Electoral, 1982 and 1984 institutional record](https://www.corteelectoral.gub.uy/institucional/creacion_y_evolucion).
- **S10 — 1984 transition:** [Act 15/1984](https://www.impo.com.uy/bases/decreto-constitucional/15-1984);
  [Act 16/1984, lifting proscriptions](https://www.impo.com.uy/bases/decreto-constitucional/16-1984);
  [Act 17/1984, repeal of Acts 7 and 14](https://www.impo.com.uy/bases/decreto-constitucional/17-1984);
  [Act 18/1984, party recognition](https://www.impo.com.uy/bases/decreto-constitucional/18-1984);
  [Act 19/1984, elections and restoration timetable](https://www.impo.com.uy/bases/decreto-constitucional/19-1984);
  [Fundamental Law 4/1984](https://www.impo.com.uy/bases/leyes-fundamentales-originales/4-1984/1);
  [Corte Electoral, official 1984 results](https://www.gub.uy/corte-electoral/sites/corte-electoral/files/2023-08/Eleccion_Nacional_1984.pdf).
- **S11 — 1985 restoration and judiciary:** [IMPO, Law 15,750, Organic Judiciary
  and Courts](https://www.impo.com.uy/bases/leyes/15750-1985);
  [Law 15,737/1985](https://www.impo.com.uy/bases/leyes/15737-1985);
  [Parliament, institutional history](http://parlamento.gub.uy/sobreelparlamento/historia/info);
  [Corte Electoral, restored membership in 1985 and subsequent record](https://www.corteelectoral.gub.uy/institucional/creacion_y_evolucion).
- **S12 — Amparo and 1989 electoral law:** [IMPO, Law 16,011/1988, amparo](https://www.impo.com.uy/bases/leyes/16011-1988);
  [IMPO, Constitution Article 43, constitutional amparo added in 1994](https://www.impo.com.uy/bases/constitucion/1967-1967/43);
  [Law 16,017/1989, elections, compulsory voting and referendum rules](https://www.impo.com.uy/bases/leyes/16017-1989);
  [Corte Electoral record for Law 16,017](https://www.gub.uy/corte-electoral/institucional/normativa/ley-n-16017-fecha-20011989-modificacion-ley-elecciones).
- **S13 — 1989–1996 party finance, audit and parliamentary checks:** [IMPO, Law
  16,103/1989, indexed electoral-party contributions](https://www.impo.com.uy/bases/leyes/16103-1989/1);
  [Law 16,567/1994, election-specific renewal](https://www.nodesur.com.uy/legis/normas/16567);
  [Law 16,698/1995, parliamentary investigative commissions](https://www.impo.com.uy/bases/leyes/16698-1995);
  [Law 16,736/1996, TOCAF and external control](https://www.mef.gub.uy/6655/1/mef/ley-16736-del-5_1_1996-.html).
- **S14 — 1996 reform and 1998–1999 implementation:** [IMPO, Constitution Articles
  77 and 324](https://www.impo.com.uy/bases/constitucion/1967-1967);
  [Corte Electoral, 1996 reform and its electoral effects](https://www.corteelectoral.gub.uy/institucional/creacion_y_evolucion);
  [Law 17,045/1998, electoral publicity](https://www.impo.com.uy/bases/leyes/17045-1998);
  [Law 17,063/1998, Electoral Court administration of party primaries](https://www.impo.com.uy/bases/leyes/17063-1998);
  [Corte Electoral, first primaries on 25 April 1999](https://www.gub.uy/corte-electoral/comunicacion/publicaciones/1999-elecciones-entrada-siglo-xxi).
- **S15 — 1999 and 2003 electoral implementation:** [IMPO, Law
  17,080/1999](https://www.impo.com.uy/bases/leyes/17080-1999);
  [Law 17,113/1999](https://www.impo.com.uy/bases/leyes-originales/17113-1999);
  [Law 17,157/1999, national, internal and second-round party finance](https://www.impo.com.uy/bases/leyes/17157-1999);
  [Law 17,690/2003, primary timetable and single-candidate proclamation](https://www.impo.com.uy/bases/leyes/17690-2003).
- **S16 — 2004–2005 candidates:** [IMPO, Law 17,787/2004, national party
  finance](https://www.impo.com.uy/bases/leyes/17787-2004/1);
  [Constitution Article 47, 2004 water amendment](https://www.impo.com.uy/bases/constitucion/1967-1967/47);
  [Law 17,830/2004, departmental/municipal finance](https://archivos.juridicas.unam.mx/www/bjv/libros/7/3014/22.pdf).
- **S17 — Judicial remedies and operative evidence:** [IMPO, Law 18,331/2008,
  data protection and habeas data](https://www.impo.com.uy/bases/leyes/18331-2008);
  [Law 18,381/2008, access to public information](https://www.impo.com.uy/bases/leyes/18381-2008);
  [official data-protection jurisprudence register](https://www.gub.uy/unidad-reguladora-control-datos-personales/tematica/jurisprudencia-nacional);
  [Tribunal de Apelaciones en lo Civil, Sentencia 120 of 16 October 2009](https://www.gub.uy/unidad-reguladora-control-datos-personales/comunicacion/publicaciones/sentencia-del-tribunal-apelaciones-civil-5-turno-n-120-16-octubre-2009).
- **S18 — INDDHH anchors and implementation:** [IMPO, Law 18,446/2008 creating
  the legislative ombudsman](https://www.impo.com.uy/bases/leyes/18446-2008);
  [Law 18,806/2011](https://www.impo.com.uy/bases/leyes/18806-2011);
  [official annual reports](https://www.gub.uy/institucion-nacional-derechos-humanos-uruguay/tematica/informe-anual);
  [2016 report recording installation of the first Council on 22 June 2012](http://www.diputados.gub.uy/inddhh/2016/Inf2016INDDHH.pdf);
  [Law 19,763/2019](https://www.impo.com.uy/bases/leyes/19763-2019);
  [Law 19,822/2019, continuing disappeared-persons mandate](https://www.impo.com.uy/bases/leyes/19822-2019).
- **S19 — Party law and permanent-finance operation:** [IMPO, Law
  18,485/2009](https://www.impo.com.uy/bases/leyes/18485-2009);
  [Decree 137/010 implementing Article 39, including the April 2010 payment](https://www.impo.com.uy/bases/decretos/137-2010);
  [Corte Electoral, party-finance archive](https://www.gub.uy/corte-electoral/partidos-politicos);
  [Vieitez, official-history study of Uruguay's election-specific subsidies and
  first permanent regime in 2009](https://www.scielo.edu.uy/j/rucp/a/rRqKgJd69qpZrRBTdR589hc/?lang=es&ilang=es).
- **S20 — Prosecutorial allocation and independence:** [IMPO, Law 19,293/2014,
  Code of Criminal Procedure](https://www.impo.com.uy/bases/codigo-proceso-penal-2017/19293-2014);
  [Law 19,334/2015 creating Fiscalía General as a decentralized service](https://www.impo.com.uy/bases/leyes/19334-2015);
  [Law 19,483/2017, Organic Fiscalía](https://www.impo.com.uy/bases/leyes/19483-2017);
  [Fiscalía, institutional normative record](https://www.gub.uy/fiscalia-general-nacion/institucional/normativa/ley-n-19483-fecha-05012017-aprobacion-ley-organica-fiscalia-general-nacion).
- **S21 — Later electoral-access proposals:** [IMPO, Law 19,654/2018,
  interpretive residence/citizenship provisions and study commission](https://www.impo.com.uy/bases/leyes/19654-2018);
  [Corte Electoral historical account, including the rejected 2009 external-vote
  amendment](https://www.scielo.edu.uy/j/rucp/a/jgc7VFFrdCXNqKKjTCGZDXN/?ilang=es&lang=es).
- **S22 — Institutional histories used for operation:** [Corte Electoral,
  *La Corte Electoral de Uruguay: origen, evolución, fortalezas y desafíos*](https://www.scielo.edu.uy/j/rucp/a/jgc7VFFrdCXNqKKjTCGZDXN/?ilang=es&lang=es),
  including the 1947 appointments, 1977 intervention, 1985 restoration and 1996–1999
  authority changes; [Suprema Corte de Justicia historical roster](http://www.poderjudicial.gub.uy/suprema-corte-de-justicia/integrantes/integracion-historica);
  [study of Act 12's restoration of the Supreme Court](https://sitiosdememoria.uy/sites/default/files/2021-01/el_poder_judicial_bajo_la_dictadura-fn.pdf).
- **S23 — Colegiado operation and rejected reforms:** [Presidency, official roster
  of the first 1952–1955 Consejo Nacional de Gobierno](http://archivo.presidencia.gub.uy/_web/noticias/2010/02/2010022810.htm);
  [Moreno, *Evolución de nuestra ingeniería constitucional*, documenting the
  1946 and 1958 failed proposals, the 1952 and 1967 orders, and the 1966-approved
  text](https://indexlaw.org/index.php/AnuariodelAreaSocioJuridica/article/download/10861/7540/30774).

## 1. National scope, continuity and dating

The baseline on 1 January 1945 is the **1942 Constitution**, itself the successor
to the 1934 order. It supplies a presidency, bicameral national legislature,
proportional Senate selection, constitutional adjudication, Electoral Court,
Tribunal of Accounts and national elections. The 1952 replacement introduced the
nine-member Consejo Nacional de Gobierno. The 1966 plebiscite approved the return
to a presidency, but the published Constitution became formally operative in 1967.
Decree 464/973 displaced that order in practice and created an appointed Council
of State. Institutional Acts from 1976 onward supplied the military order's actual
national rules; their contested legality does not place them outside URY.

Act 19/1984 scheduled restoration: elected chambers installed on **15 February
1985**, the elected President took office on **1 March 1985**, and the 1966
Constitution again governed subject to specified transitory provisions. This is
CCP's 1985 reinstatement. Later reforms are events in the same continuous series.

RegimeChange requires a new general rule directly governing national access or
authority. Accepted subjects include party recognition/competition and public
finance, national selection and tenure, electoral adjudication, parliamentary
inquiry and audit, judicial remedies, ombudsman and prosecutorial independence,
emergency allocation, and checks among national organs. Local government,
civil/social rights by themselves, military administration, routine judicial or
criminal procedure, technical electoral administration, individual succession,
and recurring appropriations are excluded. A mixed act qualifies only through a
national political component.

Election-specific campaign subsidies do not automatically establish permanent
party–state integration under dimension (c). Repeated subsidy amounts or routine
renewals are not new formal mechanisms. StructuralChange instead requires two
new effective dimensions with `end-start <= 2`; persistence cannot create another
episode.

## 2. Accepted formal-event ledger

“Non-event” means that CCP records no constitutional event in that year; the
listed official act independently supplies the qualifying rule.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-URY-01 | 1946 | Non-event | Law 10,789 replaced general national electoral/ballot and party rules, including party use of newspaper stock and reporting to the Electoral Court; no constitutional reform passed | S1, S2, S4, S23 |
| RC-URY-02 | 1947 | Non-event | Law 10,940 gave parliamentary investigative commissions access to otherwise restricted information and required executive reporting to the General Assembly; Law 11,004 completed the Electoral Court's party membership, selection and tenure rules | S1, S2, S5, S22 |
| RC-URY-03 | 1950 | Non-event | Law 11,603 changed national election-party finance, including the reimbursement ceiling and a new advance-payment mechanism based on prior electoral support | S1, S2, S4, S19 |
| RC-URY-04 | 1952 | New, evntid 1048 | 1952 Constitution replaced the presidency with the nine-member Consejo Nacional de Gobierno, allocated six seats to the winning party and three to the runner-up, changed executive/legislative checks, autonomous-body appointments, budget authority and Electoral Court jurisdiction | S1, S2, S3, S23 |
| RC-URY-05 | 1954 | Non-event | Law 12,145 replaced ballot-cost reimbursement with a fixed public electoral grant, staged distribution to party authorities and financing through the BROU | S1, S2, S4, S19 |
| RC-URY-06 | 1957 | Non-event | Law 12,376 established the general national accounting/financial-control framework and external control by the Tribunal of Accounts | S1, S2, S5 |
| RC-URY-07 | 1967 | CCP new 1966, date-corrected | The 1966-approved Constitution, published 2 February and effective 15 February 1967, restored the presidency, set a five-year term, changed executive-legislative relations, urgent consideration, referendums and party/lema rules | S1, S2, S3, S23 |
| RC-URY-08 | 1973 | Non-event | Decree 464/973 dissolved both national chambers and created an appointed Council of State with legislative, executive-control and constitutional-draft functions; subnational Decree 465 is not needed | S1, S2, S6 |
| RC-URY-09 | 1976 | Amendment, evntid 1824 | Act 1 suspended scheduled national elections; Act 2 created the Council of the Nation with appointment/removal authority and reallocated national legislative/budget powers; Act 4 imposed general political and electoral prohibitions | S1, S2, S7 |
| RC-URY-10 | 1977 | Amendment, evntid 1825 | Act 6 intervened the Electoral Court, National Electoral Office and departmental boards; Act 7 changed public employment and political-eligibility rules; Act 8 replaced constitutional judicial organization with executive-directed administration and appointments | S1, S2, S7, S22 |
| RC-URY-11 | 1981 | Amendment, evntid 1828 | Act 11 reassigned legislative/control powers to an appointed Council of State and specified presidential tenure; Act 12 repealed Act 8 and restored the Supreme Court and judicial independence, appointment and tenure rules | S1, S2, S8, S22 |
| RC-URY-12 | 1982 | CCP amendment excluded; separate statute accepted | Act 13 concerns social security. Fundamental Law 2 separately created general party recognition, internal organization, candidacy, finance and sanctions, and called the 28 November internal elections | S1, S2, S8, S9 |
| RC-URY-13 | 1983 | Amendment, evntid 1830 | Act 14 authorized general prohibitions on political activity, including or excluding the vote, with administrative sanctions and an interpretation mechanism | S1, S2, S9 |
| RC-URY-14 | 1984 | Amendment, evntid 1831 | Acts 16–18 lifted party/political proscriptions and recognized parties; Act 19 repealed Act 1, called national elections and prescribed constitutional restoration; Fundamental Law 4 changed party-recognition rules; Act 15's reform-procedure content is not needed | S1, S2, S10 |
| RC-URY-15 | 1985 | Reinstated, evntid 3111 | Act 19's 1966-Constitution restoration took effect on 15 February/1 March; Law 15,750 reorganized the independent Supreme Court, judicial career and court administration | S1, S2, S10, S11 |
| RC-URY-16 | 1988 | Non-event | Law 16,011 created a general amparo action against acts, omissions or facts of public authorities and, in specified cases, private actors, with judicial competence and remedies | S1, S2, S12 |
| RC-URY-17 | 1989 | CCP amendment excluded; separate statutes accepted | The amendment concerns social security and departmental government. Law 16,017 changed national compulsory-voting, party, ballot and referendum rules; Law 16,103 introduced an indexed national electoral-party contribution with advances and distribution to presidential and legislative lists | S1, S2, S12, S13, S19 |
| RC-URY-18 | 1994 | Amendment, evntid 1051 | The constitutional reform added Article 43's general amparo action against acts or omissions of national or other authorities, creating a direct constitutional judicial check; departmental/social-security content is not the basis | S1, S2, S3, S12 |
| RC-URY-19 | 1995 | Non-event | Law 16,698 regulated parliamentary pre-investigative and investigative commissions, including compulsory evidence, confidentiality, reporting and official responsibilities | S1, S2, S13 |
| RC-URY-20 | 1996 | Amendment, evntid 1052 | Constitutional reform required one presidential candidate per party selected in primaries, created a possible second round, changed party/lema accumulation and Electoral Court authority and selection; Law 16,736 also replaced the TOCAF external financial-control rules | S1, S2, S3, S13, S14 |
| RC-URY-21 | 1998 | Non-event | Law 17,045 imposed general national party campaign/publicity periods and restrictions; Law 17,063 assigned the Electoral Court general administration and adjudication of party-primary acts and specified candidate/party-registration rules | S1, S2, S14 |
| RC-URY-22 | 1999 | Non-event | Laws 17,080 and 17,113 changed primary, party and candidate/ballot rules; Law 17,157 supplied national, internal and possible second-round public electoral finance with staged payments and BROU advances | S1, S2, S15, S19 |
| RC-URY-23 | 2003 | Non-event | Law 17,690 changed the primary timetable, single-candidate proclamation and party-registration requirements for national selection | S1, S2, S15 |
| RC-URY-24 | 2004 | CCP amendment excluded; separate statute accepted | The water amendment concerns natural resources and public policy. Law 17,787 separately changed national party electoral contributions, distribution, advances and accounting | S1, S2, S16 |
| RC-URY-25 | 2008 | Non-event | Laws 18,331 and 18,381 created judicial/administrative remedies for data and public information; Law 18,446 created the INDDHH as a legislative ombudsman with investigation, inspection, document-requisition, habeas-corpus/amparo and reporting powers | S1, S2, S17, S18 |
| RC-URY-26 | 2009 | Non-event | Law 18,485 replaced general party registration/legal-personality, campaign and permanent finance, reporting, audit and sanctions; Article 39 created an annual subsidy in twelve monthly payments to continuing parliamentary parties | S1, S2, S19 |
| RC-URY-27 | 2011 | Non-event | Law 18,806 changed the INDDHH's legislative-institutional character, autonomy, budget route, appointment and implementation rules | S1, S2, S18 |
| RC-URY-28 | 2014 | Non-event | Law 19,293 transferred direction of criminal investigation and public prosecution to the Fiscalía, changing the allocation of national investigative/prosecutorial authority; ordinary procedural components are not the basis | S1, S2, S20 |
| RC-URY-29 | 2015 | Non-event | Law 19,334 replaced Fiscalía de Corte y Procuraduría General with the decentralized Fiscalía General de la Nación, with separate legal personality, tenure and institutional autonomy | S1, S2, S20 |
| RC-URY-30 | 2017 | Non-event | Law 19,483 established Fiscalía General's organic institutional position, independence, appointment, tenure, personnel, budget and accountability rules | S1, S2, S20 |
| RC-URY-31 | 2019 | Non-event | Law 19,763 expanded INDDHH appointment, independence, personnel and incompatibility rules; Law 19,822 gave it a continuing disappeared-persons investigation and public-access mandate | S1, S2, S18 |

All other years have `regime_change = 0`. Multiple qualifying acts in a year
collapse into the one annual ID shown above.

## 3. Complete CCP disposition

| CCP year/event | Disposition |
|---|---|
| 1952 new, evntid 1048 | **Accepted — RC-URY-04:** replacement of national executive, legislative-checking, appointment and electoral-adjudication rules |
| 1966 new, evntid 1049 | **Date-corrected and accepted — RC-URY-07:** plebiscite in 1966, but official publication and entry into force in 1967 |
| 1976 amendment, evntid 1824 | **Accepted — RC-URY-09:** national election suspension, Council of the Nation and political proscriptions; Acts 3 and 5 are not needed |
| 1977 amendment, evntid 1825 | **Accepted — RC-URY-10:** electoral intervention, political eligibility and judicial-authority changes |
| 1979 amendment, evntid 1826 | **Excluded:** Act 9 reorganizes social-security principles, benefits and administration; no qualifying national political component identified |
| 1980 amendment, evntid 1827 | **Excluded:** the proposed Constitution was rejected. Act 10 supplied only the one-off threshold for that proposal and no durable general rule independent of the failed reform |
| 1981 amendment, evntid 1828 | **Accepted — RC-URY-11:** appointed legislative authority, presidential tenure and restored judicial independence |
| 1982 amendment, evntid 1829 | **CCP content excluded; separate statute accepted — RC-URY-12:** Act 13 concerns social security; Fundamental Law 2 independently qualifies |
| 1983 amendment, evntid 1830 | **Accepted — RC-URY-13:** direct national political-activity and electoral prohibitions |
| 1984 amendment, evntid 1831 | **Accepted — RC-URY-14:** party readmission, election call and scheduled restoration |
| 1985 reinstated, evntid 3111 | **Accepted — RC-URY-15:** effective restoration of the 1966 Constitution plus the new judiciary statute |
| 1989 amendment, evntid 1050 | **CCP content excluded; separate statutes accepted — RC-URY-17:** departmental/social-security reform is outside scope; Laws 16,017 and 16,103 independently qualify |
| 1994 amendment, evntid 1051 | **Accepted — RC-URY-18:** Article 43 constitutional amparo is a national judicial check |
| 1996 amendment, evntid 1052 | **Accepted — RC-URY-20:** national executive/party selection, second round and electoral-authority reform |
| 2004 amendment, evntid 3112 | **Excluded:** water/natural-resource and public-policy content; separate Law 17,787 makes the year positive as RC-URY-24 |

The **60 CCP non-event years** are 1945–1951, 1953–1965, 1967–1975, 1978,
1986–1988, 1990–1993, 1995, 1997–2003, and 2005–2019. Nineteen become positive
through official acts: 1946, 1947, 1950, 1954, 1957, 1967, 1973, 1988, 1995,
1998, 1999, 2003, 2004, 2008, 2009, 2011, 2014, 2015, 2017 and 2019. The other
**41 non-event years remain zero**. Together with the three excluded CCP-event
years, there are 44 zero years and 31 formal positive years.

## 4. Additional non-CCP candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1945 baseline institutions | Pre-period rules are the legal baseline, not redated into an artificial 1945 event |
| 1946 competing constitutional-reform projects | Failed proposals; Law 10,789 independently supplies RC-URY-01 |
| 1946 Laws 10,757 and 10,808 | Military organic administration, not a new national political access or checking rule |
| 1946 Law 10,783 on women's civil rights | Important civil-status reform without a direct new national political access or checking rule |
| 1948–1949 routine electoral and public administration | No qualifying general national act identified |
| 1951 plebiscite approving the future 1952 text | The formal promulgation belongs to 1952; no duplicate event |
| 1958 two constitutional-reform projects | Both failed; Law 12,561 only renews the amount of the 1954 fixed-grant mechanism and creates no new general rule |
| 1962 constitutional-reform project and election-party subsidy | Failed proposal and routine renewal of the fixed-grant model |
| 1966 plebiscite and two subsidy measures | The Constitution is coded in 1967; the subsidy provisions continue the 1954 model without a new general mechanism |
| 1968 and 1972 emergency declarations | Activation of existing emergency authority, not a new general rule |
| 1971 election and subsidy | Ordinary operation and renewal, not a new formal mechanism |
| 1974–1975 public administration and security measures | No new general national political rule identified beyond the 1973 order |
| 1978 non-event year | Routine administration of the military order; no new qualifying act identified |
| 1980 proposed Constitution and Act 10 | Rejected proposal plus one-off implementation, not a durable general rule |
| 1982 Act 13 | Social-security and pension content, expressly excluded; Fundamental Law 2 supplies RC-URY-12 |
| 1985 Law 15,737 | Amnesty/repatriation context collapses into the already positive restoration year; it is not a separate structural dimension |
| 1986 Law 15,848 on extinction of punitive pretension | Ordinary criminal responsibility/amnesty, not a new general national access or checking rule |
| 1987–1993 budget, military and public-administration measures | Appropriations and administration without a new national political rule; 1988 and 1989 rest on the specified statutes |
| 1989 constitutional amendment | Departmental government and social-security components do not qualify; separate electoral statutes control |
| 1994 Law 16,567 | Election-specific continuation of the 1989 contribution model, not a new general mechanism; RC-URY-18 instead rests on constitutional amparo |
| 1995–1997 implementation, appointments and elections | Operation of existing institutions; 1995 and 1996 rest on the identified statutes |
| 2000 and 2005 departmental/municipal party subsidies, including Law 17,830 | Local-office finance without a qualifying national political component; recurring local appropriations are not permanent national party integration |
| 2001–2002 financial-emergency and regulatory measures | Economic/fiscal policy, not national political authority |
| 2003 Commission for Peace | Specific transitional inquiry, not a new general national checking mechanism; Law 17,690 independently qualifies |
| 2004 water amendment | Policy/natural-resource content, excluded; Law 17,787 supplies RC-URY-24 |
| 2005–2007 budgets, procurement, archives and electoral-offence rules | Administration and ordinary criminal/procedural regulation without a new national access or checking rule |
| 2008 Law 18,401 on the Central Bank | Financial administration, not a new general political check; RC-URY-25 rests on Laws 18,331, 18,381 and 18,446 |
| 2009 municipal and electronic-document statutes, including Law 18,600 | Local government and technical legal-form administration; Law 18,485 supplies RC-URY-26 |
| 2009 proposed external-vote constitutional amendment | Failed proposal; no new franchise rule enacted |
| 2010 Decree 137/010 | Implementation/payment of Law 18,485, not another formal event; it is operative evidence for PS-URY-08 |
| 2011 Law 18,831 restoring punitive pretension | Ordinary criminal responsibility, not a general political rule; RC-URY-27 rests on Law 18,806 |
| 2012 TOCAF consolidation | Administrative consolidation, not a new general political rule; INDDHH installation is structural evidence only |
| 2013 public-employment statute | Routine administration without a new national access or checking rule |
| 2014 decentralization and citizen-participation law | Subnational government; RC-URY-28 rests on prosecutorial allocation |
| 2015–2016 Fiscalía implementation and appointments | Operation of Laws 19,293 and 19,334, not additional annual events |
| 2018 Law 19,654 on non-resident citizens | Declares existing citizenship/political rights and creates a study commission, but supplies no operative external-vote mechanism or new general selection rule |
| 2019 ordinary elections and alternation | Operation of existing rules; RC-URY-31 rests on Laws 19,763 and 19,822 |
| Ordinary elections, individual successions, court judgments and appointments throughout | Operate existing rules. Judgments and elections are used only as implementation evidence where expressly identified |

## 5. Accepted StructuralChange episodes

Each accepted pair uses different dimensions and satisfies
`effective_end_year - effective_start_year <= 2`. Seat totals and winners do not
supply any dimension.

### PS-URY-01 — process [1951,1952], principal year 1952

**Effective pair: (a) 1952 + (c) 1952. Confidence: medium-high. Direction: mixed —
collective executive authority together with durable two-party integration into
the state executive and autonomous bodies.**

- **(a) Separation/allocation of executive authority — anchor:** the 1952
  Constitution replaced the presidency with the nine-member Consejo Nacional de
  Gobierno and redesigned executive-legislative and budget relations (S3).
- **Effective evidence:** the new Constitution entered operation on 1 March 1952;
  the official Presidency roster identifies the first Council and its 1952–1955
  operation (S23).
- **(c) Party–state integration — anchor:** the same text constitutionally assigned
  six Council seats to the largest party and three to the runner-up, with parallel
  party allocations in autonomous-body directorates (S3). This is a durable
  organizational relationship, not a campaign subsidy.
- **Effective evidence:** the first Council actually governed under the
  majority/minority formula in 1952. Its operation demonstrates party integration
  independently of the change from a single to a collective executive (S23).

The episode uses (c), not (b): guaranteed executive places do not independently
establish changed independence of national legislative representation. **Review
alternative:** reject if constitutionally guaranteed multiparty executive quotas
are deemed outside party–state fusion; that would leave only dimension (a).

### PS-URY-02 — process [1966,1967], principal year 1967

**Effective pair: (a) 1967 + (c) 1967. Confidence: medium-high. Direction: mixed —
re-concentration in a presidency and termination of guaranteed party integration;
a five-year term also weakens rotation control.**

- **(a) Executive re-concentration — anchor:** the 1967 Constitution restored the
  presidency and urgent-consideration instruments (S3).
- **Effective evidence:** the text took effect on 15 February and the elected
  President assumed and exercised office on 1 March 1967 (S3, S23).
- **(c) End of party–state executive integration — anchor:** the presidential
  replacement terminated the 1952 six-to-three Council formula and its durable
  party quotas in national executive/autonomous appointments (S3).
- **Effective evidence:** the Council was replaced by the actually governing
  presidency in 1967; this is termination of the organizational relationship, not
  an election result (S23).

The five-year presidential term supplies additional (d) context, but is not needed
to establish the pair. The formal event is 1967 despite CCP's 1966 label.

### PS-URY-03 — process [1973,1973], principal year 1973

**Effective pair: (a) 1973 + (b) 1973. Confidence: high. Direction: negative —
legislative displacement and elimination of elected national representation.**

- **(a) Legislative concentration — anchor/evidence:** Decree 464/973 dissolved
  both chambers on 27 June and reassigned General Assembly functions to a Council
  of State. The chambers ceased operating (S6).
- **(b) Form of representation — anchor/evidence:** the same decree created an
  appointed Council of State in place of directly elected national representatives.
  Appointment and operation of that body replaced direct national representation
  in 1973 (S6).

Subnational dissolutions are not used. The two effects are distinct: displacement
of checking authority and appointed rather than elected representation.

### PS-URY-04 — process [1976,1976], principal year 1976

**Effective pair: (a) 1976 + (b) 1976. Confidence: high. Direction: negative —
further military appointment/control of national offices and broad political and
electoral exclusion.**

- **(a) Appointment and checking concentration — anchor:** Act 2 created the
  Council of the Nation to designate the President, Council of State and senior
  judicial/electoral authorities and to hear accusations against them (S7).
- **Effective evidence:** the Council actually designated the President in 1976,
  exercising the new national appointment capacity (S7).
- **(b) Political/electoral exclusion — anchor:** Act 1 suspended the scheduled
  national elections; Act 4 prohibited political activity for fifteen years for
  specified parties, candidates and other categories, including the vote for some
  (S7).
- **Effective evidence:** the elections did not occur and the general exclusions
  immediately governed political access and Electoral Court enforcement in 1976
  (S7).

This is a new pair, not persistence of 1973: a scheduled election was newly
cancelled, a fifteen-year eligibility regime began, and a new national appointment
body operated.

### PS-URY-05 — process [1981,1982], principal year 1982

**Effective pair: (a) 1981 + (b) 1982. Confidence: medium-high. Direction: mixed —
partial judicial restoration and controlled reopening of party representation.**

- **(a) Judicial checking restoration — anchor:** Act 12 repealed Act 8 and restored
  the Supreme Court, judicial independence and judicial appointment/tenure rules
  (S8).
- **Effective evidence:** it took effect the day after publication in November
  1981, with the existing Court continuing under the restored Supreme status and
  tenure rules (S8, S22).
- **(b) Party organization and candidate-choice representation — anchor:**
  Fundamental Law 2 supplied general party recognition, internal democratic
  organization and candidate selection, and called internal elections (S9).
- **Effective evidence:** on **28 November 1982**, the Colorado, Nacional and
  Unión Cívica parties actually elected their national and departmental organs
  under Electoral Court administration. Candidate choice operated through party
  organs rather than the previous suspended system (S9).

The direction is only partial: the Frente Amplio remained proscribed. The code
rests on a real new candidate-selection mechanism, not a claim of full opposition
admission. **Alternative:** reject if restricted three-party internal competition
is considered insufficient independence of representation; the episode would then
leave only judicial dimension (a).

### PS-URY-06 — process [1984,1985], principal year 1985

**Effective pair: (b) 1984 + (a) 1985. Confidence: high. Direction: positive —
opposition readmission followed by restoration of elected legislative authority.**

- **(b) Opposition/readmitted representation — anchors:** Acts 16–18 lifted
  proscriptions and recognized parties; Act 19 repealed the 1976 election
  suspension and called national elections (S10).
- **Effective evidence:** Colorado, Nacional, Frente Amplio and other parties
  contested the **25 November 1984** national election under Electoral Court
  administration (S10).
- **(a) Legislative/separation restoration — anchor:** Act 19 and the 1966
  Constitution restored the elected chambers and presidency (S10).
- **Effective evidence:** the General Assembly installed on **15 February 1985**
  and the elected President took office on **1 March 1985**, ending Council of
  State legislative displacement (S10, S11).

Election results and alternation are corroboration only. The two dimensions are
operative readmission in 1984 and actual legislative restoration in 1985.

### PS-URY-07 — process [1996,1999], principal year 1999

**Effective pair: (a) 1999 + (b) 1999. Confidence: medium-high. Direction: positive —
new independent electoral administration of party selection and changed
candidate/party dependence.**

- **(a) Electoral administration/adjudication — anchors:** the 1996 reform gave
  the Electoral Court responsibility for organizing and supervising party
  primaries and proclaiming party authorities/candidates; Law 17,063 supplied the
  general implementing jurisdiction (S14).
- **Effective evidence:** the Court organized and supervised the first national
  party primaries on **25 April 1999**, actually exercising the new authority (S14).
- **(b) Candidate-choice and party dependence — anchors:** the reform required one
  presidential candidate per party chosen in mandatory internal elections, ending
  multiple presidential candidates of one party in the general election and
  changing the candidate-selection relationship (S3, S14).
- **Effective evidence:** parties actually selected their single presidential
  candidates in the April 1999 primaries (S14).

The Court's membership was renewed shortly **before** the 1996 plebiscite under
the old rules, so no fictitious 1997 reconstitution is used. Both dimensions rest
on new operative capacities in 1999. The 1998 publicity statute is additional
formal context, not a third dimension.

### PS-URY-08 — process [2008,2010], principal year 2010

**Effective pair: (a) 2008 + (c) 2010. Confidence: medium-high. Direction: mixed —
new judicial/data checking and durable multiparty integration into public finance.**

- **(a) Judicial/information checking — anchors:** Laws 18,331 and 18,381 created
  habeas-data and public-information remedies against public authorities and other
  covered bodies (S17).
- **Effective evidence:** courts applied the new data-remedy by 2009. Sentencia 120
  of the Fifth Civil Appeals Tribunal addressed habeas data against the Central
  Bank, and the official data-protection register records the operating remedy and
  resulting data-correction/deletion litigation (S17). The changed capacity is the
  new remedy; the judgments are implementation evidence rather than new formal
  events.
- **(c) Permanent party–state finance — anchor:** Law 18,485 Article 39 created an
  annual rule-based subsidy to continuing parties with parliamentary
  representation, paid in twelve monthly installments and reserved at least 20% for
  ordinary party functioning (S19).
- **Effective evidence:** Decree 137/010 set the payment machinery and required the
  period through 14 February 2010 to be paid as a lump sum in **April 2010**. The
  mechanism therefore entered an actual payment cycle in 2010, with Corte Electoral
  reporting and recurring annual accounts (S19).
- **Durable-integration finding:** beneficiaries were permanent party
  organizations, support concerned ordinary operation, entitlement was rule-based
  and recurring, and actual payments/audit occurred. It was not a one-off campaign
  reimbursement. Direction is mixed: transparent multiparty support also creates
  durable dependence on state finance.

**Alternative endpoint 2012:** if the 2008 remedies are treated merely as routine
adjudication, the episode fails at 2010; the permanent-finance change could instead
pair with the INDDHH's installation on 22 June 2012, yielding (c) 2010 + (a) 2012.
The principal coding treats the newly created judicial remedy itself as the changed
capacity and therefore uses the earlier, fully documented 2008 + 2010 pair.

## 6. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1951 | Electoral, Electoral Court and checking statutes; failed 1946 reform | At most one new effective dimension (a). Party campaign support is not permanent-organizational (c), and failed proposals supply none |
| 1954–1958 | Fixed campaign grants, external audit, failed 1958 reforms | Election-specific subsidy fails permanent integration; audit remains (a); no second dimension |
| 1962–1966 | Failed reform, campaign renewals, 1966 plebiscite | No operative pair before the 1967 replacement; recurring campaign finance is not (c) |
| 1968–1972 | Emergency activations, 1971 election and subsidy | Existing emergency authority and ordinary operation, not new dimensions |
| 1974–1975 | Military administration | No new distinct second dimension established |
| 1977 | Electoral intervention, judicial subordination and public-employment purge | New checking/concentration (a), but the employment purge does not independently establish representation or party–state integration; the 1976 pair cannot be reused through persistence |
| 1978–1981 | Act 9 social security, rejected 1980 Constitution, Act 11 Council and Act 12 judiciary | 1979/1980 fail the political-content test. Act 12 supplies (a), but the new party-representation dimension operates only in 1982, completing PS-URY-05 |
| 1983–1984 | New political bans followed by readmission | 1983 supplies exclusion (b); 1984 readmission is new (b), but restored legislative checking begins only in 1985. No separate 1983 or 1984 threshold |
| 1986–1988 | Caducidad and statutory amparo | Criminal amnesty is outside scope. Amparo is (a) only; campaign subsidies are not permanent (c) |
| 1989–1995 | Departmental reform, amparo, parliamentary inquiries, election subsidies | 1989 reform has no national structural dimension; amparo and inquiries remain (a); recurring campaign finance is not permanent (c) |
| 1996–1998 text-only combinations | Primaries, second round, Electoral Court composition, audit and publicity | Formal text cannot substitute for operation. PS-URY-07 waits for the new authority and candidate-selection rules to operate in 1999; the Court was not reconstituted under the new selection rule in 1997 |
| 2000–2007 | Primary timetable, local/national campaign finance, emergency economic measures, electoral offences | Routine implementation, local subsidy and campaign finance fail the relevant tests; no different new effective pair |
| 2008–2010 | Habeas data/access to information and permanent party finance | These jointly form PS-URY-08. Access to information is not relabelled as another dimension independent of the same (a) checking change |
| 2010–2012 | Permanent-party payments and INDDHH installation in June 2012 | The 2010 (c) change cannot be reused to manufacture another rolling episode; INDDHH supplies only new (a) by 2012. It is retained solely as the stated alternative to PS-URY-08 |
| 2013–2017 | Prosecutorial transfer, decentralized Fiscalía and Organic Fiscalía | Repeated institutional checking remains (a); no second new dimension demonstrated |
| 2018–2019 | Interpretive residence act, INDDHH amendments and investigation mandate | No operative external-vote mechanism; new INDDHH checking remains (a); no second dimension |
| Elections and alternation throughout | 1954, 1958, 1962, 1966, 1971, 1984, 1989, 1994, 1999, 2004, 2009, 2014, 2019 | Corroborate implementation only where expressly used; ordinary elections and government turnover are not structural dimensions |

All remaining windows have at most one supported new dimension, only formal or
unimplemented text, the same dimension relabelled, local content, or persistence
of an earlier change.

## 7. Annual-file construction and interpretation

The URY rows in `data_clean/regime_structural.csv` have exactly 75 ordered rows
from 1945 through 2019 and the six required columns:

- `regime_change = 1` for RC-URY-01 through RC-URY-31, otherwise 0;
- `structural_change = 1` only in the eight principal years;
- `regime_event_id` contains the sequential annual formal ID and is empty in
  formal-zero years;
- `structural_episode_id` appears only in the principal threshold year and is
  empty elsewhere;
- multiple acts in a year collapse into one formal ID.

Thus 2010 has an effective structural episode without a new general formal act,
while 1966 is zero because the replacement Constitution was published and took
effect in 1967. The 1979, 1980, and 2004 CCP entries are excluded on actual
content, while 1982, 1989, and 2004 remain positive through separate statutes.
The series records formal national rules and effective changes in specified
power dimensions, not democracy scores or institutional completion.

### Review-sensitive judgments

1. PS-URY-01 and PS-URY-02 treat guaranteed party quotas in the national executive
   as dimension (c), not as seat arithmetic or dimension (b). A reviewer rejecting
   that application would remove PS-URY-01 and require another pair for PS-URY-02.
2. PS-URY-04 requires genuinely new military-order changes rather than
   persistence of 1973: the separate 1976 election/proscription regime and new
   Council of the Nation are the evidence. The 1977 judicial/employment changes
   are rejected as a structural episode because they do not supply a second
   different dimension.
3. PS-URY-05 uses controlled three-party internal competition. Its direction and
   confidence expressly record the Frente Amplio's continuing exclusion.
4. PS-URY-07 uses two distinct 1999 effects: Electoral Court administration of
   primaries and the single-candidate selection relationship. It does not infer a
   new Court composition in 1997.
5. PS-URY-08 treats habeas data as a new checking capacity and permanent party
   finance as durable organizational integration. The alternative principal year
   2012 substitutes INDDHH installation if the 2008 remedy is rejected as merely
   routine adjudication.

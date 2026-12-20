# Bolivia Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review; canonical rows merged.** The annual rows
are in `data_clean/regime_structural.csv`. Bolivia is one continuous panel country
throughout the 1938, 1945, 1947, 1961, 1967 and 2009 constitutional orders,
the civil/military and other de facto orders, provisional governments, democratic
restorations and constituent processes. A coup or a replacement constitution changes
the national legal order, not the BOL identifier. No economic outcome, V-Dem, Polity
or CHISOLS classification was used. Elections and alternation are used only as
operative evidence where expressly stated.

## Result

- `RegimeChange = 1` in **41 country-years**: 1945, 1947, 1951, 1952, 1956,
  1961, 1964–1967, 1969, 1974, 1977, 1979, 1980, 1986, 1990–1994,
  1996–2006, 2008–2013, and 2016–2018. The sequential ledger below is controlling;
  1995 and 2007 are zero despite those ranges.
- `StructuralChange = 1` in **12 principal years**: **1951, 1956, 1966, 1974,
  1979, 1980, 1982, 1997, 2000, 2008, 2009 and 2019**.
- CCP has exactly **75 BOL chronology rows**: five new constitutions, five amendments,
  one reinstatement and 64 non-events. Eight CCP events qualify directly on their
  constitutional content; 2002 and 2005 are positive through separate statutes rather
  than independent acceptance of the CCP-recorded amendment content; 1968 is excluded.
  Thirty-one CCP non-event years
  qualify through separate official acts. No CCP event requires a year correction.
- Formal dates are promulgation or the instrument's prescribed formal entry into force.
  Operative dates are separate. Thus the 1994 constitutional reform remains a 1994
  formal event, the mixed electoral system first operated in 1997, the Constitutional
  Tribunal began deciding cases in 1999, ordinary party finance began operating in
  2000, and the departmental constitutional chambers began work in 2019.

## Named source register

S1 and S2 were screened for every BOL row in 1945–2019. S2 was read with
`pandas.read_stata(..., convert_categoricals=False)`. S2 has no coded content for the
1945 and 1964 rows and marks the 1968 row imputed from the 1967 constitution; the legal
instruments below therefore decide content. LexiVox and Derechoteca are used as
primary-text reproductions where their pages reproduce the Gazeta text, and official
Gazeta/institutional links are supplied where available.

- **S1 — CCP Chronology v6, Bolivia rows:** local
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
  COW code 145, 75 rows in the coding window.
- **S2 — CCP Content v3, Bolivia rows:** local
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
- **S3 — Constitutional texts and promulgation record:** [Gazeta, 1945 Constitution](https://gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/56155);
  [1945 primary text](https://www.lexivox.org/norms/BO-CPE-19451124.html);
  [Gazeta, 1947 reforms](https://gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/49551);
  [1947 primary text](https://www.lexivox.org/norms/BO-CPE-19471126.html);
  [Stanford catalogue, 1961 Constitution promulgated 4 August](https://searchworks.stanford.edu/view/622592);
  [Gazeta, consolidated 1967 Constitution and reform record](https://gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/17029);
  [1967 primary text](https://www.lexivox.org/norms/BO-CPE-19670202.html);
  [Gazeta, 2009 Constitution](https://gacetaoficialdebolivia.gob.bo/app/webroot/archivos/CONSTITUCION.pdf);
  [OAS, 2009 Constitution](https://www.oas.org/dil/esp/constitucion_bolivia.pdf).
- **S4 — 1951–1959 political and electoral instruments:** [Decree-Law 2560/1951, Junta powers and termination of congressional mandates](https://www.lexivox.org/norms/BO-DL-2560.html);
  [Decree-Law 3128/1952, universal suffrage](https://www.derechoteca.com/gacetabolivia/decreto-supremo-3128-del-21-julio-1952);
  [Decree 4315/1956, Electoral Statute](https://www.derechoteca.com/gacetabolivia/decreto-supremo-4315-del-09-febrero-1956);
  [Gazeta PDF of Decree 4315](https://gacetaoficialdebolivia.gob.bo/normas/descargarPdf/54280);
  [Law of 26 December 1959 elevating Decree 4315 to law](https://www.lexivox.org/norms/BO-L-19591226-4.xhtml).
- **S5 — 1964–1969 constitutional and electoral orders:** [Gazeta, Decree-Law 6949/1964](https://gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/1581);
  [Gazeta, Decree-Law 7409/1965 reciting the 1964 order and constituent authority](https://gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/2047);
  [Decree-Law 7137/1965, Electoral Law](https://www.derechoteca.com/gacetabolivia/decreto-ley-7137-del-30-abril-1965);
  [Decree-Law 7490/1966, electoral reforms](https://www.derechoteca.com/gacetabolivia/decreto-ley-7490-del-27-enero-1966);
  [Law 314/1966, interim constitutional order](https://www.lexivox.org/norms/BO-L-314.html);
  [Decree 8947/1969, Constitution subordinated to the revolutionary mandate and decrees](https://www.derechoteca.com/legal-tech-bolivia-bo-d-lex-norma/decreto-supremo-8947-del-06-octubre-1969).
- **S6 — 1974–1980 governing, electoral and audit instruments:** [Decree-Law 11947/1974, government statute](https://www.derechoteca.com/gacetabolivia/decreto-ley-11947-del-09-noviembre-1974);
  [Decree-Law 11949/1974, recess of every political party/alliance](https://www.derechoteca.com/gacetabolivia/decreto-ley-11949-del-09-noviembre-1974);
  [Gazeta edition containing both November 1974 decrees](http://www.gacetaoficialdebolivia.gob.bo/edicions/view/749);
  [Decree-Law 14933/1977, Organic Comptroller Law](https://www.lexivox.org/norms/BO-L-DL14933A.html);
  [Decree-Law 15160/1977, national/constituent election](https://www.derechoteca.com/gacetabolivia/decreto-ley-15160-del-01-diciembre-1977);
  [Decree-Law 16095/1979, electoral reform](https://www.derechoteca.com/gacetabolivia/decreto-supremo-16095-del-11-enero-1979);
  [1980 Electoral Law, text signed and promulgated 28 March 1980](https://www.lexivox.org/norms/BO-L-531A.xhtml);
  [Law 514/1980, additional electoral rules](https://www.lexivox.org/norms/BO-L-514.html).
- **S7 — 1986–1993 electoral, registry and audit statutes:** [Law 857/1986](https://www.lexivox.org/norms/BO-L-857.html);
  [Law 1178/1990, SAFCO and external governmental audit](https://www.lexivox.org/norms/BO-L-1178.html);
  [Law 1246/1991, Electoral Law](https://www.lexivox.org/norms/BO-L-1246.html);
  [Law 1367/1992, transfer of Civil Registry direction/assets/budget to electoral courts](https://www.lexivox.org/norms/BO-L-1367.html);
  [Law 1453/1993, impartial electoral courts and national electoral authority](https://www.lexivox.org/norms/BO-L-1453.html);
  [Law 1500/1993, technical registration changes](https://www.lexivox.org/norms/BO-L-1500.html).
- **S8 — 1994–2000 constitutional adjudication, judicial governance and Ombudsman:** [Law 1585/1994](https://www.lexivox.org/norms/BO-L-1585.xhtml);
  [Gazeta consolidated 1967/1994 text](http://www.gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/17029);
  [Law 1817/1997, Council of the Judiciary](https://www.lexivox.org/norms/BO-L-1817.html);
  [Law 1818/1997, Ombudsman](https://www.lexivox.org/norms/BO-L-1818.html);
  [Law 1836/1998, Constitutional Tribunal](https://www.lexivox.org/norms/BO-L-1836.html);
  [Law 1979/1999, shortened vacatio legis](https://www.lexivox.org/norms/BO-L-1979.html);
  [Law 2087/2000, Tribunal substitutes and accession](https://www.lexivox.org/norms/BO-L-2087.html);
  [Defensoría, first Ombudsman took office 31 March 1998](https://www.defensoria.gob.bo/noticias/bolivia-tardo-seis-anyos-en-implementar-su-defensoria-del-pueblo-y-en-elegir-a-su-primera-titular).
- **S9 — 1996–2004 electoral and party statutes:** [Law 1704/1996, mixed-member national selection](https://www.lexivox.org/norms/BO-L-1704.html);
  [Gazeta PDF, Law 1779/1997](https://gacetaoficialdebolivia.gob.bo/normas/descargarPdf/22166);
  [Law 1779/1997 primary text](https://www.lexivox.org/norms/BO-L-1779.html);
  [Law 1983/1999, Political Parties Law](https://www.lexivox.org/norms/BO-L-1983.html);
  [Law 1984/1999, Electoral Code](https://www.lexivox.org/norms/BO-L-1984.html);
  [Law 2232/2001, electoral-court composition and discipline](https://www.lexivox.org/norms/BO-L-2232.html);
  [Law 2282/2001, national electoral/candidacy rules](https://www.lexivox.org/norms/BO-L-2282.html);
  [Law 2346/2002, Electoral Code amendments](https://www.lexivox.org/norms/BO-L-2346.html);
  [Law 2771/2004, citizen groups and Indigenous peoples](https://www.lexivox.org/norms/BO-L-2771.html);
  [Law 2802/2004, electoral-code reform](https://www.lexivox.org/norms/BO-L-2802.html).
- **S10 — 2001–2005 prosecutorial, accountability and constitutional acts:** [Law 2175/2001, Organic Public Ministry](https://www.lexivox.org/norms/BO-L-2175.html);
  [Law 2410/2002, declaration of need and proposed constitutional text](https://www.lexivox.org/norms/BO-L-2410.html);
  [Law 2411/2002, high-official responsibility trials](https://www.lexivox.org/norms/BO-L-2411.html);
  [Law 2445/2003, replacement responsibility-trial regime](https://www.lexivox.org/norms/BO-L-2445.html);
  [Law 2631/2004, constitutional reform](https://www.lexivox.org/norms/BO-L-2631.html);
  [Law 2769/2004, Referendum Law](https://www.lexivox.org/norms/BO-L-2769.html);
  [Law 3091/2005, election of a Constituent Assembly](https://www.lexivox.org/norms/BO-L-3091.html).
- **S11 — Constituent, recall and party-finance acts:** [Law 3364/2006, sovereign elected Constituent Assembly](https://www.lexivox.org/norms/BO-L-3364.html);
  [Law 3792/2007, modification of the Assembly's sessions](https://www.lexivox.org/norms/BO-L-3792.html);
  [Gazeta, Law 3850/2008, incumbent-specific recall](https://gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/263);
  [Law 3850 primary text](https://www.lexivox.org/norms/BO-L-3850.html);
  [Law 3925/2008, elimination of state party finance in electoral and non-electoral years](https://www.lexivox.org/norms/BO-L-3925.html);
  [OAS observation report, recall operated 10 August 2008](https://www.oas.org/EOMDatabase/GetFileA.aspx?id=173-226-5-0).
- **S12 — 2009 transition and electoral operation:** [Law 4021/2009, Transitional Electoral Regime](https://www.lexivox.org/norms/BO-L-4021.html);
  [OEP, 2009 general-election record](https://web.oep.org.bo/informacion-publica/elecciones-generales-2009/);
  [OEP Atlas, special Indigenous constituency results](https://web.oep.org.bo/wp-content/uploads/2017/03/Atlas_Electoral_tomo-I_Cap_IV.pdf);
  [OEP institutional history, OEP as fourth organ of public power](https://web.oep.org.bo/institucional/historia/).
- **S13 — 2010–2013 institutional statutes:** [Law 018/2010, Electoral Organ](https://www.lexivox.org/norms/BO-L-N18.html);
  [Law 025/2010, Judicial Organ](https://www.lexivox.org/norms/BO-L-N25.html);
  [OEP, Law 026/2010, Electoral Regime](https://www.oep.org.bo/wp-content/uploads/2019/07/LEY_026.pdf);
  [Law 027/2010, Plurinational Constitutional Tribunal](https://tcpbolivia.bo/wp-content/uploads/2021/08/ley027.pdf);
  [Law 125/2011, judicial-election eligibility](https://www.lexivox.org/norms/BO-L-N125.html);
  [Law 243/2012, political harassment/violence against women](https://www.lexivox.org/norms/BO-L-N243.html);
  [Law 254/2012, Constitutional Procedural Code](https://www.lexivox.org/norms/BO-L-N254.html);
  [Gazeta, Law 260/2012, Organic Public Ministry](http://www.gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/140053);
  [Gazeta, Law 381/2013, Application of Norms](http://www.gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/141961).
- **S14 — 2014–2019 statutes and party rules:** [Law 575/2014, election-call periods](https://www.lexivox.org/norms/BO-L-N575.html);
  [Gazeta, Law 870/2016, Ombudsman](http://www.gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/154277);
  [Law 929/2017, judicial/constitutional/electoral selection](https://www.lexivox.org/norms/BO-L-N929.html);
  [Gazeta, Law 1066/2018, overseas registration and voting](https://gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/158062);
  [Gazeta, Law 1096/2018, Political Organizations](http://www.gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/158869);
  [Law 1096 primary text](https://www.lexivox.org/norms/BO-L-N1096.html);
  [TCP, Law 1104/2018, departmental constitutional chambers](https://tcpbolivia.bo/wp-content/uploads/2025/04/LEY-1104.pdf);
  [Law 1139/2018, constitutional-procedure and chamber amendments](https://www.lexivox.org/norms/BO-L-N1139.html);
  [Law 1160/2019, election-call periods](https://www.lexivox.org/norms/BO-L-N1160.html).
- **S15 — Electoral institutional operation:** [OEP, sixty-year institutional history](https://web.oep.org.bo/institucional-institucional/institucionalidad-electoral-boliviana-60-anos-de-historia/);
  [Romero Ballivián, *Medio siglo de historia del organismo electoral de Bolivia*](https://www.redalyc.org/pdf/308/30811731005.pdf);
  [OEP, 1982 constitutional-restoration chronicle](https://sisin.oep.org.bo/medios_digitales/110726/detalle);
  [IPU, 1997 parliamentary election](http://archive.ipu.org/parline-e/reports/arc/2037_97.htm).
- **S16 — Party regulation and finance operation:** [Lazarte, *Regulación jurídica de los partidos políticos en Bolivia*](https://pdba.georgetown.edu/Parties/Bolivia/Leyes/regulacionjuridica.pdf);
  [Romero Ballivián, *La corta y sobresaltada historia del financiamiento público a los partidos en Bolivia*](https://revistas.onpe.gob.pe/index.php/elecciones/article/download/120/118);
  [UNAM/IDEA financing chapter, ordinary-activity finance applied from 2000](https://archivos.juridicas.unam.mx/www/bjv/libros/4/1593/25.pdf);
  [EU 2009 observation statement recording elimination of public finance under Law 3925](https://aceproject.org/ero-en/regions/americas/BO/bolivia-preliminary-statement-general-elections-1/at_download/file).
- **S17 — Constitutional and judicial implementation:** [Rivera Santiváñez, political-institutional evolution, including magistrates' August 1998 installation and jurisdiction from 1 June 1999](http://www.scielo.cl/scielo.php?script=sci_arttext&pid=S0718-52002008000100007);
  [Saavedra Mogro, judicial reforms 1991–2017, including October 2011 judicial election](https://www.scielo.org.bo/scielo.php?script=sci_arttext&pid=S2413-28102017000100008);
  [TCP 2012 judgments](https://www.gacetaoficialdebolivia.gob.bo/normas/listadonor/16).
- **S18 — Military/de facto operation and restoration:** [IACHR, 1981 country report, political-rights chapter](https://cidh.oas.org/countryrep/bolivia81sp/Capitulo4.htm);
  [IACHR, constitutional/system chapter](https://cidh.oas.org/countryrep/bolivia81sp/Capitulo1.htm).
- **S19 — 2019 constitutional-chamber operation:** [TSJ/TCP joint appointment and February 2019 installation record](https://tsj.bo/wp-content/uploads/2019/11/boletin-informativo-enero-febrero-2019-min.pdf);
  [TCP operating rules adopted 18 February 2019](https://tcpbolivia.bo/2019/02/20/tcp-de-bolivia-firma-acuerdo-jurisdiccional-sobre-normas-generales-para-el-funcionamiento-de-las-salas-constitucionales-en-los-tdj/);
  [SCP 0586/2019-S2 reviewing a La Paz constitutional-chamber judgment of 26 February](https://jurisprudenciaconstitucional.com/resolucion/40276-sentencia-constitucional-plurinacional-0586-2019-s2).
- **S20 — 2017–2019 continuity-control operation:** [SCP 0084/2017, full text](https://jurisprudenciaconstitucional.com/resolucion/16361-sentencia-constitucional-plurinacional-0084-2017);
  [TSE's December 2018 application to future elections](https://www.opinion.com.bo/articulo/el-pais/tse-afirma-repostulaci-oacute-n-indefinida-es-plenamente-aplicable-2019-m-aacute-s-procesos/20181210191600634938.html);
  [OEP, official 2019 primary process and results](https://web.oep.org.bo/elecciones-primarias-2019/);
  [OEP, 2019 general-election record](https://web.oep.org.bo/elecciones-generales-2019/).

## 1. National scope, continuity and formal dating

The pre-period baseline is the 1938 Constitution as displaced by the 1943 Junta. The
1945 Constitution expressly abrogated the 1938 text; the 1947 text then replaced the
1945 order. The 1961 Constitution followed the 1952 revolution and universal suffrage.
Decree-Law 6949/1964 declared the 1945 text with the 1947 reforms in force while
preserving mine nationalization, agrarian/education reform and universal suffrage. The
1966–1967 Constituent Assembly and the 1967 Constitution continued the same national
series. Decree 8947/1969, the 1974 government statute, the 1980 Junta instruments and
the restoration acts all subordinated or restored constitutional authority within that
same Bolivian order. The 2006–2009 constituent process and the 2009 Constitution are
also events within BOL, not the creation of a new panel country.

Formal acceptance requires a general national rule governing political access, party
competition/finance, national executive/legislative selection or tenure, or national
institutional authority/checks. National electoral administration, civil-registry
authority insofar as it supports the electoral roll, constitutional adjudication,
judicial appointment/discipline, high-official responsibility, Ombudsman and external
public audit qualify. De facto decree-laws and restricted constitutional revivals are
formal acts when they actually allocate national governing authority.

Municipal/departmental autonomy and offices, economic/social policy, mine
nationalization, agrarian reform, education, ordinary criminal/civil/administrative
procedure, routine agency organization, individual appointments, election annulments,
and election-date/notice changes do not qualify by themselves. A mixed act qualifies
through a national component. One-off calls and implementation do not qualify merely
because they concern a national election; Law 3364 is accepted because it creates and
empowers an elected sovereign national constituent body, while Law 3850 is excluded
from the formal ledger because its questions and thresholds are tailored to named
incumbents. Law 3850's actual operation is nevertheless relevant to effective control
of rulers.

## 2. Accepted formal-event ledger

For CCP events, S1/S2 supply the catalogue event and the official/primary legal source
supplies content. “Non-event” expressly means that CCP has no qualifying constitutional
event in that year and the separate official act supplies the formal event.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-BOL-01 | 1945 | New, evntid 115 | 24 November Constitution: national legislature/executive selection, tenure, legislative scrutiny, ministerial responsibility and interbranch authority; municipal female suffrage is not the basis | S1, S2, S3 |
| RC-BOL-02 | 1947 | New, evntid 116 | 26 November replacement Constitution: national citizenship, Congress, presidency, selection/tenure, ministerial responsibility and judicial/legislative authority | S1, S2, S3 |
| RC-BOL-03 | 1951 | Non-event | Decree-Law 2560 established the Junta with inherent public powers and declared national senatorial/deputy mandates terminated and the May elections without effect | S1, S2, S4 |
| RC-BOL-04 | 1952 | Non-event | Decree-Law 3128 replaced restricted male/literate/propertied suffrage with universal national voting rights for men and women regardless of instruction or income | S1, S2, S4, S15 |
| RC-BOL-05 | 1956 | Non-event | Decree 4315 created the national electoral courts, general party recognition/competition and party-based national candidacy, and supplied general selection rules for the first universal-suffrage election | S1, S2, S4, S15 |
| RC-BOL-06 | 1961 | New, evntid 117 | 4 August Constitution: universal suffrage, party-based popular representation, national executive/legislative selection and tenure, and national institutional authority | S1, S2, S3, S16 |
| RC-BOL-07 | 1964 | Reinstated, evntid 2032 | Decree-Law 6949 replaced the 1961 baseline with the 1945/1947 order plus revolutionary social conquests and universal suffrage under the Junta; it changed the general national constitutional allocation | S1, S2, S3, S5 |
| RC-BOL-08 | 1965 | Non-event | Decree-Law 7137 promulgated a replacement Electoral Law and associated general national party/candidate/selection rules after consultation with political parties | S1, S2, S5 |
| RC-BOL-09 | 1966 | Non-event | Decree-Law 7490 substantively amended national electoral/party rules; Law 314 supplied the interim constitutional basis and constituent-congressional authority | S1, S2, S5 |
| RC-BOL-10 | 1967 | New, evntid 118 | 2 February Constitution: national presidency/Congress, parties, direct universal selection, judicial and emergency/checking authority | S1, S2, S3 |
| RC-BOL-11 | 1969 | Non-event | Decree 8947 kept the 1967 Constitution only insofar as compatible with the Armed Forces' revolutionary mandate and government decrees, formally subordinating ordinary constitutional authority | S1, S2, S5 |
| RC-BOL-12 | 1974 | Non-event | Decree-Law 11947 instituted a government statute and restricted constitutional authority; Decree-Law 11949 placed every national party, alliance and political front in recess | S1, S2, S6, S18 |
| RC-BOL-13 | 1977 | Non-event | Decree-Law 14933 created an autonomous national Comptroller with fiscal investigation, documentary requisition, administrative responsibility and coactive jurisdiction; Decree-Law 15160 also vested the elected national representatives with constituent authority | S1, S2, S6 |
| RC-BOL-14 | 1979 | Non-event | Decree-Law 16095 amended the general Electoral Law, including national electoral-court and national deputy apportionment/selection rules | S1, S2, S6 |
| RC-BOL-15 | 1980 | Non-event | The 28 March Electoral Law replaced national electoral jurisdiction, party and selection rules; the July/September Junta proclamation and Decrees 17607–17608 subordinated the Constitution and created the Junta/CONAL legislative order | S1, S2, S6, S18 |
| RC-BOL-16 | 1986 | Non-event | Law 857 replaced national party-recognition, electoral-court composition/tenure, national seat-allocation and candidacy rules | S1, S2, S7 |
| RC-BOL-17 | 1990 | Non-event | Law 1178 established national external governmental audit, internal/external control, public-office responsibility and Comptroller powers over all branches and public entities | S1, S2, S7 |
| RC-BOL-18 | 1991 | Non-event | Law 1246 replaced the Electoral Law, transferred national electoral administration/adjudication to impartial courts, adopted preclusion and general national party/candidacy/selection rules | S1, S2, S7, S15 |
| RC-BOL-19 | 1992 | Non-event | Law 1367 transferred Civil Registry direction, officials, assets, records, revenue and budget from executive control to the national/departmental electoral courts, directly supporting the national electoral roll | S1, S2, S7, S15 |
| RC-BOL-20 | 1993 | Non-event | Law 1453 recast impartial electoral-court appointment and national electoral adjudication/audit; Law 1500's registration mechanics are not the basis | S1, S2, S7 |
| RC-BOL-21 | 1994 | Amendment, evntid 119 | Law 1585 introduced five-year executive/legislative terms, mixed uninominal/plurinominal deputy selection, a Constitutional Tribunal, Judicial Council, Ombudsman, Public Ministry and national legislative checking | S1, S2, S3, S8 |
| RC-BOL-22 | 1996 | Non-event | Law 1704 implemented mixed national selection: 68 direct single-member deputy districts, two votes, a 3% list barrier and national seat-allocation/candidacy rules | S1, S2, S9 |
| RC-BOL-23 | 1997 | Non-event | Law 1779 changed national party registration, finance, candidate quotas and parliamentary ethics/mandate loss; Law 1817 transferred judicial nomination/administration/discipline to the Council; Law 1818 organized the Ombudsman | S1, S2, S8, S9 |
| RC-BOL-24 | 1998 | Non-event | Law 1836 organized independent nationwide constitutional adjudication, abstract/incidental review, interbranch conflicts, binding interpretation and tutelary review | S1, S2, S8 |
| RC-BOL-25 | 1999 | Non-event | Law 1983 replaced national party recognition, internal democracy, candidacy, finance and extinction rules, including ordinary non-election support; Law 1984 replaced the national Electoral Code; Law 1979 adjusted Tribunal implementation | S1, S2, S8, S9, S16 |
| RC-BOL-26 | 2000 | Non-event | Law 2087 changed Constitutional Tribunal substitute magistrates' replacement, accession to titular office, tenure-related duties and decision participation | S1, S2, S8 |
| RC-BOL-27 | 2001 | Non-event | Law 2175 organized an independent national Public Ministry; Laws 2232 and 2282 changed national electoral-court appointment/discipline, electoral adjudication, candidacy and selection | S1, S2, S9, S10 |
| RC-BOL-28 | 2002 | CCP proposed amendment excluded; separate statutes accepted | Law 2410 was a declaration/proposed future text, not the operative 2004 reform. Law 2411 replaced general presidential/vice-presidential/ministerial responsibility-trial rules; Law 2346 separately amended the Electoral Code | S1, S2, S9, S10 |
| RC-BOL-29 | 2003 | Non-event | Law 2445 replaced the national high-official responsibility regime, adding bribery/cohecho and new prosecutorial/congressional/Supreme Court procedure | S1, S2, S10 |
| RC-BOL-30 | 2004 | Amendment, evntid 2034, plus statutes | Law 2631 created national citizen legislative initiative, referendum/constituent routes, direct candidacy by citizen groups/Indigenous peoples and new checking rules; Laws 2769, 2771 and 2802 supplied general implementing mechanisms | S1, S2, S3, S9, S10 |
| RC-BOL-31 | 2005 | CCP amendment accepted through separate constituent/electoral acts | Law 3091 required election of a national Constituent Assembly; Law 3089 rejected the unimplemented 2002 proposal, while associated electoral changes supplied general national selection rules | S1, S2, S3, S10 |
| RC-BOL-32 | 2006 | Non-event | Law 3364 created an elected, independent and sovereign national Constituent Assembly, defined 255 national representative mandates, territorial/departmental selection, eligibility, replacement and constitutional-referendum authority | S1, S2, S11 |
| RC-BOL-33 | 2008 | Non-event | Law 3925 abolished general public financing for parties/citizen groups/Indigenous peoples in both electoral and non-electoral years; Law 3850 is separately excluded as an incumbent-specific recall | S1, S2, S11, S16 |
| RC-BOL-34 | 2009 | New, evntid 3689 | 7 February Constitution: four public-power organs, national executive/legislative selection, one continuous reelection, recall, parties, constitutional adjudication, judicial selection and direct/participatory lawmaking | S1, S2, S3, S12 |
| RC-BOL-35 | 2010 | Non-event | Laws 018, 025, 026 and 027 organized the autonomous fourth electoral organ, judicial governance/discipline, national electoral/recall rules and the Plurinational Constitutional Tribunal | S1, S2, S13 |
| RC-BOL-36 | 2011 | Non-event | Law 125 changed general incompatibilities/eligibility for candidates to the national Judicial Organ and Constitutional Tribunal, with first application to the October 2011 judicial election | S1, S2, S13, S17 |
| RC-BOL-37 | 2012 | Non-event | Law 243 protected women's national political candidacy/officeholding; Law 254 replaced national constitutional adjudication procedure; Law 260 replaced the autonomous national Public Ministry's organization and functions | S1, S2, S13 |
| RC-BOL-38 | 2013 | Non-event | Law 381 allocated judicial administrative control and Comptroller selection and authoritatively reset the application of presidential/vice-presidential continuous reelection and transitional tenure rules | S1, S2, S13 |
| RC-BOL-39 | 2016 | Non-event | Law 870 replaced the Ombudsman's national mandate, six-year tenure, independence, investigative and constitutional-action powers | S1, S2, S14 |
| RC-BOL-40 | 2017 | Non-event | Law 929 changed national judicial/constitutional candidate preselection, eligibility and election rules, modifying Laws 025, 026 and 027 | S1, S2, S14 |
| RC-BOL-41 | 2018 | Non-event | Law 1096 replaced national party/political-organization recognition, internal candidate selection, primaries, parity, finance and sanctions; Law 1104 created constitutionally specialized departmental chambers under TCP functional authority; Laws 1066/1139 also changed electoral/constitutional rules | S1, S2, S14 |

All other years have `regime_change = 0`. Multiple qualifying acts collapse to one annual
ID. Law 531A is dated **1980** from its signed promulgation text (28 March), despite a
repository title associating it with 6 October 1982; no duplicate 1982 formal event is
created. Law 870's promulgation year is 2016 despite later publication metadata.

## 3. Complete CCP disposition

### 3.1 Every CCP event

| CCP year/event | Disposition |
|---|---|
| 1945 new, evntid 115 | **Accepted — RC-BOL-01:** replacement national political order |
| 1947 new, evntid 116 | **Accepted — RC-BOL-02:** replacement national political order |
| 1961 new, evntid 117 | **Accepted — RC-BOL-06:** national access, selection and institutional authority |
| 1964 reinstated, evntid 2032 | **Accepted — RC-BOL-07:** Decree-Law 6949's 1945/1947 revival and Junta order; it was not a revival of the 1961 text |
| 1967 new, evntid 118 | **Accepted — RC-BOL-10:** replacement national order |
| 1968 amendment, evntid 2033 | **Excluded:** S2 supplies only imputed 1967 content and the official Gazeta reform sequence contains no substantive 1968 constitutional amendment; no separate qualifying national act was established |
| 1994 amendment, evntid 119 | **Accepted — RC-BOL-21:** Law 1585 national political/institutional reform |
| 2002 amendment, evntid 120 | **CCP constitutional content excluded; separate statutes accepted — RC-BOL-28:** Law 2410 proposed future text; Laws 2411 and 2346 independently qualify |
| 2004 amendment, evntid 2034 | **Accepted — RC-BOL-30:** Law 2631 plus national electoral/referendum statutes |
| 2005 amendment, evntid 2035 | **Accepted through constituent/electoral acts — RC-BOL-31:** Law 3091's elected national Constituent Assembly; Law 3089's rejection of the unimplemented 2002 text is not treated as an independent structural change |
| 2009 new, evntid 3689 | **Accepted — RC-BOL-34:** replacement national order |

### 3.2 Every CCP non-event

The **31 non-event years accepted through separate official acts** are:

| Years | Disposition and ledger link |
|---|---|
| 1951, 1952, 1956 | Junta/universal-suffrage/electoral statutes — RC-BOL-03–05 |
| 1965, 1966 | Electoral statutes and interim constituent order — RC-BOL-08–09 |
| 1969 | Restricted constitutional/governing decree — RC-BOL-11 |
| 1974, 1977, 1979, 1980 | Government/party, audit and electoral acts — RC-BOL-12–15 |
| 1986 | Electoral/party statute — RC-BOL-16 |
| 1990, 1991, 1992, 1993 | Audit, electoral administration and registry transfers — RC-BOL-17–20 |
| 1996, 1997, 1998, 1999, 2000, 2001 | National selection, parties, judicial/constitutional/electoral institutions — RC-BOL-22–27 |
| 2003 | Replacement responsibility-trial statute — RC-BOL-29 |
| 2006 | Constituent Assembly statute — RC-BOL-32 |
| 2008 | Party-finance termination — RC-BOL-33 |
| 2010, 2011, 2012, 2013 | Electoral, judicial, constitutional, party-access and accountability statutes — RC-BOL-35–38 |
| 2016, 2017, 2018 | Ombudsman, judicial selection, political organizations and constitutional chambers — RC-BOL-39–41 |

The **33 remaining non-event years are zero**: 1946, 1948–1950, 1953–1955,
1957–1960, 1962–1963, 1970–1973, 1975–1976, 1978, 1981–1985, 1987–1989,
1995, 2007, 2014–2015 and 2019. These years were screened for substantive national
electoral, party, judicial, emergency, responsibility and parliamentary acts; the
serious candidates and rejection reasons are below. Together with the 11 event rows,
this accounts for all 75 S1/S2 rows.

## 4. Additional candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1946 civil Junta, overthrow of Villarroel and call for a constituent congress | Important government change and repression, but no additional general national political act was established beyond the call implementing a constituent election; operative claims are not inferred from the coup alone |
| 1948–1950 party/government conflicts and individual exclusions | Individual/political enforcement rather than an identified new general national rule |
| 1953 agrarian reform and 1952 mine nationalization | Economic/social/property changes outside the national political-access test |
| 1959 Law elevating Decree 4315 to statutory rank | Confirmed the existing 1956 electoral rules without creating a new general mechanism; no second formal event |
| 1962 and routine midterm/electoral administration | Operation of existing rules; no substantive new access/selection rule identified |
| 1966 Law 314 agrarian provisions | Excluded economic/agrarian content; the year qualifies through electoral reform and interim national constitutional authority |
| 1968 budget, municipal and loan laws | No qualifying national political component; CCP's imputed amendment is excluded |
| 1970 Torres and 1971 Banzer military replacements | Effective concentration considered below, but no separate new general legal instrument beyond the existing restricted constitutional order was established |
| 1972 penal code and 1975 civil code | Ordinary criminal/civil content, not national political rules |
| 1977 Decree-Law 15160 standing alone | The specific election call would be transitional implementation; the constituent authority component qualifies, and the general Comptroller statute independently supports RC-BOL-13 |
| 1978 Decrees 15237, 15305 and 15363; annulment of the July election | Particular court constitution, one-election procedure and a case-specific annulment; no new general national rule. Actual party competition is structural evidence only |
| 1980 Law 514 | Collapses into RC-BOL-15; it is not a second annual event |
| 1981 Junta statutes and particular judicial renewals | Consolidation/appointments under the 1980 order; no new annual formal event |
| 1982 Laws 530 and the October restoration | Law 530 proclaims particular elected executives; Congress's reconvening and constitutional restoration are structural operation, not a new general rule |
| 1985 municipal organic/electoral laws and Decree 21060 | Subnational offices and economic/emergency policy without a demonstrated new general national political authority rule |
| 1987 municipal election and 1989 Law 1113 | Municipal operation and municipal council arithmetic; outside national scope |
| 1993 Law 1473 declaring constitutional reform necessary | Agenda-setting/procedure for a future reform; the qualifying reform is Law 1585/1994. Law 1453 independently qualifies in 1993 |
| 1994 Participation Popular and municipal/decentralization components | Subnational devolution; RC-BOL-21 rests on national selection/checking rules |
| 1995 Law 1615 constitutional concordance and Law 1649 | Textual coordination/implementation and a loan authorization respectively; no new general national rule |
| 1996 agrarian, forestry, capitalization and administrative laws | Economic/administrative content; Law 1704 independently qualifies |
| 1997 Law 1779 campaign finance | Qualifies formally as a general electoral finance mechanism, but its 1997 campaign-only component is not used as permanent-organizational dimension (c) |
| 1999 Code of Criminal Procedure | Ordinary criminal procedure excluded; party/electoral statutes independently qualify |
| 2000 Law 2123 and other public administration | Monument/local administration excluded; RC-BOL-26 rests on Law 2087 |
| 2001 Law 2235 National Dialogue | Poverty-policy/social-control machinery without a demonstrated new interbranch national political check; other statutes independently qualify |
| 2002 Law 2341 administrative procedure | General administrative procedure without a direct new national political check; responsibility/electoral statutes qualify instead |
| 2003 social/health measures and the October presidential succession | Excluded policy and individual succession under existing rules |
| 2004 hydrocarbons referendum and subnational autonomy components | Policy/subnational content excluded; general national referendum, party-access and constituent mechanisms qualify |
| 2005 direct prefect election | Subnational selection excluded; national constituent/electoral acts supply RC-BOL-31 |
| 2007 Law 3792 extending/modifying Constituent Assembly sessions | Temporary-body implementation; no additional general national rule |
| 2008 Law 3850 recall | **Formal exclusion:** one incumbent-specific consultation with thresholds derived from the last election, not a general recall mechanism. Its actual national operation is dimension (d) evidence for PS-BOL-10 |
| 2009 Law 4021 | One transitional electoral regime implementing the Constitution; operative representation evidence for PS-BOL-11, not a second annual formal event |
| 2010 Law 004 anti-corruption and ordinary penal laws | Criminal/administrative provisions without a separately demonstrated national institutional check; structural statutes independently qualify |
| 2011 jurisdictional-demarcation and first judicial-election implementation | Ordinary jurisdiction/implementation; Law 125 supplies the formal eligibility change |
| 2013 Law 439 civil procedure and Law 348 | Ordinary civil/family/criminal content excluded; Law 381 qualifies |
| 2014 Law 575 and 2019 Law 1160 | Election-call notice periods and calendar coordination; expressly excluded technical timing administration |
| 2014 Law 587 and 2015 subnational electoral laws | Departmental/municipal selection and apportionment, outside national scope |
| 2015 constitutional-reform convocation and 2016 referendum | One-off proposal and failed constitutional reform; no new general rule. Law 870 independently qualifies in 2016 |
| 2017 SCP 0084/2017 | A court judgment operating existing abstract-review jurisdiction is not automatically a new formal act; its actual removal of continuity limits is assessed under dimension (d), not added as RegimeChange |
| 2018 public “fortalecimiento” under Law 1096 | Qualifies formally within a general party-finance regime, but actual permanent-organizational support was not established within 2019 and is not used as structural dimension (c) |
| 2019 Laws 1173/1226 and Law 1266 | Ordinary criminal procedure and an exceptional transition to the 2020 election; no qualifying general national rule in 2019 |
| All ordinary elections, party alternation, presidential succession and court judgments | Operate existing rules; used only as operative evidence where expressly stated |

## 5. Accepted StructuralChange episodes

Every pair below uses different dimensions and satisfies
`effective_end_year - effective_start_year <= 2`. Continued party organization, seat
shares, incumbent victories and persistence are not treated as new dimensions.

### PS-BOL-01 — process [1951,1951], principal year 1951

**Effective pair: (a) 1951 + (b) 1951. Confidence: high. Direction: negative concentration and exclusion.**

- **(a) Concentration — anchor/evidence:** Decree-Law 2560 vested public power in the
  military Junta and declared national legislative mandates terminated. Congress ceased
  to check legislation under that order in **1951** (S4).
- **(b) Opposition/representative exclusion — anchor/evidence:** Article 5 also declared
  the May national elections without effect after the MNR-led formula had won the
  restricted-franchise contest. This was an actual denial of representative mandates,
  not a seat calculation or ordinary succession (S4, S15).

Both changes were immediate and independently observable.

### PS-BOL-02 — process [1952,1956], principal year 1956

**Effective pair: (a) 1956 + (b) 1956. Confidence: high. Direction: mixed — restored legislative operation with stronger party-gatekeeping over candidacy.**

- **(a) Legislative restoration/electoral administration — anchors:** Decree 4315 created
  the national electoral courts and supplied the framework for elected national powers
  after the revolutionary government had ruled without Parliament (S4, S15).
- **Effective evidence:** the June **1956** presidential and congressional election was
  administered under the new framework and the elected Congress resumed national
  legislative operation (S4, S15). CNE's continuing executive dependence limits the
  direction finding but does not erase legislative reconstitution.
- **(b) Candidate dependence/representative access — anchor:** Decree 4315 made recognized
  parties the exclusive electoral intermediaries and required candidates for elective
  office to be affiliated with and nominated by a recognized party (S4, S16).
- **Effective evidence:** those party-recognition and nomination rules governed the actual
  **1956** national election. This is a changed representative relationship, not the
  1952 franchise expansion reused as dimension (b).

The universal-suffrage decree remains formal access evidence; it is not relabelled as
an independent second dimension.

### PS-BOL-03 — process [1964,1966], principal year 1966

**Effective pair: (a) 1966 + (b) 1966. Confidence: medium-high. Direction: mixed — representative institutions restored under restrictive/officially skewed competition.**

- **(a) Legislature reconstituted with constituent authority — anchors:** the 1964 Junta
  order and Decree-Law 7409/1965 assigned the next Congress specific constituent power;
  Decree-Law 7137 and the 1966 reforms supplied its selection (S5).
- **Effective evidence:** national elections occurred on 3 July **1966**, the elected
  Constituent Assembly/Congress took office and enacted Law 314, actually exercising
  constitutional and legislative authority (S5).
- **(b) Opposition exclusion/party-dependent representation — anchors/evidence:** the new
  1965–1966 party/candidate rules governed the 1966 election; Paz and Siles could not
  participate and opposition activists faced restrictions, while competing lists were
  admitted under the new framework (S5, S15). This finding rests on actual exclusion and
  changed party-mediated access, not on Barrientos's vote share.

The 1964 coup supplies process context and dimension (a) concentration, but the principal
pair uses the new 1966 legislative restoration and representation change rather than
recycling 1964 concentration with the 1966 restoration.

### PS-BOL-04 — process [1974,1974], principal year 1974

**Effective pair: (a) 1974 + (b) 1974. Confidence: high. Direction: negative concentration and comprehensive party exclusion.**

- **(a) Concentration — anchor/evidence:** Decree-Law 11947 instituted military national
  mobilization and kept the 1967 Constitution only where compatible with the government
  statute and decree-laws. The Armed Forces assumed total political/administrative
  responsibility in **1974** (S6, S18).
- **(b) Opposition/representation exclusion — anchor/evidence:** Decree-Law 11949 Article 1
  declared every political party, alliance and political front in recess. The prohibition
  was self-executing and ended lawful party-mediated competition in **1974** (S6, S18).

The initial 1971 Banzer coalition did not itself establish comprehensive party exclusion;
the accepted event uses the distinct 1974 changes.

### PS-BOL-05 — process [1977,1979], principal year 1979

**Effective pair: (b) 1978 + (a) 1979. Confidence: high. Direction: positive restoration of party competition and legislative representation.**

- **(b) Opposition competition — anchor/evidence:** the 1977 opening/election framework and
  reconstituted electoral courts readmitted national parties. Thirteen presidential
  candidates and multiple opposition parties actually competed in July **1978** (S6, S18).
  The subsequent annulment does not erase the documented admission to competition and is
  not counted as a new dimension.
- **(a) Legislative restoration — anchor/evidence:** Decree-Law 16095 and the 1979 election
  framework supplied national selection. The Congress elected on 1 July **1979** convened,
  debated and voted on presidential selection, actually exercising constitutional
  legislative authority after prolonged displacement (S6, S18). The Natusch interruption
  and subsequent congressional restoration are part of this operation, not new episodes.

Effective difference: one year. Ordinary alternation and particular presidents are not
additional dimensions.

### PS-BOL-06 — process [1980,1980], principal year 1980

**Effective pair: (a) 1980 + (b) 1980. Confidence: high. Direction: negative concentration and representative exclusion.**

- **(a) Concentration — anchor/evidence:** the July military proclamation vested national
  direction in the Junta/President, disregarded the constitutional Congress and subordinated
  the 1967 Constitution; Decrees 17607–17608 then created the restricted constitutional and
  CONAL advisory order. The Junta immediately ruled by decree and replaced the judiciary
  through Decree 17612 (S6, S18).
- **(b) Representative/opposition exclusion — anchor/evidence:** the Junta declared Congress
  unconstitutional, refused to recognize the June 1980 election and suppressed party
  opposition through arrests, exile and control of political organization. Elected national
  representatives and the winning UDP formula were denied their mandates in **1980** (S18).

These are distinct actual transfers of checking authority and representative access.

### PS-BOL-07 — process [1982,1982], principal year 1982

**Effective pair: (a) 1982 + (b) 1982. Confidence: high. Direction: positive restoration of legislative authority and party representation.**

- **(a) Legislative/separation restoration — institutional anchor/evidence:** the transition
  decision restored the 1967 constitutional order and reconvened the Congress elected in
  1980. It actually resumed sessions in October **1982**, selected the constitutional
  executive and ended Junta legislative authority (S6, S15, S18).
- **(b) Opposition/representative readmission — anchor/evidence:** party representatives
  elected in 1980, including the UDP and other opposition organizations, were admitted to
  their congressional mandates and participated in the restored legislature and executive
  selection in **1982** (S15, S18).

Law 530's proclamation of Siles/Paz is not treated as a new general formal rule. The
structural event is actual institutional restoration, not the identity of the winners.

### PS-BOL-08 — process [1994,1997], principal year 1997

**Effective pair: (d) 1997 + (b) 1997. Confidence: high. Direction: mixed — direct territorial representation introduced and electoral frequency of presidential control reduced. Alternative endpoint: 1998.**

- **(d) Control of rulers — anchor:** Law 1585 Article 87 replaced the four-year presidential
  mandate with an improrogable five-year term and retained only non-consecutive reelection;
  its transitional rule deferred the new periods to the next renewal (S8).
- **Effective evidence:** the new five-year tenure first governed the president and Congress
  selected in **1997** (S8, S15). This is changed tenure, not Banzer's victory.
- **(b) Direct territorial representation — anchor:** Law 1585 Article 60 and Law 1704 replaced
  an exclusively party-list Chamber with 68 directly elected single-member territorial
  deputies plus compensatory departmental lists and two separate votes (S8, S9).
- **Effective evidence:** voters actually cast selective district votes and elected those
  deputies in the June **1997** national election (S9, S15).

The two effects are independent: one governs executive continuity; the other changes the
representative relationship. **Alternative endpoint 1998:** if tenure extension is not
treated as a sufficient new (d), the Ombudsman took office on 31 March 1998 and began
exercising its new investigative/constitutional standing, giving 1997 (b) + 1998 (a). The
principal code uses the expressly deferred 1997 tenure operation.

### PS-BOL-09 — process [1994,2000], principal year 2000

**Effective pair: (a) 1999 + (c) 2000. Confidence: medium-high. Direction: mixed — new constitutional checking plus durable multiparty integration into public finance. Alternative endpoint: 2001.**

- **(a) Constitutional adjudication — anchors:** Law 1585 created the Tribunal; Law 1836
  supplied nationwide abstract/incidental review, binding interpretation and interbranch
  conflict jurisdiction (S8).
- **Effective evidence:** magistrates were installed in August 1998 but the Tribunal did not
  begin jurisdiction then. After Law 1979 shortened the vacatio, it actually began work on
  **1 June 1999** and issued constitutional judgments (S8, S17). No dimension is inferred
  from the 1994 text.
- **(c) Party–state relationship — anchor:** Law 1983 established recurring direct public
  support to continuing parties, including 0.5 per mil of the national budget in
  non-election years for citizen-education and political-program projects, annual plans,
  accounting, CNE audit and sanctions (S9, S16).
- **Effective evidence:** this ordinary-activity mechanism applied from **2000**, the first
  non-election year after the law; CNE financial records document actual allocations,
  accounting resolutions, audits, sanctions and recoveries under the regime (S16).
- **Durable-integration test:** beneficiaries were continuing legal party organizations;
  non-election support concerned regular educational/programmatic activity rather than
  candidate reimbursement; entitlements were rule-based and recurring; and payments/audit
  actually operated. Direction is mixed: support could reduce private capture while making
  permanent parties financially dependent on the state.

Effective difference: one year. **Alternative endpoint 2001:** a reviewer requiring a more
granular party-level 2000 disbursement extract can use the documented 2001 operating/audit
cycle, giving 1999 (a) + 2001 (c), still within two years. The 1997 campaign-only subsidy
is not substituted for this permanent-organizational dimension.

### PS-BOL-10 — process [1997,2008], principal year 2008

**Effective pair: (c) 2008 + (d) 2008. Confidence: high. Direction: mixed — termination of durable public party integration and a new operative recall capacity.**

- **(c) Termination of party–state financial integration — anchor:** Law 3925 Article 1
  abolished state financing for parties, citizen groups and Indigenous peoples in both
  electoral and non-electoral years in **2008** (S11).
- **Effective evidence:** the previous regime had made actual recurring payments and audits;
  after abolition the 2009 election operated without that public-finance entitlement, as
  the EU observation record expressly notes (S16). This was termination of a durable
  relationship, not an annual amount change.
- **(d) Control of rulers — anchor:** Law 3850 created a national vote on continuity of the
  President and Vice President, with removal and a new election if the statutory thresholds
  were exceeded (S11).
- **Effective evidence:** CNE organized and the electorate actually voted in the **10 August
  2008** recall; OAS observation documents the national operation and application of the
  continuity/removal rules (S11). Morales's survival is irrelevant to the new capacity.

Both dimensions were effective in 2008. Law 3850 remains a formal zero component because
it was incumbent-specific; that does not negate its operative effect. An alternative
2006 (a) sovereign Constituent Assembly + 2008 (d) pairing supports the same principal
year, but is not needed.

### PS-BOL-11 — process [2009,2009], principal year 2009

**Effective pair: (a) 2009 + (d) 2009. Confidence: high. Direction: mixed — electoral administration elevated to an independent organ while immediate presidential continuity became easier.**

- **(a) Electoral-administration transfer — anchor:** the 2009 Constitution made the OEP a
  fourth organ of public power, with equal constitutional rank, functional autonomy and
  countermajoritarian electoral/jurisdictional authority (S3, S12).
- **Effective evidence:** the OEP actually administered the December **2009** national
  election under the new constitutional order; its institutional record identifies this
  fourth-organ transition and subsequent nationwide processes (S12).
- **(d) Control of rulers — anchor:** the Constitution and its transitional rules replaced
  the prior ban on immediate reelection with one continuous reelection and specified how
  the incumbent's mandates counted (S3, S12).
- **Effective evidence:** Morales was eligible for and actually contested the December
  **2009** election under that changed continuity rule. The victory is only corroboration
  of eligibility; the dimension is the new rule governing executive continuity.

Effective difference: zero years. **Alternative pair with the same principal year:** the
2009 special Indigenous territorial constituencies actually elected representatives,
providing (b) direct community/territorial representation alongside (d). The principal
coding uses the clearer institutional transfer in (a), not seat arithmetic.

### PS-BOL-12 — process [2017,2019], principal year 2019

**Effective pair: (d) 2017 + (a) 2019. Confidence: medium-high. Direction: mixed — weaker constitutional continuity control and more specialized decentralized constitutional checking. Alternative operative interpretation: (d) consolidated in 2018, with the same 2019 principal year.**

- **(d) Removal of executive continuity limits — legal anchor:** SCP 0084/2017 of
  28 November declared the challenged national electoral term-limit provisions
  unconstitutional and the constitutional continuity limits inapplicable, changing legal
  capacity in **2017** (S20).
- **Operative evidence:** the TSE applied the judgment to future elections in December
  2018 and admitted Morales's 2019 candidacy; the OEP records his participation in the
  2019 process (S20). This coding records the operative removal of a continuity limit,
  without treating the judgment as a new formal statute or endorsing its contested
  reasoning.
- **(a) Constitutional adjudication materially changed — legal anchor and whose authority
  shifted:** Law 1104 created two-vocal constitutional chambers in departmental courts,
  functionally dependent on the TCP. It transferred the listed tutelary actions from the
  ordinary judges who had previously handled them to specialized constitutional vocales;
  the Council of the Magistratura preselected and the TSJ/TCP jointly appointed them,
  rather than merely changing court membership totals (S14, S19).
- **Effective evidence:** the TSJ/TCP jointly designated 30 vocales and installed them in
  February **2019** across all nine departments; the TCP adopted operating rules on
  18 February. The new vocales began hearing the actions formerly handled by ordinary
  judges. SCP 0586/2019-S2, for example, reviewed the La Paz Second Constitutional
  Chamber's Resolution 008/2019 of 26 February, documenting actual adjudication (S19).

Effective difference: two years. Confidence is medium-high because the 2017 judgment was
constitutionally contested and chamber staffing was phased, but both operative changes
are directly documented. **Alternative interpretation:** treat TSE's December 2018
application as the fully consolidated (d) date; 2019 − 2018 = 1 and the principal year
remains 2019. Moving (a) back to the 2018 promulgation would confuse enactment with the
February 2019 appointments and decisions.

## 6. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1947 | New constitutions, 1946 civil Junta and 1947 elected Congress | Possible (a) restoration/reversal, but no second independently anchored new dimension established. Female municipal voting is subnational/access evidence, not national (b); replacement text alone is insufficient |
| 1952–1955 | Revolution, universal suffrage and MNR organizational dominance | Franchise expansion is not automatically (b); continued congressional displacement is persistence of (a), and durable party–state financial integration was not established to the (c) standard. PS-BOL-02 waits for new 1956 changes |
| 1956 alone | First universal election | Used as operation of new party/candidacy and legislative rules, not as an ordinary-election dimension |
| 1961–1964 | 1961 Constitution, possible reelection change and 1964 coup | Party monopoly had statutory roots in 1956; 1964 gives strong new (a), but comprehensive new (b) exclusion was not established until the 1965–1966 electoral framework. No 1964 threshold inferred |
| 1967–1973 | 1967 Constitution, 1969 restricted revival, Torres and Banzer coups | Repeated concentration remains (a). Parties initially participated in Banzer's coalition; no general new party exclusion until 1974, and 1974 − 1971 = 3 exceeds the effective window |
| 1969 direct-selection removal alternative | Constitution subordinated and elected institutions displaced | Concentration and displacement are one supported complex without a separately documented general party/representation rule; no relabelling into (a)+(b) |
| 1977–1978 | Comptroller reform, party opening and fraudulent/annulled election | Strong new (b) competition supports PS-BOL-05; audit/administration remains (a) candidate only. Election annulment is a particular decision, not another dimension |
| 1979 Natusch and 1980 election before the coup | Brief military interruption followed by congressional restoration | Operation of contested existing authority; PS-BOL-06 uses the independently documented July 1980 Junta transformation |
| 1982–1986 | Restoration, municipal elections and Law 857 | PS-BOL-07 completes in 1982. Later electoral-court/party changes are at most same-dimension refinement; no new second dimension |
| 1990–1993 | SAFCO audit, independent CNE and Civil Registry transfer | Repeated national checking/electoral administration remains (a); no distinct new (b), (c) or (d). Seat/register administration is not independent representation |
| 1994 text-only combinations | Tribunal, Council, Ombudsman, five-year term and direct districts | Direct districts/tenure waited for 1997; Ombudsman for 1998; Tribunal for 1999; ordinary finance for 2000. Promulgation does not supply effective dates |
| 1997–1999 rolling alternatives | Districts, Ombudsman, Tribunal and party law | PS-BOL-08 uses new 1997 (b)+(d); reusing those districts with every later institution would create rolling episodes. PS-BOL-09 instead requires new 1999 (a) and new 2000 (c) |
| 2000 Law 2087 | Substitute-magistrate accession and duties | Formal composition/tenure rule, but membership/procedure alone does not demonstrate a new operative checking transfer; it does not supply PS-BOL-09's (a) |
| 2001–2005 | Public Ministry, electoral courts, responsibility statutes, referendum and citizen groups | Mostly repeated (a) or formal access; citizen-group candidacy does not automatically establish independence of existing representatives. No operative two-dimension pair established |
| 2006–2007 | Constituent election/installation and internal session extensions | Strong (a) constituent authority, but one supported new dimension only. Law 3792 is temporary-body implementation |
| 2008 constituent/finance/recall | Three possible dimensions | PS-BOL-10 uses new 2008 (c)+(d); the 2006 Assembly is an alternative (a), not split into multiple principal years |
| 2009 Indigenous seats and party alternation | Seven special constituencies and Morales's reelection | Special direct territorial/community selection can support (b), but party seat shares/alternation cannot. PS-BOL-11 uses (a)+(d), with (b)+(d) only as same-year alternative |
| 2010–2012 | New OEP/Judicial/TCP statutes, 2011 popular judicial election and 2012 Public Ministry | Popular judicial selection and new institutions remain (a); general recall had not operated, and party finance had already been terminated in 2008. No second new dimension |
| 2013–2014 | Law 381 reset of term counting and 2014 reelection | New (d) candidate only; ordinary election outcome is not a second dimension. The 2011 judicial-selection change is more than two years from 2014 |
| 2015–2017 | Failed 2016 referendum, Law 870 and SCP 0084/2017 | Failed reform has no effect; Ombudsman reform is at most (a); SCP supplies (d) but needs the later independent 2019 chamber operation for PS-BOL-12 |
| 2018 Law 1096 public strengthening | Annual non-election training and indirect support | Formal party-finance content, but actual permanent-organizational payments/appropriation/audit were not established by 2019; no new (c) inferred |
| 2019 presidential primaries | Mandatory member vote for presidential binomios | Operated, but concerns executive nomination rather than demonstrated independence of national legislative representatives; each organization registered a single binomio. It is not used as (b) or as a second PS-BOL-12 dimension |
| 2019 general-election crisis and presidential succession | Annulment/contested succession and new interim authorities | Contested operation of existing institutions, not a new general formal act or independently anchored new dimension within the coding window |
| Ordinary elections and court judgments throughout | All routine alternation, succession and adjudication | Corroborate operation only where stated; they do not independently create dimensions or move threshold dates |

All remaining windows have at most one supported new effective dimension, unimplemented
text, same-dimension repetition, subnational content, or effective dates separated by
more than two years.

## 7. Annual-file construction and interpretation

`data_clean/regime_structural.csv` contains exactly 75 rows, 1945–2019 inclusive, with the required
six-column schema:

- `regime_change = 1` for RC-BOL-01 through RC-BOL-41, otherwise 0;
- `structural_change = 1` only in the 12 principal years;
- `regime_event_id` is the sequential annual ledger ID, empty in formal-zero years;
- `structural_episode_id` appears only in the principal threshold year, empty elsewhere;
- multiple acts in one year collapse into one annual formal ID.

Thus 1982 and 2019 are structural ones without new general formal acts, while 1968 is
zero for both variables despite CCP's amendment label. The 1994 reform has separate
operative dates in 1997–2000; the 2008 one-off recall is a structural dimension without
an independent formal event; and the 2018 chamber statute becomes structurally effective
in 2019. The series records formal national rules and effective changes in specified
power dimensions, not democracy scores or claims of institutional completion.

### Unresolved evidence flagged for review

1. **CCP 1968:** no substantive official amendment corresponding to evntid 2033 was
   found; S2 is expressly imputed from 1967. The exclusion is documented rather than
   treating the catalogue row as proof.
2. **PS-BOL-09:** the legal/financial review identifies 2000 as the start of ordinary
   non-election party finance and CNE reports document the regime's actual allocations
   and audits. A party-level 2000 disbursement table was not located; 2001 is therefore
   retained as the alternative endpoint.
3. **PS-BOL-03:** the 1966 representative finding combines the new electoral statute,
   documented exclusions and actual constituent-congressional operation. It is rated
   medium-high rather than high because competition remained officially skewed.
4. **PS-BOL-12:** SCP 0084/2017's legality remained contested and constitutional chambers
   were staffed in phases. Installation, operating rules and actual 2019 judgments resolve
   operation, but confidence remains medium-high.
5. **1961 Constitution:** the checked Gazeta edition page contains 1996 decrees rather than
   the 1961 text, and the Uruguayan parliamentary catalogue supplies no full-text
   reproduction. The formal row therefore rests on CCP content, the Stanford promulgation
   catalogue and the later official Decree-Law 6949 record; no official full text was
   located in this search.
6. Early de facto periods were coded only where an identified instrument or authoritative
   institutional record establishes actual authority. No additional 1946, 1970 or 1971
   formal event was inferred from a leadership change alone.

# Argentina Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review; canonical rows merged 2026-12-15.**
The annual rows are in `data_clean/regime_structural.csv`; the reviewed staging copy
is retained at `.step4_work/ARG.csv`. No economic outcome,
V-Dem, Polity, or CHISOLS classification was used. Elections and alternation are
used only to establish that changed institutions actually operated.

Argentina is one continuous panel country. The 1853 Constitution, as amended,
the 1949 replacement text, the post-1955 restorations, the 1966–1973 and
1976–1983 de facto orders, and the 1983 restoration all belong to the same
national legal/political series. A coup changes the governing order, not the
country identifier.

## Result

- `RegimeChange = 1` in **48 country-years**: 1947, 1949, 1951, 1953,
  1955–1958, 1962–1966, 1970–1973, 1975, 1976, 1978, 1982–1986,
  1988–1995, 1997–2003, 2006, 2007, 2009, 2012, 2013, 2015, 2017,
  and 2019.
- `StructuralChange = 1` in **14 principal years**: **1946, 1951, 1955,
  1957, 1958, 1962, 1964, 1966, 1973, 1976, 1983, 1995, 2002, and 2007**.
- CCP has 75 chronology rows and 13 event years. Eleven event years are
  accepted for their CCP-classified constitutional content; 1957 is excluded as
  a constitutional amendment but accepted through a separate electoral statute;
  1979 is excluded. Thirty-six CCP non-event years qualify through separate
  statutes or de facto decree-laws.
- Formal dates use the act's official promulgation year where available. Thus
  Law 23,476 is a **1986** event although published in 1987; Laws 24,444 and
  25,858 are **1995** and **2003** events although published in the following
  January. Structural dates below instead use operative implementation.

## Source register

S1 and S2 were screened for every ARG row in 1945–2019. S2 was read with
`pandas.read_stata(..., convert_categoricals=False)`. CCP content reproduces a
constitutional order and has no coded content for the de facto interim and
amendment rows; the instruments below therefore decide the legal findings.

- **S1 — CCP Chronology v6, Argentina rows:** local
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
  COW code 160, 75 rows, event IDs reported below.
- **S2 — CCP Content v3, Argentina rows:** local
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`;
  [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
- **S3 — Constitutional baseline and replacements:** [Senate, 1853
  Constitution](https://www.senado.gob.ar/CN);
  [SAIJ, 1949 text](https://www.saij.gob.ar/docs-f/ediciones/libros/CONST%20NACIONAL%201949%20digital.pdf);
  [1956 primary-text reproduction](https://www.crteducazione.org/wp-content/uploads/2025/02/ARG_Constitution_1853-1956_ES.pdf);
  [SAIJ, 1957 reform](https://www.saij.gob.ar/0-nacional-texto-reforma-constitucional-1957-lnn0029939-1957-11-14/123456789-0abc-defg-g93-99200ncanyel);
  [InfoLEG, official 1994 consolidated text](https://servicios.infoleg.gob.ar/infolegInternet/anexos/0-4999/804/norma.htm);
  [Congress, current constitutional text](https://www.congreso.gob.ar/constitucionParte1Cap1.php).
- **S4 — 1947–1953 electoral and party instruments:** [Law 13,010, women's
  political rights](https://www.argentina.gob.ar/normativa/nacional/norma-47353/texto);
  [Law 13,645, 1949 party regime, primary-text reproduction](https://revistas.juridicas.unam.mx/index.php/derecho-comparado/article/view/22258/21501);
  [Law 14,032, 1951 electoral regime](https://www.argentina.gob.ar/normativa/nacional/norma-296397/texto);
  [Law 14,292, 1953 amendment](https://www.argentina.gob.ar/normativa/nacional/norma-296609);
  [Law 14,062/51, approval of the internal-war emergency decree](https://www.argentina.gob.ar/normativa/nacional/norma-296417).
- **S5 — 1955–1958 de facto, party and electoral instruments:** [Decree-Law
  2,908/55, Revolutionary Military Council](https://www.argentina.gob.ar/normativa/nacional/decreto_ley-2908-1955-296765/texto);
  [Decree-Law 3,855/55, dissolution and seizure of Peronist parties](https://www.argentina.gob.ar/normativa/nacional/norma-296773/texto);
  [Decree-Law 4,161/56, Peronist prohibition](https://www.argentina.gob.ar/normativa/nacional/norma-296876);
  [Decree-Law 4,034/57, replacement electoral regime](https://www.argentina.gob.ar/normativa/nacional/norma-297184);
  [Law 14,444/58, repeal of political disqualifications](https://www.argentina.gob.ar/normativa/nacional/norma-297731);
  [Decree-Law 15,100/57, general-election regime](https://www.argentina.gob.ar/normativa/nacional/norma-310294).
- **S6 — 1962–1965 party and electoral instruments:** [Decree-Law 4,046/63,
  Union Popular's electoral exclusion](https://www.argentina.gob.ar/normativa/nacional/norma-299720);
  [Decree-Law 4,874/63, limitation of party electoral possibilities](https://www.argentina.gob.ar/normativa/nacional/norma-299744/texto);
  [Decree-Law 5,069/63, implementation and electoral adjudication](https://www.argentina.gob.ar/normativa/nacional/norma-299748/texto);
  [Law 16,582/64, national electoral-system amendment](https://www.argentina.gob.ar/normativa/nacional/norma-300100);
  [Law 16,648/64, repeal of Peronist-propaganda prohibitions](https://www.argentina.gob.ar/normativa/nacional/norma-198458);
  [Law 16,652, party regime, official record](https://www.argentina.gob.ar/normativa/nacional/norma-300161);
  [official 1971 record identifying repeal and succession of Law 16,652](https://www.argentina.gob.ar/normativa/nacional/ley-19102-301855).
- **S7 — 1966–1971 instruments and archival records:** [Ministry of Defense,
  1966–1973 declassified acts](https://www.argentina.gob.ar/defensa/archivos-abiertos/proyectos-de-desclasificacion-1/actas-de-la-dictadura-1971-1973-0);
  [Act and Statute of the Argentine Revolution, primary-text reproduction](https://es.wikisource.org/wiki/Acta_de_la_Revoluci%C3%B3n_Argentina);
  [Law 18,713/70, Statute amendment](https://www.argentina.gob.ar/normativa/nacional/norma-166369/texto);
  [Law 19,102/71, party statute](https://www.argentina.gob.ar/normativa/nacional/ley-19102-301855);
  [constitutional/legal history of the 1966, 1970 and 1971 orders](https://argentinahistorica.com.ar/intro_libros.php?cap=502&doc=57&tema=8).
- **S8 — 1972–1975 constitutional, electoral, party and succession acts:**
  [24 August 1972 Fundamental Statute](https://argentinahistorica.com.ar/intro_archivo.php?tema=7&titulo=7&subtitulo=15&doc=200);
  [Law 19,945, National Electoral Code](https://www.argentina.gob.ar/normativa/nacional/norma-19442);
  [Law 20,175/73, electoral amendment](https://www.argentina.gob.ar/normativa/nacional/norma-302610);
  [Law 20,508/73, political amnesty, extinction of incapacities and restitution of rights](https://www.argentina.gob.ar/normativa/nacional/norma-302816/texto);
  [Law 21,018/75, party regime and state subsidy](https://www.argentina.gob.ar/normativa/nacional/norma-303331);
  [Law 20,972/75, presidential succession](https://servicios.infoleg.gob.ar/infolegInternet/anexos/80000-84999/81179/texact.htm).
- **S9 — 1976–1983 de facto and transition instruments:** [Ministry of
  Education, official 1980 compilation of the Act, Statute, Junta regulations,
  1978 amendments and 1979 Political Bases](https://bnm.educacion.gob.ar/digital/documentos/EL000162.pdf);
  [SAIJ, 1976 Junta Statute](https://www.saij.gob.ar/400000-nacional-lnn0000426-1976-03-24/123456789-0abc-defg-g62-40000ncanyel);
  [Law 21,323/76, suspension and punishment of party activity](https://www.argentina.gob.ar/normativa/nacional/norma-303568);
  [Law 22,624/82, amnesty for political activity](https://www.argentina.gob.ar/normativa/nacional/norma-260581/texto);
  [Law 22,627/82, party statute](https://www.argentina.gob.ar/normativa/nacional/norma-304296);
  [Law 22,734/83, party-statute amendment](https://www.argentina.gob.ar/normativa/nacional/norma-304349/texto);
  [Law 22,838/83, electoral system](https://www.argentina.gob.ar/normativa/nacional/norma-151849/texto);
  [Law 22,864/83, Electoral Code amendments](https://www.argentina.gob.ar/normativa/nacional/norma-253107/texto);
  [1982 Junta statute and repeal record](https://www.ancmyp.org.ar/categoria.asp?id=631).
- **S10 — 1984–1986 party, judicial-remedy and electoral statutes:** [Law
  23,048/84, permanent party fund for institutional functions](https://www.argentina.gob.ar/normativa/nacional/norma-28158/texto);
  [Law 23,098/84, habeas corpus](https://www.argentina.gob.ar/normativa/nacional/norma-48612);
  [Law 23,298/85, Organic Party Law](https://servicios.infoleg.gob.ar/infolegInternet/anexos/20000-24999/23893/texact.htm);
  [Law 23,168, promulgated 1985, electoral-list administration](https://www.argentina.gob.ar/normativa/nacional/norma-26347/texto);
  [Law 23,476/86, electoral and alliance rules](https://www.argentina.gob.ar/normativa/nacional/norma-21969/texto).
- **S11 — 1988–1993 national authority, electoral and accountability acts:**
  [Law 23,554/88, National Defence](https://servicios.infoleg.gob.ar/infolegInternet/anexos/20000-24999/20988/texact.htm);
  [Law 23,696/89, administrative emergency and delegated authority](https://www.argentina.gob.ar/normativa/nacional/norma-98/texto);
  [Law 23,774/90, Supreme Court enlargement](https://servicios.infoleg.gob.ar/infolegInternet/verNorma.do?id=175);
  [Law 24,007/91, overseas electors](https://www.argentina.gob.ar/normativa/nacional/norma-406/actualizacion);
  [Law 24,012/91, candidate quotas](https://servicios.infoleg.gob.ar/infolegInternet/anexos/0-4999/411/norma.htm);
  [Law 24,059/92, Internal Security and parliamentary control](https://www.argentina.gob.ar/normativa/nacional/norma-458/texto);
  [Law 24,156/92, congressional audit and public control](https://servicios.infoleg.gob.ar/infolegInternet/anexos/0-4999/554/texact.htm);
  [Law 24,284/93, national Ombudsman](https://www.argentina.gob.ar/normativa/nacional/norma-680);
  [Law 24,309/93, constituent-process declaration](https://servicios.infoleg.gob.ar/infolegInternet/anexos/0-4999/693/norma.htm).
- **S12 — 1994–1995 constitutional and electoral implementation:** [Law
  24,379/94, Ombudsman amendment](https://www.argentina.gob.ar/normativa/nacional/norma-766);
  [Law 24,444, promulgated January 1995, national selection rules](https://www.argentina.gob.ar/normativa/nacional/norma-781/texto);
  [Decree 977/95 account of the Chief of Cabinet's implementation](https://palabrasdelderecho.com.ar/articulo/1657/Se-cumplen-25-anos-de-la-Jefatura-de-Gabinete-de-Ministros);
  [1994 reform legal/institutional study](https://gabrielnegretto.com/wp-content/uploads/2016/07/Origen_y_Efectos_de_la_Reforma_de_1994..pdf).
- **S13 — 1997–2000 judicial, party and accountability statutes:** [Law
  24,937/97, Council of the Magistracy](https://servicios.infoleg.gob.ar/infolegInternet/anexos/45000-49999/48231/norma.htm);
  [Law 24,904/97, electoral eligibility](https://servicios.infoleg.gob.ar/infolegInternet/anexos/45000-49999/47964/norma.htm);
  [Law 24,946/98, independent Public Ministry](https://servicios.infoleg.gob.ar/infolegInternet/anexos/45000-49999/49874/texact.htm);
  [Law 25,188/99, national public-office ethics and tenure](https://servicios.infoleg.gob.ar/infolegInternet/anexos/60000-64999/60847/texact.htm);
  [Law 25,233/99, Anti-Corruption Office](https://www.argentina.gob.ar/normativa/nacional/norma-61394/texto);
  [Law 25,320/00, national immunities and removal procedure](https://servicios.infoleg.gob.ar/infolegInternet/anexos/60000-64999/64286/norma.htm).
- **S14 — 2001–2004 national political statutes:** [Law 25,432/01, binding
  and non-binding popular consultation](https://servicios.infoleg.gob.ar/infolegInternet/anexos/65000-69999/67518/texact.htm);
  [Law 25,561/02, public emergency](https://www.argentina.gob.ar/normativa/nacional/norma-71477/actualizacion);
  [Law 25,600/02, permanent party finance](https://www.argentina.gob.ar/normativa/nacional/norma-75022/texto);
  [Law 25,610/02, Electoral Code reform](https://www.argentina.gob.ar/normativa/nacional/norma-75736/texto);
  [Law 25,658/02, national selection rules](https://www.argentina.gob.ar/normativa/nacional/norma-78722/texto);
  [Law 25,716, promulgated January 2003, presidential succession](https://www.argentina.gob.ar/normativa/nacional/norma-81152/texto);
  [Law 25,858/03, voting rights of pretrial detainees](https://servicios.infoleg.gob.ar/infolegInternet/anexos/90000-94999/91513/norma.htm);
  [Law 25,983/04, election dates and calls](https://www.argentina.gob.ar/normativa/nacional/norma-102403/texto).
- **S15 — 2006–2009 judicial, party-finance and electoral statutes:** [Law
  26,080/06, Council of the Magistracy](https://servicios.infoleg.gob.ar/infolegInternet/anexos/110000-114999/114258/norma.htm);
  [Law 26,122/06, congressional review of delegated and urgent decrees](https://www.argentina.gob.ar/normativa/nacional/norma-118261/texto);
  [Law 26,191/06, party regime](https://www.argentina.gob.ar/normativa/nacional/norma-123584/texto);
  [Law 26,215, promulgated January 2007, replacement permanent finance regime](https://www.argentina.gob.ar/normativa/nacional/norma-124231/texto);
  [Law 26,571/09, party recognition and mandatory open primaries](https://www.argentina.gob.ar/normativa/nacional/norma-161453/texto);
  [Law 26,522/09, audiovisual services](https://www.enacom.gob.ar/multimedia/normativas/2009/Ley%2026522.pdf).
- **S16 — 2012–2019 electoral and judicial statutes:** [Law 26,774/12,
  voting from age 16](https://servicios.infoleg.gob.ar/infolegInternet/anexos/200000-204999/204176/norma.htm);
  [Law 26,855/13, Council of the Magistracy](https://servicios.infoleg.gob.ar/infolegInternet/anexos/215000-219999/215215/norma.htm);
  [Law 27,148/15, Public Prosecution Ministry](https://servicios.infoleg.gob.ar/infolegInternet/anexos/245000-249999/248194/texact.htm);
  [Law 27,149/15, Public Defence Ministry](https://servicios.infoleg.gob.ar/infolegInternet/anexos/245000-249999/248189/texact.htm);
  [Law 27,275/16, access to public information](https://servicios.infoleg.gob.ar/infolegInternet/verNorma.do?id=265949);
  [Law 27,337/16, candidate debates](https://www.argentina.gob.ar/normativa/nacional/norma-268872/texto);
  [Law 27,412/17, parity in national lists and party organs](https://www.argentina.gob.ar/normativa/nacional/ley-27412-304794/texto);
  [Law 27,504/19, replacement party-finance and electoral rules](https://www.argentina.gob.ar/normativa/nacional/norma-323729/texto).
- **S17 — 1946 electoral operation:** Solís Carnicer, [multi-party competition
  and the 24 February 1946 election, CONICET](https://ri.conicet.gov.ar/server/api/core/bitstreams/d5131795-898f-4203-8df7-795bbb91f61d/content);
  [study of the 1946 election and party field](https://dialnet.unirioja.es/descarga/articulo/2650559.pdf).
- **S18 — Electoral-form evidence:** [Abal Medina, Argentine electoral
  system](https://materiales.untrefvirtual.edu.ar/documentos_extras/1269_Politica_Comparada_1/Unidad_3/12-ABAL_MEDINA.pdf);
  [Ajmechet, the 1951 single-member-district law](https://historia-actual.org/Publicaciones/index.php/hao/article/view/965/955);
  [historical electoral legislation review](https://revistas.unlp.edu.ar/ReDeA/article/download/10163/8973/30498);
  [ACE, *Historia electoral argentina*](https://aceproject.org/ero-en/regions/americas/AR/materiales/argentina-historia-electoral-argentina-1912-2007-1).
- **S19 — 1962–1964 institutional operation:** [Senate, institutional
  history](https://www.senado.gob.ar/bundles/senadomicrositios/pdf/museo/publicaciones/historia_politica.pdf);
  [1962 coup, Congress dissolution decree 2,887 and electoral exclusions](https://es.wikipedia.org/wiki/Golpe_de_Estado_en_Argentina_de_1962);
  [Casa Rosada, Illia administration](https://www.casarosada.gob.ar/informacion/actividad-oficial/36336-arturo-umberto-illia-1963-1966).
- **S20 — 1973 and 1983 restorations:** [1973 election and congressional
  restoration in the legal/institutional history](https://argentinahistorica.com.ar/intro_libros.php?cap=502&doc=57&tema=8);
  [Presidency, 10 December 1983 restoration](https://www.argentina.gob.ar/noticias/10-de-diciembre-dia-de-la-restauracion-de-la-democracia-2);
  [electoral authority, 30 October 1983 election](https://www.electoralmisiones.gov.ar/30-de-octubre-dia-de-la-recuperacion-de-la-democracia/).
- **S21 — 1995 operative presidency and congressional checking:** [Valdez,
  reports by Chiefs of Cabinet to Congress beginning with the office's
  8 July 1995 operation](https://revistasdigitales.udesa.edu.ar/index.php/revistajuridica/article/download/34/revistajuridicanum10valdez/35);
  [CIPPEC, congressional report mechanism](https://cippec.org/publicacion/el-jefe-de-gabinete-de-ministros-en-el-congreso/);
  [Menem's 1995 reelection under the new rule](https://www.lanacion.com.ar/politica/la-reeleccion-de-carlos-menem-en-1995-nid1417128/).
- **S22 — Judicial-governance operation:** [ACIJ, Council inauguration in
  November 1998, changed composition in November 2006, and annual decisions,
  competitions and appointments](https://justa.acij.org.ar/articulos/25-anos-del-consejo-de-la-magistratura-ii);
  [Official Gazette, Council began sitting in 1998](https://www.boletinoficial.gob.ar/detalleAviso/primera/202719/20190306).
- **S23 — Party-finance operation:** [Poder Ciudadano, party budgets and
  public funding, including 2007](https://poderciudadano.org/libros/PartidosPoliticosparalaDemocracia_I.pdf);
  [contemporaneous report that parties received over ARS 35 million in 2007](https://www.lanacion.com.ar/politica/multan-a-19-partidos-por-no-presentar-informes-de-gastos-nid1001178/);
  [Decree 936/2010, operating distribution, payment and audit machinery](https://servicios.infoleg.gob.ar/infolegInternet/anexos/165000-169999/168877/texact.htm);
  [DNE historical distribution archive](https://www.argentina.gob.ar/dine/archivos-historicos-fondo-partidario-permanente);
  [MERCOSUR-party finance review recording annual funding from 2003](https://cdsa.aacademica.org/000-036/583.pdf).
- **S24 — Direct Senate implementation:** [IACHR record distinguishing the
  indirect 1995/1998 regime from direct election in 2001](https://cidh.oas.org/annualrep/99span/Admisible/Argentina12.135.htm);
  [PDBA, 2001 national legislative election](https://pdba.georgetown.edu/Elecdata/Arg/cong01.html).
- **S25 — Decree-power operation:** [CIPPEC, legal and empirical review of
  urgent/delegated decrees](https://www.cippec.org/wp-content/uploads/2017/03/1948.pdf);
  [Law 25,561 official text](https://www.argentina.gob.ar/normativa/nacional/norma-71477/actualizacion).
- **S26 — 2013 judicial invalidation:** [Rizzo judgment account and affected
  provisions](https://aldiaargentina.microjuris.com/2013/06/19/la-csjn-declaro-la-inconstitucionalidad-de-los-arts-2o-4o-18-y-30-de-la-ley-26855-y-del-dec-57713/).
- **S27 — 2006–2007 judicial-governance transfer and operation:** [Law 24,937,
  original Articles 7, 10, 12–15 and 22–26](https://servicios.infoleg.gob.ar/infolegInternet/anexos/45000-49999/48231/norma.htm);
  [Law 26,080, amended Articles 6–14 and 22–26 and transitional provisions](https://servicios.infoleg.gob.ar/infolegInternet/anexos/110000-114999/114258/norma.htm);
  [new Council's 17 November 2006 assumption and departing/arriving members](https://www.diariojudicial.com/news-54107-quien-es-quien-en-el-nuevo-consejo-de-la-magistraturaun-reemplazo-de-ultimo-momento);
  [Pablo Mosca's 30 November 2006 election as president by seven votes](https://www.pagina12.com.ar/diario/ultimas/20-77003-2006-11-30.html);
  [Council Resolution 97/2007, general regulations and presidential assignment/referral powers](https://www.argentina.gob.ar/normativa/nacional/norma-126759/texto);
  [Council Resolution 98/2007, unified Discipline and Accusation Commission, its members and sanction/removal procedure](https://servicios.infoleg.gob.ar/infolegInternet/anexos/125000-129999/126760/texact.htm);
  [Jury Resolution 4/2007, seven-member operation and five-vote removal rule](https://www.argentina.gob.ar/normativa/nacional/norma-126993/texto);
  [ACIJ official-record review, including Guillermo Tiscornia's 17 December 2007 removal](https://justa.acij.org.ar/articulos/25-anos-del-consejo-de-la-magistratura-iii);
  [the new Council's August 2007 unanimous accusation and suspension of Tiscornia](https://www.pagina12.com.ar/diario/elpais/1-89499-2007-08-10.html);
  [contemporaneous account of the seven-member Tiscornia jury and five-vote rule](https://www.rionegro.com.ar/empezo-el-juicio-politico-contra-tiscornia-por-mal-desempeno-BAHRN20071114202004/).
- **S28 — 1955 institutional operation:** [Casa Rosada, Eduardo Lonardi's
  official institutional record, listing congressional dissolution and dismissal
  of Supreme Court members as accomplished government measures](https://www.casarosada.gob.ar/informacion/actividad-oficial/36332-eduardo-lonardi-1955-1955);
  [Decree-Law 2,908/55 official text](https://www.argentina.gob.ar/normativa/nacional/decreto_ley-2908-1955-296765/texto);
  [Decree-Law 3,855/55 official text](https://www.argentina.gob.ar/normativa/nacional/norma-296773/texto).

## 1. National scope, continuity and formal dating

The pre-period baseline is the 1853 Constitution as amended through 1898, but
in 1945 the elected Congress remained displaced by the 1943 de facto order.
Restoration of ordinary constitutional operation is therefore evaluated as an
effective structural change in 1946 without inventing a new constitution in
that year. The 1949 text directly replaced national selection, tenure and
institutional rules. The 1956 restoration is a new formal event; the 1957
amendment added Article 14 bis and social/labor legislative authority and does
not itself pass the national political-content test.

The 1966 Act and Statute subordinated the Constitution to the revolutionary
order, transferred congressional legislative authority to the president,
provided military succession, dissolved Congress and disbanded parties. Their
1970 and 1971 amendments reallocated authority between the president and Junta.
The 1972 Fundamental Statute temporarily rewrote national executive and
legislative selection and interbranch procedure. The 1976 Act, Statute and Junta
regulations similarly formed Argentina's national de facto order. Their
supra-constitutional status does not put them outside the national scope.
Restoration in 1983 again concerns the same ARG country.

National party recognition, competition and durable public finance, national
suffrage/candidacy, executive/legislative selection and tenure, national
emergency/delegated powers, judicial selection/discipline, national audit,
ombudsman, immunities and constitutional accountability all qualify. Provincial
autonomy and interventions, municipal rules, economic/social policy, ordinary
criminal/civil procedure, military administration without a new political
allocation, and technical electoral administration do not qualify by themselves.
A mixed act qualifies through its national component; multiple qualifying acts
collapse into one annual ID.

## 2. Accepted formal-event ledger

For CCP events, S1+S2 identify the catalogue event and the official source
establishes content. “Non-event” below explicitly means that CCP has no
qualifying constitutional amendment/new/reinstatement/interim event in that
year; the separate official act supplies the event.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-ARG-01 | 1947 | Non-event | Law 13,010 gave Argentine women equal national voting, candidacy and electoral obligations | S1, S2, S4 |
| RC-ARG-02 | 1949 | Amendment, evntid 36 | Replacement Constitution: direct executive/legislative selection, unlimited presidential reelection, composition and institutional authority; Law 13,645 supplied general national party rules | S1, S2, S3, S4 |
| RC-ARG-03 | 1951 | Non-event | Law 14,032 replaced national electoral rules, including single-member deputy districts and an integrated register without sex distinction; Law 14,062 approved Decree 19,376/51 declaring internal-war emergency authority | S1, S2, S4, S18 |
| RC-ARG-04 | 1953 | Non-event | Law 14,292 changed national electoral allocation, including the minority component of Senate selection and associated candidacy/selection rules | S1, S2, S4, S18 |
| RC-ARG-05 | 1955 | Non-event | Decree-Law 2,908 created the Revolutionary Military Council and required its concurrence in national legislation and senior appointments; Decree-Law 3,855 dissolved the Peronist parties and transferred their assets | S1, S2, S5 |
| RC-ARG-06 | 1956 | Amendment, evntid 37 | Restored the pre-1949 constitutional national selection/tenure rules, including the prohibition on immediate presidential reelection; Decree-Law 4,161 and the 1956 party statutes defined recognition, exclusion and competition | S1, S2, S3, S5 |
| RC-ARG-07 | 1957 | CCP amendment excluded; separate statute accepted | CCP's amendment is Article 14 bis and social/labor authority. Decree-Law 4,034 separately replaced the general national electoral system, abolishing Law 14,032 and introducing list-based proportional selection | S1, S2, S3, S5, S18 |
| RC-ARG-08 | 1958 | Non-event | Law 14,444 repealed national political, administrative and union disqualifications and political-propaganda restrictions imposed by the provisional government | S1, S2, S5 |
| RC-ARG-09 | 1962 | Non-event | Decrees 7,162 and 12,530 replaced national party recognition, ideology-based exclusions, internal selection and dissolution rules; Decree 7,164 changed national list allocation; Congress was dissolved by Decree 2,887 | S1, S2, S6, S19 |
| RC-ARG-10 | 1963 | Non-event | Decree-Laws 4,046 and 4,874 excluded Union Popular and linked organizations from national electoral competition and revoked list officializations; Decree-Law 5,069 supplied the implementation and summary adjudication procedure | S1, S2, S6 |
| RC-ARG-11 | 1964 | Non-event | Law 16,648 repealed national Peronist-propaganda and related political restrictions, changing opposition access; Law 16,582 also removed the national electoral threshold | S1, S2, S6 |
| RC-ARG-12 | 1965 | Non-event | Law 16,652, sanctioned in December 1964 but promulgated/published in January 1965, replaced general party recognition, competition, candidate selection, finance and dissolution rules | S1, S2, S6 |
| RC-ARG-13 | 1966 | Interim, evntid 1949 | Act and Statute of the Argentine Revolution: Congress and all parties dissolved, Supreme Court displaced, presidential legislative authority and military succession instituted | S1, S2, S7 |
| RC-ARG-14 | 1970 | Amendment, evntid 3718 | Law 18,713 required Junta consideration and countersignature for nationally significant laws/decrees and changed executive/Junta competences | S1, S2, S7 |
| RC-ARG-15 | 1971 | Amendment, evntid 3710, plus statutes | The Statute amendment made the Junta the governing organ and reallocated executive/legislative power; Law 19,102 restored general party organization/competition and national electoral adjudication | S1, S2, S7 |
| RC-ARG-16 | 1972 | Reinstated, evntid 1279 | Fundamental Statute directly elected president and senators, shortened and synchronized terms, allowed one presidential reelection, and changed budget, urgency, quorum and judicial-accountability rules; Law 19,945 supplied the new National Electoral Code | S1, S2, S8 |
| RC-ARG-17 | 1973 | Non-event | Law 20,508 extinguished political incapacities attached to earlier political/military offenses and required restitution of rights (Articles 2 and 5), directly restoring national political access; Law 20,175's voting/scrutineer procedure is not the basis | S1, S2, S8 |
| RC-ARG-18 | 1975 | Non-event | Law 21,018 replaced the Organic Party Law and state-subsidy/permanent-fund rules; Law 20,972 created a general presidential-succession and legislative-selection mechanism | S1, S2, S8 |
| RC-ARG-19 | 1976 | Interim, evntid 3711 | Act, Statute and Junta regulations transferred constituent, executive and legislative authority to military organs; Law 21,323 suspended and penalized national party activity | S1, S2, S9 |
| RC-ARG-20 | 1978 | Amendment, evntid 1950 | The 26 July Junta law replaced Statute Article 6 and the Junta/executive/Legislative Advisory Commission regulations, changing national legislative allocation and procedure | S1, S2, S9 |
| RC-ARG-21 | 1982 | Amendment, evntid 3713, plus statutes | The 22 June Junta statute and its September replacement altered national governing authority; Laws 22,624 and 22,627 lifted political restrictions and established party recognition, organization and competition | S1, S2, S9 |
| RC-ARG-22 | 1983 | Reinstated, evntid 3714, plus statutes | Restoration of constitutional national authority; Laws 22,734, 22,838 and 22,864 recast parties, candidacy, electoral adjudication and national selection | S1, S2, S9, S20 |
| RC-ARG-23 | 1984 | Non-event | Law 23,048 created a permanent fund expressly supporting recognized parties' institutional functions; Law 23,098 established a general national habeas-corpus check on public authority | S1, S2, S10 |
| RC-ARG-24 | 1985 | Non-event | Law 23,298 replaced the general national party legal-personality, competition, internal democracy, finance, dissolution and judicial-control regime | S1, S2, S10 |
| RC-ARG-25 | 1986 | Non-event | Law 23,476, promulgated 1 December 1986, changed national party confederation/alliance rights and electoral-register rules; publication in 1987 is not a second event | S1, S2, S10 |
| RC-ARG-26 | 1988 | Non-event | Law 23,554 allocated national defense direction and control among President, ministers and military organs within constitutional civilian authority | S1, S2, S11 |
| RC-ARG-27 | 1989 | Non-event | Law 23,696 declared administrative emergency and delegated time-limited legislative/reorganization authority to the national executive; economic/privatization components are excluded but the authority component qualifies | S1, S2, S11, S25 |
| RC-ARG-28 | 1990 | Non-event | Law 23,774 enlarged the Supreme Court from five to nine, changing national judicial composition and checking capacity | S1, S2, S11 |
| RC-ARG-29 | 1991 | Non-event | Law 24,007 created overseas national electoral participation; Law 24,012 imposed enforceable gender requirements for national candidate lists | S1, S2, S11 |
| RC-ARG-30 | 1992 | Non-event | Law 24,059 instituted internal-security allocation and parliamentary control; Law 24,156 created congressional external audit, the AGN, annual investment-account and public-control machinery | S1, S2, S11 |
| RC-ARG-31 | 1993 | Non-event | Law 24,284 created a national Ombudsman within Congress with autonomous investigation/reporting authority; the separate one-off constituent declaration is not the basis | S1, S2, S11 |
| RC-ARG-32 | 1994 | Amendment, evntid 38 | Constitutional replacement of national direct presidential/Senate selection, presidential reelection, Chief of Cabinet responsibility, decree limits, judicial governance, audit, ombudsman and popular initiative; Law 24,379 also amended the Ombudsman regime | S1, S2, S3, S12 |
| RC-ARG-33 | 1995 | Non-event | Law 24,444, promulgated 11 January 1995, implemented direct presidential and Senate selection, second-round rules, list exclusion and candidacy/scrutiny authority | S1, S2, S12 |
| RC-ARG-34 | 1997 | Non-event | Law 24,937 organized the Council of the Magistracy and Judicial Trial Jury, transferring selection, discipline and administration; Law 24,904 changed national electoral exclusions | S1, S2, S13 |
| RC-ARG-35 | 1998 | Non-event | Law 24,946 organized an independent, functionally and financially autonomous Public Ministry and its national appointment/accountability rules | S1, S2, S13 |
| RC-ARG-36 | 1999 | Non-event | Law 25,188 made ethical conduct a condition of national office tenure, created disclosure/incompatibility rules and an independent congressional Public Ethics Commission; Law 25,233 added anti-corruption machinery | S1, S2, S13 |
| RC-ARG-37 | 2000 | Non-event | Law 25,320 replaced national legislator/official/magistrate immunity, desafuero and removal procedure | S1, S2, S13 |
| RC-ARG-38 | 2001 | Non-event | Law 25,432 created general binding and non-binding national popular-consultation mechanisms with electoral-judicial administration and legislative effects | S1, S2, S14 |
| RC-ARG-39 | 2002 | Non-event | Law 25,561 delegated broad emergency authority; Law 25,600 replaced permanent ordinary and campaign party finance; Laws 25,610, 25,611 and 25,658 changed national party/electoral selection and administration | S1, S2, S14, S25 |
| RC-ARG-40 | 2003 | Non-event | Law 25,858, promulgated 29 December 2003, restored voting rights to pretrial detainees and removed electoral exclusions; Law 25,716, promulgated in January, replaced general presidential-succession rules | S1, S2, S14 |
| RC-ARG-41 | 2006 | Non-event | Law 26,080 replaced the Chief Justice's ex officio Council presidency with election by the Council majority, admitted the executive representative to the unified Discipline/Accusation Commission, changed shortlist-selection bodies and reconstituted the removal jury; Law 26,122 created general congressional review of urgent/delegated decrees; Law 26,191 replaced party-regime rules | S1, S2, S15, S27 |
| RC-ARG-42 | 2007 | Non-event | Law 26,215, promulgated 15 January 2007, replaced Law 25,600 and established recurring annual institutional-development support, tax treatment, party accounting, audit, campaign and sanctions rules | S1, S2, S15, S23 |
| RC-ARG-43 | 2009 | Non-event | Law 26,571 changed party recognition/caducity, internal candidate selection, mandatory simultaneous open primaries, campaign finance and national electoral administration | S1, S2, S15 |
| RC-ARG-44 | 2012 | Non-event | Law 26,774 extended national voting rights to citizens aged 16–17 and changed party/electoral rules accordingly | S1, S2, S16 |
| RC-ARG-45 | 2013 | Non-event | Law 26,855 changed Council composition and introduced direct election and party-linked selection of judicial-governance members; subsequent invalidation does not erase its promulgation, but prevents structural implementation | S1, S2, S16, S26 |
| RC-ARG-46 | 2015 | Non-event | Laws 27,148 and 27,149 split and replaced the organic Public Ministry regimes, defining independent prosecutorial/defence authority, tenure, appointment and accountability | S1, S2, S16 |
| RC-ARG-47 | 2017 | Non-event | Law 27,412 required alternating gender parity in national candidate lists and party authorities and attached party-caducity sanctions | S1, S2, S16 |
| RC-ARG-48 | 2019 | Non-event | Law 27,504 replaced national public/private party finance, permanent-fund administration, reporting, campaign and electoral-audit rules | S1, S2, S16 |

All other years have `regime_change = 0`.

## 3. Complete CCP disposition

| CCP year/event | Disposition |
|---|---|
| 1949 amendment, evntid 36 | **Accepted — RC-ARG-02:** national replacement constitutional and party rules |
| 1956 amendment, evntid 37 | **Accepted — RC-ARG-06:** restoration of pre-1949 national political rules |
| 1957 amendment, evntid 1278 | **CCP content excluded; separate statute accepted — RC-ARG-07:** Article 14 bis/social-labor content is outside scope; Decree-Law 4,034 independently qualifies |
| 1966 interim, evntid 1949 | **Accepted — RC-ARG-13:** national de facto governing Statute |
| 1970 amendment, evntid 3718 | **Accepted — RC-ARG-14:** Junta/executive national lawmaking authority |
| 1971 amendment, evntid 3710 | **Accepted — RC-ARG-15:** governing-organ and party/electoral changes |
| 1972 reinstated, evntid 1279 | **Accepted — RC-ARG-16:** temporary national constitutional selection and authority rules |
| 1976 interim, evntid 3711 | **Accepted — RC-ARG-19:** national military governing order and party suspension |
| 1978 amendment, evntid 1950 | **Accepted — RC-ARG-20:** Statute Article 6 and national Junta/legislative procedure |
| 1979 amendment, evntid 3712 | **Excluded:** the 19 December Political Bases announced a future political/constitutional program but did not itself institute an operative general national selection or checking rule; future-oriented military representation claims are not treated as accomplished law |
| 1982 amendment, evntid 3713 | **Accepted — RC-ARG-21:** Junta-order and separate party-political statutes |
| 1983 reinstated, evntid 3714 | **Accepted — RC-ARG-22:** constitutional restoration and national electoral statutes |
| 1994 amendment, evntid 38 | **Accepted — RC-ARG-32:** extensive national political-content reform |

The **62 non-event years** are 1945–1948, 1950–1955, 1958–1965, 1967–1969,
1973–1975, 1977, 1980–1981, 1984–1993, and 1995–2019. They remain zero unless
a separate official act is expressly accepted in the ledger. This accounts for
all 75 CCP chronology rows.

## 4. Additional non-CCP candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1945 Decree-Laws 25,251 and 28,959 calling/rescheduling the 1946 general election | Transitional implementation of existing constitutional selection, not a new general electoral rule; operative evidence for PS-ARG-01 only |
| 1946 presidential inauguration, congressional reconstitution and party mergers | Operation of restored institutions and party organization, not a new general national rule |
| 1948 recognition of the Peronist Party | Individual party recognition, not a general party-registration statute |
| 1950–1952 ordinary registers, constituency maintenance and election calls | Technical administration and scheduled operation; 1951 and 1953 rest on separately identified substantive laws |
| 1959 Law 15,262 and Decree 17,265 on simultaneous national/provincial elections | Coordination, dates and administration, without a new general national selection/access rule; no separate 1961 event from delayed publication |
| 1960–1961 routine electoral regulations | No substantive national access/selection change demonstrated |
| 1962 annulment of particular March election results | Contested operative exclusion evidence, but a specific annulment is not a general rule; RC-ARG-09 rests on party/electoral statutes and Congress dissolution |
| 1963 Decree-Law 787 on provincial electoral sections | Provincial/technical administration; RC-ARG-10 instead rests on Decree-Law 5,069 |
| 1967–1969 defense, university and public-order laws | Education, labor, security or ordinary administration without a new general national political rule |
| 1973 Law 20,175 | Voting and party-scrutineer procedure without a demonstrated new substantive selection/access rule; RC-ARG-17 instead rests on Law 20,508's express extinction of incapacities and restitution of rights |
| 1974 Perón's death and vice-presidential succession | Individual succession under existing rules |
| 1975 state-of-siege decrees | Activation of pre-existing emergency authority; RC-ARG-18 rests on the party and succession statutes |
| 1977–1981 internal military succession and defense administration | Individual replacement/apparatus administration; no qualifying general rule beyond the accepted 1978 order |
| 1979 Political Bases | Programmatic transition plan, excluded as explained in the CCP disposition |
| 1983 CONADEP creation | Specific transitional inquiry, not a new general national checking mechanism |
| 1984 Law 23,168, promulgated January 1985 | Provisional electoral-list printing/exhibition administration only; excluded from the 1985 positive year |
| 1986 Punto Final and 1987 Due Obedience | Ordinary criminal amnesty/limitation rules, not national political access or a new general institutional check |
| 1987 publication of Law 23,476 | The promulgation event belongs to 1986; no duplicate annual event |
| 1989 early transfer from Alfonsín to Menem | Individual succession/alternation, not a new succession statute |
| 1990 pardons | Individual executive clemency, not a general political rule |
| 1993 Law 24,309 declaring constitutional reform necessary and selecting one convention | Specific transitional implementation; the general Ombudsman Law 24,284 independently qualifies |
| 1994 Buenos Aires autonomy and municipal components | Subnational content excluded; RC-ARG-32 rests on national rules |
| 1996 annual budget setting a party-subsidy amount | Amount revision implementing an existing mechanism, not a new general rule |
| 1998 territorial/fiscal reforms | Subnational/economic content; RC-ARG-35 rests on the Public Ministry |
| 1999 Law 25,233 standing alone | Internal executive anti-corruption administration would be insufficient; RC-ARG-36 rests on Law 25,188's office-tenure and congressional checking rules |
| 2001 December resignations and legislative succession | Operation/contested application of succession rules, not a new general act |
| 2004 Law 25,983 | Fixed the October election date and notice period; expressly excluded technical election-date administration |
| 2005 routine constituency and voting amendments | No substantive national access/selection change established |
| 2006 national defense regulation | Additional executive/military organization collapses into an already positive year; it is not the structural second dimension |
| 2008 repeal of the Code of Military Justice | Ordinary military criminal jurisdiction/procedure, not a general national political check |
| 2009 Law 26,522 audiovisual regulation | Regulatory/media-governance content does not independently establish a national political-access rule; considered only as a possible party–state structural candidate below |
| 2010–2011 implementation regulations and first PASO election | Operation of 2009 rules, not new annual formal events |
| 2014 civil/commercial code and ordinary judicial procedure | Excluded subject matter |
| 2015 decrees appointing particular prosecutors or judges | Individual appointments, not general rules |
| 2016 Law 27,275 access to information | General transparency rights and administrative enforcement without a demonstrated new interbranch political checking rule |
| 2016 Law 27,337 mandatory presidential debates | Campaign communication regulation, not candidate selection, tenure or institutional checking |
| 2018 electoral administration and budget measures | No new general national political rule demonstrated |
| All ordinary elections, government formation, alternation and court judgments | Operate existing rules; judgments can corroborate operation but are not automatically formal events |

## 5. Accepted StructuralChange episodes

Each accepted pair uses different dimensions and satisfies
`effective_end_year - effective_start_year <= 2`. A later election supplies
operation only where stated. Seat totals, incumbent victories and persistence do
not supply dimensions.

### PS-ARG-01 — process [1945,1946], principal year 1946

**Confidence: high. Direction: positive, restoration of representative and
legislative operation.**

- **(b) Opposition competition/representation — anchor and effective evidence:**
  the 1945 general-election call restored party competition under the existing
  electoral Constitution. On **24 February 1946**, multiple national parties,
  including the Labor Party, UCR-Junta Renovadora, UCR/Union Democrática and
  other opposition organizations, actually contested national executive and
  legislative mandates (S17).
- **(a) Legislature/separation — anchor and effective evidence:** the same
  restoration process reconstituted the elected national Congress in **1946**,
  ending its displacement by the 1943 de facto order. The new executive and
  Congress assumed their respective constitutional functions (S3, S17).

The legal rules largely predate the panel; the event is the documented effective
restoration, not Perón's victory itself.

### PS-ARG-02 — process [1949,1951], principal year 1951

**Confidence: high. Direction: mixed — weaker presidential rotation control and
more direct territorial deputy selection.**

- **(d) Control of rulers — anchor:** the 1949 Constitution removed the prior
  prohibition on immediate presidential reelection (S3). The new legal capacity
  was self-executing in **1949**; Perón's 1951 reelection confirms operation but
  does not supply the dimension.
- **(b) Form of representation — anchor:** Law 14,032 replaced the previous
  list/incomplete-list design with single-member territorial deputy
  constituencies (S4, S18).
- **Effective evidence:** those constituencies actually selected deputies in the
  **1951** national election (S4, S18). This is changed representative form, not
  female franchise expansion or a seat calculation.

Effective pair: 1949 (d) and 1951 (b), difference 2.

### PS-ARG-03 — process [1955,1955], principal year 1955

**Confidence: high. Direction: negative concentration and opposition exclusion.**

- **(a) Concentration — legal/institutional anchors:** the September de facto
  order displaced Congress and the Supreme Court; Decree-Law 2,908 of
  13 November then required Revolutionary Military Council concurrence in
  decree-laws and senior appointments (S5, S28).
- **Operative evidence:** Casa Rosada's institutional record lists congressional
  dissolution and dismissal of the Court's members as accomplished measures of
  the Lonardi government, not merely proposed powers. Congress did not continue
  legislating: Decree-Law 3,855 was issued on 24 November by the provisional
  president exercising legislative power and was signed by the vice president
  and ministers. The coding therefore rests on actual legislative displacement
  in **1955**; the promulgation of Decree-Law 2,908 alone is not treated as proof
  that the Military Council exercised every power assigned to it (S5, S28).
- **(b) Opposition exclusion — legal anchor and operative effect:** Article 1 of
  Decree-Law 3,855 itself declared the male and female Peronist parties dissolved
  nationwide, making the exclusion immediately operative in **1955**. Article 2
  ordered the Interior Ministry and federal interventions to take custody of
  party assets. Decree-Law 4,161/56 subsequently recited that dissolution and
  enforced the associated Peronist prohibition. This finding does not assume
  that every asset transfer was completed in 1955 (S5, S28).

Both dimensions were effective in 1955. Party-asset seizure corroborates (c),
but is not split into an unnecessary third effect.

### PS-ARG-04 — process [1956,1957], principal year 1957

**Confidence: medium-high. Direction: mixed — restored term control but continued
Peronist exclusion; representative form changed to PR lists. Alternative
endpoint: 1958.**

- **(d) Control of rulers — anchor/effective evidence:** the 1956 restoration
  reinstated the pre-1949 prohibition on immediate presidential reelection. This
  self-executing limit changed legal capacity in **1956** (S3, S5).
- **(b) Form of representation — anchor:** Decree-Law 4,034/57 abolished Law
  14,032 and replaced single-member districts with national list-based
  proportional selection (S5, S18).
- **Effective evidence:** the new list rules operated in the **July 1957**
  national Constituent Convention election (S5, S18). A defensible alternative
  waits for their use in the **February 1958 general election**; that would move
  the principal year to 1958. The principal code uses the documented 1957
  national constituent selection.

Effective pair: 1956 (d) and 1957 (b), difference 1.

### PS-ARG-05 — process [1958,1958], principal year 1958

**Confidence: medium-high. Direction: positive restoration, limited by continuing
Peronist party exclusion.**

- **(a) Legislative checking — anchor/evidence:** the 1957–1958 election
  instruments reconstituted national representative institutions; the elected
  Congress and executive took office in **May 1958**, ending the direct
  legislative displacement instituted in 1955 (S5).
- **(b) Opposition access — anchor/evidence:** Law 14,444 repealed political,
  administrative and union disqualifications and propaganda restrictions in
  **1958**, actually restoring eligibility to persons covered by those measures
  (S5). This was a partial liberalization, not full Peronist legalization.

This episode uses new 1958 changes, not persistence of the 1955 ban or the 1957
PR rule.

### PS-ARG-06 — process [1962,1962], principal year 1962

**Confidence: high. Direction: negative concentration and exclusion.**

- **(a) Legislative displacement — anchor/evidence:** Decree 2,887 of 3 April
  dissolved the national Congress after the military removal of Frondizi; the
  legislature ceased operating in **1962** (S19).
- **(b) Opposition/representative exclusion — anchors/evidence:** the March
  election results were annulled and the 1962 party statutes imposed renewed
  ideological and Peronist-related recognition/candidacy restrictions. These
  exclusions actually governed national competition in **1962** (S6, S19).

The Guido succession alone is not the event; actual congressional displacement
and operative party exclusion are.

### PS-ARG-07 — process [1963,1964], principal year 1964

**Confidence: medium-high. Direction: positive restoration. Alternative endpoint:
1965.**

- **(a) Legislative restoration — anchor/evidence:** the July 1963 election and
  October inauguration reconstituted Congress and constitutional executive
  authority in **1963** (S19).
- **(b) Opposition access — anchor/evidence:** Law 16,648, promulgated in
  November **1964**, repealed Peronist-propaganda and associated political
  restrictions, ending their operative criminal/political exclusion (S6).
- **Alternative:** Law 16,652's general 1965 party statute supplies a later
  consolidation endpoint, but the 1964 repeal is the earlier documented change.

Effective pair: 1963 (a) and 1964 (b), difference 1.

### PS-ARG-08 — process [1966,1966], principal year 1966

**Confidence: high. Direction: negative concentration and exclusion.**

- **(a) Concentration — anchors/evidence:** on 28 June 1966 the Act dissolved
  Congress and removed the Supreme Court; the Statute gave the president the
  legislative powers of Congress. The military president immediately exercised
  those powers (S7).
- **(b) Party/representation exclusion — anchor/evidence:** point 5 of the Act
  dissolved every political party and the organizations were deprived of
  operation/assets in **1966** (S7).

Both dimensions were effective in 1966.

### PS-ARG-09 — process [1971,1973], principal year 1973

**Confidence: high. Direction: positive restoration of party representation and
legislative authority.**

- **(b) Opposition competition/direct representation — anchors:** Law 19,102/71
  restored general party organization; the 1972 Fundamental Statute and
  Electoral Code supplied direct national executive/Senate selection and open
  list competition (S7, S8).
- **Effective evidence:** Peronist and other national parties actually contested
  the **11 March 1973** election under these rules (S8, S20).
- **(a) Legislative restoration — anchor/evidence:** the constitutional Congress
  was elected and assumed legislative functions with the new executive on
  **25 May 1973**, displacing the 1966 Statute order (S8, S20).

The threshold uses effective 1973 operation, not merely the 1971–1972 texts.

### PS-ARG-10 — process [1976,1976], principal year 1976

**Confidence: high. Direction: negative concentration and exclusion.**

- **(a) Concentration — anchors/evidence:** the 24 March Act and Statute vested
  supreme authority in the Junta, dissolved Congress and allocated executive and
  legislative power to military organs, which immediately operated (S9).
- **(b) Opposition exclusion — anchor/evidence:** Junta Decree 6 and Law 21,323
  suspended party activity nationally and attached penalties; parties ceased
  lawful operation in **1976** (S9).

Both dimensions were effective in 1976.

### PS-ARG-11 — process [1982,1983], principal year 1983

**Confidence: high. Direction: positive restoration.**

- **(b) Party competition/representation — anchor:** Laws 22,624 and 22,627/82
  lifted restrictions and supplied general party recognition and competition;
  Laws 22,734, 22,838 and 22,864/83 completed the electoral framework (S9).
- **Effective evidence:** multiple parties, including the Justicialist Party,
  contested the **30 October 1983** national election (S9, S20).
- **(a) Legislative/separation restoration — anchor/evidence:** the restored
  constitutional order ended Junta legislative authority; the elected Congress
  and President assumed their functions on **10 December 1983** (S9, S20).

Both dimensions were effective in 1983. Alternation is corroboration, not a
third dimension.

### PS-ARG-12 — process [1994,1995], principal year 1995

**Confidence: medium-high. Direction: mixed — new congressional checking and
limited presidential continuity control.**

- **(d) Control of rulers — anchor/effective evidence:** the 1994 Constitution
  shortened the presidential term to four years and permitted one immediate
  reelection. Menem actually used the new eligibility in the **14 May 1995**
  election (S3, S12, S21).
- **(a) Congressional checking — anchor:** the Constitution created a Chief of
  Cabinet responsible to Congress, monthly reporting, interpellation and
  possible censure, and subjected urgent/delegated decrees to a bicameral
  commission (S3, S12).
- **Effective evidence:** the office began operation on **8 July 1995**, and its
  heads subsequently appeared for the new congressional report mechanism; the
  first operating cycle was in **1995** (S12, S21).

Both dimensions were effective in 1995. The direct Senate rule was delayed until
2001 and is not used here. A 1994 principal year would confuse promulgation with
operation.

### PS-ARG-13 — process [1994,2002], principal year 2002

**Confidence: medium-high. Direction: mixed — direct territorial Senate
representation followed by emergency executive concentration. Alternative
endpoint: 2003.**

- **(b) Direct representation — anchor:** the 1994 Constitution and Law 24,444
  replaced indirect provincial-legislature Senate selection with direct election,
  while expressly deferring general operation until 2001 (S3, S12, S24).
- **Effective evidence:** voters directly selected the renewed national Senate in
  the **14 October 2001** election (S24).
- **(a) Emergency concentration — anchor:** Law 25,561 of January **2002**
  delegated broad economic/administrative legislative authority to the executive
  under Article 76 (S14, S25).
- **Effective evidence:** the executive exercised the delegated emergency
  authority through implementing decrees in **2002**; this was actual decree
  legislation, not merely the statute's enactment (S14, S25).

Effective pair: 2001 (b) and 2002 (a), difference 1. **Alternative endpoint
2003:** if the time-limited economic emergency is treated as insufficiently
transformative, Law 25,600's permanent ordinary party-finance regime has its
best documented operating allocation in **2003**, yielding a 2001 (b) + 2003 (c)
pair. The principal code uses the direct emergency operation.

### PS-ARG-14 — process [2006,2007], principal year 2007

**Confidence: medium-high. Direction: mixed — greater political weight in
judicial governance plus durable multiparty integration into public finance.**

- **(a) Judicial-governance transfer — legal anchors and whose power shifted:**
  Law 26,080 made four concrete changes to decision authority, rather than only
  reducing Council membership (S15, S27):
  1. **Council agenda/executive authority:** under Law 24,937 Article 10, the
     Chief Justice presided automatically. Under Law 26,080 Articles 6–7, the
     Council's absolute majority elects the president and vice president for
     one-year terms. Resolution 97/2007 Article 19 gives that president direction
     of sessions, assignment of business to commissions, referral of judicial
     complaints and administrative authority. This shifted those powers away
     from the Chief Justice's ex officio control to the elected Council majority.
  2. **Discipline and accusation:** Law 24,937 Articles 7(12) and 14 required
     two-thirds of members present to sanction a judge and expressly excluded
     the executive representative from the Discipline Commission. Law 26,080
     Articles 7(12), 8 and 10 lowered the plenary sanction vote to an absolute
     majority of members present and put the executive representative, two
     senators and two deputies on the unified nine-member Discipline and
     Accusation Commission, alongside two judges, one lawyer and one academic.
     Political appointees thereby acquired participation in proposing both
     disciplinary sanctions and removal accusations from which the executive
     had previously been excluded.
  3. **Shortlist production:** Law 26,080 Articles 12–13 fixed a Selection
     Commission of three judges, three deputies, the executive representative
     and one academic, excluding the lawyers' estate from that commission, and
     replaced each judge/lawyer/professor selection jury with two judges and
     two professors. The plenary still sends binding shortlists by a two-thirds
     vote; the coding does not claim that the political bloc could appoint
     judges unilaterally. It records a material change in the bodies controlling
     competitions and proposed shortlists.
  4. **Removal adjudication:** Law 24,937 Articles 22 and 25 supplied a
     nine-member jury of three judges, three legislators and three lawyers,
     with six votes to remove. Law 26,080 Articles 14 and 22–26 substituted a
     seven-member jury of four legislators, two judges and one lawyer, with
     five votes to remove, applicable to designations from **1 March 2007**.
- **Operative evidence of the transfer:** the new thirteen-member Council
  assumed office on **17 November 2006**, with the Chief Justice departing the
  body. On **30 November 2006**, lawyer Pablo Mosca defeated judge Luis María
  Cabral seven votes to six and actually became president under the new
  elective rule (S27). On **22 March 2007**, that Council adopted Resolutions
  97 and 98; Resolution 98's named signatories include executive representative
  Marcela Losardo and the legislative members, and its Article 22 puts sanction
  and removal proposals through the new unified commission (S27). Jury
  Resolution 4/2007 then implemented the seven-member/five-vote removal rules.
  In **August 2007**, the new Council unanimously voted to accuse and suspend
  Tiscornia—the first suspension by the thirteen-member body—and the
  reconstituted jury actually removed him on **17 December 2007** (S27).
  ACIJ's official-record review records 17 ordinary
  and two extraordinary plenary sessions and 52 completed competitions in 2007;
  its 2007–2009 phase totals 165 binding shortlists and 20 disciplinary
  sanctions (S22). Thus the operative record demonstrates exercise of the
  transferred presidency, discipline/accusation, shortlist and removal powers;
  the 19/20-to-13 membership arithmetic is not the dimension-(a) basis.
  Law 26,122 remains same-dimension checking evidence, not a second dimension.
- **(c) Party–state relationship — anchor:** Law 26,215, promulgated in January
  **2007**, repealed Law 25,600 and created a replacement annual public-finance
  regime for continuing parties' institutional development, training and
  ordinary administration, with recurring budget contributions and audit
  (Articles 5–13) (S15).
- **Effective evidence:** the new financing and election cycle operated in
  **2007**; contemporary financial reporting records parties receiving over
  ARS 35 million that year and Poder Ciudadano documents the recurring party
  budgets/public allocations (S23).
- **Durable-integration finding:** beneficiaries were continuing party
  organizations and ordinary institutional activity, not only candidates or a
  one-off campaign reimbursement. Direction is mixed: transparent rule-based
  multiparty support coexists with durable party dependence on the state.

Effective pair: 2006 (a) and 2007 (c), difference 1.

## 6. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1947–1949 | Women's suffrage, new Constitution and presidential reelection | Franchise expansion is not automatically (b); before 1951 there is only the supported new (d), not a completed second dimension |
| 1953–1954 | Senate minority allocation and normal midterm election | Composition/allocation arithmetic without changed representative independence or another dimension |
| 1956 alone | Restored term limit and continued Peronist prohibition | New (d); the ban had already operated in PS-ARG-03 and cannot be reused as a new dimension |
| 1958 alternative based only on PR | 1957 PR rule operating again | Persistence/second election is not a new dimension; PS-ARG-05 instead uses new legislative restoration and repeal of disqualifications |
| 1959–1961 | Simultaneous elections and registers | Technical administration; no supported dimension |
| 1963 election before the 1964 repeal | Restoration of Congress with continued Peronist restrictions | (a) only until Law 16,648; PS-ARG-07 correctly waits for (b) |
| 1965 party finance and party legalization | State aid, postal/transport franchises and campaign support | (b) can consolidate PS-ARG-07, but durable ordinary-party financing/payments are unresolved; no new (c) inferred |
| 1970–1972 | Junta lawmaking amendments, direct selection and new term rule | Junta changes remain (a); formal direct selection did not operate until 1973, which completes PS-ARG-09 |
| 1975–1976 early endpoint | Permanent fund, presidential succession and coup | Succession rules are not relabelled as (d); (c) operation is not sufficiently established before the coup, and PS-ARG-10 uses the independently documented 1976 pair |
| 1978–1981 | Junta procedure and 1979 Political Bases | Repeated (a) concentration plus unimplemented political program; no new second dimension |
| 1982 opening before Congress restoration | Party re-registration and removal of restrictions | (b) candidate only; PS-ARG-11 completes with 1983 operation |
| 1984–1986 | Institutional party fund, party law and alliances | New (c) candidate in 1984, but 1983 dimensions already completed PS-ARG-11 and cannot be reused through persistence; no distinct new second dimension |
| 1987–1990 | Alliance publication, defense, emergency delegation and Court enlargement | Checking/concentration remains (a); no demonstrated separate (b), (c) or (d) pair |
| 1991–1994 | Gender quota, audit, internal security and Ombudsman | Quota/access does not by itself prove (b); Ombudsman lacked early operative appointment; audit/security/checking remain (a) |
| 1994 text-only combinations | Reelection, direct Senate, Council, AGN and Ombudsman | Direct Senate waited until 2001; Council began in 1998; no inference from promulgation. PS-ARG-12 uses only operative 1995 (a)+(d) |
| 1997–2000 | Council, Public Ministry, ethics and immunities | Repeated checking under (a); no effective second dimension. The Public Ethics Commission's changed operation is insufficiently documented for a 1999–2001 threshold |
| 2000–2001 alternative | Immunities/desafuero followed by direct Senate | Serious (a)+(b) candidate, but a new operative checking capacity in 2000 was not established beyond changed procedure; PS-ARG-13 uses the stronger 2002 emergency implementation |
| 2001 direct Senate plus 1998 Council | Two different formal anchors | Effective gap `2001 - 1998 = 3`, outside the rule |
| 2002–2003 finance alternative | Law 25,600 and annual funding from 2003 | Retained only as the PS-ARG-13 alternative; it cannot create another episode by reusing 2001 representation |
| 2003 detainee voting | Restored franchise | National access, not automatically independence of representation; no second dimension |
| 2004–2005 | Fixed election date and routine electoral implementation | Technical administration; no dimension |
| 2006–2007 membership-only reading | Council reduced from 20 to 13 and political/judicial/professional proportions changed | **Rejected as an insufficient standalone basis:** size and balance arithmetic alone do not establish §9(a). PS-ARG-14 instead rests on the elective transfer of the Chief Justice's presidency, executive entry into discipline/accusation and changed sanction threshold, changed shortlist/removal bodies, and the Mosca election, 2007 operating regulations and Tiscornia removal (S22, S27) |
| 2009–2011 PASO | Open internal candidate selection first operated in 2011 | Strong new (b) candidate, but only one new supported dimension; existing party-finance persistence cannot supply a new (c) |
| 2009 media law | Public-media regulatory and appointment machinery | Possible (c), but durable ruling-party capture with actual operation was not established to the required standard; no pair |
| 2013 judicial reform | Direct election of Council members | Key provisions were suspended/invalidated before operating; formal RC-ARG-45 only |
| 2015–2017 | Public Ministry split, access to information, debates and parity | Public Ministry/access changes remain (a) or general rights; parity changes candidacy access, not automatically representative independence; no distinct pair |
| 2019 | Replacement party-finance regime | New (c) candidate only; no second effective dimension by 2019 |
| Ordinary elections and alternation throughout | 1946, 1958, 1973, 1983, 1989, 1999, 2003, 2007, 2015 and others | Corroborate operation only where expressly used; they do not independently create dimensions or move dates |

All remaining windows have at most one supported new effective dimension,
unimplemented text, same-dimension repetition, or an effective gap greater than
two years.

## 7. Annual-file construction and interpretation

`.step4_work/ARG.csv` contains exactly 75 rows, 1945–2019 inclusive:

- `regime_change = 1` for RC-ARG-01 through RC-ARG-48, otherwise 0;
- `structural_change = 1` only in the 14 principal years;
- `regime_event_id` is the sequential annual ledger ID and is empty in formal
  zero years;
- `structural_episode_id` appears only in the principal threshold year and is
  empty elsewhere;
- multiple acts in a year collapse into one annual formal ID.

Thus 1946 has an effective structural event without a new general formal act,
while 1957 has a formal one through a separate electoral statute even though the
CCP constitutional amendment is excluded. The direct Senate rule promulgated in
1994 becomes structurally effective in 2001, and Law 24,444's formal year is 1995.
The series records national formal rules and effective changes in specified power
dimensions, not democracy scores or claims of institutional completion.

### Residual evidence limits for review

1. The 1979 Political Bases are classified as programmatic rather than an
   operative general rule; the official compilation is retained for audit.
2. Public financing in 1965, 1975 and 1985 was not used as a structural (c)
   dimension because the record reviewed did not establish durable ordinary
   organizational support and actual payments with the same clarity as 2007.
3. The 2002 party-finance regime's clearest annual operating allocation found is
   2003; it is therefore used only in the stated PS-ARG-13 alternative.
4. The operative independence of the 1999 Public Ethics Commission was not
   established sufficiently to support a 1999–2001 structural episode.
5. Law 26,855/13 is retained as a promulgated formal event but no structural
   dimension is inferred because its central provisions did not operate.

# Chile Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review; staging rows pending canonical merge.**
The annual rows are in `.step4_work/CHL.csv`. They have not been merged into
`data_clean/regime_structural.csv`. `StructuralChange` is the episode-level label
for the panel's `power_structure` variable. No economic outcome, V-Dem, Polity, or
CHISOLS classification was used. Elections and alternation corroborate operation
only where expressly stated.

Chile is **one continuous panel country** throughout. CHL covers the same national
state under the 1925 Constitution, the 1973 coup and Junta, the Constitutional
Acts, the 1980 Constitution and its delayed entry into force, the transition, and
the 1989–2019 constitutional/statutory order. A coup or constitutional replacement
changes the legal order inside the series; it does not create a new panel country.

## Result

- `RegimeChange = 1` in **38 country-years**: **1948, 1949, 1958, 1960,
  1962, 1965, 1967, 1969–1971, 1973–1977, 1980, 1981, 1985–1990,
  1994, 1997–2000, 2002–2005, 2009, 2012, 2014–2016, and 2019**.
- `StructuralChange = 1` in **six principal years**: **1973, 1977, 1987,
  1990, 2006, and 2016**.
- CCP has **75 CHL rows**: **36 amendment years, one new constitution
  (1980), and 38 non-event years**. There are no CCP reinstatement,
  suspension, or interim events in the window. Twenty CCP event years qualify
  directly; four remain positive through separate statutes (1986, 2003, 2012,
  2016); thirteen are zero. Fourteen CCP non-event years qualify through
  separate statutes.
- Formal dating uses official promulgation, or formal entry into force where
  that is the instrument's governing convention. Important distinctions are
  DL 1.319, signed **31 December 1975** and published 9 January 1976;
  Law 19.597, promulgated **24 December 1998** and published 14 January
  1999; and Law 20.414, promulgated **28 December 2009** and published
  4 January 2010. They are not duplicated in the publication years. The 1980
  Constitution is a 1980 formal event but entered into force on **11 March
  1981**. No accepted row requires a cross-year correction to CCP.

## Named source register

S1 and S2 were screened for every CHL row in 1945–2019. S2 was read with
`pandas.read_stata(..., convert_categoricals=False)`. Its military-era rows,
1986, and several recent rows are imputed reproductions of the constitutional
order, not descriptions of the particular amending act. The official instruments
below decide content.

- **S1 — Comparative Constitutions Project, Chronology v6, Chile rows:** local
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
  COW code 155 has exactly 75 rows and 37 event years in the coding window.
- **S2 — Comparative Constitutions Project, Content v3, Chile rows:** local
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/).
- **S3 — Official constitutional baseline and continuity:** [BCN, 1925
  constitutional history and complete reform list](https://www.bcn.cl/constitucion1925/historia.html);
  [BCN, constitutions and Constitutional Acts](https://www.bcn.cl/historiapolitica/constituciones/index.html);
  [LeyChile, 1925 consolidated text](https://www.bcn.cl/leychile/navegar?idNorma=241091);
  [LeyChile, DL 3.464/1980](https://www.bcn.cl/leychile/navegar?idNorma=7129);
  [BCN constitutional-history guide](https://www.bcn.cl/formacioncivica/detalle_guia?h=10221.3/45676).
- **S4 — BCN official electoral chronology and legal explanations:** [1925–1973
  electoral history](https://www.bcn.cl/historiapolitica/elecciones/index.html?periodo=1925-1973);
  [Decree 5.839/1948](https://www.bcn.cl/historiapolitica/elecciones/detalle_eleccion?handle=10221.1/63014&periodo=1925-1973);
  [Law 9.292/1949](https://www.bcn.cl/historiapolitica/elecciones/detalle_eleccion?handle=10221.1/63027&periodo=1925-1973);
  [Law 9.334/1949](https://www.bcn.cl/historiapolitica/elecciones/detalle_eleccion?handle=10221.1/63039&periodo=1925-1973);
  [Law 12.927/1958](https://www.bcn.cl/historiapolitica/elecciones/detalle_eleccion?handle=10221.1/63061&periodo=1925-1973);
  [Law 14.851/1962](https://www.bcn.cl/historiapolitica/elecciones/detalle_eleccion?handle=10221.1/63070&periodo=1925-1973);
  [Law 14.853/1962](https://www.bcn.cl/historiapolitica/elecciones/detalle_eleccion?handle=10221.1/63071&periodo=1925-1973);
  [Law 14.852/1962](https://www.bcn.cl/historiapolitica/elecciones/detalle_eleccion?handle=10221.1/63072&periodo=1925-1973);
  [Decree 1.667/1969](https://www.bcn.cl/historiapolitica/elecciones/detalle_eleccion?handle=10221.1/63091&periodo=1925-1973).
- **S5 — Official pre-1973 legal texts:** [Law 8.987/1948](https://www.bcn.cl/leychile/Navegar?idLey=8987&idVersion=1948-09-03);
  [Law 9.261/1948](https://www.bcn.cl/leychile/Navegar/imprimir?idNorma=25965&idVersion=1948-11-15);
  [Law 9.292/1949](https://www.leychile.cl/Navegar?idNorma=249479);
  [Law 9.334/1949](https://www.bcn.cl/leychile/Navegar?idNorma=26022);
  [Law 12.889/1958](https://www.bcn.cl/leychile/Navegar?idNorma=27262);
  [Law 12.891/1958](https://www.bcn.cl/leychile/navegar?idNorma=253140);
  [Law 12.927/1958](https://www.bcn.cl/leychile/navegar?idNorma=27292);
  [Law 14.089/1960](https://www.bcn.cl/leychile/Navegar?idNorma=27664);
  [Law 14.851/1962](https://www.leychile.cl/leychile/navegar?i=27929&f=1962-04-30&p=9026323);
  [Law 14.852/1962](https://www.bcn.cl/leychile/Navegar?idNorma=27930);
  [Law 14.853/1962](https://www.bcn.cl/leychile/navegar?idNorma=27931);
  [Law 16.282/1965](https://www.bcn.cl/leychile/navegar?idNorma=214428&idVersion=1965-07-28);
  [Decree 1.667/1969](https://www.bcn.cl/leychile/Navegar?idNorma=1013434&idParte=0);
  [Law 16.672/1967](https://www.bcn.cl/leychile/navegar?idNorma=130887);
  [Law 17.284/1970](https://www.bcn.cl/leychile/navegar?idNorma=28888);
  [Law 17.398/1971](https://www.bcn.cl/leychile/navegar?idNorma=28981).
- **S6 — Emergency-law content and rejection of false candidates:** [Ríos,
  *Los estados de excepción constitucional en Chile*](https://www.scielo.cl/scielo.php?pid=s0718-00122002000100014&script=sci_arttext);
  [Law 10.336/1952, expressly a consolidated text](https://www.bcn.cl/leychile/navegar?idNorma=26356);
  [Law 12.042/1956 official title, specific USS Franklin D. Roosevelt visit](https://www.bcn.cl/leychile/navegar?idLey=12042);
  [Law 11.151/1953, administrative reorganization](https://www.bcn.cl/leychile/navegar?idNorma=26570).
  The general permanent provisions of Law 16.282, rather than its specific tax
  and reconstruction provisions, supply the 1965 formal basis.
- **S7 — Official Junta and Constitutional Acts:** [DL 1/1973](https://www.bcn.cl/leychile/navegar?idNorma=237897);
  [DL 27/1973, Congress dissolved](https://www.bcn.cl/leychile/navegar?idNorma=209763);
  [DL 77/1973, parties dissolved](https://www.bcn.cl/leychile/navegar?idNorma=5730);
  [DL 78/1973, other parties in recess](https://www.bcn.cl/leychile/navegar?idNorma=5731);
  [DL 527/1974, Junta Statute](https://www.bcn.cl/leychile/navegar?idNorma=6164);
  [DL 788/1974, constituent power](https://www.bcn.cl/leychile/navegar?idNorma=204417);
  [DL 1.319, signed 1975, Council of State](https://www.bcn.cl/leychile/navegar?idNorma=6567);
  [DL 1.551/1976, Act 2](https://www.bcn.cl/leychile/Navegar?idNorma=6655);
  [DL 1.552/1976, Act 3](https://www.bcn.cl/leychile/navegar?idNorma=6656);
  [DL 1.553/1976, Act 4](https://www.bcn.cl/leychile/navegar?idNorma=6657);
  [DL 1.697/1977](https://www.bcn.cl/leychile/navegar?idNorma=6723);
  [DL 1.873/1977](https://www.bcn.cl/leychile/navegar?idNorma=6762);
  [DL 2.603/1979](https://www.bcn.cl/leychile/Navegar?idNorma=6965);
  [DL 2.755/1979](https://www.bcn.cl/leychile/Navegar?idNorma=6990).
- **S8 — Operative military-era evidence:** [National Archive, DL 77's party
  dissolution, cancellation of legal personality and expropriation](https://www.archivonacional.gob.cl/noticias/decreto-ley-77-proscripcion-y-despojo);
  [Poder Judicial institutional history, Supreme Court hearing protection
  appeals from 1976](https://www.pjud.cl/post/historia-del-poder-judicial);
  [IACHR 1977 report, DL 1.697's dissolution of all parties](https://cidh.oas.org/annualrep/77sp/sec.4.htm).
  Act 4 is not used as operative evidence: S6 records that its complementary
  implementing law was never enacted.
- **S9 — Official organic laws, 1981–1990:** [Law 17.997/1981, Constitutional
  Tribunal](https://www.bcn.cl/leychile/Navegar?idNorma=29427);
  [Law 18.415/1985, states of exception](https://www.bcn.cl/leychile/navegar?idNorma=29824);
  [Law 18.460/1985, TRICEL](https://www.bcn.cl/leychile/navegar?idNorma=29864);
  [Law 18.556/1986, electoral registration and SERVEL](https://www.bcn.cl/leychile/Navegar?idNorma=29951);
  [Law 18.603/1987, parties](https://www.bcn.cl/leychile/navegar?idNorma=29994);
  [Law 18.604/1987, TRICEL](https://www.bcn.cl/leychile/navegar?idNorma=29995);
  [Law 18.700/1988, voting and scrutiny](https://www.bcn.cl/leychile/navegar?idNorma=30082);
  [Law 18.733/1988](https://www.bcn.cl/leychile/navegar?idNorma=30114);
  [Law 18.825/1989](https://www.bcn.cl/leychile/Navegar?idNorma=30201);
  [Law 18.918/1990, Congress](https://www.bcn.cl/leychile/Navegar?idNorma=30289&idVersion=1990-02-05);
  [Law 18.948/1990, Armed Forces](https://www.bcn.cl/leychile/navegar?idNorma=30318);
  [Law 18.961/1990, Carabineros](https://www.bcn.cl/leychile/Navegar?idNorma=30329).
- **S10 — 1985–1990 institutional operation:** [BCN, TRICEL's regular functions
  beginning April 1987](https://www.bcn.cl/historiapolitica/elecciones/detalle_eleccion?handle=10221.1/63188&periodo=1973-1990);
  [SERVEL institutional history, 1986 reopening and later autonomy](https://www.servel.cl/servel/h/);
  [SERVEL legal party constitution dates](https://www.servel.cl/partidos-politicos/partidos-constituidos/);
  [BCN, National Party history](https://www.bcn.cl/historiapolitica/partidos_politicos/wiki/Partido_Nacional);
  [Izaguirre, SERVEL-based review of party registrations from 1987](https://www.redalyc.org/pdf/645/64579191003.pdf);
  [TRICEL's 7 November 1988 plebiscite judgment](https://tricel.cl/wp-content/uploads/2020/11/SENTENCIA-PLEBISCITO-1988.pdf);
  [SERVEL 1989 election results](https://www.servel.cl/biblioteca-de-documentos/procesos-electorales/presidenciales-y-parlamentarias-1989/);
  [BCN, Congress reopened 11 March 1990](https://www.bcn.cl/historiapolitica/congreso_nacional/historia?periodo=1990-2026).
- **S11 — Official 1991–2005 constitutional reforms and review:** [LeyChile,
  constitution with article-level reform notes](https://www.bcn.cl/leychile/navegar?idNorma=7129);
  [Carmona, University of Chile review of 1989–2013 reforms](https://revistaderechopublico.uchile.cl/index.php/RDPU/article/download/31676/33448/106895);
  [Law 19.295/1994](https://www.bcn.cl/leychile/navegar?idNorma=30662);
  [Law 19.519/1997, Public Ministry](https://www.bcn.cl/leychile/navegar?idNorma=75674);
  [Law 19.541/1997, judiciary](https://www.bcn.cl/leychile/Navegar?idNorma=81905);
  [Law 19.527/1997, party survival](https://www.bcn.cl/leychile/navegar?i=76598);
  [Law 19.597, promulgated 1998](https://www.bcn.cl/leychile/navegar?idNorma=129735);
  [Law 19.643/1999](https://www.bcn.cl/leychile/navegar?idNorma=146611);
  [Law 19.671/2000](https://www.bcn.cl/leychile/navegar?idNorma=167310);
  [Law 20.050/2005](https://www.bcn.cl/leychile/navegar?idNorma=241331).
- **S12 — Official party/campaign statutes, 2002–2005:** [Law 19.806/2002,
  especially Article 20's party-affiliation eligibility rule](https://www.bcn.cl/leychile/navegar?idNorma=198675);
  [Law 19.884/2003](https://www.bcn.cl/leychile/navegar?idNorma=213283);
  [Law 19.963/2004](https://www.bcn.cl/leychile/Navegar?idNorma=229514&idVersion=2004-08-26);
  [Law 19.964/2004](https://www.bcn.cl/leychile/Navegar?idNorma=229515&idParte=8371501);
  [Law 20.053/2005](https://www.bcn.cl/leychile/Navegar?idNorma=241668).
- **S13 — Official later accepted amendments and statutes:** [Law 20.337/2009](https://www.bcn.cl/leychile/navegar?idNorma=1000965);
  [Law 20.414, promulgated 2009](https://www.bcn.cl/leychile/navegar?idNorma=1009826);
  [Law 20.568/2012](https://www.bcn.cl/leychile/navegar?idNorma=1035420);
  [Law 20.725/2014](https://www.bcn.cl/leychile/navegar?idNorma=1059478);
  [Law 20.748/2014](https://www.bcn.cl/leychile/navegar?idNorma=1061853);
  [Law 20.840/2015](https://www.bcn.cl/leychile/navegar?idNorma=1077039);
  [Law 20.860/2015](https://www.bcn.cl/leychile/navegar?idNorma=1082962);
  [Law 20.870/2015](https://www.bcn.cl/leychile/navegar?idNorma=1083852);
  [Law 20.900/2016](https://www.bcn.cl/leychile/navegar?idNorma=1089342);
  [Law 20.915/2016](https://www.bcn.cl/leychile/Navegar?idNorma=1089164);
  [Law 21.200/2019](https://www.bcn.cl/leychile/navegar?idNorma=1140340).
- **S14 — Later rejected constitutional content:** [2005 consolidated
  Constitution and amendment notes](https://www.bcn.cl/leychile/navegar?idNorma=242302);
  [Law 20.990, promulgated 2016 and published 2017](https://www.bcn.cl/leychile/navegar?idNorma=1098725);
  [Law 20.573/2012](https://www.bcn.cl/leychile/navegar?idNorma=1037692);
  [Law 20.503/2011](https://www.bcn.cl/leychile/navegar?idNorma=1024821);
  [Law 20.515/2011](https://www.bcn.cl/leychile/navegar?idNorma=1027335);
  [Law 20.710/2013](https://www.bcn.cl/leychile/navegar?idNorma=1057032);
  [Law 21.096/2018](https://www.bcn.cl/leychile/navegar?idNorma=1119730).
  S11 and S14 also cover the education, municipal, territorial, rights, and
  election-date amendments not individually linked here.
- **S15 — 2005 reform's effective operation:** [BCN, senators designated and for
  life eliminated with effect from March 2006](https://www.bcn.cl/historiapolitica/hitos_periodo/detalle_periodo.html?filtros=1,2,3,4,5,6&per=1990-2022&pagina=2&K=1);
  [Senate, 2005 reform's all-elected Senate, stronger checking and four-year
  presidency](https://www.senado.cl/comunicaciones/noticias/los-cambios-politicos-sociales-y-economicos-de-las-ultimas-dos-decadas);
  [Chamber record, 38 elected senators from 11 March 2006](https://www.camara.cl/verDoc.aspx?prmID=3072%20&prmTIPO=TEXTOSESION).
- **S16 — 2012–2017 electoral governance and representation:** [SERVEL,
  Directorial Council installed 18 February 2013 under Law 20.568](https://www.servel.cl/servel/h/);
  [SERVEL, Law 20.840's inclusive proportional system](https://archivo.servel.cl/index.php/servicio-electoral);
  [SERVEL, D'Hondt method and candidate-quota rules](https://www.servel.cl/2015/08/18/nuevo-sistema-electoral-chileno-metodo-dhont-2/);
  [SERVEL historical results archive](https://www.servel.cl/biblioteca-de-documentos/resultados-electorales-historicos/).
- **S17 — Permanent party-finance operation:** [Law 20.915 official text](https://www.bcn.cl/leychile/Navegar?idNorma=1089164);
  [SERVEL annual party payments, beginning 2016](https://www.servel.cl/cifra-aporte-publico-anual-a-cada-partido-politico/);
  [SERVEL quarterly party payments, beginning 2016](https://www.servel.cl/aporte-publico-trimestral-a-cada-partido-por-ano/);
  [SERVEL 2017 quarterly resolutions and audit framework](https://www.servel.cl/2017/07/27/aportes-publicos-a-partidos-politicos/);
  [Treasury, operating public electoral-finance payment system](https://tgr.gob.cl/financiamiento-publico-electoral/).

## 1. National scope, continuity and formal dating

The 1 January 1945 baseline is the **1925 Constitution**, including its directly
elected President and bicameral Congress, electoral courts, emergency rules, and
1925–1943 amendments. Pre-period institutions are baseline, not redated into
1945. DL 1 and DL 128/1973 expressly subordinated the surviving constitutional
text to the Junta. DL 27 dissolved Congress; DLs 77 and 78 dissolved or recessed
parties. DLs 527 and 788/1974, DL 1.319 (signed in 1975), and Acts 2–4/1976 are
therefore Chilean national legal instruments despite their contested legitimacy.

DL 3.464 approved the 1980 Constitution and submitted it to plebiscite. The new
text was promulgated and published in 1980 and entered into force on 11 March
1981. Its permanent and transitional rules belong to the same CHL series. The
1988 plebiscite, 1989 reforms and elections, and Congress's 1990 reopening are
events inside that order. Laws 18.415, 18.460, 18.556, 18.603, 18.700, 18.918,
and later organic/electoral statutes are national general rules even where CCP
has no constitutional amendment event.

**National-content application.** Accepted acts directly change national voting
or candidacy, party recognition/competition or public party finance, national
executive/legislative composition/selection/tenure/removal, emergency or decree
authority, constitutional adjudication, judicial appointment/tenure as a national
check, electoral administration/adjudication, or substantive parliamentary
checking. A mixed act qualifies through a national component; all qualifying
acts in a year collapse into one ID.

Municipal and regional government, property/agrarian and mining policy,
education, general rights without a direct access/check change, ordinary criminal
or judicial procedure, routine administration, technical election dates,
restated texts without a demonstrated new rule, individual appointments and
succession, and ordinary elections are excluded. Campaign-finance rules can
qualify formally, but candidate/campaign support does not establish structural
dimension (c). Franchise expansion and seat totals do not automatically establish
structural dimension (b).

## 2. Accepted formal-event ledger

“Non-event” expressly means that CCP records no qualifying constitutional
amendment/new/reinstatement/interim event in that year; the official separate act
supplies the event. S1+S2 are included in every row to make that partition clear.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-CHL-01 | 1948 | Non-event | Law 8.987 prohibited the Communist Party, cancelled party registrations, and excluded members from national candidacy and voting; Law 9.261 separately authorized national emergency restrictions | S1, S2, S4, S5, S6 |
| RC-CHL-02 | 1949 | Non-event | Law 9.292 extended national presidential/parliamentary suffrage and eligibility to women; Law 9.334 supplied the general national election and party-competition code | S1, S2, S4, S5 |
| RC-CHL-03 | 1958 | Non-event | Law 12.889 introduced the official single ballot and changed national voting/party competition; Law 12.927 repealed the Communist ban and created permanent emergency rules; Law 12.891 restated the amended election code | S1, S2, S4, S5, S6 |
| RC-CHL-04 | 1960 | Non-event | Law 14.089 eliminated electoral pacts for deputies, directly changing national party/list competition | S1, S2, S4, S5 |
| RC-CHL-05 | 1962 | Non-event | Laws 14.851–14.853 recast national electoral pacts, candidacy/list selection, the general election code, registration and compulsory voting | S1, S2, S4, S5 |
| RC-CHL-06 | 1965 | Non-event | Law 16.282's permanent Title I created general national disaster/emergency authority; specific reconstruction and tax provisions are not the qualifying basis | S1, S2, S5, S6 |
| RC-CHL-07 | 1967 | Amendment, evntid 1355 | Law 16.672 created a tenth senatorial grouping and changed Senate/Chamber composition and national selection; Law 16.615's property content is excluded | S1, S2, S3, S5 |
| RC-CHL-08 | 1969 | Non-event | Decree 1.667 established facsimile-ballot rules giving blind citizens effective access to the national franchise | S1, S2, S4, S5 |
| RC-CHL-09 | 1970 | Amendment, evntid 2120 | Law 17.284 lowered voting age to 18, enfranchised illiterate citizens, authorized delegated decrees with force of law, recast legislative initiative/urgency/veto, created the Constitutional Tribunal and added constitutional plebiscites | S1, S2, S3, S5 |
| RC-CHL-10 | 1971 | Amendment, evntid 2121 | Law 17.398 recognized parties as public-law juridical persons and guaranteed free party access to state-controlled media; Law 17.420 is municipal-only and Law 17.450 concerns copper/property | S1, S2, S3, S5 |
| RC-CHL-11 | 1973 | Amendment, evntid 2123, plus decree-laws | DLs 1/128 vested national authority in the Junta; DL 27 dissolved Congress; DLs 77/78 dissolved or recessed national parties | S1, S2, S3, S7, S8 |
| RC-CHL-12 | 1974 | Amendment, evntid 2124 | DL 527 allocated legislative/executive authority through the Junta Statute; DL 788 defined the Junta's constituent power and constitutional amendment by decree-law | S1, S2, S3, S7 |
| RC-CHL-13 | 1975 | Amendment, evntid 3499 | DL 1.319, signed 31 December 1975, created the constitutionally supreme Council of State to advise the President on government, legislation and the constituent process; publication in 1976 does not move it | S1, S2, S3, S7 |
| RC-CHL-14 | 1976 | Amendment, evntid 2125 | Acts 2–4 (DLs 1.551–1.553) recast national institutional bases, governing organs, judicial remedies and emergency authority; Act 3 created the protection remedy | S1, S2, S3, S7, S8 |
| RC-CHL-15 | 1977 | Amendment, evntid 3500 | DL 1.697 dissolved every remaining national party/movement; DL 1.873 amended Acts 2–3 and national institutional arrangements | S1, S2, S3, S7, S8 |
| RC-CHL-16 | 1980 | New, evntid 212 | 1980 Constitution: presidency/Congress, parties and elections, emergency powers, judicial/constitutional checks, armed-force allocation and transitional succession | S1, S2, S3 |
| RC-CHL-17 | 1981 | Non-event | Law 17.997 organized the autonomous Constitutional Tribunal and its preventive and subsequent constitutional-review authority | S1, S2, S9 |
| RC-CHL-18 | 1985 | Non-event | Law 18.415 established general emergency allocation/limits; Law 18.460 restored TRICEL's general national electoral scrutiny, adjudication and proclamation authority | S1, S2, S9, S10 |
| RC-CHL-19 | 1986 | CCP amendment label; separate organic statute accepted | No qualifying textual constitutional amendment was identified. Law 18.556 independently established the general national registration system and SERVEL's electoral administration | S1, S2, S9, S10 |
| RC-CHL-20 | 1987 | Non-event | Law 18.603 established general national party constitution, registration, competition, internal governance and dissolution; Law 18.604 made TRICEL's regular operation mandatory | S1, S2, S9, S10 |
| RC-CHL-21 | 1988 | Non-event | Law 18.700 established the general national voting, candidacy, list, plebiscite, scrutiny and electoral-offence framework; Law 18.733 changed national party broadcast competition | S1, S2, S9 |
| RC-CHL-22 | 1989 | Amendment, evntid 215 | Law 18.825 repealed Article 8's ideological party proscription, changed presidential/congressional selection and tenure, emergency limits, party rules and constitutional-reform authority | S1, S2, S3, S9, S10 |
| RC-CHL-23 | 1990 | Non-event | Law 18.918 established Congress's general legislative, oversight, inquiry and internal-authority rules; Laws 18.948 and 18.961 allocated national armed-force and police authority | S1, S2, S9, S10 |
| RC-CHL-24 | 1994 | Amendment, evntid 1358 | Law 19.295 reduced presidential tenure from eight to six years | S1, S2, S11 |
| RC-CHL-25 | 1997 | Amendment, evntid 1360, plus statutes | Law 19.519 created the autonomous Public Ministry and national prosecutorial authority; Law 19.541 changed Supreme Court composition, appointment and judicial tenure; Law 19.527 changed party-dissolution/competition rules | S1, S2, S11 |
| RC-CHL-26 | 1998 | Amendment, evntid 3805 | Law 19.597, promulgated 24 December 1998, required prior hearing of the Supreme Court before amendment of the judiciary's organic law, creating a general judicial checking channel | S1, S2, S11 |
| RC-CHL-27 | 1999 | Amendment, evntid 2126 | Law 19.643 changed presidential second-round selection and TRICEL composition; Laws 19.611 and 19.634 concern general equality wording and education | S1, S2, S11 |
| RC-CHL-28 | 2000 | Amendment, evntid 2127 | Law 19.671 changed the general constitutional-reform ratification procedure; Law 19.672's ex-president status is not the qualifying basis | S1, S2, S11 |
| RC-CHL-29 | 2002 | Non-event | Law 19.806 Article 20 directly changed the disqualification threshold for affiliation to national political parties; its many ordinary criminal-procedure provisions are excluded | S1, S2, S12 |
| RC-CHL-30 | 2003 | CCP amendment excluded; separate statute accepted | Law 19.876 concerns secondary education. Law 19.884 independently created general national party/candidate electoral finance, spending limits, public reimbursement, reporting and control | S1, S2, S11, S12 |
| RC-CHL-31 | 2004 | Non-event | Laws 19.963 and 19.964 created new general national electoral-spending sanctions and public-reimbursement/reporting procedures | S1, S2, S12 |
| RC-CHL-32 | 2005 | Amendment, evntid 2129, plus statute | Law 20.050 eliminated designated/life senators, shortened presidential tenure, strengthened Chamber/Constitutional Tribunal/Comptroller checks and recast emergency and military authority; Law 20.053 changed national campaign-finance rules | S1, S2, S11, S12, S15 |
| RC-CHL-33 | 2009 | Amendment, evntid 3767 | Law 20.337 established automatic registration and voluntary voting; Law 20.414, promulgated 28 December, established binding party primaries and national officeholder incompatibility/declaration rules | S1, S2, S13, S14 |
| RC-CHL-34 | 2012 | CCP amendments excluded; separate statute accepted | Laws 20.573 and 20.644 concern special territories and temporary regional selection. Law 20.568 independently implemented automatic registration and created SERVEL's Directorial Council/general governance machinery | S1, S2, S13, S14, S16 |
| RC-CHL-35 | 2014 | Amendment, evntid 4128 | Law 20.725 removed the fixed 120-deputy constitutional number and changed Chamber composition authority; Law 20.748 created overseas voting for national presidential contests and plebiscites | S1, S2, S13 |
| RC-CHL-36 | 2015 | Amendment, evntid 4391, plus statute | Law 20.860 gave SERVEL constitutional, financial and management autonomy; Law 20.870 added parliamentary removal for serious electoral-finance violations; Law 20.840 replaced binomial selection with inclusive proportional representation | S1, S2, S13, S16 |
| RC-CHL-37 | 2016 | CCP amendment excluded; separate statutes accepted | Law 20.990 concerns regional executives. Laws 20.900 and 20.915 independently replaced national party/campaign finance, party governance, permanent public support, reporting and audit | S1, S2, S13, S14, S17 |
| RC-CHL-38 | 2019 | Amendment, evntid 10221 | Law 21.200 created a general national constituent procedure, entry plebiscite, directly selected constitutional convention options and ratification rules | S1, S2, S13, S14 |

All other years have `regime_change = 0`. Formal acceptance is not an assertion
that the rule was democratic or immediately operative.

## 3. Complete CCP disposition

### 3.1 All 37 amendment/new event years

| CCP year/event | Disposition |
|---|---|
| 1957 amendment, evntid 2117 | **Excluded:** Law 12.548 concerns Spanish dual nationality, cancellation of naturalization and loss of nationality, without a demonstrated national access/authority change |
| 1959 amendment, evntid 2118 | **Excluded:** Law 13.296 lengthens municipal councillors' terms; local office only |
| 1963 amendment, evntid 2119 | **Excluded:** Law 15.295 concerns expropriation/property and agrarian policy |
| 1967 amendment, evntid 1355 | **Accepted — RC-CHL-07:** Law 16.672 national legislative composition; Law 16.615 excluded |
| 1970 amendment, evntid 2120 | **Accepted — RC-CHL-09:** national franchise, decree, legislative, plebiscite and constitutional-review rules |
| 1971 amendment, evntid 2121 | **Accepted — RC-CHL-10:** Law 17.398's national party status/media access; municipal suffrage and copper components excluded |
| 1973 amendment, evntid 2123 | **Accepted — RC-CHL-11:** Junta authority, Congress dissolution and party exclusion |
| 1974 amendment, evntid 2124 | **Accepted — RC-CHL-12:** Junta legislative/executive and constituent authority |
| 1975 amendment, evntid 3499 | **Accepted — RC-CHL-13:** Council of State; signed 1975, published 1976 |
| 1976 amendment, evntid 2125 | **Accepted — RC-CHL-14:** Acts 2–4 and national judicial/emergency institutions |
| 1977 amendment, evntid 3500 | **Accepted — RC-CHL-15:** all-party dissolution and Constitutional Act amendments |
| 1979 amendment, evntid 3501 | **Excluded:** DL 2.603 concerns water/property and DL 2.755 labor/economic rights; no qualifying national political component |
| 1980 new, evntid 212 | **Accepted — RC-CHL-16:** replacement national order; formal 1980, entry into force 1981 |
| 1986 amendment, evntid 3187 | **CCP textual-amendment label not substantiated; separate statute accepted — RC-CHL-19:** Law 18.556 national registration/SERVEL |
| 1989 amendment, evntid 215 | **Accepted — RC-CHL-22:** extensive national political reform |
| 1991 amendment, evntid 1357 | **Excluded:** Law 19.055 concerns terrorist conduct/general rights and Law 19.097 regional/municipal administration |
| 1994 amendment, evntid 1358 | **Accepted — RC-CHL-24:** presidential tenure |
| 1996 amendment, evntid 1359 | **Excluded:** Law 19.448 postpones municipal elections and installation; local and technical timing |
| 1997 amendment, evntid 1360 | **Accepted — RC-CHL-25:** Public Ministry and national judiciary; Law 19.526 municipal content excluded |
| 1998 amendment, evntid 3805 | **Accepted — RC-CHL-26:** Law 19.597 judicial-organic-law checking; promulgated 1998 |
| 1999 amendment, evntid 2126 | **Accepted — RC-CHL-27:** Law 19.643 presidential/TRICEL rules; equality wording and preschool education excluded |
| 2000 amendment, evntid 2127 | **Accepted — RC-CHL-28:** constitutional-reform procedure |
| 2001 amendment, evntid 216 | **Excluded:** Law 19.742 replaces film censorship and protects artistic expression; general cultural rights, no direct national political rule |
| 2003 amendment, evntid 2128 | **CCP content excluded; separate statute accepted — RC-CHL-30:** education amendment excluded; Law 19.884 qualifies |
| 2005 amendment, evntid 2129 | **Accepted — RC-CHL-32:** national legislative/executive/checking reform |
| 2007 amendment, evntid 3765 | **Excluded:** Law 20.162 preschool finance and Law 20.193 special territorial status |
| 2008 amendment, evntid 3766 | **Excluded:** Law 20.245 staggers regional implementation of criminal procedure; ordinary procedure/transitional implementation |
| 2009 amendment, evntid 3767 | **Accepted — RC-CHL-33:** Laws 20.337 and 20.414 qualify; municipal association, Rome Statute authorization, election-date and regional components are not needed |
| 2011 amendment, evntid 3804 | **Excluded:** Laws 20.503, 20.515 and 20.516 concern weapons administration, election timing and legal-aid rights |
| 2012 amendment, evntid 3935 | **CCP content excluded; separate statute accepted — RC-CHL-34:** special-territory and temporary regional rules excluded; Law 20.568 qualifies |
| 2013 amendment, evntid 4127 | **Excluded:** Law 20.710 concerns preschool education and finance |
| 2014 amendment, evntid 4128 | **Accepted — RC-CHL-35:** Chamber composition and overseas national voting |
| 2015 amendment, evntid 4391 | **Accepted — RC-CHL-36:** SERVEL autonomy and parliamentary removal; Law 20.840 also qualifies |
| 2016 amendment, evntid 10070 | **CCP content excluded; separate statutes accepted — RC-CHL-37:** regional-executive reform excluded; Laws 20.900/20.915 qualify |
| 2017 amendment, evntid 10135 | **Excluded:** Law 20.990's regional-executive content (published January) and Law 21.011's change of the presidential account date do not meet the national test |
| 2018 amendment, evntid 10176 | **Excluded:** Law 21.096 establishes personal-data protection, a general right without a direct national access/check change |
| 2019 amendment, evntid 10221 | **Accepted — RC-CHL-38:** national constituent and plebiscitary procedure |

### 3.2 All 38 CCP non-event years

| Year | Disposition |
|---:|---|
| 1945 | **Excluded:** no new general national political act identified; pre-existing 1925 rules continued |
| 1946 | **Excluded:** presidential/congressional operation and government formation under existing rules |
| 1947 | **Excluded:** ordinary electoral/public administration; no qualifying act identified |
| 1948 | **Separate statutes accepted — RC-CHL-01:** Laws 8.987 and 9.261 |
| 1949 | **Separate statutes accepted — RC-CHL-02:** Laws 9.292 and 9.334; Law 9.341 collapses into the same year |
| 1950 | **Excluded:** routine registers/electoral administration and ordinary policy |
| 1951 | **Excluded:** no qualifying general national act identified; first women in Congress are operation, not a new rule |
| 1952 | **Excluded:** Law 10.336 expressly consolidated the existing Comptroller statute without a demonstrated new checking power |
| 1953 | **Excluded:** Law 11.151 delegated administrative reorganization; routine administration, not a new national political allocation |
| 1954 | **Excluded:** ordinary administration and election preparation |
| 1955 | **Excluded:** no qualifying general national political act identified |
| 1956 | **Excluded:** Law 12.042 authorized the specific USS Franklin D. Roosevelt visit; it is not a general emergency law |
| 1958 | **Separate statutes accepted — RC-CHL-03:** official ballot, repeal of party ban and emergency rules |
| 1960 | **Separate statute accepted — RC-CHL-04:** Law 14.089 party/list competition |
| 1961 | **Excluded:** parliamentary election under the 1960 rules |
| 1962 | **Separate statutes accepted — RC-CHL-05:** Laws 14.851–14.853 |
| 1964 | **Excluded:** Decree 2.421 restated Comptroller rules without a demonstrated new general authority |
| 1965 | **Separate statute accepted — RC-CHL-06:** Law 16.282 permanent disaster/emergency authority |
| 1966 | **Excluded:** no qualifying national political act identified; ordinary administration |
| 1968 | **Excluded:** no qualifying general national political act identified |
| 1969 | **Separate statute accepted — RC-CHL-08:** Decree 1.667 blind-voter access |
| 1972 | **Excluded:** TRICEL's federation/confederation judgment operated the 1971 Constitution; no new general statute |
| 1978 | **Excluded:** DL 2.191 amnesty, DL 2.222 navigation and DL 2.306 recruitment concern criminal clemency, maritime regulation and military administration |
| 1981 | **Separate statute accepted — RC-CHL-17:** Law 17.997 Constitutional Tribunal |
| 1982 | **Excluded:** mining and ordinary organic/administrative laws; no qualifying political act |
| 1983 | **Excluded:** substitute-penalty and ordinary administrative legislation |
| 1984 | **Excluded:** party/electoral proposals and public-order measures did not supply a new general national rule |
| 1985 | **Separate statutes accepted — RC-CHL-18:** Laws 18.415 and 18.460 |
| 1987 | **Separate statutes accepted — RC-CHL-20:** Laws 18.603 and 18.604 |
| 1988 | **Separate statutes accepted — RC-CHL-21:** Laws 18.700 and 18.733 |
| 1990 | **Separate statutes accepted — RC-CHL-23:** Congress and security organic laws |
| 1992 | **Excluded:** municipal/ordinary administration; no new national political rule |
| 1993 | **Excluded:** ordinary municipal, media and administrative statutes |
| 1995 | **Excluded:** no qualifying general national political act identified |
| 2002 | **Separate statute accepted — RC-CHL-29:** Law 19.806 Article 20 |
| 2004 | **Separate statutes accepted — RC-CHL-31:** Laws 19.963/19.964 |
| 2006 | **Excluded:** implementation of the 2005 constitutional reform and existing electoral/party rules; structural episode only |
| 2010 | **Excluded:** Law 20.414 was promulgated in 2009; its January publication is not a second formal event |

These two tables account for every one of the 75 S1 chronology rows.

## 4. Additional non-CCP candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1948 Decree 5.839 | Consolidates and expands Law 8.987's exclusions; collapses into RC-CHL-01 rather than creating another annual event |
| 1949 Law 9.341 | National registration rules collapse into RC-CHL-02; no separate annual ID |
| 1952 Law 10.336 and 1964 Decree 2.421 | Consolidated Comptroller texts; no demonstrated new audit authority, hence no formal event |
| 1953 Law 11.151 | Administrative-reorganization delegation; excluded subject matter |
| 1956 Law 12.042 | Specific foreign naval visit. A secondary emergency-law list mentions it, but the official title/content controls and supplies no general emergency rule |
| 1958 Law 12.891 | Restatement incorporating the substantive 1958 reforms; collapses into RC-CHL-03 |
| 1972 TRICEL federation judgment | Operative constitutional interpretation, not a new general formal rule |
| 1978 DLs 2.191, 2.222 and 2.306 | Amnesty/criminal clemency, navigation and military recruitment/administration; no national political-access/check basis |
| 1979 DL 2.460 | Police organic/administrative law; no new general national checking authority demonstrated |
| 1982–1984 mining, penal and public-order acts | Economic, ordinary criminal and administrative content; failed party/electoral proposals are excluded |
| 1991–1993 regional and municipal organic laws | Subnational scope; the accepted 1990 Congress/security statutes do not roll forward |
| 1996 Law 19.448 and later election-date amendments | Technical election dates/local installation, expressly excluded |
| 1997 Law 19.527 | General party-survival rule; collapses into the already positive RC-CHL-25 |
| 1998 publication of Law 19.597 in January 1999 | Formal promulgation belongs to 1998; 1999 remains positive independently through Law 19.643 |
| 2000 Law 19.672 | Ex-president privileges/status, not a new rule for selection or control of the current executive |
| 2002 remainder of Law 19.806 | Ordinary criminal/procedural adaptation excluded; only the direct party-affiliation component qualifies |
| 2003 Law 19.884 and 2004–2005 amendments | Campaign finance qualifies formally; it is not treated as permanent-organizational dimension (c) |
| 2006 entry into force of Law 20.050 | Operative evidence for PS-CHL-05, not another promulgation event |
| 2008 Law 20.266 | Creates regional SERVEL staffing positions; technical administration |
| 2009 Laws 20.346, 20.352, 20.354 and 20.390 | Municipal association, treaty authorization, technical election timing and regional government respectively; RC-CHL-33 rests on Laws 20.337/20.414 |
| 2010 publication of Law 20.414 | Already coded in 2009; no duplicate event |
| 2011 Law 20.556 and 2012 implementation rules | Administrative facilitation of the existing automatic-registration rule; Law 20.568 independently qualifies through its general governance machinery |
| 2013 election-law amendments | Poll-worker exemptions/deadlines and routine administration, without a new substantive selection/access rule |
| 2015 Law 20.854 | Annual public accounts by chamber presidents; general transparency/internal accountability, not needed for RC-CHL-36 |
| 2016–2017 Law 20.990 | Regional executive selection excluded in both promulgation and publication years; party statutes independently support 2016 |
| 2018 Law 21.073 | Implements regional-governor selection and associated local rules; subnational scope |
| All ordinary elections, government formation, alternation, appointments and court judgments | Operate existing rules; used only as expressly identified structural corroboration |

## 5. Accepted StructuralChange episodes

Each pair uses different dimensions and satisfies
`effective_end_year - effective_start_year <= 2`. Persistence, seat shares,
routine elections and alternation do not supply dimensions.

### PS-CHL-01 — process [1973,1973], principal year 1973

**Effective pair: (a) 1973 + (b) 1973. Confidence: high. Direction: negative
concentration and opposition exclusion.**

- **(a) Legislative displacement/concentration — anchor:** DLs 1 and 128 vested
  constituent, legislative and executive authority in the Junta; DL 27 expressly
  dissolved Congress and terminated serving parliamentarians' functions (S7).
- **Effective evidence:** Congress ceased legislating immediately in September
  1973; the Junta issued DLs 27, 77 and 78 exercising the displaced national
  legislative/constituent authority (S7, S8). This is actual displacement, not
  inference from the coup declaration.
- **(b) Opposition exclusion/representation — anchor:** DL 77 dissolved parties
  supporting the deposed government; DL 78 placed the other national parties and
  movements in recess (S7).
- **Effective evidence:** the National Archive records cancellation of legal
  personalities and expropriation of dissolved parties' property in 1973 (S8).
  Party competition and representative admission actually ended. Asset seizure
  corroborates party–state dimension (c), but is not split into an unnecessary
  third effect.

Both dimensions were effective in 1973; no alternative endpoint is needed.

### PS-CHL-02 — process [1976,1977], principal year 1977

**Effective pair: (a) 1976 + (b) 1977. Confidence: medium-high. Direction: mixed —
a new judicial remedy alongside total party exclusion.**

- **(a) Judicial checking — anchor:** Act 3/DL 1.552 created the general recurso
  de protección before the courts of appeals, with Supreme Court review (S7).
- **Effective date and operation:** **18 September 1976**. The Poder Judicial's
  institutional history states that the Supreme Court has heard the remedy in
  second instance **since 1976** (S8). This documents actual judicial operation,
  while not claiming effective or rights-complete review under the dictatorship.
- **(b) Opposition exclusion — anchor/evidence:** DL 1.697 dissolved all parties,
  entities, factions and movements not already covered by DL 77 (S7). The IACHR's
  1977 report records that nationwide dissolution (S8). This was a new exclusion
  of the organizations previously only in recess, not persistence of DL 77.
- **Effective pair:** 1976 (a) and 1977 (b), difference 1.

Confidence is medium-high because the operative judicial evidence is an
institutional history rather than a complete 1976 case-level docket. Act 4 is not
used: S6 records that its required complementary law was never enacted. No
alternative endpoint is supported.

### PS-CHL-03 — process [1985,1988], effective pair 1987+1987, principal year 1987

**Confidence: medium-high. Direction: positive restoration of electoral
adjudication and organized party competition. Alternative endpoint: 1988.**

- **(a) Electoral adjudication/checking — anchor:** Law 18.460/1985 restored
  TRICEL's general national scrutiny, complaint, qualification and proclamation
  powers; Law 18.604/1987 required it to constitute after the party law (S9).
- **Effective evidence:** BCN records that TRICEL began **regular functions in
  April 1987** (S10). Its later 1988 qualification judgment corroborates the
  capacity but does not move the principal date (S10).
- **(b) Opposition organization/representation — anchor:** Law 18.603 supplied
  general party formation, registration, competition and dissolution after the
  1977 total dissolution (S9).
- **Effective evidence:** SERVEL's reopened registry administered party
  constitution under the law; the National Party obtained legal recognition in
  **December 1987**, followed by broader party registrations in 1988 (S10).
- **Effective pair:** 1987 (a) and 1987 (b), difference 0. The longer process
  interval retains the 1985 anchor and 1988 consolidation.

**Alternative 1988:** wait for PDC/PPD registration and TRICEL's actual national
plebiscite qualification. The principal coding uses the documented April and
December 1987 operation. SERVEL's 1986 reopening is administrative corroboration,
not treated as proof of independence from the executive.

### PS-CHL-04 — process [1989,1990], principal year 1990

**Effective pair: (b) 1989 + (a) 1990. Confidence: high. Direction: positive
restoration of competitive representation and legislative authority.**

- **(b) Opposition admission/competitive representation — anchor:** Law 18.825
  repealed Article 8's ideological proscription and recast national party and
  election rules (S9).
- **Effective evidence:** multiple competing parties/pacts, including the
  Concertación and government-supporting lists, contested the **14 December
  1989** presidential and congressional elections administered by SERVEL (S10).
  The winners' identities are irrelevant.
- **(a) Legislative restoration/checking — anchor:** the 1980 Constitution as
  reformed in 1989 and Law 18.918/1990 allocated ordinary legislative and
  oversight authority to the elected bicameral Congress (S9).
- **Effective evidence:** Congress reopened and both chambers assumed legislative
  functions on **11 March 1990**, ending the Junta's legislative displacement
  (S10). The event is institutional restoration, not Aylwin's alternation itself.

Effective difference: 1. No alternative endpoint is required.

### PS-CHL-05 — process [2005,2006], principal year 2006

**Effective pair: (b) 2006 + (d) 2006. Confidence: high. Direction: positive —
wholly elected Senate and shorter presidential continuity.**

- **(b) Independence/form of representation — anchor:** Law 20.050 eliminated
  designated senators and senators for life, leaving a Senate selected through
  general national elections (S11).
- **Effective evidence:** on **11 March 2006**, the new Congress operated with
  **38 elected senators** and without the designated/life membership (S15). This
  is replacement of appointed selection, not the numerical reduction from 48 to
  38.
- **(d) Capacity to control rulers — anchor:** Law 20.050 reduced the presidential
  term from six to four years while retaining the prohibition on immediate
  reelection (S11).
- **Effective evidence:** the four-year tenure governed the presidency beginning
  **11 March 2006** (S15). This self-executing tenure change is independent of
  Senate selection; Bachelet's election is corroboration, not the dimension.

Both dimensions became effective in 2006. Stronger congressional and
Constitutional Tribunal checking is additional (a) context, not needed for the
pair. No alternative endpoint is required.

### PS-CHL-06 — process/robustness interval [2015,2017], principal year 2016

**Effective pair: (a) 2015 + (c) 2016. Confidence: medium-high. Direction: mixed —
independent electoral administration and durable multiparty integration into
public finance. Alternative endpoint: 2017.**

- **(a) Electoral administration/checking — anchor:** Law 20.860/2015 made SERVEL
  an autonomous constitutional body with legal personality, its own assets, and
  constitutional, financial and managerial independence from state powers (S13).
- **Effective evidence:** SERVEL's institutional history records the **20 October
  2015** autonomy reform and its exclusion from the state administration; the
  existing Directorial Council thereafter directed the body under that autonomy
  (S10, S16). The finding is a transfer of durable electoral governance authority,
  not the agency's earlier creation or membership arithmetic.
- **(c) Party–state relationship — anchor:** Law 20.915/2016 amended Law 18.603
  to give continuing, legally constituted parties recurring quarterly public
  support, with rule-based vote/territorial allocation, eligible permanent
  activities, a general fund administrator, reporting and audit. Law 20.900
  separately recast campaign finance (S13, S17).
- **Durable-integration test:** beneficiaries were continuing party
  organizations; support covered ordinary/permanent activity; entitlement was
  rule-based and durable; and SERVEL's official annual and quarterly datasets
  record actual money paid **from 2016 onward**, with Treasury operating the
  payment system (S17). It was not a one-off candidate reimbursement.
- **Effective pair:** 2015 (a) and 2016 (c), difference 1. Direction is mixed:
  electoral administration became more independent while permanent parties became
  durably integrated into public finance.

**Alternative endpoint 2017:** a more conservative implementation reading waits
for the first full annual allocation/audit cycle and pairs 2015 (a) with 2017
(c), still within two years. The principal year uses SERVEL's explicit record of
2016 payments. Law 20.840's inclusive proportional system operated in the 2017
congressional election (S16), supplying a later (b) change, but it is not used to
roll this episode forward or manufacture a second threshold.

## 6. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1948–1949 | Communist prohibition, emergency restrictions and female national franchise | Strong (b) opposition exclusion in 1948; the same act's registration/candidacy exclusions are one effect. Franchise expansion in 1949 is access, not automatically (b). No independent operative second dimension established |
| 1950–1953 | Comptroller restatement, first women in Congress and administrative delegation | Restatement/ordinary operation/administration; no new two-dimension transformation |
| 1956–1958 | USS Roosevelt authorization, single ballot, emergency text and Communist legalization | 1956 supplies no general political rule. In 1958, party readmission supports (b); no demonstrated new emergency operation or independent (a)/(c) change. Official ballot/secrecy effects are not relabelled as another dimension |
| 1960–1962 | Pact prohibition followed by replacement electoral code/compulsory voting | Party/list competition at most (b); seat/list arithmetic and voting obligation do not establish another dimension |
| 1962–1965 | Electoral pacts and 1965 disaster-emergency authority | 1965 supports (a) through actual reconstruction/emergency administration, but `1965 - 1962 = 3`; no different dimension in 1963–1965 |
| 1967–1969 | Senate/Chamber enlargement and blind-voter access | Membership/seat arithmetic is not automatically (b); voting accommodation is access; no qualifying pair |
| 1970–1972 | Constitutional Tribunal, delegated decrees, party media access and 1972 TRICEL judgment | Constitutional adjudication/decree changes remain (a); party/media access does not demonstrate durable (c). One effective dimension at most |
| 1974–1976 before PS-CHL-02 | Junta Statute, Council of State and Acts 2–4 | Repeated institutionalization/concentration under (a); no new second dimension until 1977. Act 4 did not become operative and is excluded |
| 1978–1983 | Amnesty, navigation/recruitment, water/labor Acts, 1980 Constitution and 1981 TC organic law | Potential (a) only; party bans already established are persistence. Act 4 and unimplemented constitutional text cannot supply another dimension |
| 1985–1986 | Emergency law, TRICEL text and SERVEL reopening | TRICEL did not begin regular functions until 1987; SERVEL's executive-linked reopening alone does not prove independent electoral governance |
| 1987–1989 rolling alternative | TRICEL/party registration, 1988 plebiscite and 1989 elections | PS-CHL-03 completes in 1987. The 1988 plebiscite and 1989 election corroborate operation; PS-CHL-04 requires new 1989 (b) and 1990 (a), not persistence alone |
| 1991–1993 | Regional/municipal reforms and ordinary Congress operation | Subnational or same-dimension operation; no pair |
| 1994–1996 | Six-year presidential term and municipal election timing | New (d) in 1994 only; municipal timing supplies no national dimension |
| 1997–2000 | Public Ministry, Supreme Court reforms, party survival, TRICEL and amendment procedure | Repeated national checking/institutional-composition changes under (a); no demonstrated new (b), (c) or (d). Court membership arithmetic alone is not used |
| 2001–2004 | Film rights, party-affiliation eligibility and campaign-finance rules | Rights/access and campaign regulation; no durable permanent-party financing or second effective dimension |
| 2005–2006 | Designated senators, four-year presidency and stronger checks | Accepted PS-CHL-05 uses distinct (b)+(d). Additional checks are not split into another episode |
| 2007–2010 | Education/territory/criminal procedure, automatic registration, binding primaries and transparency | Automatic registration and overseas/franchise access are not automatically (b); primaries are a serious candidate-choice candidate but only one supported dimension, with no qualifying pair |
| 2011–2014 | SERVEL Directorial Council, poll-worker rules, Chamber number and overseas vote | 2013 Council operation supports (a); registration, seat arithmetic and franchise expansion do not supply (b). No different-dimension pair |
| 2015–2017 proportional-representation alternative | SERVEL autonomy, permanent finance and 2017 proportional election | PS-CHL-06 uses the earliest documented pair, 2015 (a)+2016 (c). A 2017 endpoint is retained only as robustness; continuing autonomy/finance cannot create another rolling episode |
| 2017–2019 | Proportional election, regional-governor rules, data rights and constituent mechanism | 2017 supplies new (b) only; regional government is excluded and the constituent mechanism did not operate within the panel window. No second new dimension by 2019 |
| Ordinary elections and alternation throughout | 1946, 1952, 1958, 1970, 1988–1989, 1999–2000, 2009–2010 and 2017 | Corroboration only where expressly used; no independent dimensions or threshold-date changes |

All remaining windows have at most one supported new effective dimension,
unimplemented text, same-dimension repetition, subnational content, or an
effective gap greater than two years.

## 7. Annual-file construction and interpretation

`.step4_work/CHL.csv` contains exactly 75 rows, 1945–2019 inclusive, with the
required six-column schema:

- `regime_change = 1` for RC-CHL-01 through RC-CHL-38, otherwise 0;
- `structural_change = 1` only in 1973, 1977, 1987, 1990, 2006 and 2016;
- `regime_event_id` carries the sequential annual RC-CHL ID and is empty in
  formal-zero years;
- `structural_episode_id` appears only in the principal threshold year and is
  empty elsewhere;
- multiple qualifying acts in a year collapse into one formal ID.

Thus 1975 is formal even though DL 1.319 was published in 1976; 2006 is
structural without a new formal event because Law 20.050 then became operative;
and 2016 is both formal through separate party statutes and structural through
actual permanent party financing. The 2010 publication of Law 20.414 remains
zero. These are event series, not democracy scores or claims of institutional
completion.

### Evidence limits and review flags

1. **PS-CHL-02:** the operative protection-remedy finding relies on the Poder
   Judicial's institutional statement that Supreme Court review began in 1976;
   a complete 1976 docket was not compiled. Confidence is therefore medium-high.
2. **PS-CHL-03:** 1987 uses TRICEL's regular functions and the first documented
   party recognition; **1988** is retained for broader party/electoral operation.
3. **PS-CHL-06:** SERVEL documents payments beginning in 2016; **2017** is the
   defensible full annual/audit-cycle alternative. No accepted coding treats the
   2003–2005 campaign subsidies as permanent-organizational finance.
4. **CCP 1986:** the chronology's amendment label is not treated as proof of a
   textual constitutional amendment. The year is positive solely through the
   official Law 18.556 organic statute.
5. **Law 12.042/1956:** a secondary emergency-law list includes it, but its
   official title concerns a particular foreign aircraft-carrier visit. It is
   excluded rather than treated as an emergency-power event.

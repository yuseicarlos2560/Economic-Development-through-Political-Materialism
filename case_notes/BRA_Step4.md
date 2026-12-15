# Brazil Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review; canonical rows merged 2026-12-15.**
The annual rows are in `data_clean/regime_structural.csv`; the reviewed staging copy
is retained at `.step4_work/BRA.csv`. `StructuralChange` is the episode-level label for the panel's
`power_structure` variable. No economic outcome, V-Dem, Polity, or CHISOLS evidence
was used. Elections and alternation corroborate operation only where expressly
stated; they do not independently supply a structural dimension.

## Result

- `RegimeChange = 1` in **51 country-years**: 1945–1948, 1950–1952, 1955,
  1961–1972, 1974, 1976–1982, 1985–1986, 1988–1995, 1997–1999, 2001,
  2004, 2006, 2009–2010, 2013, 2015–2017, and 2019. The IDs below are the
  controlling list.
- `StructuralChange = 1` in **11 principal years**: **1946, 1961, 1963, 1964,
  1965, 1968, 1978, 1980, 1987, 1989, and 1996**.
- CCP has **75 BRA rows**, comprising **48 amendment years**, **three new
  constitutions** (1946, 1967, 1988), and **24 non-event years**. Of the 51 CCP
  event years, 34 qualify directly, four remain positive through a separate
  statute after the CCP-coded constitutional content is excluded, and 13 are zero.
  Thirteen CCP non-event years qualify through statutes.
- No CCP year requires a formal-date correction. Important delayed operative dates
  are EC 11/1978 (effective 1979), ECR 5/1994 (effective 1995), and EC 45/2004
  (CNJ installed in 2005). These do not move the formal promulgation year.

## Named source register

S1 and S2 were screened for every Brazilian row in 1945–2019. S2 was read with
`pandas.read_stata(..., convert_categoricals=False)`. Many post-1988 S2 content rows
are imputed reproductions of the constitutional order, not descriptions of the
particular amending act; the official instruments below decide content.

- **S1 — Comparative Constitutions Project, Chronology v6, Brazil rows:** local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP data downloads](https://comparativeconstitutionsproject.org/download-data/).
  COW code 140 has exactly 75 rows in the coding window.
- **S2 — Comparative Constitutions Project, Content v3, Brazil rows:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; [CCP data downloads](https://comparativeconstitutionsproject.org/download-data/).
- **S3 — Official constitutional texts:** [1937 Constitution](https://www.planalto.gov.br/ccivil_03/constituicao/constituicao37.htm);
  [1946 Constitution](https://www.planalto.gov.br/ccivil_03/constituicao/constituicao46.htm);
  [1967 Constitution](https://www.planalto.gov.br/ccivil_03/constituicao/constituicao67.htm);
  [1967 Constitution as replaced by EC 1/1969](https://www.planalto.gov.br/ccivil_03/constituicao/constituicao67emc69.htm);
  [1988 Constitution](https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm).
- **S4 — Official pre-1988 amendment record:** [Planalto amendment index and ementas](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc_anterior1988/_emcs_cf1967.htm);
  [EC 3/1972](https://www2.camara.leg.br/legin/fed/emecon/1970-1979/emendaconstitucional-3-15-junho-1972-364992-publicacaooriginal-1-pl.html);
  [EC 6/1976](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc_anterior1988/emc06-76.htm);
  [EC 13/1979](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc_anterior1988/emc13-79.htm);
  [EC 19/1981](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc_anterior1988/emc19-81.htm);
  [EC 22/1982](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc_anterior1988/emc22-82.htm);
  [EC 23/1983](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc_anterior1988/emc23-83.htm).
- **S5 — Official post-1988 amendment record:** [EC index and full-text links](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/quadro_emc.htm);
  [constitutional-revision index](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/ecr/quadro_ecr.htm);
  [ECR 5/1994](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/ecr/ecr5.htm);
  [EC 7/1995](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc07.htm);
  [EC 16/1997](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc16.htm);
  [EC 45/2004](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc45.htm);
  [EC 61/2009](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc61.htm);
  [EC 86/2015](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc86.htm);
  [EC 91/2016](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc91.htm);
  [EC 97/2017](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc97.htm);
  [EC 100/2019](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc100.htm);
  [EC 102/2019](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc102.htm).
- **S6 — Official Institutional and Complementary Acts:** [Planalto index for the 1967 order](https://www.planalto.gov.br/ccivil_03/ait/_aits_cf1967.htm);
  [AI-1/1964](https://www.planalto.gov.br/ccivil_03/ait/ait-01-64.htm);
  [AI-2/1965](https://www2.camara.leg.br/legin/fed/atoins/1960-1969/atoinstitucional-2-27-outubro-1965-363603-republicacao-136948-pe.html);
  [AC-4/1965](https://www2.camara.leg.br/legin/fed/atocom/1960-1969/atocomplementar-4-20-novembro-1965-351199-publicacaooriginal-1-pe.html);
  [AI-5/1968](https://portaldalegislacao.presidencia.gov.br/ccivil_03/ait/ait-05-68.htm);
  [AC-38/1968, congressional recess](https://www2.camara.leg.br/legin/fed/atocom/1960-1969/atocomplementar-38-13-dezembro-1968-364743-publicacaooriginal-1-pe.html);
  [AI-6/1969](https://www.planalto.gov.br/ccivil_03/ait/ait-06-69.htm).
- **S7 — Official 1945 transition instruments:** [Constitutional Law 9, 28 February 1945](https://www2.camara.leg.br/legin/fed/leicon/1940-1949/leiconstitucional-9-28-fevereiro-1945-365005-publicacaooriginal-1-pe.html);
  [Decree-Law 7,586, Electoral Code, 28 May 1945](https://www.planalto.gov.br/ccivil_03/decreto-lei/1937-1946/del7586.htm).
- **S8 — Official 1947–1962 statutes:** [Law 85/1947](https://legis.senado.leg.br/norma/541021/publicacao/15639198);
  [Law 211/1948](https://www2.camara.leg.br/legin/fed/lei/1940-1949/lei-211-7-janeiro-1948-367835-publicacaooriginal-1-pl.html);
  [Law 1,164/1950, Electoral Code](https://www.planalto.gov.br/ccivil_03/leis/1950-1969/l1164.htm);
  [Law 1,079/1950, presidential responsibility/impeachment](https://www.planalto.gov.br/ccivil_03/leis/l1079.htm);
  [Law 1,395/1951, contingent congressional presidential election](https://www.planalto.gov.br/ccivil_03/leis/1950-1969/l1395.htm);
  [Law 1,579/1952, parliamentary inquiries](https://www.planalto.gov.br/ccivil_03/leis/l1579.htm);
  [Law 2,550/1955](https://www.planalto.gov.br/ccivil_03/leis/1950-1969/l2550.htm);
  [Law 4,109/1962](https://www.planalto.gov.br/ccivil_03/leis/1950-1969/l4109.htm).
- **S9 — Official 1965–1979 electoral and party statutes:** [Law 4,737/1965, Electoral Code](https://www.planalto.gov.br/ccivil_03/leis/l4737compilado.htm);
  [Law 4,740/1965, party organizations and Party Fund](https://www.planalto.gov.br/ccivil_03/leis/1950-1969/l4740.htm);
  [Law 5,581/1970](https://www.planalto.gov.br/ccivil_03/leis/1970-1979/l5581.htm);
  [Law 5,682/1971, Organic Party Law](https://www.planalto.gov.br/ccivil_03/leis/1970-1979/l5682.htm);
  [Law 6,043/1974](https://www.planalto.gov.br/ccivil_03/leis/1970-1979/l6043.htm);
  [Law 6,055/1974](https://www.planalto.gov.br/ccivil_03/leis/1970-1979/l6055.htm);
  [Law 6,091/1974, party broadcast competition](https://www.planalto.gov.br/ccivil_03/leis/l6091.htm);
  [Law 6,339/1976, Lei Falcão](https://www.planalto.gov.br/ccivil_03/leis/1970-1979/l6339.htm);
  [Law 6,767/1979, party reform](https://www.planalto.gov.br/ccivil_03/leis/1970-1979/l6767.htm).
- **S10 — Official 1982–1991 electoral/party instruments:** [TRE-RJ historical electoral-legislation catalogue](https://www.tre-rj.jus.br/institucional/memoria/legislacao-eleitoral-historica/legislacao-eleitoral-por-eleicao-tipo-de-norma-ou-assunto/codigo-eleitoral-e-alteracoes);
  [Law 6,978/1982](https://www.planalto.gov.br/ccivil_03/leis/1980-1988/l6978.htm);
  [Law 7,493/1986](https://www.planalto.gov.br/ccivil_03/leis/1980-1988/l7493.htm);
  [Law 7,508/1986](https://www.planalto.gov.br/ccivil_03/leis/1980-1988/l7508.htm);
  [Laws 7,307 and 7,379/1985, party-law amendments](https://www.tre-rj.jus.br/institucional/memoria/legislacao-eleitoral-historica/legislacao-eleitoral-por-eleicao-tipo-de-norma-ou-assunto/leis-dos-partidos-politicos);
  [Law 7,514/1986, party-law amendment](https://www.tre-rj.jus.br/institucional/memoria/legislacao-eleitoral-historica/legislacao-eleitoral-por-eleicao-tipo-de-norma-ou-assunto/leis-dos-partidos-politicos);
  [Law 7,773/1989](https://www2.camara.leg.br/legin/fed/lei/1989/lei-7773-8-junho-1989-365542-publicacaooriginal-1-pl.html);
  [LC 64/1990, general ineligibility rules](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp64.htm);
  [Law 8,247/1991](https://www.planalto.gov.br/ccivil_03/leis/1989_1994/l8247.htm).
- **S11 — Official 1990s and 2010 general statutes:** [Law 8,713/1993](https://www.planalto.gov.br/ccivil_03/leis/l8713.htm);
  [LC 78/1993, Chamber apportionment](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp78.htm);
  [LC 81/1994, ineligibility](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp81.htm);
  [Law 9,096/1995, Political Parties Law](https://www.planalto.gov.br/ccivil_03/leis/l9096.htm);
  [Law 9,100/1995](https://www.planalto.gov.br/ccivil_03/leis/l9100.htm);
  [Law 9,504/1997, Elections Law](https://www.planalto.gov.br/ccivil_03/leis/l9504.htm);
  [Law 9,709/1998, plebiscites, referendums and popular initiative](https://www.planalto.gov.br/ccivil_03/leis/l9709.htm);
  [LC 135/2010, national ineligibility reform](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp135.htm).
- **S12 — Official later electoral statutes and catalogue:** [TRE-RJ catalogue](https://www.tre-rj.jus.br/institucional/memoria/legislacao-eleitoral-historica/legislacao-eleitoral-por-eleicao-tipo-de-norma-ou-assunto/codigo-eleitoral-e-alteracoes);
  [Law 12,034/2009](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2009/lei/l12034.htm);
  [Law 13,107/2015, national party registration and fusion](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13107.htm);
  [Law 13,165/2015](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13165.htm);
  [Law 13,488/2017](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2017/lei/l13488.htm);
  [Law 13,877/2019](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/lei/l13877.htm).
- **S13 — Electoral Justice institutional records:** [official history, including restoration in 1945 and the 1945–1946 election/assembly chronology](https://www.justicaeleitoral.jus.br/a-justica-eleitoral.html);
  [TSE historical party-registration archive](https://www.tse.jus.br/partidos/partidos-registrados-no-tse/historico);
  [TSE, *Eleições no Brasil: uma história de 500 anos*](https://www.tse.jus.br/institucional/catalogo-de-publicacoes/arquivos/tse-eleicoes-no-brasil-uma-historia-de-500-anos-2014.pdf/@@display-file/file/tse-eleicoes-no-brasil-uma-historia-de-500-anos-2014.pdf);
  [TSE, direct-election record](https://www.tse.jus.br/servicos-eleitorais/glossario/termos/eleicao-direta).
- **S14 — 1946–1949 parliamentary records:** [Câmara, 1946 Constituent Assembly annals, installation on 5 February](https://bd.camara.leg.br/items/220d9e7b-760d-4faf-bfbc-b3572d3485ee);
  [Câmara, Fourth Republic chronology and January 1948 PCB mandate exclusions](https://www2.camara.leg.br/a-camara/conheca/historia/Ex_presidentesCD_Republica/republica4.html);
  [TSE, PCB registration cancellation and mandate history](https://www.tse.jus.br/jurisprudencia/julgados-historicos/cancelamento-de-registro-do-partido-comunista-brasileiro).
- **S15 — 1961–1963 parliamentarism and restoration:** [EC 4/1961 full text](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc_anterior1988/emc04-61impressao.htm);
  [Council of Ministers Decree 5, 21 September 1961](https://www2.camara.leg.br/legin/fed/decmin/1960-1969/decretodoconselhodeministros-5-21-setembro-1961-355888-publicacaooriginal-1-pe.html);
  [EC 6/1963](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc_anterior1988/emc06-63.htm);
  [Senate institutional history of cabinet operation and the January 1963 restoration](https://www12.senado.leg.br/noticias/especiais/arquivo-s/ha-55-anos-senado-ajudou-a-derrubar-parlamentarismo/ha-55-anos-senado-ajudou-a-derrubar-parlamentarismo).
- **S16 — Military-era operation:** [Câmara, AI-5 institutional history, congressional closure, decree legislation and mandate exclusions](https://www.camara.leg.br/noticias/124868-leia-a-integra-do-discurso-do-presidente-da-camara-sobre-o-ai-5/);
  [Câmara, 1964 history](https://www2.camara.leg.br/atividade-legislativa/plenario/discursos/escrevendohistoria/destaque-de-materias/golpe-de-1964);
  [M. G. Torres, scholarly study documenting the first AI-5 federal-mandate list on 30 December 1968](https://ojs.ufgd.edu.br/movimentacao/article/download/8894/4768);
  [TSE historical archive](https://www.tse.jus.br/institucional/catalogo-de-publicacoes/arquivos/tse-eleicoes-no-brasil-uma-historia-de-500-anos-2014.pdf/@@display-file/file/tse-eleicoes-no-brasil-uma-historia-de-500-anos-2014.pdf).
- **S17 — 1977–1980 rules and operation:** [EC 8/1977](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc_anterior1988/emc08-77.htm);
  [EC 11/1978](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc_anterior1988/emc11-78.htm);
  [Senate, indirectly selected senators in 1978](https://www12.senado.leg.br/noticias/especiais/arquivo-s/ha-40-anos-ditadura-impunha-pacote-de-abril-e-adiava-abertura-politica/pacote-de-abril-criou-senadores-e-governadores-bionicos);
  [TSE, ARENA registration/extinction record](https://www.tse.jus.br/partidos/partidos-registrados-no-tse/historico/registros-de-partidos-politicos-1945-a-1979-1/alianca-renovadora-nacional);
  [TSE, MDB registration/extinction record](https://www.tse.jus.br/partidos/partidos-registrados-no-tse/historico/registros-de-partidos-politicos-1945-a-1979-1/movimento-democratico-brasileiro);
  [scholarly review of the 1979 party transition](https://www.scielo.br/j/vh/a/SLffh7mZSBdVkDHxgZqmR7j/?lang=pt).
- **S18 — 1985–1987 party admission and constituent operation:** [EC 25/1985](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc_anterior1988/emc25-85.htm);
  [Câmara, Constituent Assembly timeline and installation on 1 February 1987](https://www2.camara.leg.br/atividade-legislativa/legislacao/Constituicoes_Brasileiras/constituicao-cidada/assembleia-nacional-constituinte/linha-do-tempo/principais-eventos-de-1987);
  [Senate, Constituent Assembly installation record](https://www12.senado.leg.br/noticias/materias/2012/02/01/em-entrevista-a-tv-brasil-sarney-lembra-os-25-anos-da-instalacao-da-assembleia-constituinte);
  [J. R. Sales, scholarly evidence of PCdoB legalization in 1985 and competition under its own label in 1986](https://www.scielo.br/j/his/a/Nt5W8jPS8mttCCZsTwrLZPH/?format=html&lang=pt&ilang=en).
- **S19 — 1988–1989 checking and direct selection:** [STF, expanded concentrated constitutional review under the 1988 Constitution](https://portal.stf.jus.br/noticias/verNoticiaDetalhe.asp?idConteudo=435436);
  [STF, first ADI filed in 1988](https://noticias.stf.jus.br/postsnoticias/lei-das-adis-completa-12-anos/);
  [TSE, 1989 first-round record, 15 November](https://www.tse.jus.br/jurisprudencia/julgados-historicos/silvio-santos);
  [TSE, direct presidential-election chronology](https://www.tse.jus.br/servicos-eleitorais/glossario/termos/eleicao-direta).
- **S20 — Party-finance operation:** [Câmara study, *Fundo Partidário*, with annual distributions and identification of 1996 as the first effective year of Law 9,096/1995](https://bd.camara.leg.br/bitstreams/f7ec20d8-6daf-4015-b4d2-0c99b036c962/download);
  [TSE, Party Fund legal basis and monthly payment records](https://www.tse.jus.br/partidos/contas-partidarias/fundo-partidario-1);
  [Law 9,096/1995, especially Articles 38–50](https://www.planalto.gov.br/ccivil_03/leis/l9096.htm).
- **S21 — Judicial-governance implementation:** [CNJ, creation by EC 45/2004 and installation on 14 June 2005](https://www.cnj.jus.br/sobre-o-cnj/gestao-da-informacao-documental-e-memoria-do-cnj/memoria-institucional/historia-do-cnj-antecedentes-e-instalacao/);
  [CNJ, subsequent control and disciplinary operation](https://www.cnj.jus.br/em-10-anos-cnj-consolida-sua-atuacao-como-orgao-de-controle-do-judiciario/).

## 1. National scope, continuity, and legal baseline

Brazil is **one continuous panel country** throughout. BRA denotes the same national
state through the Estado Novo, the 1946 republic, the 1961–1963 parliamentary
experiment, the civil-military regime, the 1967 and 1969 orders, and the 1988
Constitution. Coups, replacement constitutions and transitions are events inside
that series, not new panel countries.

The legal baseline on 1 January 1945 is the **1937 Constitution**, with Congress
closed and national political organizations dissolved. Constitutional Law 9 and the
1945 Electoral Code begin the in-window transition. The 1946 Constitution was
promulgated on 18 September. AI-1/1964 expressly maintained the 1946 Constitution
with modifications; AI-2/1965 and AI-5/1968 likewise purported to modify and maintain
the existing national order. Those acts therefore belong to the Brazilian legal
baseline despite their revolutionary claims and contested legality. AI-4/1966 called
Congress to prepare the constitution promulgated on 24 January 1967. EC 1/1969 was a
comprehensive replacement text but CCP correctly treats it as an amendment rather
than a new panel country. The 1988 Constitution was promulgated on 5 October.

**Dating convention.** RegimeChange uses the year of promulgation/publication or
formal entry into force prescribed by the instrument. Delayed operation is recorded
separately for StructuralChange. Thus 1978, 1983, 1994 and 2004 remain the formal
years for EC 11, EC 23, ECR 5 and EC 45 respectively; this is not a claim that all
their provisions operated immediately.

**National-content application.** Accepted acts directly change national voting or
candidacy, national parties or public party finance, national executive/legislative
selection or tenure, national emergency/decree authority, constitutional adjudication,
impeachment/inquiry, judicial governance as a national check, or substantive national
legislative budget authority. A mixed act qualifies through a national component;
state and municipal components are recorded but do not supply the basis.

Local autonomy and offices, territorial changes, judicial salaries, ordinary judicial
or electoral procedure, social/economic/fiscal policy, public administration, technical
registration/deadlines, individual successions and failed proposals are excluded.
Annual appropriations and changes only in Party Fund amounts do not create a new
formal mechanism. For StructuralChange, franchise or candidacy expansion alone is not
dimension (b); seat arithmetic is not dimension (b); campaign subsidies and the FEFC
are not permanent-organizational dimension (c); and ordinary impeachments, elections,
court decisions and alternation are not new dimensions.

## 2. Accepted formal-event ledger

For non-CCP rows, S1/S2 record no qualifying CCP constitutional event and the named
official act supplies the rule. For separate-statute rows, the CCP-coded amendment is
expressly excluded but the year remains positive through the listed statute.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-BRA-01 | 1945 | Amendment | Constitutional Law 9 restored constituent/national elections; Decree-Law 7,586 restored electoral justice, national party registration/competition and direct national selection | S1, S2, S3, S7 |
| RC-BRA-02 | 1946 | New | 1946 Constitution: national suffrage/candidacy, Congress, presidency, interbranch authority, emergency and responsibility rules | S1, S2, S3, S14 |
| RC-BRA-03 | 1947 | Non-event | Law 85: general party nomination/registration of national candidates and full-bench TSE authority over party cancellation and national election/diploma annulment | S1, S2, S8 |
| RC-BRA-04 | 1948 | Non-event | Law 211: general extinction/declaration rules for Union legislative mandates, including party-registration cancellation and loss of political rights | S1, S2, S8, S14 |
| RC-BRA-05 | 1950 | Amendment excluded; statutes accepted | EC 1 concerns judicial salaries; Law 1,164 replaces national electoral/party/selection rules and Law 1,079 supplies general presidential responsibility and impeachment rules | S1, S2, S4, S8 |
| RC-BRA-06 | 1951 | Non-event | Law 1,395: general contingent selection of President and Vice-President by Congress in second-half vacancies, including convocation, quorum and ballots | S1, S2, S8 |
| RC-BRA-07 | 1952 | Non-event | Law 1,579: general parliamentary inquiry powers, including investigative diligence, testimony and documentary requisitions | S1, S2, S8 |
| RC-BRA-08 | 1955 | Non-event | Law 2,550: national candidate registration/exclusion, Senate choice, party/alliance rules, party propaganda and electoral adjudication | S1, S2, S8 |
| RC-BRA-09 | 1961 | Amendment | EC 4 institutes parliamentarism, Council of Ministers, reallocates executive authority and establishes legislative confidence/removal | S1, S2, S4, S15 |
| RC-BRA-10 | 1962 | Non-event | Laws 4,109/4,115: official candidate ballots, national party/candidate media access and candidate-choice rules | S1, S2, S8, S10 |
| RC-BRA-11 | 1963 | Amendment | EC 6 revokes parliamentarism, restores presidential authority and changes presidential succession | S1, S2, S4, S15 |
| RC-BRA-12 | 1964 | Amendment plus Institutional Act | AI-1 and ECs 9–10: congressional/executive authority, indirect presidential selection, decree/emergency powers, mandate/political-rights suspension and national judicial/legislative rules | S1, S2, S4, S6 |
| RC-BRA-13 | 1965 | Amendment plus statutes/acts | AI-2, AC-4, ECs 13–17, Laws 4,737/4,740: indirect presidency, executive decree authority, party extinction/registration, national candidacy, legislature/judiciary and recurring Party Fund | S1, S2, S4, S6, S9 |
| RC-BRA-14 | 1966 | Amendment excluded; AI accepted | ECs 20–21 concern public employment/Amazon finance; AI-4 creates the national constituent process and convenes Congress to deliberate and promulgate a new constitution | S1, S2, S4, S6 |
| RC-BRA-15 | 1967 | New | 1967 Constitution: national executive/legislative selection and tenure, emergency/decree authority, judicial and national-security allocation | S1, S2, S3, S6 |
| RC-BRA-16 | 1968 | Amendment (AI-5) | AI-5/AC-38: presidential decree legislation, congressional recess, political-rights/mandate suspension, judicial exclusion and emergency authority; Law 5,453 also changes party sub-tickets | S1, S2, S6, S10, S16 |
| RC-BRA-17 | 1969 | Amendment | EC 1 replacement text plus AI-6/AI-7: national institutional allocation, presidency/Congress, STF composition/jurisdiction, national elections and emergency rules | S1, S2, S3, S4, S6 |
| RC-BRA-18 | 1970 | Non-event | Law 5,581 (as amended): national deputy/senator nomination conventions, candidate numbers, registration, replacement and apportionment rules | S1, S2, S9 |
| RC-BRA-19 | 1971 | Non-event | Law 5,682 replaces general national party registration, organization, competition, finance and accountability rules | S1, S2, S9 |
| RC-BRA-20 | 1972 | Amendment | EC 3 changes Congress's sessions and federal deputy/senator mandate preservation, substitution and vacancy rules; EC 2's gubernatorial component is not needed | S1, S2, S4 |
| RC-BRA-21 | 1974 | Non-event | Law 6,055 changes national candidate numbers/nomination/registration; Law 6,043 creates annual TCU accounting and sanctions for recurring Party Fund resources; Law 6,091 recasts party broadcast competition | S1, S2, S9 |
| RC-BRA-22 | 1976 | Amendment plus statute | EC 6 directly regulates public servants' exercise of federal legislative mandates; Law 6,339 changes party/candidate access to national broadcast election competition | S1, S2, S4, S9 |
| RC-BRA-23 | 1977 | Amendment | ECs 7–8, issued after executive-imposed congressional recess: national judicial governance, presidential term, indirect national senatorial selection, apportionment and amendment authority | S1, S2, S4, S17 |
| RC-BRA-24 | 1978 | Amendment | EC 11 rewrites party/mandate, emergency, parliamentary-immunity and judicial-check rules and revokes contrary Institutional Acts effective 1979; EC 12 is not needed | S1, S2, S4, S17 |
| RC-BRA-25 | 1979 | Amendment plus statute | EC 13 changes federal deputy/senator mandate preservation, substitution, vacancy and mission rules; Law 6,767 ends imposed bipartism and supplies general multiparty formation/registration rules | S1, S2, S4, S9, S17 |
| RC-BRA-26 | 1980 | Amendment | EC 15 restores direct Senate selection; EC 16 changes national superior-court composition/appointment. Direct gubernatorial and local components are not the basis | S1, S2, S4 |
| RC-BRA-27 | 1981 | Amendment | EC 19 changes national candidacy/ineligibility, desincompatibilization and relatives-of-officeholders rules | S1, S2, S4 |
| RC-BRA-28 | 1982 | Amendment plus statutes | EC 22 changes congressional sessions, inquiry/oversight, legislative tenure, decree-law review, candidacy and Chamber selection; Laws 6,978/7,015 regulate national nomination and selection | S1, S2, S4, S10 |
| RC-BRA-29 | 1985 | Amendment plus statutes | EC 25 restores direct presidential selection, readmits banned parties, changes national representation and suffrage; EC 26 convenes the Constituent Assembly; Laws 7,307/7,379 change national party rules and Law 7,434 ends tied voting | S1, S2, S4, S10, S18 |
| RC-BRA-30 | 1986 | Non-event | Laws 7,493 and 7,508 supply general national constituent/congressional selection, candidacy and party broadcast-competition rules; Law 7,514 also changes national party rules | S1, S2, S10 |
| RC-BRA-31 | 1988 | New | 1988 Constitution: national access, parties, presidency/Congress, emergency, checks, constitutional adjudication, audit and direct lawmaking | S1, S2, S3, S5, S19 |
| RC-BRA-32 | 1989 | Non-event | Law 7,773 supplies general direct presidential selection, candidacy, two-round competition and national party broadcast rules | S1, S2, S10, S19 |
| RC-BRA-33 | 1990 | Non-event | LC 64 creates general national eligibility/ineligibility, desincompatibilization, abuse-of-power investigation and electoral-adjudication rules | S1, S2, S10 |
| RC-BRA-34 | 1991 | Non-event | Law 8,247 changes general national party access to radio/television and party-competition rules | S1, S2, S10 |
| RC-BRA-35 | 1992 | Amendment | EC 2 supplies national constituent-choice plebiscite rules; EC 1 concerns state/municipal remuneration and is excluded | S1, S2, S5 |
| RC-BRA-36 | 1993 | Amendment plus statutes | EC 3 changes STF tenure/composition; EC 4 adds the one-year general electoral-law rule; LC 78 apportions the Chamber and Law 8,713 supplies national general-election rules | S1, S2, S5, S11 |
| RC-BRA-37 | 1994 | Amendment plus statute | ECR 5 reduces presidential tenure from five to four years effective 1995; LC 81 lengthens ineligibility for parliamentarians who lost mandates; ECR 1's Emergency Social Fund is excluded fiscal content | S1, S2, S5, S11 |
| RC-BRA-38 | 1995 | Amendment plus statutes | EC 7 restricts use of provisional measures to implement newly amended constitutional text; Law 9,096 replaces national party registration/autonomy/finance. Law 9,100 is municipal-only and is not a qualifying basis | S1, S2, S5, S11, S20 |
| RC-BRA-39 | 1997 | Amendment plus statute | EC 16 permits one subsequent presidential reelection and changes election timing; Law 9,504 replaces general national candidacy, party competition and campaign-finance rules | S1, S2, S5, S11 |
| RC-BRA-40 | 1998 | Amendment excluded; statute accepted | ECs 18–20 concern military/public administration and pensions; Law 9,709 creates general national plebiscite, referendum and popular-legislative-initiative procedures | S1, S2, S5, S11 |
| RC-BRA-41 | 1999 | Amendment | EC 23 creates the Ministry of Defence and changes national executive appointment and STF/STJ jurisdiction; ECs 22/24 are not needed | S1, S2, S5 |
| RC-BRA-42 | 2001 | Amendment | EC 32 recasts provisional-measure/decree authority and congressional review; EC 35 changes national parliamentary immunity | S1, S2, S5 |
| RC-BRA-43 | 2004 | Amendment | EC 45 creates the CNJ, transfers judicial-governance/disciplinary authority, expands constitutional adjudication and creates binding precedent | S1, S2, S5, S21 |
| RC-BRA-44 | 2006 | Amendment plus statute | EC 50 changes national legislative sessions; EC 52 changes party coalitions; Law 11,300 changes national candidacy, campaign finance and accountability | S1, S2, S5, S12 |
| RC-BRA-45 | 2009 | Amendment plus statute | EC 61 changes CNJ composition and national judicial governance; Law 12,034 changes party coalitions, gender candidate composition, registration and national electoral competition | S1, S2, S5, S12 |
| RC-BRA-46 | 2010 | Amendment excluded; statute accepted | ECs 63–67 concern social/economic policy; LC 135 expands general national ineligibility, collective-judgment effects and electoral checking | S1, S2, S5, S11 |
| RC-BRA-47 | 2013 | Amendment plus statute | EC 76 abolishes secret voting for national legislative mandate loss and veto review; Law 12,891 changes national party/election competition | S1, S2, S5, S12 |
| RC-BRA-48 | 2015 | Amendment plus statutes | EC 86 makes individual parliamentary budget amendments nationally binding; Law 13,107 changes national party registration/fusion and Law 13,165 changes party registration, candidate composition and national campaign rules | S1, S2, S5, S12 |
| RC-BRA-49 | 2016 | Amendment | EC 91 creates a general, time-limited right for national mandate holders to change party without losing their mandates | S1, S2, S5 |
| RC-BRA-50 | 2017 | Amendment plus statute | EC 97 bans proportional coalitions and conditions Party Fund/broadcast access on performance; Law 13,488 changes candidacy, party finance and creates the campaign-specific FEFC | S1, S2, S5, S12 |
| RC-BRA-51 | 2019 | Amendment plus statute | ECs 100/102 strengthen binding parliamentary budget authority; Law 13,877 changes national party registration, affiliation, accountability and permanent-activity finance rules | S1, S2, S5, S12 |

All other years have `regime_change = 0`. Multiple acts in an accepted year remain one
annual event. The formal code is not an assertion that the rules were democratic or
effectively implemented in that year.

## 3. Complete CCP disposition

### 3.1 All 51 CCP amendment/new event years

| CCP year, event and evntid | Disposition |
|---|---|
| 1945 amendment, 2046 | **Accepted — RC-BRA-01:** Constitutional Law 9 and national electoral restoration |
| 1946 new, 140 | **Accepted — RC-BRA-02:** replacement national order |
| 1950 amendment, 3486 | **Excluded as CCP content; separate statutes accepted — RC-BRA-05:** EC 1 sets judicial salary ratios; Electoral Code and impeachment statute qualify |
| 1956 amendment, 2047 | **Excluded:** EC 2 concerns Federal District autonomy; Law 2,982 is voter registration/technical electoral administration |
| 1961 amendment, 2048 | **Accepted — RC-BRA-09:** EC 4 parliamentarism; ECs 3/5 local/fiscal content not needed |
| 1963 amendment, 2049 | **Accepted — RC-BRA-11:** presidential restoration and succession |
| 1964 amendment, 2050 | **Accepted — RC-BRA-12:** national executive/legislative/judicial content plus AI-1 |
| 1965 amendment, 2051 | **Accepted — RC-BRA-13:** national electoral, party, legislative and judicial content |
| 1966 amendment, 2052 | **Excluded as CCP content; separate AI accepted — RC-BRA-14:** ECs 20/21 public employment/economic content; AI-4 constituent process qualifies |
| 1967 new, 141 | **Accepted — RC-BRA-15:** replacement national order |
| 1968 amendment, 2053 | **Accepted — RC-BRA-16:** AI-5 national authority/access changes |
| 1969 amendment, 142 | **Accepted — RC-BRA-17:** EC 1 replacement and related Institutional Acts |
| 1972 amendment, 2054 | **Accepted — RC-BRA-20:** EC 3 national legislative sessions/tenure; EC 2 subnational component not needed |
| 1975 amendment, 2055 | **Excluded:** EC 4 municipal remuneration and EC 5 revenue participation/fiscal policy |
| 1976 amendment, 2056 | **Accepted — RC-BRA-22:** EC 6 federal mandate/incompatibility; Lei Falcão collapses into the same year |
| 1977 amendment, 2057 | **Accepted — RC-BRA-23:** national judicial, executive tenure and Senate selection rules |
| 1978 amendment, 2058 | **Accepted — RC-BRA-24:** national party/mandate, emergency and checking rules; formal 1978, principal operation 1979 |
| 1979 amendment, 2059 | **Accepted — RC-BRA-25:** EC 13 federal legislative tenure; separate party reform also qualifies |
| 1980 amendment, 2060 | **Accepted — RC-BRA-26:** direct Senate selection and national superior-court composition |
| 1981 amendment, 2061 | **Accepted — RC-BRA-27:** EC 19 national ineligibility; other ECs local/social content not needed |
| 1982 amendment, 2062 | **Accepted — RC-BRA-28:** national legislative, candidacy, decree-review and selection content |
| 1983 amendment, 3487 | **Excluded:** EC 23 taxation/revenue participation, including Senate rate-setting as fiscal authority, and EC 24 education finance; no qualifying general political-access/check rule |
| 1985 amendment, 2063 | **Accepted — RC-BRA-29:** direct presidency, party readmission, suffrage and constituent authority |
| 1988 new, 143 | **Accepted — RC-BRA-31:** replacement national order |
| 1992 amendment, 1116 | **Accepted — RC-BRA-35:** EC 2 national plebiscite; EC 1 local remuneration excluded |
| 1993 amendment, 1117 | **Accepted — RC-BRA-36:** national judicial tenure/composition and general electoral-law timing |
| 1994 amendment, 1118 | **Accepted — RC-BRA-37:** ECR 5 presidential tenure; ECR 1 fiscal content excluded |
| 1995 amendment, 1119 | **Accepted — RC-BRA-38:** EC 7 national provisional-measure constraint; other economic ECs not needed |
| 1996 amendment, 1120 | **Excluded:** ECs 10–15 fiscal, education, research, monetary or subnational content; no national political component |
| 1997 amendment, 1121 | **Accepted — RC-BRA-39:** presidential reelection/tenure and selection |
| 1998 amendment, 1122 | **Excluded as CCP content; separate statute accepted — RC-BRA-40:** ECs 18–20 military/administrative/pension rules; Law 9,709 qualifies |
| 1999 amendment, 1123 | **Accepted — RC-BRA-41:** EC 23 national executive/judicial allocation |
| 2000 amendment, 1124 | **Excluded:** ECs 25–31 local legislature, social/labor, health/fiscal and public-debt content; no qualifying national political component |
| 2001 amendment, 1125 | **Accepted — RC-BRA-42:** provisional-measure/decree review and parliamentary immunity |
| 2002 amendment, 144 | **Excluded:** ECs 36–39 media regulation, public debt, personnel/territorial and municipal-tax content |
| 2003 amendment, 1115 | **Excluded:** ECs 40–42 financial regulation, pensions/public administration and taxation; no new national political check |
| 2004 amendment, 145 | **Accepted — RC-BRA-43:** EC 45 judicial governance and constitutional adjudication |
| 2005 amendment, 2064 | **Excluded:** ECs 46–48 territory, pensions and culture |
| 2006 amendment, 3926 | **Accepted — RC-BRA-44:** ECs 50/52 national legislative sessions and party coalitions |
| 2007 amendment, 3927 | **Excluded:** ECs 54–56 nationality/consular registration, municipal transfers and fiscal extension |
| 2008 amendment, 3928 | **Excluded:** EC 57 validates municipal boundary acts |
| 2009 amendment, 3761 | **Accepted — RC-BRA-45:** EC 61 CNJ composition/governance; other ECs not needed |
| 2010 amendment, 3762 | **Excluded as CCP content; separate statute accepted — RC-BRA-46:** ECs 63–67 health/social/family/fiscal content; LC 135 qualifies |
| 2011 amendment, 3929 | **Excluded:** EC 68 transitional public-pay content |
| 2012 amendment, 3930 | **Excluded:** EC 69 Federal District, EC 70 pension calculation and EC 71 culture |
| 2013 amendment, 3931 | **Accepted — RC-BRA-47:** EC 76 open national legislative mandate/veto voting |
| 2014 amendment, 4119 | **Excluded:** ECs 77–84 military personnel, transitional/local administration, public-defender rights, regulation and fiscal transfers; no national access/check change |
| 2015 amendment, 4390 | **Accepted — RC-BRA-48:** EC 86 binding national parliamentary budget authority |
| 2016 amendment, 10026 | **Accepted — RC-BRA-49:** EC 91 national legislative tenure/party-switching exception |
| 2017 amendment, 10134 | **Accepted — RC-BRA-50:** EC 97 national party competition and finance/broadcast access |
| 2019 amendment, 10219 | **Accepted — RC-BRA-51:** ECs 100/102 national legislative budget authority |

### 3.2 All 24 CCP non-event years

| CCP non-event year | Disposition |
|---:|---|
| 1947 | **Separate statute accepted — RC-BRA-03:** Law 85 national candidacy/electoral adjudication |
| 1948 | **Separate statute accepted — RC-BRA-04:** Law 211 national legislative mandate extinction |
| 1949 | **Excluded:** Law 648 fills the particular PCB-cancellation vacancies; case-specific succession implementation, not a new general rule |
| 1951 | **Separate statute accepted — RC-BRA-06:** Law 1,395 contingent congressional presidential selection |
| 1952 | **Separate statute accepted — RC-BRA-07:** Law 1,579 parliamentary inquiry powers |
| 1953 | **Excluded:** voter-title photographs and other technical administration |
| 1954 | **Excluded:** voter-title issuance/use and technical administration |
| 1955 | **Separate statute accepted — RC-BRA-08:** Law 2,550 national candidate/party/selection rules |
| 1957 | **Excluded:** Law 3,338 registration/deadline administration |
| 1958 | **Excluded:** Laws 3,416/3,429 deadlines and electoral administration |
| 1959 | **Excluded:** no qualifying general national political act identified |
| 1960 | **Excluded:** capital/territorial and ordinary policy measures, no qualifying national political act |
| 1962 | **Separate statute accepted — RC-BRA-10:** official candidate ballot and national party competition rules |
| 1970 | **Separate statute accepted — RC-BRA-18:** Law 5,581 national candidate/selection rules |
| 1971 | **Separate statute accepted — RC-BRA-19:** replacement national party law |
| 1973 | **Excluded:** no qualifying general national political act identified |
| 1974 | **Separate statutes accepted — RC-BRA-21:** national candidacy and Party Fund audit rules |
| 1984 | **Excluded:** Law 7,191 routine TSE/TRE composition without authority transfer; the defeated direct-election proposal is a failed reform |
| 1986 | **Separate statutes accepted — RC-BRA-30:** national constituent/congressional selection and competition |
| 1987 | **Excluded:** Constituent Assembly standing orders organize a temporary body and implement EC 26; no additional general national rule |
| 1989 | **Separate statute accepted — RC-BRA-32:** Law 7,773 direct presidential selection |
| 1990 | **Separate statute accepted — RC-BRA-33:** LC 64 general ineligibility |
| 1991 | **Separate statute accepted — RC-BRA-34:** Law 8,247 national party competition |
| 2018 | **Excluded:** no new general national political rule identified; the election operated under the 2017 framework |

This accounts for every one of the 75 S1 rows. No reinstatement or suspension event is
present in S1 for BRA in the window.

## 4. Additional candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1947 TSE cancellation of PCB registration | Important operative opposition exclusion, but a court applying existing constitutional party authority is not automatically a new general formal rule; RC-BRA-03 rests on Law 85 |
| 1948 PCB legislative exclusions | Operate Law 211; not a second formal event. RC-BRA-04 records the general rule |
| 1949 Law 648 | Specifically allocates seats vacated by PCB cancellation; individual/case-specific succession implementation rather than a new general national rule |
| 1950 EC 1 | Judicial remuneration only; national electoral and impeachment statutes independently support the positive year |
| 1953–1958 title photographs, registration, ballots and deadline adjustments | Technical electoral administration unless substantive candidate/party rules are identified; Law 2,550/1955 and Law 4,109/1962 are accepted because they contain such rules |
| 1956 EC 2 and Law 2,982 | Federal District autonomy and voter-registration/technical implementation; neither supplies a national political rule |
| 1966 ECs 20/21 | Public employment and Amazon finance; AI-4 independently supplies the qualifying constituent rule |
| 1972 EC 2 and 1975 ECs 4/5 | Gubernatorial/local selection, municipal remuneration and fiscal transfers; 1972 remains positive only through EC 3 |
| 1973 and routine party-organizational amendments | Internal organizational/amount adjustments without a new national access, selection or checking mechanism |
| 1983 ECs 23/24 and Law 7,179 | Tax/revenue/education policy and technical electoral accounting; Senate tax-rate authority is fiscal policy, not a new checking mechanism |
| 1984 direct-election amendment | Failed proposal, expressly excluded. Law 7,191 changes TSE/TRE membership but does not transfer or create substantive electoral authority |
| 1987 Constituent Assembly standing orders | Temporary parliamentary organization and implementation; operative evidence for PS-BRA-09, not another formal event |
| 1992 Collor and 2016 Rousseff impeachments | Operation of pre-existing responsibility rules, not new formal rules or new structural dimensions |
| 1995 Law 9,100 | Municipal election, candidacy and coalition rules; subnational offices are excluded. RC-BRA-38 rests on EC 7 and the national Political Parties Law |
| 1996 ECs and LC 86/Law 9,259 | Economic/subnational amendments and electoral procedure/municipal candidate rules; no qualifying national component |
| 1998 ECs and Law 9,693 | Constitutional amendments excluded; Law 9,693 party sanctions collapses into the already positive Law 9,709 year |
| 2000 Law 10,064 and electoral-fine amnesties | Fine/amnesty administration, not a new general access/selection/checking rule |
| 2002 electronic voting and Law 10,560 | Technical voting security and tax legislation respectively; no qualifying separate act |
| 2003 electoral-procedure amendments | Criminal/digital-vote procedure without a substantive national selection or checking change |
| 2005 and 2007 Party Fund/rate changes | Amount/distribution adjustments to an existing mechanism, not a new formal mechanism or new dimension (c) |
| 2007 STF party-fidelity decisions | Application/interpretation of existing constitutional and party rules; no new formal act. Structural relevance is rejected below as ordinary adjudication |
| 2011 access-to-information law | General transparency/right and administration; no demonstrated new national legislative inquiry, audit or other direct check on rulers |
| 2014 public-defender and security amendments | Rights/public administration without a direct national access or checking change |
| 2017 FEFC | Qualifies formally as public electoral finance, but is campaign-specific and therefore fails the permanent-organization test for dimension (c) |
| 2018 election and party fund distributions | Operation of existing rules and recurring payments, not new formal events |
| All ordinary elections, government formation, successions and alternation | Operation under existing rules; corroboration only where expressly used below |

## 5. Accepted StructuralChange episodes

Every accepted pair uses different dimensions and satisfies
`effective_end_year - effective_start_year <= 2`. Formal intervals can be longer.
Persistence after an episode is not coded again.

### PS-BRA-01 — interval [1945,1946], principal panel year 1946

**Effective pair: (b) 1945 + (a) 1946. Confidence: high. Direction: increased
independent representation and restored separated/checking authority.**

- **(b) Independence/form of representation — anchor:** Constitutional Law 9 and
  Decree-Law 7,586 restored national party registration, candidate competition and
  direct selection after Estado Novo dissolution (S7).
- **Effective date and operation:** **2 December 1945**, when competing parties and
  candidates contested the presidential and Constituent Assembly elections; the TSE
  administered and recorded the process (S7, S13).
- **(a) Separation/checking — anchor:** the 1946 Constitution reconstituted Congress,
  the presidency and judiciary with legislative, executive, responsibility and
  emergency-check authority (S3).
- **Effective date and operation:** the elected Constituent Assembly was installed on
  **5 February 1946**, actually exercising national legislative/constituent authority;
  the constitutional allocation was promulgated on **18 September 1946** (S3, S14).

The effective difference is one year. **Alternative endpoint 1945:** a defensible
alternative uses the restored electoral judiciary as dimension (a), already operating
in 1945, and party competition as (b). The principal coding instead waits for the
reconstituted national legislature, avoiding reliance on the same election to establish
both dimensions. The 1947–1948 reversal is evaluated separately below.

### PS-BRA-02 — interval [1961,1961], principal panel year 1961

**Effective pair: (a) 1961 + (d) 1961. Confidence: medium-high. Direction:
de-concentration of executive authority and increased legislative control over cabinet
continuity.**

- **(a) Separation/checking — anchor:** EC 4/1961 divided executive authority between
  President, Prime Minister and Council of Ministers and required executive countersignature
  and congressional participation (S15).
- **Effective date and operation:** **September 1961**. João Goulart took office under
  the arrangement; Tancredo Neves formed a Council of Ministers that issued actual
  Council decrees, including Decree 5 on 21 September (S15).
- **(d) Capacity to control rulers — anchor:** EC 4 made the Council collectively
  responsible to the Chamber and created confidence/no-confidence and censure procedures
  (S15). This is a new statutory confidence mechanism, distinct from the allocation of
  day-to-day executive authority in (a).
- **Effective date and operation:** **1961**. Cabinets were formed, appeared before and
  negotiated with Congress under that responsibility rule; subsequent cabinet resignations
  and replacements document that cabinet continuity operated politically under the new
  order, although no no-confidence vote is needed to establish the new capacity (S15).

Both capacities became effective in 1961. Confidence is medium-high because Brazilian
parliamentarism retained unusually strong presidential prerogatives; that limitation
does not erase the documented transfer or confidence machinery.

### PS-BRA-03 — interval [1963,1963], principal panel year 1963

**Effective pair: (a) 1963 + (d) 1963. Confidence: high. Direction: executive
re-concentration and termination of legislative confidence over cabinet continuity.**

- **(a) Separation/concentration — anchor:** EC 6/1963 revoked EC 4 and restored the
  1946 presidential allocation (S3, S15).
- **Effective date and operation:** **23 January 1963**, when the amendment promulgated
  the restoration and João Goulart again exercised undivided presidential executive
  authority (S15).
- **(d) Capacity to control rulers — anchor:** the same restoration terminated the
  Council's collective responsibility and the Chamber's confidence/censure capacity;
  it also changed presidential succession (S15).
- **Effective date and operation:** **1963**, when the parliamentary cabinet order
  ceased to operate following the 6 January plebiscite and formal restoration (S15).

This is a new reversal, not persistence of PS-BRA-02: both the institutional allocation
and the ruler-control mechanism actually changed back in 1963.

### PS-BRA-04 — interval [1964,1964], principal panel year 1964

**Effective pair: (a) 1964 + (b) 1964. Confidence: high. Direction: concentration of
national authority and exclusion of opposition representatives.**

- **(a) Concentration/checking — anchor:** AI-1 allowed presidential constitutional
  initiatives, deemed-approved bills, exclusive spending initiative, emergency action
  and restrictions on judicial review (S6).
- **Effective date and operation:** **9 April 1964**. The revolutionary command and the
  new presidency immediately used the new legislative and appointment/sanctioning
  authority; Congress continued only with the reserved powers in AI-1 (S6, S16).
- **(b) Opposition exclusion/representation — anchor:** AI-1 Article 10 authorized
  ten-year political-rights suspension and cancellation of federal legislative mandates
  without judicial review (S6).
- **Effective date and operation:** **1964**, with actual federal mandate cancellations
  and political-rights exclusions, including documented exclusions of named opposition
  legislators (S6, S16).

Both changes were immediate and independently observable. The finding rests on actual
opposition exclusion, not seat shares or a democracy rating.

### PS-BRA-05 — interval [1965,1966], principal panel year 1965

**Effective pair: (a) 1965 + (b) 1965. Confidence: high. Direction: further executive
concentration and compulsory two-party restriction.**

- **(a) Concentration/checking — anchor:** AI-2 expanded presidential decree and
  constitutional authority, indirect presidential selection and emergency powers (S6).
- **Effective date and operation:** **27 October 1965**, when the act entered into force
  and the executive began operating under its expanded authority (S6, S16).
- **(b) Opposition exclusion/representation — anchor:** AI-2 extinguished existing
  parties; AC-4 authorized only congressionally organized ARENA and MDB, while Law
  4,740 imposed demanding national registration and competition rules (S6, S9).
- **Effective date and operation:** existing parties were extinguished in **1965** and
  political representation was reorganized into the two authorized organizations.
  ARENA/MDB organization and the 1966 election under those labels corroborate operation
  (S6, S13, S16).

Both exclusion and executive concentration were effective in 1965. **Alternative
endpoint 1966:** use actual ARENA/MDB electoral organization in 1966 as the operative
(b) date, paired with 1965 (a). The principal year uses the documented 1965 dissolution,
which is itself the relevant exclusion. Law 4,740's Party Fund is additional dimension
(c) context, but a complete payment-level 1965–1966 record was not needed and is not
used to manufacture another episode.

### PS-BRA-06 — interval [1968,1969], principal panel year 1968

**Effective pair: (a) 1968 + (b) 1968. Confidence: high. Direction: extreme executive
concentration and renewed exclusion of elected opposition.**

- **(a) Concentration/checking — anchor:** AI-5 authorized presidential decree
  legislation during legislative recess, congressional recess, emergency action,
  political-rights/mandate suspension and exclusion of judicial review; AC-38 actually
  decreed Congress's recess on 13 December (S6).
- **Effective date and operation:** **13 December 1968**, when Congress was closed and
  the executive legislated under AI-5. The recess lasted until October 1969 (S6, S16).
- **(b) Opposition exclusion/representation — anchor:** AI-5's mandate-cancellation and
  political-rights provisions directly removed elected representatives and excluded
  opponents from political access (S6).
- **Effective date and operation:** the first AI-5 federal-mandate list was published on
  **30 December 1968**, with eleven federal deputies excluded; further lists followed in
  1969 (S16).

Both dimensions were effective in 1968; the interval retains 1969 consolidation. AI-6's
1969 STF reduction/purge is further dimension-(a) evidence, not a separate dimension or
new annual structural event.

### PS-BRA-07 — interval [1977,1978], principal panel year 1978

**Effective pair: (a) 1977 + (b) 1978. Confidence: high. Direction: executive
concentration and less direct national representation.**

- **(a) Concentration/checking — anchor:** after AC-102 closed Congress, the President
  used AI-5 to decree ECs 7–8, changing judicial governance, presidential tenure,
  amendment rules and legislative selection (S6, S17).
- **Effective date and operation:** **April 1977**, when Congress was actually recessed
  and the executive promulgated the constitutional package without ordinary legislative
  deliberation (S17).
- **(b) Independence/form of representation — anchor:** EC 8 made one of the two Senate
  seats in two-thirds renewals indirectly selected by an electoral college rather than
  direct voters (S17).
- **Effective date and operation:** **1978**, when the indirectly selected senators were
  actually chosen and took their places in the reconstituted Senate (S17).

The effective difference is one year. Presidential term extension is additional (d)
context but is not needed and is not split into another episode.

### PS-BRA-08 — interval [1978,1980], principal panel year 1980

**Effective pair: (a) 1979 + (b) 1980. Confidence: high. Direction: restoration of
checking authority and multiparty representation.**

- **(a) Separation/checking — anchor:** EC 11/1978 revoked contrary Institutional and
  Complementary Acts, restored parliamentary and judicial guarantees and rewrote
  emergency and decree-review rules (S17).
- **Effective date and operation:** **1 January 1979**, the express effective date, when
  Congress and courts operated without AI-5's extraordinary allocation (S17).
- **(b) Opposition admission/representation — anchor:** Law 6,767/1979 ended imposed
  bipartism, permitted new parties and replaced general registration rules; EC 15/1980
  also restored direct Senate selection (S4, S9).
- **Effective date and operation:** **1980**, when ARENA/MDB were formally extinguished
  and successor/new parties were registered and admitted to organize for competition
  (S9, S17).

The effective difference is one year. **Alternative endpoint 1979:** treat Law 6,767's
immediate legalization as (b), paired with 1979 (a). The principal year waits for the
documented 1980 organizational reconstitution and does not wait for the 1982 election.

### PS-BRA-09 — interval [1985,1987], principal panel year 1987

**Effective pair: (b) 1985 + (a) 1987. Confidence: high. Direction: broader opposition
access and a national legislature newly exercising sovereign constituent authority.**

- **(b) Opposition admission/representation — anchor:** EC 25/1985 Article 6 allowed
  parties whose registration had been denied, cancelled or annulled to reorganize and
  removed the prior national party restrictions (S18).
- **Effective date and operation:** **1985**, when PCdoB obtained legal registration;
  it and other previously excluded organizations then competed under their own labels
  in 1985–1986, including the 1986 constituent/congressional election (S18).
- **(a) Legislature reconstituted with new authority — anchor:** EC 26/1985 convened the
  National Constituent Assembly and gave the national legislature sovereign constituent
  authority (S4, S18).
- **Effective date and operation:** **1 February 1987**, when the Assembly was installed,
  elected its presidency and began actual constituent deliberation (S18).

The effective difference is two years. This pair does not use direct presidential
selection: that rule's representative operation belongs to PS-BRA-10. The 1987 standing
orders are implementation evidence, not a second formal RegimeChange.

### PS-BRA-10 — interval [1985,1989], principal panel year 1989

**Effective pair: (a) 1988 + (b) 1989. Confidence: high. Direction: stronger national
checks and restoration of direct national executive representation.**

- **(a) Separation/checking — anchor:** the 1988 Constitution allocated independent
  legislative, executive and judicial authority, restored congressional/audit/emergency
  checks and expanded concentrated constitutional adjudication and standing (S3, S19).
- **Effective date and operation:** **5 October 1988**, when the new order governed the
  sitting national institutions; ADI 1 was filed in 1988, documenting invocation of the
  expanded constitutional-review channel (S3, S19). The filing is corroboration, not a
  claim that every later judicial capacity matured immediately.
- **(b) Direct national representation — anchor:** EC 25/1985 restored universal direct
  presidential selection; the 1988 Constitution retained direct, two-round selection and
  Law 7,773/1989 supplied the operating statute (S3, S10, S18).
- **Effective date and operation:** **15 November 1989**, when voters directly selected
  national executive candidates for the first time under the restored rule, followed by
  the December runoff (S19).

The effective difference is one year despite the longer formal process. The winner and
later alternation are irrelevant; the act of direct selection supplies the operative
representation change. No earlier endpoint is used because promulgation alone did not
operate direct presidential representation.

### PS-BRA-11 — interval [1994,1996], principal panel year 1996

**Effective pair: (d) 1995 + (c) 1996. Confidence: medium-high. Direction: increased
electoral control over executive continuity together with deeper rule-based integration
of permanent parties into public finance.**

- **(d) Capacity to control rulers — anchor:** ECR 5/1994 reduced presidential tenure
  from five to four years (S5).
- **Effective date and operation:** **1 January 1995**, the express effective date. The
  shorter legal tenure then governed presidential continuity and the next electoral
  cycle (S5). This is a tenure-limit change, not the result of an election.
- **(c) Party–state relationship — anchor:** Law 9,096/1995 replaced the party statute
  and created a new general Party Fund regime for continuing private-law party
  organizations, with budget appropriations, recurring distribution, permitted permanent
  activities, accounting and sanctions (S11, S20).
- **Effective date and operation:** **1996**, identified by the Câmara's Party Fund study
  as the first year of effective application of the 1995 law; its annual distribution
  table records actual resources, and TSE institutional records document recurring
  payments/audit (S20).
- **Durable-integration test:** beneficiaries were continuing party organizations;
  support covered permanent/ordinary activities; the entitlement and distribution were
  rule-based; and actual distributions/audit occurred. It was not candidate reimbursement
  or a one-off campaign grant. Direction is mixed because party autonomy and multiparty
  rule-based support coexisted with durable public-finance dependence.

The effective difference is one year. Confidence is medium-high because the Party Fund
had earlier statutory predecessors; the finding is the new 1995/1996 organizational and
financial regime, supported by actual 1996 application. EC 16/1997's later reelection
change is not used to roll this episode forward without another new dimension.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1947–1949 | PCB registration cancellation, Law 211 mandate extinction and Law 648 vacancies | Strong (b) opposition exclusion, but mandate loss and vacancy filling are the same substantive effect; no new distinct second dimension |
| 1950–1952 | Replacement Electoral Code, impeachment and inquiry statutes | Potential (a) accountability/inquiry at most; no demonstrated new (b), (c) or (d) within the window |
| 1952–1955 | Parliamentary inquiry followed by electoral/candidate reform | Electoral administration and candidacy access do not demonstrate (b); in any event 1955−1952 = 3 exceeds the effective-window limit |
| 1955–1962 | Ballot/media rules and contingent presidential succession | Formal selection changes, but no operative two-dimension transformation; contingent succession text alone is not (d) |
| 1961–1963 relabelling objection | Executive transfer and confidence rules | Accepted because (a) concerns actual allocation of executive authority and (d) independently concerns cabinet continuity through legislative confidence; cabinet operation supplies effective evidence |
| 1965–1967 | AI-2, Party Fund, ARENA/MDB and 1967 Constitution | PS-BRA-05 completes in 1965; the 1967 Constitution is further (a) concentration, not a new second dimension. Existing Party Fund persistence is not a new event |
| 1968–1969 | AI-5, AI-6 court purge and EC 1 | PS-BRA-06 completes in 1968. AI-6/EC 1 consolidate the same (a)/(b) transformation and do not create another threshold year |
| 1970–1972 | Candidate-number/convention rules, party-law replacement and federal mandate compatibility | Candidate/seat arithmetic and party organizational continuity do not establish (b); recurring finance predates 1971 and no distinct operative second dimension is demonstrated |
| 1971–1974 | Party Fund, TCU annual audit and 1974 candidate limits | Finance/audit remain (c) or implementation of (c), not a separate national check on rulers under (a); no different-dimension pair |
| 1974–1976 | 1974 electoral rules and Lei Falcão | Broadcast campaign restriction does not exclude parties/lists from representative mandates and does not establish (a); one formal-access effect at most |
| 1977–1978 | Presidential term extension and indirect senators | Accepted PS-BRA-07 uses (a)+(b); term extension is not reused to create another episode from the same package |
| 1978–1982 | EC 11, multiparty reform and 1982 elections | PS-BRA-08 completes in 1980. The 1982 election corroborates multiparty operation; it is not a new dimension |
| 1982 mixed-district text | EC 22 references mixed majoritarian/proportional selection | The 1982 election used the expressly retained proportional rule; unimplemented general text cannot supply effective (b) |
| 1985–1987 direct-presidency alternative | EC 25 direct presidential rule and 1987 Constituent Assembly | Direct presidential representation did not operate until 1989; PS-BRA-09 instead uses independently documented 1985 party admission and 1987 constituent authority |
| 1987–1989 | Constituent Assembly and 1988 Constitution | PS-BRA-09 and PS-BRA-10 use new effective changes. Persistence of constituent/checking authority is not recycled; PS-BRA-10 requires new 1988 (a) and 1989 direct representation (b) |
| 1990–1993 | General ineligibility, party media and 1993 plebiscite | Integrity/candidacy restrictions and direct constitutional access do not automatically establish (b) or (d); no second effective dimension |
| 1994–1997 rolling alternative | Four-year term, Party Fund and 1997 reelection | PS-BRA-11 uses new effective 1995 (d) and 1996 (c). Reusing Party Fund persistence with 1997 reelection would manufacture a rolling episode; 1997 is (d) only |
| 1998–2001 | Popular initiative/referendum, Defence Ministry and provisional-measure reform | Potential (a) or direct lawmaking access, but no demonstrated distinct new dimension within the applicable window |
| 2004–2006 | EC 45/CNJ and 2006 electoral changes | CNJ installed and operating in 2005 supports (a); coalition/campaign rules and seat arithmetic do not demonstrate (b), and existing Party Fund continuity is not new (c) |
| 2005–2007 party-fidelity alternative | CNJ operation and STF fidelity decisions | Court application of existing party rules is not a new transformation of representative independence; no (b) accepted |
| 2009–2010 | CNJ composition, mini-reform, gender candidacy and LC 135 | Judicial-governance change is (a) at most; candidacy quotas/integrity exclusions do not establish independence of representation under (b) |
| 2011–2014 | Transparency, open mandate/veto voting and electoral reforms | Repeated checking/accountability under (a) at most; no new different dimension established |
| 2015–2017 | Binding budget amendments, EC 91 party switching, EC 97 performance rules and FEFC | EC 91 is temporary tenure access; EC 97 thresholds govern resources/media rather than access to mandates; FEFC is campaign finance, failing permanent-organization (c). No qualifying pair |
| 2017–2019 | Party Fund/FEFC payments and 2019 party/budget statutes | Recurring payments and amount/use changes are persistence or refinement of existing (c)/(a), not a new two-dimension episode |
| Elections and impeachments throughout | 1945, 1989, 2002 and later alternation; 1992/2016 impeachments | Operation of existing rules, not new dimensions; used only as corroboration where stated |

All remaining windows have at most one supported effective dimension, only formal or
unimplemented text, the same dimension relabelled, or effective dates separated by more
than two years.

## 7. Annual-file construction and interpretation

`.step4_work/BRA.csv` contains exactly 75 rows, 1945–2019 inclusive, with the required
six-column schema:

- `regime_change = 1` for RC-BRA-01 through RC-BRA-51, otherwise 0;
- `structural_change = 1` only in the eleven principal years;
- `regime_event_id` carries the sequential annual RC-BRA ID, empty in formal-zero years;
- `structural_episode_id` appears only in the principal threshold year, empty elsewhere.

Thus 1996 is a formal zero but carries PS-BRA-11 because the 1994 amendment became
effective in 1995 and the 1995 party-finance regime first operated in 1996. Conversely,
many formal amendment years remain structural zero because they do not establish two
new effective dimensions. The series records specified formal rules and effective
changes, not democracy scores or claims of institutional completion.

### Unresolved evidence flagged for review

- The Party Fund existed before 1995. PS-BRA-11 relies on the documented replacement
  regime and its actual 1996 application, not on a claim that public party finance began
  then. A reviewer could tighten dimension (c) by requiring a more granular party-level
  1996 payment/appropriation extract; the annual Câmara distribution table and TSE payment
  framework are the present operative evidence.
- A complete party-level payment series for 1965–1966 was not established. No accepted
  principal pair depends on it; PS-BRA-05 rests on party dissolution/restriction and its
  alternative endpoint uses actual ARENA/MDB electoral organization.
- PS-BRA-01's 1945 alternative depends on treating restored electoral administration as
  dimension (a). The principal 1946 coding uses the more conservative reconstituted-legislature
  endpoint.

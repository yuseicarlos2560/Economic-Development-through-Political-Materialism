# Portugal Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel.
`StructuralChange` is the episode-level label for the panel's `power_structure`
variable. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

## 1. Continuity and legal baseline

`PRT` is one continuous Portuguese country throughout 1945–2019. The starting legal
order is the **1933 Constitution of the Estado Novo**, approved by the 19 March 1933
plebiscite and brought into force on 11 April 1933 (S2). It supplied a presidential
executive, a National Assembly, the corporatist chamber, restricted electoral and
party competition, and extensive governmental legislative authority. Its 1945, 1951,
1959 and 1971 revisions are events within the same PRT series, not new countries.

The 25 April 1974 coup was legally consequential, rather than only a change of rulers.
Constitutional Law 1/74 displaced the incumbent organs and vested authority in the
Junta de Salvação Nacional; Laws 2/74 and 3/74 dissolved the old representative organs
and established the provisional constitutional framework and constituent process
(S11). Successive provisional governments implemented that framework; their formation
and replacement are not additional RegimeChange events. Decolonization was also legally
relevant: Constitutional Law 7/74 and subsequent acts, including Law 7/75 on Timor,
recognized and implemented independence for the former colonial peoples (S53). Those
acts change sovereignty and territory, and newly independent states do not become part
of the PRT panel. They do not independently qualify as PRT RegimeChange without a new
Portuguese national political-access or authority rule.

Constitutional Law 5/75 replaced the Junta and Conselho de Estado with the Council of
the Revolution and the MFA Assembly (S14). The elected Constituent Assembly operated
in 1975–1976, and the Constitution approved on 2 April and entering into force on
25 April 1976 established the new national order (S15). The 1982 revision subsequently
abolished the Council of the Revolution and replaced the Constitutional Commission
with the Constitutional Court (S20). These are successive orders within the same
continuous PRT country, not separate panel countries. Formal promulgation years remain
distinct from operative implementation years.

## 2. Results

- `regime_change = 1` in **48 country-years**: 1945, 1949, 1951, 1959, 1961, 1969,
  1971, 1973–1980, 1982–1983, 1985–1993, 1995, 1997–2008, 2010–2013, and 2015–2019.
- `structural_change = 1` in **1974, 1977, 1990, 1998 and 2005**, for:
  - **PS-PRT-01 [1974,1976]**, effective pair **(a) 1974 + (b) 1974**, principal **1974**;
  - **PS-PRT-02 [1976,1977]**, effective pair **(a) 1976 + (c) 1977**, principal **1977**;
  - **PS-PRT-03 [1988,1990]**, effective pair **(c) 1988 + (a) 1990**, principal **1990**;
  - **PS-PRT-04 [1998,1998]**, effective pair **(c) 1998 + (a) 1998**, principal **1998**; and
  - **PS-PRT-05 [2003,2005]**, effective pair **(c) 2005 + (a) 2005**, principal **2005**.
- CCP has **14 in-window events**. All 14 are accepted in their CCP year after checking
  official legal content; 34 additional positive years rest on national statutes or
  parliamentary instruments in CCP non-event years. CCP's 1974–1975 content records
  are sparse, so the constitutional laws themselves control those dispositions.
- Review-sensitive judgments are the early threshold for PS-PRT-01, the decision not
  to split the 1975–1976 settlement or the 1982–1983 civilian/checking reforms into
  further episodes, and the replacement-finance components of PS-PRT-03, PS-PRT-04 and PS-PRT-05.

## 3. Named source register

S1 supplies only candidate chronology and navigation. Every CCP acceptance below also
cites official or authoritative primary legal support. Every non-CCP acceptance cites
the official act. CCP content v3 was read with
`pandas.read_stata(..., convert_categoricals=False)` and contains 75 Portuguese rows
in the window.

- **S1 — Comparative Constitutions Project, Chronology v6 and Content v3:**
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv` and
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; project site
  https://comparativeconstitutionsproject.org/ .
- **S2 — 1933 constitutional baseline, official *Diário do Governo*:**
  https://files.diariodarepublica.pt/gratuitos/1s/1933/04/08100.pdf ; Assembly
  Historical Archive, National Assembly institutional history:
  https://ahpweb.parlamento.pt/Detalhe/?pesq=pa&t=2&id=21&q=AND__topic_type_id_2__21_%3B
- **S3 — Law 2009/1945 and Decree-Law 34938/1945:** official issue:
  https://files.diariodarepublica.pt/gratuitos/1s/1945/09/21300.pdf ; DRE:
  https://diariodarepublica.pt/dr/detalhe/decreto-lei/34938-1945-466594
- **S4 — Decree-Law 37570/1949, general electoral law:**
  https://diariodarepublica.pt/dr/detalhe/decreto-lei/37570-1949-265751
- **S5 — Law 2048/1951, constitutional revision:**
  https://diariodarepublica.pt/dr/detalhe/lei/2048-1951-153753 ; Constitutional Court
  account of the new exclusive National Assembly competences:
  https://www.tribunalconstitucional.pt/tc/textos020101.html
- **S6 — Law 2100/1959:** https://diariodarepublica.pt/dr/detalhe/lei/2100-1959-431975
  ; official PDF: https://files.diariodarepublica.pt/1s/1959/08/19800/10051007.pdf
- **S7 — Decree-Laws 43548/1961 and 43901/1961:**
  https://diariodarepublica.pt/dr/detalhe/decreto-lei/43548-1961-560016 ;
  https://diariodarepublica.pt/dr/analise-juridica/informacoes-gerais/decreto-lei/43901-1961-181375
- **S8 — Decree-Law 49229/1969, candidacies and electoral adjudication:**
  https://diariodarepublica.pt/dr/detalhe/decreto-lei/49229-1969-214177
- **S9 — Law 3/71:** https://diariodarepublica.pt/dr/detalhe/lei/3-1971-621715 ;
  Decree-Law 555/71: https://diariodarepublica.pt/redirect/LinkFicheiroAntigo.aspx?ficheiroId=632278
- **S10 — Decree-Law 471/73, candidacy exclusions and political-rights sanctions:**
  https://diariodarepublica.pt/dr/detalhe/decreto-lei/471-1973-412805
- **S11 — Constitutional Laws 1/74, 2/74 and 3/74:**
  https://diariodarepublica.pt/dr/detalhe/lei/1-1974-523192 ;
  https://diariodarepublica.pt/dr/detalhe/lei/2-1974-623394 ;
  https://diariodarepublica.pt/dr/detalhe/lei/3-1974-623395 ; Decree-Law 203/74
  primary-text reproduction: https://cd25a.uc.pt/media/pdf/Biblioteca%20digital/NReg%20EB0103_net.pdf
- **S12 — Decree-Law 595/74, party organization:**
  https://diariodarepublica.pt/dr/detalhe/decreto-lei/595-1974-471530 ; Decree-Laws
  621-A/74 and 621-C/74, registration and universal electoral rules:
  https://diariodarepublica.pt/dr/detalhe/decreto-lei/621-a-1974-309893 ;
  https://diariodarepublica.pt/dr/detalhe/decreto-lei/621-c-1974-309936
- **S13 — CNE institutional origin and operation:** temporary commission installed
  27 February 1975 and reconstituted before administering the Constituent election:
  https://www.cne.pt/content/origem ; official 1975 election record:
  https://www.cne.pt/content/eleicoes-para-assembleia-constituinte-1975 ; party list:
  https://www.cne.pt/sites/default/files/dl/partidos_ac1975.pdf ; Constitutional Court
  party-registration dates: https://www.tribunalconstitucional.pt/tc/partidos.html
- **S14 — Constitutional Laws 5/75, 6/75 and 8/75:**
  https://diariodarepublica.pt/dr/detalhe/lei/5-1975-317346 ;
  https://diariodarepublica.pt/dr/detalhe/lei/6-1975-366841 ;
  https://diariodarepublica.pt/dr/detalhe/lei/8-1975-336482 ; Law 14/75 on the
  constituent timetable: https://diariodarepublica.pt/dr/detalhe/lei/14-1975-241022
- **S15 — 1976 Constitution, Decree of 10 April:**
  https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?nid=4&tabela=leis ;
  Decree-Law 93-C/76: https://diariodarepublica.pt/dr/detalhe/decreto-lei/93-c-1976-144462 ;
  Decree-Law 319-A/76: https://diariodarepublica.pt/dr/detalhe/decreto-lei/319-a-1976-655916
- **S16 — Law 43/77, parliamentary inquiries:** official PDF:
  https://files.diariodarepublica.pt/1s/1977/06/13900/14811482.pdf
- **S17 — Law 71/78, permanent independent National Elections Commission:**
  https://diariodarepublica.pt/dr/detalhe/lei/71-1978-325307 ; CNE history of the
  1976 expansion and 1978 permanence: https://www.cne.pt/content/origem
- **S18 — Law 14/79, Assembly electoral capacity, candidacy and selection:**
  https://diariodarepublica.pt/dr/detalhe/lei/14-1979-382590 ; official PDF:
  https://files.diariodarepublica.pt/1s/1979/05/11200/09150938.pdf
- **S19 — Law 45/80, second presidential ballot rules:**
  https://diariodarepublica.pt/dr/detalhe/lei/45-1980-236685 ; CNE annotated election
  law identifying the second-ballot addition:
  https://www.cne.pt/sites/default/files/dl/legis_lepr_2015vf.pdf
- **S20 — Constitutional Law 1/82:**
  https://diariodarepublica.pt/dr/detalhe/lei-constitucional/1-1982-375254 ; Law 28/82,
  Constitutional Court organization and jurisdiction:
  https://diariodarepublica.pt/dr/detalhe/lei/28-1982-377508 ; official Court history,
  Commission decisions from 1976 and Court operation from 6 April 1983:
  https://www.tribunalconstitucional.pt/tc/tribunal-historia.html ; Commission opinions
  beginning in November 1976: https://www.tribunalconstitucional.pt/tc/content/files/biblioteca/cc/cc_volume_01.pdf
- **S21 — Laws 14-A/85 and 143/85, Assembly and presidential election rules:**
  https://diariodarepublica.pt/dr/detalhe/lei/14-a-1985-583199 ;
  https://diariodarepublica.pt/dr/detalhe/lei/143-1985-564260 ; Law 21/85, judicial
  careers and Superior Council of the Judiciary:
  https://diariodarepublica.pt/dr/detalhe/lei/21-1985-393601
- **S22 — Law 44/86, states of siege and emergency:**
  https://diariodarepublica.pt/dr/detalhe/lei/44-1986-221696
- **S23 — Law 34/87, accountability and sanctions for political officeholders:**
  https://diariodarepublica.pt/dr/detalhe/lei/34-1987-420430
- **S24 — Law 77/88, Assembly organization and parliamentary-group support:**
  https://diariodarepublica.pt/dr/detalhe/lei/77-1988-144263 ; Decree-Law 55/88:
  https://diariodarepublica.pt/dr/detalhe/decreto-lei/55-1988-286732
- **S25 — Constitutional Law 1/89:**
  https://diariodarepublica.pt/dr/detalhe/lei-constitucional/1-1989-496551 ; full
  primary text: https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?nid=9&tabela=leis ;
  Law 85/89: https://diariodarepublica.pt/dr/detalhe/lei/85-1989-547057
- **S26 — Law 59/90, administrative autonomy of independent national bodies:**
  https://diariodarepublica.pt/dr/detalhe/lei/59-1990-564586 ; Law 58/90, political
  broadcasting access: https://diariodarepublica.pt/dr/detalhe/lei/58-1990-556661 ;
  Law 18/90: https://diariodarepublica.pt/dr/detalhe/lei/18-1990-572651
- **S27 — Law 9/91, Ombudsman selection, independence, investigations and
  recommendations:** https://diariodarepublica.pt/dr/detalhe/lei/9-1991-614291 ;
  official statute: https://www.provedor-jus.pt/quem-somos/legislacao-base/estatuto-do-provedor-de-justica/ ;
  Law 31/91, screened but not needed for acceptance:
  https://diariodarepublica.pt/dr/detalhe/lei/31-1991-662558
- **S28 — Constitutional Law 1/92:**
  https://diariodarepublica.pt/dr/detalhe/lei-constitucional/1-1992-174316 ; primary
  text: https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?nid=10&tabela=leis
- **S29 — Law 72/93, first general annual permanent-party financing regime:**
  https://diariodarepublica.pt/dr/detalhe/lei/72-1993-428825 ; Law 5/93, parliamentary
  inquiries: https://diariodarepublica.pt/dr/detalhe/lei/5-1993-626806 ; official party
  account decisions showing subsequent operation:
  http://www.tribunalconstitucional.pt/tc/partidos0401.html
- **S30 — Law 88/95, Constitutional Court jurisdiction and party accounts:**
  https://diariodarepublica.pt/dr/detalhe/lei/88-1995-546980 ; Laws 10/95 and 35/95:
  https://diariodarepublica.pt/dr/detalhe/decreto/10-223180 ;
  https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/1976-34568075 ;
  Law 11/95: https://www.cne.pt/sites/default/files/dl/legis_lepr2005_anotada.pdf
- **S31 — Constitutional Law 1/97:**
  https://diariodarepublica.pt/dr/detalhe/lei-constitucional/1-1997-653562 ; primary
  text: https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?nid=11&tabela=leis ;
  Law 98/97, Court of Audit organization and powers:
  https://diariodarepublica.pt/dr/detalhe/lei/98-1997-193663 ; Law 126/97:
  https://diariodarepublica.pt/dr/detalhe/lei/126-1997-404748 ; Law 110/97:
  https://diariodarepublica.pt/dr/detalhe/lei/110-1997-649170
- **S32 — Laws 13-A/98, 15-A/98 and 56/98:**
  https://diariodarepublica.pt/dr/detalhe/lei/13-a-1998-226440 ;
  https://diariodarepublica.pt/dr/detalhe/lei/15-a-1998-186934 ;
  https://diariodarepublica.pt/dr/detalhe/lei/56-1998-437232 ; Acórdão 288/98,
  actual mandatory preventive referendum review:
  https://www.tribunalconstitucional.pt/tc/acordaos/19980288.html
- **S33 — Law 13/99, replacement electoral-registration regime:**
  https://diariodarepublica.pt/dr/detalhe/lei/13-1999-150518 ; Organic Law 1/99:
  https://diariodarepublica.pt/dr/detalhe/lei-organica/1-1999-391575
- **S34 — Law 23/2000, party and campaign finance:**
  https://diariodarepublica.pt/dr/detalhe/lei/23-2000-324144 ; Law 10/2000, screened
  opinion-poll regulation: https://diariodarepublica.pt/dr/detalhe/lei/10-2000-303580
- **S35 — Constitutional Law 1/2001:**
  https://diariodarepublica.pt/dr/detalhe/lei-constitucional/1-2001-577358 ; primary
  text: https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?nid=12&tabela=leis ;
  Law 108/2001: https://diariodarepublica.pt/dr/detalhe/lei/108-2001-568551 ; Organic
  Law 2/2001: https://diariodarepublica.pt/dr/detalhe/lei-organica/2-2001-515638
- **S36 — Law 3/2002, residence evidence for overseas electoral registration:**
  https://diariodarepublica.pt/dr/detalhe/lei/3-2002-584982
- **S37 — Organic Law 2/2003, party organization:**
  https://diariodarepublica.pt/dr/detalhe/lei-organica/2-2003-656129 ; Law 19/2003,
  replacement permanent financing and independent accounts framework:
  https://diariodarepublica.pt/dr/detalhe/lei/19-2003-692850 ; Law 17/2003, citizens'
  legislative initiative: https://diariodarepublica.pt/dr/detalhe/lei/17-2003-553428
- **S38 — Constitutional Law 1/2004:**
  https://diariodarepublica.pt/dr/detalhe/lei-constitucional/1-2004-506783 ; primary
  text: https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?nid=79&tabela=leis
- **S39 — Constitutional Law 1/2005, referendum on European treaties:**
  https://diariodarepublica.pt/dr/detalhe/lei-constitucional/1-2005-243729 ; primary
  text: https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?nid=565&tabela=leis ;
  Organic Law 2/2005: https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?nid=751&tabela=leis ;
  Organic Laws 4/2005 and 5/2005:
  https://diariodarepublica.pt/dr/detalhe/lei-organica/4-2005-142522 ;
  https://diariodarepublica.pt/dr/detalhe/lei-organica/5-2005-142521 ; Law 53/2005,
  independent media regulator: https://diariodarepublica.pt/dr/detalhe/lei/53-2005-583192
- **S40 — ECFP operative record:** constitution and start of work on 30 January 2005:
  https://www.tribunalconstitucional.pt/tc/contas00arquivo01.html ; current official
  competences and public-subsidy record: https://www.tribunalconstitucional.pt/tc/contas00.html ;
  Acórdão 146/2007 explaining the 1 January 2005 regime change, ECFP's actual 2005
  work and review of permanent parties' annual accounts:
  https://www.tribunalconstitucional.pt/tc/acordaos/20070146.html
- **S41 — Organic Law 3/2006, gender parity and list rejection:**
  https://diariodarepublica.pt/dr/legislacao-consolidada/lei-organica/2006-34530775 ;
  Law 48/2006, expanded Court of Audit jurisdiction and financial responsibility:
  https://diariodarepublica.pt/dr/detalhe/lei/48-2006-540821
- **S42 — Assembly Standing Orders 1/2007:**
  https://diariodarepublica.pt/dr/detalhe/regimento-assembleia-republica/1-2007-637190 ;
  Law 15/2007, parliamentary inquiries:
  https://diariodarepublica.pt/dr/detalhe/lei/15-2007-520192 ; Law 35/2007:
  https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?nid=934&tabela=leis
- **S43 — Organic Law 2/2008:**
  https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?nid=2884&tabela=leis ;
  Law 47/2008: https://diariodarepublica.pt/dr/detalhe/lei/47-2008-453269
- **S44 — Law 41/2010, political-office accountability:**
  https://diariodarepublica.pt/dr/detalhe/lei/41-2010-344384 ; Organic Law 3/2010,
  electoral and referendum access: https://diariodarepublica.pt/dr/detalhe/lei-organica/3-2010-306947 ;
  Law 55/2010, screened subsidy amounts:
  https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?nid=1296&tabela=leis
- **S45 — Organic Law 1/2011:**
  https://diariodarepublica.pt/dr/detalhe/lei-organica/1-2011-146220-56307478 ;
  Law 4/2011 and Law 61/2011:
  https://diariodarepublica.pt/dr/legislacao-consolidada/lei/1987-34492375 ;
  https://diariodarepublica.pt/dr/detalhe/lei/61-2011-145255
- **S46 — Organic Law 1/2012, emergency powers:**
  https://diariodarepublica.pt/dr/detalhe/lei-organica/1-2012-552035 ; Law 26/2012,
  citizens' initiative: https://diariodarepublica.pt/dr/detalhe/lei/26-2012-179366
- **S47 — Law 4/2013:**
  https://diariodarepublica.pt/dr/detalhe/lei/4-2013-588818 ; Law 17/2013:
  https://diariodarepublica.pt/dr/detalhe/lei/17-2013-258689 ; Law 62/2013:
  https://diariodarepublica.pt/dr/detalhe/lei/62-2013-499514
- **S48 — Organic Law 5/2015, Constitutional Court audit of parliamentary groups:**
  https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?nid=2298&tabela=leis ;
  Law 24/2015: https://diariodarepublica.pt/dr/detalhe/lei/24-2015-66863790 ;
  Law 30/2015: https://diariodarepublica.pt/dr/detalhe/lei/30-2015-67051302 ;
  Organic Law 10/2015: https://diariodarepublica.pt/dr/detalhe/lei-organica/10-2015-70014791 ;
  Law 72-A/2015: https://diariodarepublica.pt/dr/detalhe/lei/72-a-2015-69866640
- **S49 — Organic Law 1/2016, reduced signature thresholds for citizens' legislative
  and referendum initiatives:**
  https://diariodarepublica.pt/dr/detalhe/lei-organica/1-2016-75207495
- **S50 — Organic Law 3/2017, electronic popular-initiative access:**
  https://diariodarepublica.pt/dr/detalhe/lei-organica/3-2017-107703390 ; consolidated
  referendum text: https://www.cne.pt/sites/default/files/dl/legis_lorr_2017_decl_retif.pdf ;
  Law 4/2017, screened finance reductions:
  https://diariodarepublica.pt/dr/detalhe/lei/4-2017-105762365
- **S51 — Organic Law 1/2018, party organization, finance and ECFP powers:**
  https://diariodarepublica.pt/dr/detalhe/lei-organica/1-2018-115138846 ; Organic Law
  3/2018: https://diariodarepublica.pt/dr/detalhe/lei-organica/3-2018-116090196 ;
  Law 47/2018, overseas registration:
  https://diariodarepublica.pt/dr/detalhe/lei/47-2018-116029385
- **S52 — Organic Law 1/2019, increased gender-parity requirement:**
  https://diariodarepublica.pt/dr/detalhe/lei-organica/1-2019-121712770
- **S53 — Continuity and screened acts:** Law 7/75 on Timor:
  https://diariodarepublica.pt/dr/detalhe/lei/7-1975-336547 ; Law 2015/1946:
  https://diariodarepublica.pt/dr/detalhe/lei/2015-1946-158237 ; Decree-Law 44278/1962:
  https://diariodarepublica.pt/dr/detalhe/decreto-lei/44278-1962-398139 ; Law 14/87,
  European Parliament election: https://diariodarepublica.pt/dr/legislacao-consolidada/lei/1987-34527475 ;
  Law 6/83, forms of legal instruments:
  https://www.dgsi.pt/btal1.nsf/7bd803a0591e9ec880256c7800616089/63f6d4a2a1f607fd802579800059404e?OpenDocument
- **S54 — Early permanent party/parliamentary finance and independent checking:**
  Law 32/77, first annual party subvention and 1977 duodécimos rule:
  https://diariodarepublica.pt/dr/detalhe/lei/32-1977-632220 ; Law 5/83:
  https://diariodarepublica.pt/dr/detalhe/lei/5-1983-454305 ; official PGR legal
  history of Laws 32/77, 5/83, 77/88 and 72/93:
  https://www.dgsi.pt/pgrp.nsf/7fc0bd52c6f5cd5a802568c0003fb410/c356eb849984617580257f8d004c8d46?OpenDocument&ExpandSection=-2 ;
  Law 77/88, Article 63 annual support paid in duodécimos:
  https://diariodarepublica.pt/dr/detalhe/lei/77-1988-144263 ; Law 15/90, independent
  AACS: https://diariodarepublica.pt/dr/detalhe/lei/15-1990-575349 ; official AACS
  deliberation in 1990: https://www.erc.pt/pt/deliberacoes/deliberacoes-aacs/deliberacao-2157-1990/ ;
  Constitutional Commission opinions from November 1976:
  https://www.tribunalconstitucional.pt/tc/content/files/biblioteca/cc/cc_volume_01.pdf

## 4. National-scope application

Acceptance requires a new general rule directly governing national voting or
candidacy, national party legal status/competition or public finance, selection,
composition or tenure of national officers, national emergency/decree authority, or
national institutional checks. General electoral selection rules qualify; polling
dates, constituency maintenance and technical administration do not. Political-office
accountability qualifies when it creates a special responsibility or loss-of-office
regime, not merely an ordinary criminal rule. Independent electoral, constitutional-
review, audit, ombudsman, media and parliamentary checking bodies qualify when the act
changes their authority or organization. Annual appropriations and amount changes are
not independent events. Regional and local electoral statutes are excluded unless a
separate national component exists. Elections, government formation and alternation
corroborate operation only.

For structural coding, access expansion alone is not dimension (b); seat totals and
resulting party shares are not representation; ordinary electoral competition is not
dimension (d); and repeated checking reforms remain dimension (a). Permanent-party
finance requires continuing party beneficiaries, ordinary activity, durable rule-based
support, and an operative payment/accounting cycle. Campaign reimbursement alone does
not satisfy dimension (c). A new episode requires two different new effective dimensions,
never persistence of an earlier transformation.

## 5. Accepted formal-event ledger

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-PRT-01 | 1945 | amendment | Law 2009: governmental legislative competence and permanent National Assembly committee machinery; Decree-Law 34938: national eligibility and electoral exercise | S1, S2, S3 |
| RC-PRT-02 | 1949 | non-event | Decree-Law 37570: replacement general national electoral law, also applied to presidential selection | S1, S4 |
| RC-PRT-03 | 1951 | amendment | Law 2048: exclusive National Assembly legislative competences, including general bases of court organization | S1, S5 |
| RC-PRT-04 | 1959 | amendment | Law 2100: indirect presidential electoral college and National Assembly authority over judicial tenure/independence | S1, S6 |
| RC-PRT-05 | 1961 | non-event | Decree-Law 43548 implements the new presidential electoral college; Decree-Law 43901 changes National Assembly electoral rules | S1, S7 |
| RC-PRT-06 | 1969 | non-event | Decree-Law 49229: national list/candidacy requirements, candidate rights, electoral committees and judicial review | S1, S8 |
| RC-PRT-07 | 1971 | amendment | Law 3/71 revises national institutional and legislative authority; Decree-Law 555/71 changes the national electorate definition | S1, S9 |
| RC-PRT-08 | 1973 | non-event | Decree-Law 471/73: national candidacy exclusions and suspension of political rights for boycott advocacy | S1, S10 |
| RC-PRT-09 | 1974 | suspension | Constitutional Laws 1–3/74 displace the 1933 organs and allocate provisional authority; Decree-Law 595/74 legalizes party organization; Decree-Laws 621-A/C establish universal national electoral rules | S1, S11–S13 |
| RC-PRT-10 | 1975 | samendment | Constitutional Law 5/75 creates Council of Revolution/MFA Assembly; Laws 6/75 and 8/75 allocate provisional and special judicial authority; electoral/constituent implementation continues in the same annual event | S1, S12–S14 |
| RC-PRT-11 | 1976 | new | 1976 Constitution replaces national selection, executive, legislative, emergency and review rules; Decree-Laws 93-C and 319-A implement Assembly and presidential selection | S1, S12, S15 |
| RC-PRT-12 | 1977 | non-event | Law 43/77 creates general parliamentary-inquiry powers; Law 32/77 creates annual state financing of continuing parliamentary parties, paid in duodécimos | S1, S16, S54 |
| RC-PRT-13 | 1978 | non-event | Law 71/78 creates a permanent independent national electoral administration | S1, S17 |
| RC-PRT-14 | 1979 | non-event | Law 14/79: Assembly electoral capacity, candidacy, selection and electoral authority | S1, S18 |
| RC-PRT-15 | 1980 | non-event | Law 45/80 supplies general rules for the second presidential ballot | S1, S19 |
| RC-PRT-16 | 1982 | amendment | Constitutional Law 1/82 recasts President/Assembly/Government authority and abolishes Council of Revolution; Law 28/82 establishes Constitutional Court composition, appointment and jurisdiction | S1, S20 |
| RC-PRT-17 | 1983 | non-event | Law 5/83 replaces Assembly organization and the annual permanent-party/parliamentary support framework | S1, S54 |
| RC-PRT-18 | 1985 | non-event | Laws 14-A and 143/85 change Assembly/presidential selection and campaign rules; Law 21/85 governs judicial appointment, tenure and discipline | S1, S21 |
| RC-PRT-19 | 1986 | non-event | Law 44/86: declaration and parliamentary control of national siege/emergency powers | S1, S22 |
| RC-PRT-20 | 1987 | non-event | Law 34/87: special responsibility, sanctions and loss-of-office effects for political officeholders | S1, S23 |
| RC-PRT-21 | 1988 | non-event | Law 77/88: Assembly organization and continuing annual party/parliamentary-group support paid in duodécimos; Decree-Law 55/88 changes national electoral rules | S1, S24, S54 |
| RC-PRT-22 | 1989 | amendment | Constitutional Law 1/89 changes emergency powers, candidacy, referendums, presidency and independent checks; Law 85/89 changes Constitutional Court authority | S1, S25 |
| RC-PRT-23 | 1990 | non-event | Law 59/90 grants administrative autonomy to independent bodies attached to Parliament; Law 15/90 establishes the independent AACS; Law 58/90 governs party political broadcasting access; Law 18/90 changes Assembly election rules | S1, S26, S54 |
| RC-PRT-24 | 1991 | non-event | Law 9/91 establishes the Ombudsman's selection, tenure, investigative and recommendation authority | S1, S27 |
| RC-PRT-25 | 1992 | amendment | Constitutional Law 1/92 adds EU electoral rights and Assembly scrutiny/information powers over European authority | S1, S28 |
| RC-PRT-26 | 1993 | non-event | Law 72/93 creates general annual subsidies and accounts for continuing parties; Law 5/93 replaces parliamentary-inquiry powers; Law 59/93 revises parliamentary-group support | S1, S29, S54 |
| RC-PRT-27 | 1995 | non-event | Law 88/95 expands Constitutional Court jurisdiction including party accounts; Laws 10/95, 11/95 and 35/95 change national electoral/party-finance rules | S1, S30 |
| RC-PRT-28 | 1997 | amendment | Constitutional Law 1/97 changes political rights, referendums, deputies and national institutional authority; Law 98/97 reorganizes the Court of Audit; Law 126/97 revises inquiries; Law 110/97 revises party and electoral organization | S1, S31 |
| RC-PRT-29 | 1998 | non-event | Law 13-A/98 changes constitutional review; Law 15-A/98 establishes national referendum rules; Law 56/98 replaces permanent party/campaign financing | S1, S32 |
| RC-PRT-30 | 1999 | non-event | Law 13/99 replaces voter-registration rules including overseas access; Organic Law 1/99 changes Assembly electoral rules | S1, S33 |
| RC-PRT-31 | 2000 | non-event | Law 23/2000 changes permanent party/campaign finance and anonymous donations | S1, S34 |
| RC-PRT-32 | 2001 | amendment | Constitutional Law 1/2001 changes emergency, referendum, judicial and military-candidacy rules; Law 108/2001 revises political accountability; Organic Law 2/2001 expands early voting | S1, S35 |
| RC-PRT-33 | 2002 | non-event | Law 3/2002 recognizes residence titles for overseas national electoral registration | S1, S36 |
| RC-PRT-34 | 2003 | non-event | Organic Law 2/2003 replaces party organization; Law 19/2003 replaces permanent finance and creates independent account review; Law 17/2003 establishes citizens' legislative initiative | S1, S37 |
| RC-PRT-35 | 2004 | amendment | Constitutional Law 1/2004 changes referendums, executive-office limits, presidential and Assembly powers and constitutional adjudication | S1, S38 |
| RC-PRT-36 | 2005 | amendment | Constitutional Law 1/2005 enables referendums on European treaties; Organic Law 2/2005 establishes independent ECFP; Organic Laws 4–5/2005 revise electoral/referendum rules; Law 53/2005 creates independent ERC | S1, S39, S40 |
| RC-PRT-37 | 2006 | non-event | Organic Law 3/2006 imposes gender-parity rules and list rejection; Law 48/2006 expands Court of Audit jurisdiction and financial responsibility | S1, S41 |
| RC-PRT-38 | 2007 | non-event | Standing Orders 1/2007 recast legislative and checking procedure; Law 15/2007 revises inquiries; Law 35/2007 revises Court of Audit powers | S1, S42 |
| RC-PRT-39 | 2008 | non-event | Organic Law 2/2008 revises national party membership, organization and competition; Law 47/2008 changes voter registration | S1, S43 |
| RC-PRT-40 | 2010 | non-event | Law 41/2010 revises political-office accountability; Organic Law 3/2010 changes national electoral/referendum access and popular-initiative rules | S1, S44 |
| RC-PRT-41 | 2011 | non-event | Organic Law 1/2011 revises presidential electoral and emergency rules; Law 4/2011 revises accountability; Law 61/2011 revises Court of Audit authority | S1, S45 |
| RC-PRT-42 | 2012 | non-event | Organic Law 1/2012 revises emergency powers and enforcement; Law 26/2012 revises citizens' legislative-initiative access | S1, S46 |
| RC-PRT-43 | 2013 | non-event | Law 4/2013 revises political-office accountability; Law 17/2013 revises Ombudsman powers; Law 62/2013 reorganizes national judicial governance | S1, S47 |
| RC-PRT-44 | 2015 | non-event | Organic Law 5/2015 transfers parliamentary-group account review to Constitutional Court; Laws 24/2015, 30/2015, 72-A/2015 and Organic Law 10/2015 change independent-body autonomy, accountability, electoral competition and judicial electoral organization | S1, S48 |
| RC-PRT-45 | 2016 | non-event | Organic Law 1/2016 lowers signature thresholds for citizens' legislative and referendum initiatives | S1, S49 |
| RC-PRT-46 | 2017 | non-event | Organic Law 3/2017 enables electronic popular referendum initiation and revises national referendum procedure | S1, S50 |
| RC-PRT-47 | 2018 | non-event | Organic Law 1/2018 recasts party organization/finance and strengthens ECFP adjudication; Organic Law 3/2018 revises national electoral rules; Law 47/2018 establishes overseas registration | S1, S51 |
| RC-PRT-48 | 2019 | non-event | Organic Law 1/2019 raises the gender-parity requirement for national candidate lists and preserves list-rejection enforcement | S1, S52 |

All other years have `regime_change = 0`. Multiple acts collapse into the annual ID.

## 6. Complete CCP-event disposition

| CCP year / event ID | CCP type | Disposition |
|---|---|---|
| 1945 / 819 | amendment | **Accepted RC-PRT-01.** Law 2009 directly changes national authority; Decree-Law 34938 collapses here. |
| 1951 / 820 | amendment | **Accepted RC-PRT-03.** Exclusive National Assembly legislative competences (S5). |
| 1959 / 821 | amendment | **Accepted RC-PRT-04.** Presidential selection and Assembly judicial authority (S6). |
| 1971 / 2792 | amendment | **Accepted RC-PRT-07.** National institutional/legislative changes (S9). |
| 1974 / 2793 | suspension | **Accepted RC-PRT-09.** Constitutional Laws 1–3/74 and separate party/electoral statutes (S11–S13). |
| 1975 / 2794 | samendment | **Accepted RC-PRT-10.** Council of Revolution/provisional and special authority under Laws 5/75, 6/75 and 8/75 (S14). CCP content is sparse and is not used as proof. |
| 1976 / 822 | new | **Accepted RC-PRT-11.** Replacement Constitution (S15). |
| 1982 / 1185 | amendment | **Accepted RC-PRT-16.** Civilian/interbranch reform and Constitutional Court (S20). |
| 1989 / 1186 | amendment | **Accepted RC-PRT-22.** Emergency, candidacy, referendum and checking changes, not merely economic privatization (S25). |
| 1992 / 1187 | amendment | **Accepted RC-PRT-25.** EU electoral access and parliamentary scrutiny (S28). |
| 1997 / 1188 | amendment | **Accepted RC-PRT-28.** Political rights, referendum, deputy and institutional changes (S31). |
| 2001 / 823 | amendment | **Accepted RC-PRT-32.** Emergency, referendum, judicial and candidacy changes (S35). |
| 2004 / 1875 | amendment | **Accepted RC-PRT-35.** Executive, referendum, Assembly and adjudication changes (S38). |
| 2005 / 1884 | amendment | **Accepted RC-PRT-36.** Article 295 permits referendum on an EU treaty (S39). |

Thus every CCP event year is accepted or explicitly addressed. CCP non-events were not
used to infer zero years; the separate national acts are identified in the ledger.

## 7. Additional candidates and rejected formal acts

| Candidate/year | Determination |
|---|---|
| Law 2015/1946 and routine electoral registration maintenance | Technical registration administration without a demonstrated new substantive national selection rule; not accepted (S53). |
| 1953, 1958, 1963 and 1965 ordinary elections | Operation of the 1949 framework, not new formal acts; no separate qualifying replacement was established. Decree-Law 42264/1959 collapses into the accepted 1959 year, not into 1958. |
| Decree-Law 44278/1962 and routine court administration | Judicial career/organization provisions screened, but no new general national political check was demonstrated beyond the separately accepted constitutional/1985 governance rules (S53). |
| Salazar's 1968 replacement by Marcelo Caetano and ordinary presidential successions | Individual succession under existing rules, not a new succession rule. |
| Constitutional Law 7/74, Law 7/75 and other decolonization acts | Sovereignty/territorial changes and new states outside PRT; excluded independently from RegimeChange, while retained in continuity reasoning (S53). |
| 1976 Azores/Madeira electoral statutes, autonomy statutes and local election laws | Subnational selection/devolution alone; no separate national rule used (S15, S53). |
| Law 6/83 and Decree-Law 113/88 on legal-instrument forms | Technical publication/form requirements, not national political access or authority (S53). |
| 1983 dissolution/election and first Constitutional Court operation | Existing-rule succession and operative evidence for structural review, not a new formal rule (S20). |
| Law 14/87 and subsequent European Parliament electoral statutes | Supranational office and technical implementation; not treated as selection to the Portuguese national executive or legislature. National voting/party provisions in other acts are evaluated independently (S53). |
| 1990–2019 routine constituency, polling-date, signature-form and election-administration amendments | Technical administration unless a substantive access/selection or institutional-authority change is identified in the ledger. |
| Law 31/1991 and Law 10/2000 on opinion polls | Media/campaign regulation without a sufficiently direct national selection/access change; not needed for those annual positive decisions, and Law 10/2000 is not an independent basis (S27, S34). |
| Annual subsidy appropriations and Laws 64-A/2008, 55/2010, 1/2013, 62/2014 and 4/2017 insofar as they only reduce amounts | Amount revisions or appropriations under existing financing mechanisms, not new general mechanisms; they do not support separate annual or structural events (S43, S44, S50). |
| Law 72-A/2015 | Included within RC-PRT-43 rather than as a second annual event; its general electoral competition rules qualify, but it does not establish a new structural dimension (S48). |
| 1993–2019 referendums, elections and government alternations | Operation and corroboration only, not new formal events. The 2005 EU-treaty referendum enabling rule is a formal event; a later referendum itself would not be one. |
| Rejected constitutional proposals and non-promulgated party/electoral proposals | Failed proposals are excluded regardless of potential national content. |

## 8. Accepted StructuralChange episodes

### PS-PRT-01 — process interval [1974,1976], principal panel year 1974

**Confidence: high for the effective pair; medium-high for retaining 1974 rather than
1975 as the principal year. Direction: positive toward separation and independent
opposition representation, with continuing military provisional concentration.**

#### Dimension (a): legislature displaced and provisional national authority operating — effective April–May 1974

- **Legal anchors:** Constitutional Laws 1/74, 2/74 and 3/74 and Decree-Law 203/74
  dissolved the old representative organs, vested supreme authority in the Junta and
  organized provisional government and constituent authority (S11).
- **Operative evidence:** the old National Assembly and corporatist chamber ceased
  operating; the Junta and provisional governments actually issued the constitutional
  laws, party law and universal electoral legislation implementing the new allocation
  of authority (S11, S12).
- **Effective date:** **25 April–15 May 1974**. This is an immediate displacement and
  reallocation of authority, not merely an unlawful leader replacement.

#### Dimension (b): opposition parties legalized and operating — effective November–December 1974

- **Legal anchor:** Decree-Law 595/74 allowed party formation without prior executive
  authorization, supplied registration/legal personality and protected national party
  competition (S12).
- **Operative evidence:** parties actually organized and registered under the new rule;
  the Constitutional Court's official list records PCP registration on 26 December
  1974 and other parties in early 1975 (S13). Their participation in the April 1975
  Constituent election, documented by CNE, corroborates actual admission to competition
  (S13). The 1975 election result itself supplies no dimension.
- **Effective date:** **November–December 1974**, when the rule was in force and party
  organization/registration was operating. Direction is positive independent opposition
  representation.

The pair satisfies `1974 - 1974 = 0`; the second dimension became effective in 1974,
which is therefore the principal panel year. The temporary National Elections Commission
installed in February 1975 and the universal direct Constituent Assembly election are
corroborating operation (S13). **Alternative endpoint 1975:** a reviewer who requires
actual multiparty national electoral competition rather than party organization and
registration could date dimension (b) to the April 1975 election. That yields
`1975 - 1974 = 1` and principal year 1975 without changing the underlying episode.

The 1975 Council of the Revolution is additional dimension-(a) institutional change;
the universal franchise expands access but does not independently create another (b).
The 1976 elected Assembly, presidency, Constitutional Commission and Constitution
consolidate this process. **Alternative settlement endpoint 1976:** a broader reading
could retain [1974,1976] and treat the constitutional settlement as consummation. It is
not a separate rolling episode because no new independent two-dimension pair is needed
or established beyond PS-PRT-01.

### PS-PRT-02 — process interval [1976,1977], principal panel year 1977

**Confidence: high. Direction: mixed-positive — new constitutional adjudication began
operating while permanent parliamentary parties received first annual public support.**

#### Dimension (a): constitutional review operating — effective November 1976

- **Legal anchor:** the 1976 Constitution created the Constitutional Commission and
  assigned it concrete constitutional-review authority (S15).
- **Operative evidence:** the official collected opinions begin on **2 November 1976**,
  demonstrating that the Commission exercised its new jurisdiction rather than merely
  existing on paper (S20, S54).
- **Effective date:** **November 1976**, a new operative national check. The Commission's
  later replacement by the Constitutional Court in 1983 is assessed separately.

#### Dimension (c): first durable annual financing of parliamentary parties — effective 1977

- **Legal anchor:** Law 32/77, Article 16, granted an annual subvention to each party
  represented in the Assembly, for its own and especially parliamentary purposes (S54).
- **Durable-integration finding:** beneficiaries were continuing parliamentary parties;
  support was annual and rule-based, not candidate reimbursement or a one-off grant.
- **Operative evidence:** the statute required payment in duodécimos from a special
  Assembly appropriation, and its transitional rule required the 1977 request to trigger
  payment of accrued duodécimos (S54). The mechanism therefore entered an operative
  payment cycle in **1977**. Direction is mixed: support for plural party organization
  and durable integration of parliamentary parties into state finance.

The pair satisfies `1977 - 1976 = 1`; principal year **1977**, when the second dimension
became effective. The 1978 permanent CNE strengthens dimension (a) and does not move the
threshold. No election result supplies either dimension.

### PS-PRT-03 — process interval [1988,1990], principal panel year 1990

**Confidence: medium-high; review-sensitive replacement-finance judgment. Direction:
mixed — parliamentary parties and groups became more extensively integrated into annual
public support while independent media checking became operative.**

#### Dimension (c): replacement annual party and parliamentary-group financing — effective 1988

- **Legal anchor:** Law 77/88 replaced the Assembly organic framework and, in Article 63,
  provided annual party and parliamentary-group support, including continuing support
  for parliamentary work (S24, S54).
- **Durable-integration finding:** support concerned continuing parties and parliamentary
  groups in their recurring institutional roles, not only campaigns. It was broader than
  the original 1977 party mechanism and thus a substantive replacement, rather than an
  appropriation or amount revision.
- **Operative evidence:** Article 63(6) required payment in duodécimos from special
  Assembly appropriations, establishing an operative budget cycle in **1988** (S54).
  Direction is mixed: stronger parliamentary-party organization and deeper rule-based
  integration into state finance. The 1983 adjustment was screened as an amount/formula
  change and was not used to create a separate episode.

#### Dimension (a): independent media and autonomous institutional checking — effective 1990

- **Legal anchors:** Law 15/90 established AACS as an independent body attached to the
  Assembly, with authority to protect information freedom and media independence; Law
  59/90 granted administrative autonomy to independent national bodies (S26, S54).
- **Operative evidence:** AACS was constituted and issued deliberations in **1990**;
  the official archive of its decisions records actual operation (S54). This was a new
  operative independent institution, not the continued operation of the Constitutional
  Commission or CNE.
- **Effective date:** **1990**, the second dimension. The effective pair satisfies
  `1990 - 1988 = 2`; principal year **1990**.

**Alternative:** if Law 77/88 is treated as a mere continuation of the 1977 financing
relationship rather than a new replacement mechanism, dimension (c) fails and PS-PRT-03
must be rejected. The accepted reading rests on the new parliamentary-group beneficiary,
recurring institutional role and annual duodécimos mechanism, not on the amount paid.
The 1991 Ombudsman statute and 1993 separate general party-finance law are not used to
manufacture an adjacent episode.

### PS-PRT-04 — process and effective interval [1998,1998], principal panel year 1998

**Confidence: medium-high; review-sensitive replacement-finance judgment. Direction:
mixed — replacement permanent-party integration into public finance and a new operative
form of constitutional checking.**

#### Dimension (c): replacement annual party financing — effective 1998

- **Legal anchor:** Law 56/98 replaced Law 72/93's general regime for continuing party
  organizations, retaining annual public subventions while revising private finance,
  accounting and control (S32).
- **Durable-integration finding:** beneficiaries were continuing parties and their
  ordinary activity, support was annual and rule-based, and the statute required payment
  in duodécimos from special appropriations (S32). This was a replacement mechanism,
  not campaign reimbursement or a one-off grant.
- **Operative evidence:** the replacement entered the annual payment and party-accounting
  cycle in **1998**, as shown by the statutory duodécimos mechanism and the official
  party-account decisions (S29, S32). Direction is mixed: durable multiparty integration
  into public finance alongside stronger accounting control.

#### Dimension (a): mandatory preventive referendum review operating — effective April 1998

- **Legal anchors:** Law 15-A/98 required the President to submit referendum proposals
  to the Constitutional Court for preventive constitutional and legal review (S32).
- **Operative evidence:** in **Acórdão 288/98**, the Court actually exercised that new
  jurisdiction and found the proposal constitutionally and legally verified (S32). This
  was a new operative checking capacity, not simply continued abstract review under the
  1982 framework.
- **Effective date:** **April 1998**, when the new jurisdiction was exercised. The two
  dimensions were effective in the same year, so `1998 - 1998 = 0`; principal year **1998**.

**Alternative:** if Law 56/98 is treated as mere persistence of the 1993 subsidy relation,
PS-PRT-04 must be rejected. The accepted reading rests on the statutory replacement and
the independently demonstrated new referendum-review operation, not on payment amounts
or the fact that a referendum occurred. The referendum itself supplies no dimension.

### PS-PRT-05 — process interval [2003,2005], principal panel year 2005

**Confidence: medium-high; review-sensitive replacement-finance judgment. Direction:
mixed — stronger independent political-finance checking together with durable
multiparty organizational integration into public finance.**

#### Dimension (c): replacement durable financing of permanent parties — effective 1 January 2005

- **Legal anchor:** Law 19/2003 replaced Law 56/98's regime, retaining annual public
  subventions for continuing parties while revising ordinary accounting, private finance,
  campaign support and control (S37). Its Article 34 gave the replacement general effect
  from 1 January 2005 (S40).
- **Durable-integration finding:** beneficiaries are continuing party organizations;
  support includes annual activity, not only candidate reimbursement; it is rule-based
  and recurrent. The new mechanism therefore concerns permanent party organization and
  operation, not a one-off grant.
- **Operative evidence:** the new annual financing/accounting cycle began in 2005;
  parties submitted annual accounts and received the statutory public-support framework,
  while ECFP and the Constitutional Court processed those accounts (S40). Acórdão
  146/2007 expressly distinguishes the pre-2005 Law 56/98 substantive regime from the
  replacement and documents actual annual-party processing (S40). Direction is mixed,
  not simple party–state separation.

#### Dimension (a): independent political-finance review operating — effective 30 January 2005

- **Legal anchors:** Law 19/2003 created the ECFP as an independent body attached to
  the Constitutional Court, moved campaign-account review from CNE, and gave technical
  inspection/audit authority; Organic Law 2/2005 supplied organization and procedure
  (S37, S39).
- **Operative evidence:** the official institutional record states that ECFP was
  effectively constituted and began work on **30 January 2005** (S40). During 2005 it
  issued regulations, instructed party/campaign files and supported the Constitutional
  Court's annual-party decisions; Acórdão 146/2007 records that actual work (S40).
- **Effective date:** **30 January 2005**, a new operative checking institution and
  transfer of review authority, rather than only a statute on paper.

The effective pair satisfies `2005 - 2005 = 0`, and principal year **2005** follows the
second operative dimension. **Alternative:** if review treats Law 19/2003 as mere
persistence of the pre-existing annual subsidy relationship, dimension (c) fails and
PS-PRT-05 must be rejected, leaving only ECFP's dimension (a). The accepted reading
follows the protocol's express permission for termination or **replacement** of durable
permanent-party financing, and the statute's changed financing/control machinery and
new 2005 cycle. Later subsidy amendments are not reused to manufacture rolling episodes.

## 9. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1973 | Estado Novo revisions and electoral exclusions | Successive centralizing/checking changes remain at most (a), while restricted candidate/party competition is continuity of the authoritarian structure. No newly demonstrated two-dimension effective transformation. |
| 1975–1976 as separate from PS-PRT-01 | Council of Revolution, universal Constituent election, 1976 Constitution and Constitutional Commission | Council/checking remains (a); universal franchise is access; Constitution consolidates PS-PRT-01. Alternative 1975/1976 endpoints are retained above instead of new episodes. PS-PRT-02 rests on the independently demonstrated 1976 review mechanism and new 1977 finance, not on constitutional promulgation alone. |
| 1978–1979 | Permanent CNE and post-1977 financing | CNE strengthens the already used dimension (a); 1977 financing persists. No new different-dimension pair. |
| 1982–1983 | Abolition of Council of Revolution, civilian presidency/government and operative Constitutional Court on 6 April 1983 | Strong dimension (a), but no second different dimension. Term/selection changes are not a new capacity to control rulers under (d). The 1983 subsidy formula/amount adjustment is not treated as a new party–state transformation (S20, S54). |
| 1985–1988 | Emergency, political accountability and judicial governance | Repeated (a); no different effective dimension established before the 1988 replacement financing used in PS-PRT-03. |
| 1989–1990 as separate from PS-PRT-03 | Constitutional emergency/referendum changes, AACS and autonomous bodies | PS-PRT-03 uses the independently supported 1988 replacement finance and 1990 independent checking. Additional electoral/candidacy changes do not create another (b) or an adjacent episode. |
| 1991–1994 | 1991 Ombudsman statute and separate general annual party financing under Law 72/93 | Law 72/93 supplies a separate (c) mechanism in its operative 1994 cycle, but the Ombudsman already existed before 1991. The 1993 inquiry law repeats existing checking rather than supplying a new second dimension (S27, S29, S54). |
| 1995–1997 and 1999 | Court/account amendments and electoral-registration changes | Existing review/administration is persistence; referendum access and overseas registration are not (b) or (d). The distinct 1998 replacement finance and newly exercised referendum-review jurisdiction are instead accepted as PS-PRT-04. |
| 2000–2003 | Donation/finance amendments and Law 19/2003 | Campaign finance and incremental regulation are not automatically (c); the 2003 replacement had not yet entered its operative 2005 cycle. No independent (b) from party registration continuity. |
| 2005–2008 | ERC, parity, Standing Orders, party-law and voter-registration reforms | PS-PRT-05 is not rolled forward. New checking remains (a); parity/candidate composition and registration govern access, not automatically (b); financing continuity supplies no new episode. |
| 2010–2013 | Accountability, emergency, Court of Audit, referendum and citizen initiatives | Repeated (a) plus access to lawmaking, which is not independent representation or control of rulers. Subsidy reductions are not a new integration mechanism. |
| 2015–2019 | Constitutional Court account expansion, ECFP strengthening, electoral administration and parity | (a) is strengthened; durable party integration persists. Candidate parity is not evidence by itself of representatives' independence from party leadership, and registration/seat arithmetic is not (b). No different-dimension pair. |

No episode uses an economic result, regime rating, election winner, seat share, or
continued existence of an institution as a substitute for operative evidence.

## 10. Annual-file construction and interpretation

The PRT rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows for 1945–2019 with columns:

```text
iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id
```

- `regime_event_id` runs sequentially from `RC-PRT-01` through `RC-PRT-48` in the 48
  positive years and is empty in formal zero rows.
- `structural_episode_id` is `PS-PRT-01` only in **1974**, `PS-PRT-02` only in **1977**,
  `PS-PRT-03` only in **1990**, `PS-PRT-04` only in **1998**, and `PS-PRT-05` only in
  **2005**, empty everywhere else.
- Formal IDs record qualifying national rules, including multiple acts collapsed into
  one year. Structural IDs appear only when the second different effective dimension
  became operative, not throughout the process intervals or in later persistence years.
- Both series are calibration results pending user review; neither is a democracy score.

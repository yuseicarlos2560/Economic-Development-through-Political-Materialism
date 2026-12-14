# Mexico Step 4 example — RegimeChange and StructuralChange, 1945–2019

**Status:** full-period calibration example; user review requested. This is not merged
into `panel_spine.csv`. `StructuralChange` is the episode-level label for the panel's
`power_structure` variable. No economic outcome, V-Dem, or Polity evidence was used.

## Result

- `RegimeChange = 1` in **36 country-years**.
- `StructuralChange = 1` in **1997 only**, for episode **PS-MEX-01 [1994,1997]**.
- The 1917 Constitution remained in force throughout. CCP records 60 amendment years;
  24 are excluded under the revised national political-access/authority rule.
- The 2000 presidential alternation is corroboration that earlier electoral changes
  were operative. It is not a separate RegimeChange or StructuralChange event.

The annual example is `data_clean/regime_structural.csv`.

## Sources

All formal rows use **S1+S2**. S1 supplies the candidate year; S2 supplies the legal
article and decree record. The case-specific sources below establish content and,
for StructuralChange, operative implementation.

- **S1 — CCP Chronology v6:** `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`,
  Mexico rows, 1945–2019. Project source: Elkins, Ginsburg & Melton.
- **S2 — Cámara de Diputados, constitutional reforms by article:**
  https://www.diputados.gob.mx/LeyesBiblio/ref/cpeum_art.htm
- **S3 — INE, federal electoral-reform chronology:**
  https://www.ine.mx/wp-content/uploads/2019/04/20AlternanciaElectoralNoresteMexico.pdf
- **S4 — INE, Reform 2009 historical review, including 1977 and 1996:**
  https://portalanterior.ine.mx/archivos3/portal/historico/contenido/Reform_2009_English/
- **S5 — CRS, Mexico's Political History: From Revolution to Alternation:**
  https://www.everycrsreport.com/reports/RS22368.html
- **S6 — LSE, study of the 1994 judicial redesign and expanded constitutional review:**
  https://researchonline.lse.ac.uk/id/eprint/131985/
- **S7 — Cambridge, Supreme Court decisions after the 1994 judicial reform:**
  https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D8214315DA189EFA5FED7ECFF3E8461A/S0022216X03006989a.pdf/div-class-title-supreme-court-decisions-on-electoral-rules-after-mexico-s-1994-judicial-reform-an-empowered-court-div.pdf
- **S8 — US State Department, 1999 human-rights report: IFE operating with full
  autonomy and implementing the 1996 reforms:**
  https://www.refworld.org/reference/annualreport/usdos/2000/en/25645
- **S9 — OAS constitutional text and reform record, including party financing:**
  https://www.oas.org/ext/Portals/33/Files/Member-States/Mex_intro_txtfun_eng.pdf
- **S10 — Electoral Tribunal, 2014 Political-Electoral Reform:**
  https://www.te.gob.mx/vota_elections/page/download/16186
- **S11 — INE, 2019 recall amendment and its later implementation:**
  https://www.ine.mx/wp-content/uploads/2022/04/Mexico-The-April-10-2022-Revocation-of-Mandate-Referendum-Delian-Project-Final-April-13-2022.pdf
- **S12 — Official 1994 judicial-reform implementation record:** decree published
  31 December 1994, implementation mandated for 1 February 1995; bibliographic record:
  https://www.jstor.org/stable/25594445

## 1. Revised RegimeChange rule applied to Mexico

A CCP amendment is coded only when its legal content directly changes national
political access or authority: national voting/candidacy, national party competition,
selection/composition/tenure/removal of national executive or legislative officers,
national emergency powers, or checks among national institutions. A mixed decree
qualifies through one substantive national component.

Subnational devolution, local offices, rights, economic/social policy, ordinary
criminal procedure, labor rules, public administration, technical renaming, and
transitional implementation do not qualify by themselves. The formal code therefore
means a change in national rules, not a count of all amendments and not an effective
transformation.

## 2. Accepted formal-event ledger

| Event | Year | Qualifying national content | Sources |
|---|---:|---|---|
| RC-MEX-01 | 1951 | Federal judiciary and constitutional adjudication: Articles 94, 97, 98, 107 | S1, S2 |
| RC-MEX-02 | 1953 | Equal federal citizenship and suffrage: Article 34 | S1, S2 |
| RC-MEX-03 | 1960 | Chamber apportionment: Article 52 | S1, S2 |
| RC-MEX-04 | 1963 | Party deputies and minority legislative access: Articles 54, 63 | S1, S2, S5 |
| RC-MEX-05 | 1966 | National executive/legislative authority and constitutional procedure: Articles 73, 79, 88, 89, 135 | S1, S2 |
| RC-MEX-06 | 1967 | Federal judicial organization and constitutional review: Articles 94, 98, 100, 102–107 | S1, S2 |
| RC-MEX-07 | 1969 | National voting age reduced to 18: Article 34 | S1, S2 |
| RC-MEX-08 | 1971 | Congressional budget and audit authority: Articles 73, 74, 79 | S1, S2 |
| RC-MEX-09 | 1972 | National legislative selection and eligibility: Articles 52, 54, 55, 58 | S1, S2 |
| RC-MEX-10 | 1974 | National executive, legislative, and judicial powers: Articles 52, 55, 74, 76, 82, 89, 104–111 | S1, S2 |
| RC-MEX-11 | 1977 | Party legalization/competition and Chamber selection: Articles 41, 51–55, 60–65 | S1, S2, S3, S4 |
| RC-MEX-12 | 1980 | Congress's Permanent Commission: Article 78 | S1, S2 |
| RC-MEX-13 | 1981 | Emergency powers, electoral rules, and federal executive organization: Articles 29, 60, 90, 92 | S1, S2 |
| RC-MEX-14 | 1982 | Executive/judicial authority and public-servant accountability: Articles 89, 94, 97, 108–114 | S1, S2 |
| RC-MEX-15 | 1985 | Legislative audit authority: Article 79 | S1, S2 |
| RC-MEX-16 | 1986 | National legislative sessions/selection and expanded PR: Articles 52–56, 60, 65, 66, 69 | S1, S2, S3, S5 |
| RC-MEX-17 | 1987 | National judiciary, electoral adjudication, and accountability: Articles 94, 101, 104–111 | S1, S2, S3 |
| RC-MEX-18 | 1990 | Party/electoral institutions and legislative rules: Articles 35, 36, 41, 54, 60 | S1, S2, S3 |
| RC-MEX-19 | 1992 | CNDH institutional check and religious-political rights: Articles 102, 130 | S1, S2 |
| RC-MEX-20 | 1993 | Party/electoral, Senate, executive-eligibility, and review rules: Articles 41, 54, 56, 60, 63, 82, 100–107 | S1, S2, S3 |
| RC-MEX-21 | 1994 | Party/electoral and presidential-eligibility reforms plus national judicial redesign: Articles 41, 82, 94–111 | S1, S2, S6, S12 |
| RC-MEX-22 | 1996 | IFE autonomy, party finance, legislative selection, and adjudication: Articles 35, 36, 41, 54, 56, 60, 94–111 | S1, S2, S4, S8, S9 |
| RC-MEX-23 | 1999 | National candidacy, legislative audit, judiciary, and CNDH: Articles 58, 79, 94–107 | S1, S2 |
| RC-MEX-24 | 2002 | National public-servant accountability: Article 113 | S1, S2 |
| RC-MEX-25 | 2003 | National legislative organization and procedure: Articles 63, 77 | S1, S2 |
| RC-MEX-26 | 2004 | National interbranch budget and executive authority: Articles 73, 74, 76, 89 | S1, S2 |
| RC-MEX-27 | 2005 | National legislative and constitutional-adjudication authority: Articles 76, 105 | S1, S2 |
| RC-MEX-28 | 2006 | Electoral constitutional adjudication: Article 105 | S1, S2 |
| RC-MEX-29 | 2007 | National party/electoral, executive, judicial, and accountability rules: Articles 41, 82, 85, 94–111 | S1, S2, S4 |
| RC-MEX-30 | 2009 | National legislative budget and audit authority: Articles 73, 75, 78, 79 | S1, S2 |
| RC-MEX-31 | 2011 | Human-rights constitutional review and national legislative process: Articles 1, 71, 72, 78, 94–107 | S1, S2 |
| RC-MEX-32 | 2012 | National electoral, legislative, executive, and adjudication rules: Articles 35, 71–89, 105 | S1, S2 |
| RC-MEX-33 | 2013 | National constitutional adjudication and amparo authority: Articles 94, 103, 105, 107 | S1, S2 |
| RC-MEX-34 | 2014 | National party/electoral rules, legislative reelection, and executive rules | S1, S2, S10 |
| RC-MEX-35 | 2015 | National Anticorruption System and accountability institutions | S1, S2 |
| RC-MEX-36 | 2019 | Presidential recall and national executive/party-electoral rules | S1, S2, S11 |

All other years have `regime_change = 0`. Multiple decrees in an accepted year remain
one annual indicator.

## 3. Excluded CCP amendment years

| Years | Reason for exclusion |
|---|---|
| 1945, 1948, 1949 | Economic/agrarian or ordinary criminal content; no qualifying national political component |
| 1946 | Education/economic content and judicial procedure without a demonstrated new national political check |
| 1947 | Municipal suffrage/local government and economic content; subnational-only component |
| 1952 | Territorial boundary changes |
| 1961 | Labor/economic amendments |
| 1962 | Labor and amparo procedure without a new national political check |
| 1965 | Penitentiary rules |
| 1975, 1979 | Economic content and amparo procedure without a new national political check |
| 1976 | Municipal/economic content only under the national-scope rule |
| 1978 | Labor content |
| 1983 | Municipal devolution and economic/administrative content; no qualifying national component |
| 1988 | Foreign-policy principles added to Article 89 without changing institutional selection or authority |
| 1995 | Communications regulation |
| 1997 | Nationality rules without a national political-access/authority change |
| 2000 | Ordinary penal procedure |
| 2001 | Indigenous rights and subnational autonomy; no qualifying national political component |
| 2008 | Criminal procedure and subnational content; judicial-apparatus relevance is separate |
| 2010 | Collective procedure and Mexico City/subnational content |
| 2016 | Mexico City political reform, renaming/devolution, and other non-qualifying content; no new general national rule demonstrated |
| 2017 | Labor-court and criminal/asset-forfeiture content; no qualifying national political component |
| 2018 | Transitional implementation for the initial Fiscal General designation, not a new general rule |

These are substantive scope decisions, not missing CCP data. They should be revisited
if the project later adopts a separate subnational-regime or judicial-apparatus series.

## 4. StructuralChange: accepted episode

### PS-MEX-01 — interval [1994,1997], principal panel year 1997

**Confidence: medium-high.** The event detects a partial, direction-mixed effective
transformation. It does not assert complete party–state separation or democratic
completion.

#### Dimension (a): effective separation/checking — judicial reform

- **Formal anchor:** the 31 December 1994 decree redesigned the Supreme Court,
  reduced its membership from 26 to 11, created the Federal Judicial Council, and
  expanded constitutional-review powers (S2, S6, S12).
- **Effective date:** implementation was mandated for 1 February 1995 (S12).
- **Operative evidence:** the reconstituted Court exercised expanded constitutional
  review, including review of electoral rules; subsequent adverse decisions document
  use of the new capacity (S6, S7). Later judgments corroborate operation and do not
  move the formal start date.

#### Dimension (c): party–state relationship — 1996 electoral/party-finance reform

- **Formal anchor:** the 22 August 1996 reform made public financing predominant over
  private financing and established rule-based support for national political parties
  (S2, S4, S9). This concerned continuing party organizations and their ordinary
  activities, not only candidate reimbursement.
- **Effective date:** 1997, when the new financing and autonomous electoral framework
  operated in the federal election (S4, S8).
- **Durable-integration finding:** permanent party organizations received statutory
  public support under national rules. This satisfies the organizational-integration
  test for dimension (c). Its direction is mixed: discretionary PRI-state capture was
  reduced while national parties became durably integrated into a rule-based public
  financing regime.
- **Operative corroboration:** IFE operated autonomously in 1997 and the PRI lost its
  Chamber majority (S5, S8). IFE autonomy is additional dimension-(a) evidence, not a
  second new dimension; the congressional result is not itself a dimension.

#### Threshold and dating

Dimension (a) was effective in 1995 and distinct dimension (c) in 1997. The effective
years satisfy `1997 - 1995 = 2`, so the two dimensions fall within three calendar
years. The full formal/effective process is retained as [1994,1997], and the principal
panel year is **1997**, when the second dimension became effective.

The 2000 Fox victory demonstrates operation of the reformed electoral order. It is
not coded as a new structural event and is not needed to establish PS-MEX-01.

## 5. Rejected StructuralChange candidates

| Window | Candidate evidence | Determination |
|---|---|---|
| 1951 and surroundings | Judicial/constitutional-review change | Dimension (a) at most; no distinct second effective dimension |
| 1953 | Federal female suffrage | Formal access expansion; not automatically independence of representation |
| 1960–1963 | Apportionment and party deputies | Party deputies can support (b) through minority access; no distinct second effective dimension |
| 1966–1967 | Executive/legislative organization plus judicial reform | Checking evidence remains within (a); no second dimension |
| 1969 | Voting-age expansion | Formal access, not by itself dimension (b) |
| 1972–1974 | Legislative-selection changes plus executive/judicial reforms | Possible (b)+(a) on formal text, but operative congressional/judicial checking did not change sufficiently under PRI dominance; rejected on effective evidence (S5) |
| 1977–1982 | Opposition legalization plus later institutional reforms | 1977 supports (b); later changes are outside the applicable three-year effective window or remain within one checking/accountability dimension |
| 1982 | Executive/judicial/accountability reform | One broad checking complex, not separate (a) and (d) by relabelling |
| 1985–1987 | Audit, expanded PR, judiciary/electoral adjudication | PR seat expansion alone is not (b); operative electoral/judicial independence from the executive was not established |
| 1990–1993 | IFE creation and Senate/PR reforms | Formal IFE autonomy coexisted with executive control; Senate seat arithmetic alone is not (b); no qualifying pair |
| 1993–1995 | Senate reform plus 1994 judicial reform | Senate seat arithmetic does not supply (b); the accepted episode instead begins with effective judicial (a) in 1995 |
| 1999–2004 | Audit/judicial/accountability and legislative-procedure reforms | Repeated changes within existing checking/representation dimensions; no operative two-dimension episode established |
| 2007–2009 | Party media/finance plus budget/audit reforms | 2007 can support (c); 2009 strengthens existing audit machinery without demonstrating a new separate effective checking dimension |
| 2011–2014 | Human-rights/amparo review plus electoral reform | (a) candidate only; independent candidates expand access, and reelection alone does not demonstrate independence from party leadership |
| 2013–2016 | Amparo plus National Anticorruption System | Potential (a)+(d), but the 2015 constitutional system's operative implementation required later legislation/appointments; the effective dates do not meet the three-year rule |
| 2019 | Presidential recall and accountability changes | Dimension (d) candidate only; recall implementation occurred after 2019 and no second qualifying dimension was operative by the window's end |

## 6. Annual construction and interpretation

`data_clean/regime_structural.csv` contains all 75 years. It uses:

- `regime_change`: 1 for the 36 accepted formal-event years, otherwise 0.
- `structural_change`: 1 only in 1997.
- `regime_event_id`: the formal ledger ID, empty in zero years.
- `structural_episode_id`: PS-MEX-01 in 1997, empty elsewhere.

Thus Mexico illustrates the framework's central distinction: frequent formal changes,
one accepted effective structural transformation, and later alternation operating
within an already changed structure. Neither variable is a democracy score.

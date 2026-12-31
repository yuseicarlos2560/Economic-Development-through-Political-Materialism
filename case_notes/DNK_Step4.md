# Denmark (DNK) Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel. CCP supplies candidates only. Inclusion rests on official legal texts and operative evidence, not on CCP labels, economic outcomes, V-Dem, Polity, or CHISOLS. Elections, payments, first sessions, and institutional operation are used as implementation evidence, not as independent formal events.

## 1. Continuity and result

Denmark is one continuous country and a continuous constitutional monarchy throughout 1945–2019. The legal lineage is the 1849 Constitution, its 1866 revision, the 1915 Constitution as amended in 1920, and the 1953 Constitution. The 1849 and 1866 instruments are baseline history, not panel events. The starting baseline in 1945 is therefore the 1915/1920 order: bicameral Rigsdag, constitutional monarchy, and the pre-1953 national electoral and institutional rules. The 1953 replacement changes that order without creating a new DNK panel country.

**Counts:** 75 annual rows; **27 RegimeChange years** and **4 StructuralChange episodes**. Formal IDs are RC-DNK-01 through RC-DNK-27. Structural IDs are PS-DNK-01 through PS-DNK-04.

- `regime_change = 1` in **1953, 1954, 1961, 1964, 1965, 1970, 1971, 1972, 1975, 1977, 1978, 1980, 1986, 1987, 1990, 1991, 1992, 1996, 1998, 1999, 2004, 2007, 2009, 2012, 2016, 2017, and 2018**.
- `structural_change = 1` in **1953, 1965, 1978, and 1988**.
- All 75 chronology rows have `ccp_coverage = True`. CCP records one event: the 1953 new constitution, evntid 293. It is accepted. The other 74 years are CCP non-events; 26 qualify through official acts identified independently of CCP.
- The structural episodes pair: (i) unicameral reconstitution and Greenland's new direct national representation in 1953; (ii) ministerial accountability in 1964 and parliamentary-party financing in 1965; (iii) the operative national audit institution in 1976 and direct European representation commencing in 1978; and (iv) direct party-organization finance in 1987 and changed candidate-selection rules used in the 1988 election.

## 2. Named source register

S1 and S2 are the original raw CCP paths. S3 onward are official Danish legal or institutional sources unless expressly identified otherwise. Where an original act is available in the parliamentary archive, that text is preferred over later summaries.

- **S1 — Comparative Constitutions Project, Chronology v6, Denmark rows:** original raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). COW code 390, 75 covered years.
- **S2 — Comparative Constitutions Project, Content v3, Denmark's single 1953 event:** original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). One content row, evntid 293; coded fields are navigation only.
- **S3 — Constitutional lineage:** Aarhus University's primary-text reproductions of the [1849 Constitution](https://danmarkshistorien.dk/vis/materiale/danmarks-riges-grundlov-af-5-juni-1849-junigrundloven) and [1866 revised Constitution](https://danmarkshistorien.dk/vis/materiale/den-gennemsete-grundlov-af-28-juli-1866); [1953 Constitution, Act No. 169 of 5 June 1953, official Retsinformation text](https://www.retsinformation.dk/eli/lta/1953/169); [Folketing, constitutional development](https://www.ft.dk/da/folkestyret/grundloven-og-folkestyret/grundlovens-og-folkestyrets-udvikling).
- **S4 — 1953 implementation and representation:** [Folketing's official commentary to §89: the old 76-member Landsting and 151-member Folketing continued until the 22 September election, when the 179-member unicameral Folketing replaced them](https://www.ft.dk/da/dokumenter/bestil-publikationer/publikationer/mingrundlov/min-grundlov/kapitel-11/paragraf-89); [Augo Lynge, Greenland member from 22 September 1953](https://www.ft.dk/medlemmer/fhvmf/a/augo-lynge); [Frederik Lynge, Greenland member from 22 September 1953](https://www.ft.dk/medlemmer/fhvmf/f/frederik-lynge); [Folketing election facts and voting-age chronology](https://www.ft.dk/da/folkestyret/valg-og-afstemninger/tal-og-fakta-om-valg-og-afstemninger).
- **S5 — 1954 Ombudsman and Court of Impeachment:** [Act on the Folketing's Ombudsman, adopted text L112](https://www.folketingstidende.dk/samling/19531/lovforslag/L112/19531_L112_som_vedtaget.pdf); [Act on the Court of Impeachment, adopted text L113](https://www.folketingstidende.dk/samling/19531/lovforslag/L113/19531_L113_som_vedtaget.pdf); [Ombudsman, 1955 inauguration and 1996 own-initiative amendment](https://www.ombudsmanden.dk/find-viden/nyheder/2005/eu-ombudsmandens-tale); [Ombudsman, institutional history and first officeholder in 1955](https://www.en.ombudsmanden.dk/).
- **S6 — 1961 electoral access:** [Act No. 207 of 16 June 1961 changing the voting age to 21, official bill L43](https://www.folketingstidende.dk/samling/19602/lovforslag/L43/index.htm); S4's official voting-age chronology.
- **S7 — 1964 ministerial responsibility:** [Act No. 117 of 15 April 1964 on ministers' responsibility](https://www.retsinformation.dk/eli/lta/1964/117); [official bill L104 and committee explanation of criminal, civil, and parliamentary responsibility](https://www.folketingstidende.dk/samling/19631/lovforslag/L104/index.htm).
- **S8 — Parliamentary-party and party-organization finance:** [Folketing's 1965 report on economic assistance to parliamentary parties, BA5](https://www.folketingstidende.dk/samling/19641/beretning/BA5/19641_BA5_beretning.pdf); [official parliamentary Power Inquiry, direct public support to political parties 1965–1993 and its organizational integration](https://www.folketingstidende.dk/samling/19961/beretning/BA6/19961_BA6_beretning.pdf); [Act No. 940 of 23 December 1986 on economic support to political parties](https://www.retsinformation.dk/eli/lta/1986/940); [Interior Ministry, consolidated Act on Funding for Political Parties, including annual political-activity payments from 1 January 1987](https://www.elections.im.dk/funding-for-political-parties/political-parties-funding-consolidation-act); [current parliamentary-group grant rules and audit](https://www.retsinformation.dk/eli/retsinfo/2017/10046).
- **S9 — 1970 overseas voting and 1971 voting age:** [Act No. 283 of 10 June 1970, adopted text L66](https://www.folketingstidende.dk/samling/19691/lovforslag/L66/19691_L66_som_vedtaget.pdf); [Ombudsman's 1969 report reproducing the new prison voting rule and overseas-residence provisions](https://jura.ku.dk/jurabog/pdf/folketingets-ombudsmands-beretninger/ombudsmanden_beretning_for_aaret_1969_1970.pdf); [Act No. 445 of 5 October 1971 setting the voting age to 20, adopted text L48](https://www.folketingstidende.dk/samling/19701/lovforslag/L48/19701_L48_BEH3_M114_referat.pdf); S4.
- **S10 — 1972 EC accession and parliamentary EU checking:** [Act No. 447 of 11 October 1972, including §6's negotiating-mandate rule](https://www.retsinformation.dk/eli/lta/1972/447); [Folketing's European Affairs Committee and the negotiating-mandate system](https://www.thedanishparliament.dk/en/eu-information-centre/the-european-affairs-committee).
- **S11 — 1975 audit reform and 1991 transfer to Parliament:** [Act No. 321 of 26 June 1975, Auditor General Act, operative 1 January 1976](https://www.retsinformation.dk/eli/lta/1975/321); [Act No. 245 of 22 April 1991 transferring Rigsrevisionen to the Folketing](https://www.retsinformation.dk/eli/lta/1991/245); [Rigsrevisionen's official history: operative form in 1976 and transfer to Parliament in 1991](https://www.uk.rigsrevisionen.dk/about-us/history-and-background).
- **S12 — Direct European elections:** [Act No. 609 of 14 December 1977 on Danish representatives to the European Parliament, bill L15](https://www.folketingstidende.dk/samling/19771/lovforslag/L15/index.htm); [Act No. 619 of 14 December 1977 for Greenland, adopted text L16, commencing 1 January 1978](https://www.folketingstidende.dk/samling/19771/lovforslag/L16/19771_L16_som_vedtaget.pdf); [European Parliament official history: appointed members replaced by direct elections, with the 1976 Act in force July 1978 and first elections in June 1979](https://www.europarl.europa.eu/RegData/etudes/fiches_techniques/2013/010301/04A_FT(2013)010301_EN.html); [Act No. 483 of 27 September 1978 setting the voting age to 18, adopted text L79](https://www.folketingstidende.dk/samling/19771/lovforslag/L79/19771_L79_som_vedtaget.pdf); S4.
- **S13 — 1980 overseas voting and electoral maintenance:** [Act No. 145 of 30 April 1980, bill L143](https://www.folketingstidende.dk/samling/19792/lovforslag/L143/index.htm); [Interior and Justice Ministries, 2003 official review of voting abroad, including the 1970, 1980, 1996, and 2004 amendments](https://www.xn--betnkninger-c9a.dk/wp-content/uploads/2021/02/1432.pdf).
- **S14 — 1987 replacement electoral law and candidate selection:** [Act No. 271 of 13 May 1987, official bill L170 and its account of candidate approval and party-list selection](https://www.folketingstidende.dk/samling/19861/lovforslag/L170/index.htm); [adopted bill text](https://www.folketingstidende.dk/samling/19861/lovforslag/L170/19861_L170_som_fremsat.pdf); [Interior Ministry, official 1990 election report: candidate provisions used for the first election, full replacement law first fully applied in 1990](https://www.valg.im.dk/media/18814/folketingsvalget-den-12-december-1990.pdf); S8.
- **S15 — 1990 party accounts and contributions:** [Act No. 404 of 13 June 1990 on private contributions and publication of party accounts](https://www.retsinformation.dk/eli/lta/1990/404); [official adopted bill L179](https://www.folketingstidende.dk/samling/19891/lovforslag/L179/19891_L179_som_vedtaget.pdf).
- **S16 — 1992 emergency framework and ECHR exclusion:** [Act No. 1054 of 23 December 1992 on emergency management, including §§28, 31–32, and 38 on compulsory assistance, delegated crisis authority, and requisition without a court order](https://www.retsinformation.dk/eli/lta/1992/1054); [official bill L132](https://www.folketingstidende.dk/samling/19921/lovforslag/L132/19921_L132_som_fremsat.pdf); [Act No. 285 of 29 April 1992 incorporating the ECHR, screened but not accepted as a new adjudicative allocation](https://www.retsinformation.dk/eli/lta/1992/285).
- **S17 — 1996 overseas voting and Ombudsman replacement:** [Act No. 472 of 12 June 1996 on cohabiting partners and registered partners abroad](https://www.retsinformation.dk/eli/lta/1996/472); S13; [Act No. 473 of 12 June 1996 on the Ombudsman](https://www.retsinformation.dk/eli/lta/1996/473); [Ombudsman, official account of the 1996 own-initiative reform](https://www.ombudsmanden.dk/find-viden/nyheder/2005/eu-ombudsmandens-tale).
- **S18 — 1998 judicial governance and parliamentary checking:** [Act No. 401 of 26 June 1998 on the Court Administration, effective 1 July 1999](https://www.retsinformation.dk/eli/lta/1998/401); [Act No. 402 of 26 June 1998 on judicial appointments and the Judicial Appointments Council](https://www.retsinformation.dk/eli/lta/1998/402); [Courts of Denmark, official history: Ministry ties ended and both bodies established on 1 July 1999](https://www.domstol.dk/om-os/english/historic-outline/); [parliamentary resolution B2 of 29 January 1998 amending standing orders](https://www.retsinformation.dk/eli/ft/19971BA00002); [Prime Minister's Office record of question time on 4 February 1998](https://stm.dk/presse/pressemeddelelser/foer-2019/poul-nyrup-rasmussen-1996-2001/pnr-vedr-spoergetime-i-henhold-til-folketingets-forretningsorden-20-stk-10/).
- **S19 — 1999 standing-order refinements:** [B136, ministerial responsibility](https://www.folketingstidende.dk/samling/19981/beslutningsforslag/B136/index.htm); [B141, law quality and question time](https://www.folketingstidende.dk/samling/19981/beslutningsforslag/B141/index.htm); [current standing orders and amendment lineage](https://www.retsinformation.dk/eli/retsinfo/2023/9578).
- **S20 — 2004 overseas voting:** [Act No. 438 of 9 June 2004 expanding eligibility to persons intending to return within two years, bill L114](https://www.folketingstidende.dk/samling/20031/lovforslag/L114/index.htm); S13.
- **S21 — 2007 standing orders:** [B167 on question time, ministerial questioning, and urgent interpellations, adopted 16 May 2007](https://www.folketingstidende.dk/samling/20061/beslutningsforslag/B167/index.htm); [official 2008 evaluation of the changes](https://www.retsinformation.dk/eli/ft/20081BB00115).
- **S22 — 2009 OPCAT and succession:** [Act No. 502 of 12 June 2009 on the Ombudsman](https://www.retsinformation.dk/eli/lta/2009/502/dan/html); [Ombudsman's 2009 OPCAT report: amended mandate and cases initiated](https://www.en.ombudsmanden.dk/Media/638429075284497671/opcat2009.pdf); [Act No. 528 of 12 June 2009 on equal succession](https://www.retsinformation.dk/eli/lta/2009/528/pdf); [Folketing, L1 and equal primogeniture](https://www.ft.dk/samling/20081/lovforslag/l1/index.htm).
- **S23 — 2012 Children's Division and prime-ministerial checking:** [Act No. 568 of 18 June 2012 on the Ombudsman and Children's Division](https://www.retsinformation.dk/eli/lta/2012/568); [Ombudsman, Children's Division opened 1 November 2012](https://www.en.ombudsmanden.dk/Media/638429071403755623/ar2012.pdf); [B133 creating the new prime-ministerial question time](https://www.folketingstidende.dk/samling/20121/beslutningsforslag/B133/index.htm); S19.
- **S24 — 2016 European voting rights under guardianship:** [Act No. 381 of 27 April 2016](https://www.retsinformation.dk/eli/lta/2016/381); [official bill L15 on European voting and candidacy](https://www.ft.dk/samling/20181/lovforslag/l15/index.htm).
- **S25 — 2017 assisted voting, European access, and party-finance disclosure:** [Act No. 175 of 21 February 2017 on voting assistance and voting rights during temporary residence elsewhere in the Realm](https://www.retsinformation.dk/eli/lta/2017/175); [official bill L9 and supporting material](https://www.ft.dk/samling/20161/lovforslag/l9/bilag/4/1686979.pdf); [Act No. 712 of 8 June 2017 on contributions, anonymous donations, party accounts, and candidate declarations](https://www.retsinformation.dk/eli/lta/2017/712); [official bill L198](https://www.ft.dk/samling/20161/lovforslag/l198/index.htm).
- **S26 — 2018 voting rights under guardianship:** [Act No. 1722 of 27 December 2018](https://www.retsinformation.dk/eli/lta/2018/1722); [official bill L113](https://www.ft.dk/samling/20181/lovforslag/L113/baggrund.htm).
- **S27 — Territorial-scope controls:** [Faroe Islands Home Rule Act No. 137 of 23 March 1948](https://en.rigsombudsmanden.fo/the-high-commission/legislation-pertaining-to-the-faroe-islands/); [Prime Minister's Office, Faroese home rule and Act No. 578 of 2005](https://www.stm.dk/statsministeriet/rigsfaellesskabet/faeroeerne/); [Greenland Home Rule Act No. 577 of 29 November 1978](https://www.retsinformation.dk/eli/lta/1978/577); [Greenland Self-Government Act No. 473 of 12 June 2009](https://www.retsinformation.dk/eli/lta/2009/473/dan/xml).
- **S28 — Rejected procedural, technical, and transitional controls:** [1963 Court of Impeachment amendments L103](https://www.folketingstidende.dk/samling/19631/lovforslag/L103/19631_L103_som_vedtaget.pdf); [1995 party-subsidy amount revision](https://www.retsinformation.dk/eli/lta/1995/383); [2001 failed standing-order proposal B23](https://www.retsinformation.dk/eli/ft/20011BB00023); [2019 temporary continuation of rights after Brexit, Act No. 268](https://www.retsinformation.dk/eli/lta/2019/268); S20's court history for the 2007 district-court consolidation.

## 3. National-scope application and dating

RegimeChange requires a new general rule directly governing national political access or authority. Accepted components are national voting and eligibility, party finance and accounting, selection of national representatives, ministerial responsibility, parliamentary checking, the ombudsman, emergency authority, and judicial governance. Local government and home rule alone, rights and policy alone, constituency maintenance, routine procedure/administration, individual appointments and royal accessions, and failed proposals are excluded. A mixed act is accepted only through an independently qualifying national component.

The 1953 Constitution is dated to promulgation and immediate commencement on 5 June. Other formal events use promulgation year, not operative year: the 1975 audit act is therefore 1975 rather than 1976; the 1998 judicial-governance acts are 1998 rather than 1999; and the 2018 guardianship electoral act is 2018 rather than 2019. Structural pairing instead uses effective years. Legal commencement can establish effectiveness where a rule changes capacity directly; elections and institutional records independently corroborate operation.

Greenland and the Faroes are treated distinctly. Home rule, self-government, territorial administration, and local electoral instruments are excluded by themselves. The 1953 Constitution qualifies nationally because it replaces the constitutional order and creates two directly elected Greenland seats in the national Folketing. The seat total is not the structural basis; the new direct territorial channel of national representation is. Faroese national parliamentary representation predates the panel. Local municipal reforms and instruments applicable only to Greenland or the Faroes do not qualify.

## 4. Accepted formal-event ledger

“Non-event” means CCP records no constitutional event; the listed act independently supplies the national rule.

| ID | Year | CCP status | Qualifying act(s) and national content | Sources |
|---|---:|---|---|---|
| RC-DNK-01 | 1953 | New, evntid 293 | Constitution Act No. 169 replacing the 1915/1920 order: abolition of Landsting, unicameral Folketing with two Greenland members, direct national election rules, national referendum and emergency powers, judicial and ministerial checks, and the §55 ombudsman mandate. The 1953 Succession Act also changes general royal succession. | S1, S2, S3, S4 |
| RC-DNK-02 | 1954 | Non-event | Act No. 203 creating the Folketing Ombudsman as a parliamentary check on civil and military administration; Act No. 100 organizing the Court of Impeachment's ministerial jurisdiction, membership, and parliamentary accusation process. | S1, S2, S5 |
| RC-DNK-03 | 1961 | Non-event | Act No. 207 lowers national voting age from 23 to 21; the related electoral revision removes poor-relief disenfranchisement. | S1, S2, S6 |
| RC-DNK-04 | 1964 | Non-event | Act No. 117 establishes a general ministerial-responsibility regime, including knowledge and failure-to-prevent standards, criminal and civil responsibility, and the basis for Court of Impeachment proceedings. | S1, S2, S7 |
| RC-DNK-05 | 1965 | Non-event | Folketing's decision and report establish recurring economic assistance to parliamentary parties for continuing parliamentary work. | S1, S2, S8 |
| RC-DNK-06 | 1970 | Non-event | Act No. 283 creates overseas-service voting exceptions and expressly enables voting by persons detained in criminal institutions, directly governing national electoral access. | S1, S2, S9 |
| RC-DNK-07 | 1971 | Non-event | Act No. 445 lowers national voting age from 21 to 20. | S1, S2, S9 |
| RC-DNK-08 | 1972 | Non-event | Act No. 447 §6 requires the government to obtain a negotiating mandate from the Folketing's market/European affairs committee, creating a substantive parliamentary check on EC negotiations. Treaty accession alone is not the qualifying component. | S1, S2, S10 |
| RC-DNK-09 | 1975 | Non-event | Act No. 321 recasts state audit and creates Rigsrevisionen in its current cross-government form, with parliamentary reporting and performance-audit capacity. | S1, S2, S11 |
| RC-DNK-10 | 1977 | Non-event | Acts Nos. 609 and 619 replace appointed European parliamentary representation with direct election of Danish and Greenland members, commencing 1 January 1978. | S1, S2, S12 |
| RC-DNK-11 | 1978 | Non-event | Act No. 483 lowers national voting age from 20 to 18. | S1, S2, S12 |
| RC-DNK-12 | 1980 | Non-event | Act No. 145 deems defined groups temporarily abroad for public/private employment, international organizations, aid work, education, health, and cohabiting spouses to remain resident for national voting. | S1, S2, S13 |
| RC-DNK-13 | 1986 | Non-event | Act No. 940 creates rule-based annual public subsidies for continuing party organizations and independent candidates' ordinary political activity, commencing 1 January 1987. | S1, S2, S8 |
| RC-DNK-14 | 1987 | Non-event | Act No. 271 replaces the electoral law: party candidates require explicit party approval rather than voter nominators, and party-list selection changes candidate choice and representatives' dependence on party leadership. It also creates the national Valgretsnævn for overseas-registration decisions. | S1, S2, S14 |
| RC-DNK-15 | 1990 | Non-event | Act No. 404 creates a general national regime for contributions to parties and publication of annual party accounts. | S1, S2, S15 |
| RC-DNK-16 | 1991 | Non-event | Act No. 245 transfers Rigsrevisionen from the Ministry of Economic Affairs to the Folketing, changing institutional control of national audit. | S1, S2, S11 |
| RC-DNK-17 | 1992 | Non-event | Act No. 1054 establishes the general emergency-management framework: compulsory assistance, crisis delegation, and requisition without a court order. | S1, S2, S16 |
| RC-DNK-18 | 1996 | Non-event | Act No. 472 extends overseas voting to unmarried cohabitants and expressly equates registered partners; Act No. 473 replaces the Ombudsman Act, removing prior complaint restrictions and expressly authorizing own-initiative investigations. | S1, S2, S17 |
| RC-DNK-19 | 1998 | Non-event | Acts Nos. 401 and 402 transfer court administration away from the Justice Ministry and create the Judicial Appointments Council, effective July 1999. B2 creates the special parliamentary question time and related substantive checking rules. | S1, S2, S18 |
| RC-DNK-20 | 1999 | Non-event | B136 and B141 revise ministerial-responsibility questioning and the operation of parliamentary question time, substantive checking rules rather than mere scheduling. | S1, S2, S19 |
| RC-DNK-21 | 2004 | Non-event | Act No. 438 expands national voting eligibility to persons abroad who intend to return to Denmark within two years. | S1, S2, S20 |
| RC-DNK-22 | 2007 | Non-event | B167 revises question time, urgent interpellations, and the conditions under which ministers must answer, a substantive parliamentary checking change. | S1, S2, S21 |
| RC-DNK-23 | 2009 | Non-event | Act No. 502 supplies the Ombudsman's OPCAT mandate and access to private institutions holding persons deprived of liberty; Act No. 528 replaces male-preference royal succession with equal primogeniture. | S1, S2, S22 |
| RC-DNK-24 | 2012 | Non-event | Act No. 568 creates the Ombudsman's Children's Division and fixes the Ombudsman's term; B133 establishes the new prime-ministerial question time. | S1, S2, S23 |
| RC-DNK-25 | 2016 | Non-event | Act No. 381 grants European Parliament voting and candidacy rights to persons under guardianship deprived of legal capacity. | S1, S2, S24 |
| RC-DNK-26 | 2017 | Non-event | Act No. 175 permits personal voting assistance and extends European Parliament/referendum access during temporary residence in Greenland or the Faroes; Act No. 712 expands party, candidate-list, and candidate contribution/anonymous-donation declarations and public reporting. | S1, S2, S25 |
| RC-DNK-27 | 2018 | Non-event | Act No. 1722 grants national voting rights to persons under guardianship deprived of legal capacity, replacing the prior exclusion. | S1, S2, S26 |

All other years have `regime_change = 0`. Multiple acts in one year collapse into the one annual ID.

## 5. Complete CCP disposition

| CCP year/event | Disposition |
|---|---|
| 1953, new constitution, evntid 293 | **Accepted — RC-DNK-01:** official Act No. 169 replaces the constitutional order, abolishes Landsting, changes national selection and checks, and introduces Greenland's two directly elected national members. CCP content is not needed to prove any component. |

The other **74 CCP non-event years** are 1945–1952 and 1954–2019. Twenty-six become positive through the separate official acts in the ledger. The remaining **48 non-event years stay zero**. The single CCP event and all non-events are therefore fully dispositioned.

## 6. Additional non-CCP candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1945–1952 elections, government formation, and individual royal/political succession | Operation of the existing 1915/1920 rules; no new general rule. |
| 1948 Faroe Islands Home Rule | Subnational devolution only; no national rule change. Faroese national parliamentary representation predates it. |
| 1952 fisheries emergency-control powers | Sectoral economic/emergency administration, not a general allocation of national political authority. |
| 1959 Ombudsman revision and 1961 implementing instructions | The 1959 revision primarily delimits court administration and instructions; it does not create a new general checking capacity. The separate 1961 electoral act supplies RC-DNK-03. |
| 1963 Court of Impeachment amendments | Judgment and procedural mechanics requested by the Court; no new general ministerial-accountability allocation. The substantive 1964 responsibility act controls. |
| 1969 referendum to lower voting age to 18 | Failed proposal; no formal event. |
| 1972 EC accession and later treaty amendments | Only §6's 1972 negotiating-mandate rule qualifies independently. Membership, treaty-title updates, and referendums do not create additional events. |
| 1976 reduction of civil majority age to 18 | General civil capacity/policy, not itself a national political access or authority rule. |
| 1979 Greenland Home Rule, 1984 Greenland EC-status change, 2005 Faroese Takeover Act, 2009 Greenland Self-Government | Territorial/devolution changes without a new national access, selection, or checking rule. Greenland's 1953 national parliamentary representation remains the relevant national component. |
| 1980 apportionment revision | Screened with Act No. 145; overseas voting qualifies, while five-year seat-allocation maintenance is arithmetic and supplies no structural dimension. |
| 1983–1984 European electoral and remuneration amendments | Technical electoral administration and remuneration, not a new general selection/access mechanism. |
| 1985 Public Administration Act | General administrative standards and codified practice; no demonstrated transfer of national political authority. |
| 1992 ECHR incorporation | Adds rights standards without creating a new adjudicative organ, standing rule, or allocation of national checking authority. The emergency act supplies the positive year. |
| 1995 party-subsidy increase | Amount revision of an existing mechanism; not a new general financing mechanism and no new dimension (c). |
| 1997 Ombudsman commencement | Operative evidence for the 1996 formal act, not a second formal event. |
| 2001 B23 standing-order proposal | Failed proposal limiting the length of motions; no enacted rule. |
| 2005 Ombudsman amendments | Municipal reform, pensions, and Faroese/Greenland application; no demonstrated new national checking capacity. |
| 2007 municipal and district-court consolidations | Local government and routine court organization/procedure, not a new national political check. B167 independently qualifies through parliamentary checking. |
| 2008 standing-order and treaty revisions | Routine procedural/title revisions; no demonstrated new general checking capacity. |
| 2010 judicial procedure and electoral personal-number changes | Ordinary judicial/electoral administration, not new political access or authority. |
| 2011–2014 consolidated Ombudsman, audit, patent, and electoral measures | Consolidation without new general content, specialized patent jurisdiction, or technical administration; the 2012 Ombudsman and standing-order changes supply the positive year. |
| 2015 nomination and party-filing administration | Candidate-list and administrative process, not a new substantive selection or financing mechanism. |
| 2016 electoral administration beyond Act No. 381 | Personal identifiers, filing, and routine administration are excluded. |
| 2018 party-list designation and party-account consequential changes | List-name administration and consequential edits do not establish a new general financing or competition mechanism. Act No. 1722 supplies the positive year. |
| 2019 temporary post-Brexit rights continuation and party-finance consolidation | Transitional implementation and consolidation, not a new general rule. The 2019 signature-collection agreement is administrative and not an enacted new registration/finance regime. |
| Routine court judgments, including constitutional review, elections, and the 1995 impeachment judgment | Operation of existing authority; not formal events. They are used only where implementation evidence is expressly required. |
| Failed constitutional, electoral-age, party-registration, and home-rule proposals throughout | Failed proposals are excluded. General succession legislation is distinguished from individual royal accessions, which remain excluded. |

## 7. Accepted StructuralChange episodes

### PS-DNK-01 — process [1953,1953], principal year 1953

**Effective pair: (a) 1953 + (b) 1953. Confidence: high. Direction: unicameral legislative reconstitution alongside direct Greenlandic territorial representation in the national parliament.**

- **(a) Legislature reconstituted and checking reallocated — anchor:** the 1953 Constitution abolishes Landsting, creates a unicameral Folketing, and adds the one-third minority referendum and minority-delay mechanisms (S3).
- **Effective evidence:** §89 kept the old Rigsdag alive only until the 22 September 1953 election, when the 179-member unicameral Folketing replaced it (S4). This was an actual reconstitution of national legislative authority, not seat arithmetic.
- **(b) Direct territorial representation introduced — anchor:** §§28 and 31 establish two members elected in Greenland by direct national election and permit special statutory representation rules (S3).
- **Effective evidence:** Greenland voters elected Augo Lynge and Frederik Lynge on 22 September 1953, and both served as Greenland's national members (S4). This is a new direct territorial representative channel, independent of the increase in total seats.
- **Window:** `1953-1953 = 0`.

The §55 ombudsman mandate and the 1954 implementing act are not needed for the pair. A possible 1955 ombudsman-based alternative would recycle the 1953 representation change and is therefore rejected.

### PS-DNK-02 — process [1964,1965], principal year 1965

**Effective pair: (a) 1964 + (c) 1965. Confidence: medium-high. Direction: stronger ministerial accountability alongside durable parliamentary-party integration into public finance.**

- **(a) Ministerial responsibility and parliamentary checking — anchor:** Act No. 117 creates the general responsibility regime for ministers, including knowing failure to prevent official wrongdoing and the corresponding criminal/civil consequences (S7).
- **Effective evidence:** the general standard was legally operative in 1964 and directly changed ministers' exposure to responsibility and parliamentary/judicial checking; no later case is needed to demonstrate a new legal capacity (S7). The 1995 judgment is not used to move the effective year.
- **(c) Parliamentary-party financing — anchor:** the 1965 Folketing decision establishes recurring economic assistance to parliamentary parties for continuing parliamentary work (S8).
- **Effective evidence:** the official Power Inquiry records direct public support from 1965 onward and subsequent expansion into secretarial assistance, establishing recurring rule-based support for continuing party organizations rather than a one-off appropriation (S8). Beneficiaries, recurring activity, durability, and actual support are all established.
- **Window:** `1965-1964 = 1`.

The direction is mixed: greater parliamentary capacity coexists with durable integration of parliamentary parties into state finance. Later amount increases and replacement schemes are not reused as fresh structural dimensions.

### PS-DNK-03 — process [1975,1978], principal year 1978

**Effective pair: (a) 1976 + (b) 1978. Confidence: medium-high. Direction: stronger legislative audit capacity and replacement of appointed European representation with direct election.**

- **(a) National legislative audit — anchor:** Act No. 321 creates Rigsrevisionen in its current form, merging the remaining audit departments and enabling cross-government and performance audit (S11).
- **Effective evidence:** Rigsrevisionen began operating in that form on **1 January 1976**, with actual audit capacity supporting the Public Accounts Committee (S11).
- **(b) Form of representation — anchor:** Acts Nos. 609 and 619 replace national-parliament-appointed European representatives with direct election, commencing **1 January 1978** (S12).
- **Effective evidence:** the legal selection channel was effective in 1978; the European Act entered into force in July 1978, and the first direct elections occurred in June 1979. The election corroborates implementation but does not supply the rule (S12).
- **Window:** `1978-1976 = 2`.

**Alternative endpoint:** if operative representation were dated to the first election in 1979, the pair would fail because `1979-1976 = 3`. The retained principal year therefore rests on the statutes' actual 1978 commencement, with 1979 as corroboration. This is the episode's principal review-sensitive judgment.

### PS-DNK-04 — process [1986,1988], principal year 1988

**Effective pair: (c) 1987 + (b) 1988. Confidence: medium-high. Direction: durable multiparty organizational integration into public finance and altered candidate dependence on party leadership.**

- **(c) Permanent party-organization finance — anchor:** Act No. 940 creates annual rule-based subsidies for party organizations' continuing political activities, effective **1 January 1987** (S8).
- **Effective evidence:** the consolidated act requires annual application and payment for ordinary political activity, while the official Power Inquiry records direct public support and its integration into the party system from 1987 onward (S8). This is not candidate reimbursement or a one-time campaign grant.
- **(b) Candidate choice and party dependence — anchor:** Act No. 271 removes voter-nominator requirements for party candidates, substitutes explicit party approval, and changes selection where a party list is registered (S14).
- **Effective evidence:** the new candidate chapter applied to the next national election in 1988; the official 1990 election report identifies both that first application and the replacement law's full application in 1990 (S14). The code concerns altered dependence and selection, not the resulting candidates or party shares.
- **Window:** `1988-1987 = 1`.

**Alternative endpoint 1987:** immediate legal commencement of the candidate provisions would support a 1987 endpoint. The retained principal year uses their first demonstrated national-election application in 1988, avoiding reliance on promulgation alone.

## 8. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1953–1955 | 1953 representation plus 1954 Ombudsman, operative 1955 | PS-DNK-01 already pairs 1953 legislative reconstitution with new direct territorial representation. Reusing that representation to create a second 1955 episode would manufacture rolling persistence. |
| 1959–1963 | Ombudsman revision, voting-age reduction, Court of Impeachment procedure | The Ombudsman revision and court procedure do not create a different new dimension. Voting-age expansion alone is not dimension (b). |
| 1964–1965 alternative constructions | Ministerial responsibility and parliamentary-party finance | These are the retained PS-DNK-02 pair. Court procedure is not added as another episode, and public support is not split into multiple dimensions. |
| 1969 | Rejected voting-age referendum | Failed proposal; no effective dimension. |
| 1970–1972 | Overseas voting, age 20, EU negotiating mandate | Voting access alone is not (b); the EU mandate supplies only (a). |
| 1975–1979 | Rigsrevisionen, voting age 18, direct European elections | PS-DNK-03 uses audit (a) in 1976 plus direct representation (b) in 1978. Dating representation to the first election in 1979 would exceed the window; voting age is not used as a substitute for representation. |
| 1980–1984 | Overseas voting and European electoral/remuneration changes | Overseas voting is access alone, while seat allocation and remuneration are arithmetic/administration. No second dimension. |
| 1986–1990 alternative endpoints | 1987 party finance and candidate-selection rules | PS-DNK-04 retains 1988 based on first national-election use. Immediate legal commencement supplies the stated 1987 alternative, not a second episode. |
| 1990–1992 | Party accounts, audit transfer, emergency framework | Accounts/disclosure do not establish permanent public financing; audit and emergency changes remain (a). ECHR incorporation is rights alone, and overseas voting is access alone. |
| 1996–1999 | Ombudsman replacement, judicial-governance transfer, parliamentary question time | These are predominantly repeated checking dimension (a). Overseas voting is not (b), and no new party–state relationship is demonstrated. No structural episode. |
| 2000–2004 | Standing orders, overseas voting, party-finance adjustments | Procedural refinements and overseas voting do not create different dimensions. Amount revisions and administrative changes do not create durable new (c). |
| 2005–2009 | Faroese/Greenland home rule, municipal/court consolidation, standing orders, OPCAT, equal succession | Devolution and routine administration are excluded. Standing orders and OPCAT remain (a); equal royal succession changes general selection formally but is not a new capacity to control rulers under (d). |
| 2010–2015 | Ombudsman consolidation and Children's Division, patent jurisdiction, nomination administration | Repeated checking remains (a); specialized jurisdiction and routine administration supply no new representation or party–state dimension. |
| 2016–2019 | Guardianship voting, assisted voting, party disclosures, Brexit transition | Franchise expansion alone is not (b); disclosure is not durable public financing; temporary continuation is not a new general rule. No valid pair. |

All remaining windows have at most one supported new dimension, the same dimension relabelled, seat arithmetic, access alone, subnational change, routine administration, failed proposals, or persistence of an earlier transformation.

## 9. Annual-file construction and interpretation

The DNK rows in `data_clean/regime_structural.csv` have exactly the six columns in the required order: `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.

- 75 ordered DNK rows, one for each year 1945–2019;
- `regime_change = 1` for RC-DNK-01 through RC-DNK-27, otherwise 0;
- `structural_change = 1` only in 1953, 1965, 1978, and 1988;
- formal IDs are sequential and blank in formal-zero years;
- structural IDs PS-DNK-01 through PS-DNK-04 appear only in the four principal years and are blank elsewhere;
- corresponding zero rows have blank IDs;
- multiple acts in a year collapse into one annual ID.

A formal one marks a new qualifying national rule. A structural one marks the year the second different dimension became effective, which need not be the promulgation year. Thus 1975 has a formal event without a structural event; 1978 has both a voting-age event and the audit/representation structural threshold; 1998 has formal judicial/checking changes without a new two-dimension transformation; and 1999 has only implementation of the 1998 judicial reform plus further checking rules, not a structural episode.

### Review-sensitive judgments

1. **1953 representation:** Greenland's two directly elected national members are dimension (b) because they introduce direct territorial representation, not because they add seats. The same year's unicameral reconstitution supplies (a), preventing an artificial 1955 ombudsman episode.
2. **1965 party finance:** recurring parliamentary-party support meets all four permanent-integration tests. The 1964 ministerial-responsibility act supplies a self-executing legal capacity; no impeachment judgment is needed to establish (a).
3. **1978 direct European representation:** statutory commencement in 1978 supplies (b), with the 1979 election as corroboration. If only the first election counts as operative, the audit pair fails the three-year rule.
4. **1988 candidate selection:** the retained endpoint is first demonstrated national-election use in 1988. Immediate legal commencement in 1987 is the stated alternative, not a second episode.
5. **Party finance across the series:** the 1965 and 1986 mechanisms are distinct first introductions at parliamentary-group and national-organization levels. Amount revisions, reporting rules, and accounting requirements alone do not manufacture further (c) episodes.
6. **Formal scope:** general succession legislation in 1953 and 2009 qualifies, while individual royal accessions do not. ECHR incorporation is excluded as rights alone. The 1992 emergency act qualifies through its general coercive/delegated authority rather than civil-protection administration alone.
7. **Non-CCP screen:** substantive parliamentary standing orders are included only when they create or materially alter checking capacity. Routine scheduling, court organization, electoral maintenance, home rule, local government, and transitional consolidation remain zero.

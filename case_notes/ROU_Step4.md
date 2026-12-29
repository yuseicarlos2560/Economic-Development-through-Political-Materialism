# Romania (ROU): Step 4 regime and structural change, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged into
`data_clean/regime_structural.csv`, the canonical panel.

## 1. Status, continuity, and baseline

Romania is coded as **one continuous panel country** for all 75 years from 1945 through 2019. Continuity runs through the late-monarchy order, the republic proclaimed in 1947, the socialist Constitutions of 1948, 1952, and 1965, the revolutionary instruments of 1989–1991, and the 1991 Constitution. Neither the replacement of the monarchy nor the revolutionary break creates a new panel country.

The pre-window baseline is the **1923 Constitution as partially restored and modified by royal decrees in 1944**. The official historical text's note identifies Royal Decrees 1626 and 1849 of 1944, Royal Decree 2218/1946 on legislative power, and Law 560/1946 [D1]. This restoration is the baseline, not a new 1945 panel event. Law 363/1947 then expressly repealed the 1866/1923 constitutional order, established the republic, temporarily retained the Assembly, and created a five-member Presidium [D2].

All 75 years have `ccp_coverage=True` in the supplied chronology extract. CCP content rows before 1991 generally have `coding_available=0`; they are used as event candidates, not as proof of the content or direction of a change.

## 2. Result

| Measure | Result |
|---|---:|
| Panel rows | 75 |
| Continuous panel segments | 1 |
| `RegimeChange = 1` | **42 years** |
| Accepted CCP-event years | 22 |
| Additional non-CCP formal-event years | 20 |
| Rejected CCP-event years | 2 (1956, 1959) |
| Accepted structural episodes | **6** |
| `StructuralChange = 1` principal years | **1946, 1948, 1989, 1992, 2008, 2016** |

The sequential formal ledger is `RC-ROU-01` through `RC-ROU-42`. The structural ledger is `PS-ROU-01` through `PS-ROU-06`. A formal event is not automatically a structural episode; structural acceptance requires two different effective dimensions and evidence that the relevant rules operated.

Review-sensitive judgments are: (i) accepting the direct national executive-composition changes in 1953, 1955, and 1957; (ii) retaining separate 1946 and 1948 structural episodes; (iii) dating the revolutionary structural threshold to 1989 rather than 1990; and especially (iv) using the changed continuing party-finance regime as dimension (c) of `PS-ROU-05`.

## 3. Source register

### Constitutional-event data

- **[CCP]** Comparative Constitutions Project, download portal: <https://comparativeconstitutionsproject.org/download-data/>. Original raw chronology: `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`. Original raw content events: `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`. The compact work extracts were used only to inspect the supplied candidate set; the paths in this paragraph are the evidence-register paths.

### Primary legal and institutional sources

- **[D1]** 1923 Constitution, official Portal Legislativ text and restoration/amendment note: <https://legislatie.just.ro/public/DetaliiDocument/15014>.
- **[D2]** Law 363/1947, republic and interim allocation of authority: <https://legislatie.just.ro/Public/DetaliiDocument/19339>.
- **[D3]** Law 32/1948, dissolution of the Assembly and temporary legislative transfer: <https://legislatie.just.ro/public/DetaliiDocument/37667>.
- **[D4]** Senate, 1948 Constitution text and history: <https://www.senat.ro/pagini/constitutia/1948/constitutiunea_din_1948.htm>.
- **[D5]** 1952 Constitution, official text and complete amendment note: <https://legislatie.just.ro/Public/DetaliiDocument/14933>.
- **[D6]** Law 28/1966, general election statute, primary-text reproduction: <https://lege5.ro/gratuit/g43dqnrx/legea-nr-28-1966-cu-privire-la-alegerea-deputatilor-in-marea-adunare-nationala-si-in-consiliile-populare>.
- **[D7]** Law 1/1969, parliamentary committees and State Council: <https://www.legistm.ro/legislatie/acte-normative/LEGE-1-13-03-1969>.
- **[D8]** Law 26/1971, Council of Ministers Permanent Bureau: <https://www.legistm.ro/legislatie/acte-normative/LEGE-26-17-12-1971>.
- **[D9]** Law 1/1972, Grand National Assembly term and elections: <https://www.legistm.ro/legislatie/acte-normative/LEGE-1-20-04-1972>.
- **[D10]** Law 1/1974, presidency and related national authority: <https://www.legistm.ro/legislatie/acte-normative/LEGE-1-28-03-1974>.
- **[D11]** Law 67/1974, general election statute: <https://legislatie.just.ro/Public/DetaliiDocument/23315>.
- **[D12]** Law 2/1975, Constitutional and Legal Commission: <https://www.legistm.ro/legislatie/acte-normative/LEGE-2-18-03-1975>.
- **[D13]** Law 19/1979, representation norm and delimitation authority: <https://www.legistm.ro/legislatie/acte-normative/LEGE-19-14-12-1979>.
- **[D14]** Law 19/1986, referendum decision and organization: <https://www.legistm.ro/legislatie/acte-normative/LEGE-19-23-10-1986>.
- **[D15]** Decree-Law 2/1989, Council of the National Salvation Front (CFSN): <https://www.legistm.ro/legislatie/acte-normative/DECRET-LEGE-2-27-12-1989>.
- **[D16]** Decree-Law 8/1989, political parties: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/695>.
- **[D17]** Decree-Law 81/1990, Provisional Council of National Unity (CPUN): <https://legislatie.just.ro/Public/DetaliiDocument/20051>.
- **[D18]** Decree-Law 92/1990, direct parliamentary and presidential elections: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/891>.
- **[D19]** 1991 Constitution, official text: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/1413>.
- **[D20]** Law 47/1992, Constitutional Court organization and operation: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/2248>.
- **[D21]** Law 68/1992, Chamber of Deputies and Senate elections, including consolidated amendment history: <https://legislatie.just.ro/Public/DetaliiDocument/2296>.
- **[D22]** Law 69/1992, presidential election: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/2298>.
- **[D23]** Law 94/1992, Court of Accounts: <https://legislatie.just.ro/Public/DetaliiDocument/152896>.
- **[D24]** Chamber of Deputies Standing Orders, official consolidated text: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/142767>.
- **[D25]** Law 27/1996, political parties and permanent-party finance: <https://legislatie.just.ro/Public/DetaliiDocument/8073>.
- **[D26]** Law 35/1997, Ombudsman: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/11200>.
- **[D27]** Emergency Ordinance 1/1999, siege and emergency authority: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/16739>.
- **[D28]** Law 189/1999, citizens' legislative initiative: <https://legislatie.just.ro/public/DetaliiDocument/20219>.
- **[D29]** Law 3/2000, general referendum regime: <https://legislatie.just.ro/Public/DetaliiDocument/21139>.
- **[D30]** 2003 constitutional-revision law, official text: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/46359>.
- **[D31]** Law 14/2003, political parties: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/41241>.
- **[D32]** Law 43/2003, party finance, official printable text: <https://legislatie.just.ro/Public/FormaPrintabila/00000G1S6936YMKSF7G203U5W3GQDU9K>.
- **[D33]** Law 370/2004, presidential election: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/55481>.
- **[D34]** Law 373/2004, parliamentary elections: <https://legislatie.just.ro/Public/DetaliiDocument/55496>.
- **[D35]** Law 303/2004, judges' and prosecutors' status: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/53074>.
- **[D36]** Law 304/2004, judicial organization: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/53087>.
- **[D37]** Law 317/2004, Superior Council of Magistracy (CSM): <https://legislatie.just.ro/Public/DetaliiDocumentAfis/53191>.
- **[D38]** Law 453/2004, Emergency Ordinance 1/1999 approval and emergency framework: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/56604>.
- **[D39]** Law 247/2005, judicial governance and CSM reform: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/63447>.
- **[D40]** Law 334/2006, party finance: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/73672>.
- **[D41]** Law 96/2006, deputies' and senators' mandates: <https://legislatie.just.ro/Public/DetaliiDocument/71194>.
- **[D42]** Law 144/2007, National Integrity Agency (ANI): <https://legislatie.just.ro/Public/DetaliiDocument/82317>.
- **[D43]** Law 35/2008, parliamentary elections: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/90301>.
- **[D44]** Law 176/2010, integrity, incompatibilities, and tenure consequences: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/121924>.
- **[D45]** Venice Commission, operative review of the 2012 Constitutional Court and referendum changes: <https://www.venice.coe.int/webforms/documents/?pdf=CDL-AD(2012)026-e>.
- **[D46]** Constitutional Court decision referring to Emergency Ordinance 38/2012: <https://legislatie.just.ro/Public/DetaliiDocument/139595>.
- **[D47]** Law 113/2015, party subsidies, reporting, and Permanent Electoral Authority (AEP) control: <https://legislatie.just.ro/Public/DetaliiDocument/168050>.
- **[D48]** Law 208/2015, parliamentary elections and AEP: <https://legislatie.just.ro/public/detaliidocument/170037>.
- **[D49]** Law 288/2015, postal voting and amendment of Law 208/2015: <https://lege5.ro/Gratuit/ha2dmmbtga/legea-nr-288-2015-privind-votul-prin-corespondenta-precum-si-modificarea-si-completarea-legii-nr-208-2015-privind-alegerea-senatului-si-a-camerei-deputatilor-precum-si-pentru-organizarea-si-functionar>.
- **[D50]** Law 242/2018 and official references to the judicial-reform package: <https://legislatie.just.ro/Public/DetaliiDocument/205973>.
- **[D51]** Law 148/2019, national voting access and election administration: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/216577>.

### Operative and electoral evidence

- **[O1]** Senate, institutional history: <https://www.senat.ro/pagini/istoric/istoric.htm>.
- **[O2]** Alexandru Radu, legal-electoral analysis of the 1946 and 1948 elections: <https://revistasferapoliticii.ro/sfera/172/art01-Radu.php>.
- **[O3]** AEP, official 1990 election archive: <https://www.roaep.ro/prezentare/stire/totul-despre-alegerile-din-anul-1990-pe-site-ul-aep/>.
- **[O4]** AGERPRES, PNL's legal reconstitution in January 1990: <https://agerpres.ro/documentare/2020/01/09/romania-post-revolu-ie-1990-pnl---30-de-ani-de-la-reinfiintare--432327>.
- **[O5]** AGERPRES, Constitutional Court appointments and first decisions in June 1992: <https://agerpres.ro/documentare/2022/06/20/documentar-30-de-ani-de-activitate-a-curtii-constitutionale-a-romaniei-30-iunie--942254>.
- **[O6]** Official Constitutional Court appointment record: <https://legislatie.just.ro/Public/FormaPrintabila/00000G3F35N7GN5PJ5U18MGVR4K2HYM0>.
- **[O7]** AEP electoral research, thresholds in 1990, 1992, and 2000: <https://www.roaep.ro/prezentare/wp-content/uploads/2016/08/Expert_Electoral_Ed_%20Speciala%202016.pdf>.
- **[O8]** Government Decision 749/2007, implementation and reporting under the party-finance regime: <https://legislatie.just.ro/Public/DetaliiDocumentAfis/141964>.
- **[O9]** AEP, official English text of Law 35/2008: <http://www.roaep.ro/prezentare/wp-content/uploads/2013/02/LAW-No.-35-2008-new.pdf>.
- **[O10]** AEP, official report on the 2016 parliamentary elections: <https://roaep.ro/legislatie/wp-content/uploads/2017/07/RAPORT-ALEGERI-PARLAMENTARE-2016.pdf>.

No economic outcomes, V-Dem, Polity, or CHISOLS were used. Elections and alternation are used only to corroborate that legal arrangements operated, not as independent proxies for a formal or structural change.

## 4. National-scope and coding rules

The annual `RegimeChange` flag records a discrete formal change in the selection, composition, authority, or checking rules of Romania's **national** executive, legislature, judiciary, electoral institutions, or party system. A change in the directly specified membership of a national executive or collective head-of-state organ qualifies even when other parts of the same act concern administration. Territorial reorganization, local tenure, ministry renaming, ordinary policy, election results, and external commitments do not independently qualify.

For CCP years, the underlying instruments were inspected rather than accepting the event code mechanically. Non-CCP years require an identifiable statute, decree-law, constitutional instrument, or standing order. The annual flag is assigned to the year of the formal instrument; later implementation can corroborate operation but does not manufacture another annual formal event.

## 5. Accepted formal ledger

| Formal ID | Year | Instrument and qualifying national content | Sources |
|---|---:|---|---|
| RC-ROU-01 | 1946 | Royal Decree 2218 abolished the Senate and reorganized national representation. Law 560 introduced universal, direct, secret list-PR parliamentary elections, equal franchise and candidacy for women, and national exclusions/nominations. CCP amendment accepted. | D1, O1, O2 |
| RC-ROU-02 | 1947 | Law 363 abolished the monarchy and the old constitutional order and allocated interim legislative and executive authority. Non-CCP event accepted. | D2 |
| RC-ROU-03 | 1948 | Law 32 dissolved the Assembly and temporarily transferred legislative power to the Government. The new Constitution replaced national executive, legislative, judicial, electoral, and checking rules. CCP new constitution accepted. | D3, D4, CCP |
| RC-ROU-04 | 1952 | Replacement Constitution recast the Grand National Assembly (GNA), Presidium, emergency powers, electoral access, courts, prosecution, and PMR leadership. Law 9/1952 replaced national electoral rules and collapses into this annual event. CCP new constitution accepted. | D5, CCP |
| RC-ROU-05 | 1953 | Law 3 changed Constitution Articles 43 and 50, including ex officio Council of Ministers membership for the State Architecture/Construction Committee chair. The qualifying component is direct national executive composition. | D5, CCP |
| RC-ROU-06 | 1954 | Law 7/1953 was published in January 1954; Law 3/1954 changed Article 35, the composition of the GNA Presidium. The latter supplies the clear national collective-head-of-state composition change. | D5, CCP |
| RC-ROU-07 | 1955 | Law 4 changed Articles 43 and 50, including the composition of the Council of Ministers. Accepted on the direct national executive-composition rule. | D5, CCP |
| RC-ROU-08 | 1957 | Law 1 changed Council of Ministers composition and authority and repealed ministry/local provisions. The national executive-composition component qualifies. | D5, CCP |
| RC-ROU-09 | 1958 | Law 1 changed Article 35, the composition of the GNA Presidium. | D5, CCP |
| RC-ROU-10 | 1960 | Law 2 changed Article 39 on elections after expiry of the GNA mandate and continuation of Presidium authority. Territorial components are not the qualifying basis. | D5, CCP |
| RC-ROU-11 | 1961 | Law 1 replaced the GNA Presidium with the State Council as a permanent supreme organ and recast related national authority and accountability. | D5, CCP |
| RC-ROU-12 | 1964 | Law 2 changed Article 25's national apportionment and representation rule. Accepted under national selection/composition; no unverified seat-count change is asserted. | D5, CCP |
| RC-ROU-13 | 1965 | The new socialist Constitution, effective 21 August, recast the GNA, State Council, courts, prosecution, elections, and PCR leadership. CCP new constitution accepted. | CCP |
| RC-ROU-14 | 1966 | Law 28 replaced the general national election statute, including nomination through the Socialist Unity Front, direct territorial selection, electoral bodies, and recall. Non-CCP event accepted. | D6 |
| RC-ROU-15 | 1968 | Law 1 is local/territorial, but Law 56 changed national Supreme Court selection and tenure and related judicial/prosecutorial provisions; Law 34 also amended the national electoral statute. The CCP year is accepted through these national components. | CCP |
| RC-ROU-16 | 1969 | Law 1 expanded permanent parliamentary committees' reporting and checking role, constitutional review of draft laws and decrees, and fixed State Council composition. | D7, CCP |
| RC-ROU-17 | 1971 | Law 26 created the Council of Ministers' Permanent Bureau and specified its national membership. Accepted under executive composition. | D8, CCP |
| RC-ROU-18 | 1972 | Law 1 changed the GNA term to five years and aligned elections with national political planning. The local term change is not the qualifying component. Law 14 on national defence/emergency authority is supporting content. | D9, CCP |
| RC-ROU-19 | 1974 | Law 1 created the President of the Socialist Republic and allocated presidential appointment/removal, command, emergency, judicial, and executive powers while adjusting GNA and State Council authority. Law 66 changed national electoral/composition/tenure rules; Law 67 replaced the general election law. | D10, D11, CCP |
| RC-ROU-20 | 1975 | Law 2 created the Constitutional and Legal Commission's broader review of laws, decree-laws, and Council of Ministers decisions. | D12, CCP |
| RC-ROU-21 | 1979 | Law 19 removed the fixed 349-seat statement and assigned the representation norm and delimitation to State Council decree. This is a national apportionment/authority rule, not a structural inference from seat arithmetic. | D13, CCP |
| RC-ROU-22 | 1986 | Law 19 allocated national referendum decision and organization authority among the GNA, State Council, and President. | D14, CCP |
| RC-ROU-23 | 1989 | Decree-Law 2 dissolved the old power structures and gave CFSN decree, appointment, electoral, emergency, and other national authority. Decree-Law 8 legalized and registered political parties. Non-CCP event accepted. | D15, D16 |
| RC-ROU-24 | 1990 | Decree-Law 81 constituted CPUN with party representation. Decree-Law 92 established direct election of a bicameral Parliament and President. | D17, D18 |
| RC-ROU-25 | 1991 | The new Constitution was adopted by the Constituent Assembly and approved by referendum on 8 December. It recast direct national access, executive-legislative relations, emergency powers, parties, constitutional adjudication, referendum, and audit. CCP new constitution accepted. | D19, CCP |
| RC-ROU-26 | 1992 | Law 47 organized Constitutional Court operation; Laws 68 and 69 established parliamentary and presidential selection, including the new 3% electoral threshold; Law 94 created national audit rules. | D20, D21, D22, D23 |
| RC-ROU-27 | 1994 | New Chamber and Senate standing orders supplied substantive inquiry, interpellation, motion, and parliamentary-checking rules, rather than only routine internal procedure. | D24 |
| RC-ROU-28 | 1996 | Law 27 replaced party registration, organization, and dissolution rules and created annual, monthly paid, rule-based permanent-party subsidies subject to Court of Accounts control. | D25 |
| RC-ROU-29 | 1997 | Law 35 created the Ombudsman's national checking machinery. | D26 |
| RC-ROU-30 | 1999 | Emergency Ordinance 1 allocated national siege/emergency authority and exceptional powers. Law 189 implemented citizens' legislative initiative. | D27, D28 |
| RC-ROU-31 | 2000 | Law 3 created the general national referendum regime. Amendments to Law 68/1992 raised the national party threshold to 5% and revised alliance thresholds. | D29, D21, O7 |
| RC-ROU-32 | 2003 | Constitutional revision changed executive-legislative relations, referendum, constitutional adjudication, and EU-related allocation/scrutiny. Law 14 replaced party law and Law 43 replaced durable party-finance rules. CCP amendment accepted. | D30, D31, D32, CCP |
| RC-ROU-33 | 2004 | Laws 370 and 373 replaced presidential and parliamentary electoral rules. Laws 303, 304, and 317 recast judicial status, organization, and CSM authority. Law 453 approved the emergency framework. | D33–D38 |
| RC-ROU-34 | 2005 | Law 247 substantively revised CSM organization, appointment, evaluation, and judicial governance. | D39 |
| RC-ROU-35 | 2006 | Law 334 replaced party-finance law, retaining annual permanent-party subsidies while changing allocation and control and transferring functions to AEP. Law 96 recast deputies' and senators' mandates, eligibility, and incompatibilities. | D40, D41 |
| RC-ROU-36 | 2007 | Law 144 created ANI and national integrity/checking powers over officeholders. | D42 |
| RC-ROU-37 | 2008 | Law 35 introduced territorial single-member colleges and candidate-centred parliamentary voting while retaining party-linked allocation. | D43, O9 |
| RC-ROU-38 | 2010 | Law 176 revised integrity rules, national-office incompatibilities, and candidacy/tenure consequences. Law 177 changed Constitutional Court procedure and effects but is not needed to prove the year. | D44 |
| RC-ROU-39 | 2012 | Emergency Ordinances 38 and 41 changed Constitutional Court review and referendum organization/quorum. The Venice Commission review and the Court's own decision identify the operative changes. | D45, D46 |
| RC-ROU-40 | 2015 | Law 113 extensively revised permanent-party income, subsidies, reporting, and AEP control. Law 208 restored list PR, recast AEP as an autonomous general electoral institution, and moved appointment of its president to a joint parliamentary vote. Law 288 added postal voting. | D47, D48, D49 |
| RC-ROU-41 | 2018 | Laws 234, 235, and 242 changed judges' status, court organization, and CSM appointment, evaluation, and discipline, meeting the national judicial-governance test. | D50 |
| RC-ROU-42 | 2019 | Law 148 changed national voting access, including postal and overseas voting and election administration; it was not confined to technical corrections. | D51 |

## 6. Complete CCP disposition

The table contains every one of the 24 Romania events in the supplied chronology extract. `Accept` means the year enters the formal ledger; it does not imply acceptance of every component of every act in that year.

| CCP event ID | Year | CCP kind | Disposition | Formal ID | Reason |
|---:|---:|---|---|---|---|
| 2802 | 1946 | amendment | Accept | RC-ROU-01 | Senate abolition and a replacement national electoral framework. |
| 840 | 1948 | new | Accept | RC-ROU-03 | Replacement national institutional order. |
| 841 | 1952 | new | Accept | RC-ROU-04 | Replacement national institutional and electoral order. |
| 2803 | 1953 | amendment | Accept | RC-ROU-05 | Direct Council of Ministers composition change. |
| 2804 | 1954 | amendment | Accept | RC-ROU-06 | GNA Presidium composition change. |
| 2805 | 1955 | amendment | Accept | RC-ROU-07 | Direct Council of Ministers composition change. |
| 2806 | 1956 | amendment | **Reject** | — | Law 5 changed territorial/autonomous-region Articles 18–19 and the ministry inventory in Article 50, without a direct national political-rule change. |
| 2807 | 1957 | amendment | Accept | RC-ROU-08 | National Council of Ministers composition/authority component. |
| 2808 | 1958 | amendment | Accept | RC-ROU-09 | GNA Presidium composition change. |
| 2809 | 1959 | amendment | **Reject** | — | Law 2 changed Articles 52 and 58 on local people's councils and autonomous-region local tenure only. |
| 2810 | 1960 | amendment | Accept | RC-ROU-10 | GNA election after mandate expiry and interim Presidium authority. |
| 2811 | 1961 | amendment | Accept | RC-ROU-11 | State Council replaced the Presidium as permanent supreme organ. |
| 2812 | 1964 | amendment | Accept | RC-ROU-12 | National apportionment/representation rule changed. |
| 842 | 1965 | new | Accept | RC-ROU-13 | Replacement socialist constitutional order. |
| 2813 | 1968 | amendment | Accept | RC-ROU-15 | National judicial selection/tenure and electoral components qualify; local reorganization does not. |
| 2814 | 1969 | amendment | Accept | RC-ROU-16 | Parliamentary checking and State Council composition changed. |
| 2815 | 1971 | amendment | Accept | RC-ROU-17 | National executive Permanent Bureau created. |
| 2816 | 1972 | amendment | Accept | RC-ROU-18 | National GNA term and election timing changed. |
| 1657 | 1974 | amendment | Accept | RC-ROU-19 | National presidency and associated authority created; electoral statutes also replaced. |
| 2817 | 1975 | amendment | Accept | RC-ROU-20 | Constitutional/legal checking mandate expanded. |
| 2818 | 1979 | amendment | Accept | RC-ROU-21 | National representation norm/delimitation authority changed. |
| 1658 | 1986 | amendment | Accept | RC-ROU-22 | National referendum authority allocated. |
| 843 | 1991 | new | Accept | RC-ROU-25 | Replacement post-communist constitutional order. |
| 1189 | 2003 | amendment | Accept | RC-ROU-32 | National constitutional revision plus party and finance replacements. |

## 7. Non-CCP additions and rejected acts

### Accepted additions

These 20 years have no accepted CCP chronology event of their own. Their detailed qualifying content appears in the formal ledger.

| Year | Formal ID | Independent non-CCP basis |
|---:|---|---|
| 1947 | RC-ROU-02 | Law 363/1947 abolished the monarchy and old constitutional order. |
| 1966 | RC-ROU-14 | Law 28/1966 replaced the general election statute. |
| 1989 | RC-ROU-23 | Decree-Laws 2 and 8 reconstituted authority and legalized parties. |
| 1990 | RC-ROU-24 | Decree-Laws 81 and 92 constituted CPUN and direct national elections. |
| 1992 | RC-ROU-26 | Constitutional Court, national election, threshold, and audit statutes. |
| 1994 | RC-ROU-27 | Substantive parliamentary checking rules in new standing orders. |
| 1996 | RC-ROU-28 | Replacement party law and new permanent-party subsidies. |
| 1997 | RC-ROU-29 | Ombudsman checking machinery. |
| 1999 | RC-ROU-30 | Emergency authority and citizens' legislative initiative. |
| 2000 | RC-ROU-31 | General referendum law and higher electoral thresholds. |
| 2004 | RC-ROU-33 | Electoral, judicial-governance, and emergency statutes. |
| 2005 | RC-ROU-34 | Substantive CSM/judicial-governance revision. |
| 2006 | RC-ROU-35 | Party-finance replacement and parliamentary-mandate statute. |
| 2007 | RC-ROU-36 | ANI creation and national integrity powers. |
| 2008 | RC-ROU-37 | Candidate-centred single-member-college electoral framework. |
| 2010 | RC-ROU-38 | Integrity, incompatibility, candidacy, and tenure revision. |
| 2012 | RC-ROU-39 | Constitutional Court review and referendum rules changed. |
| 2015 | RC-ROU-40 | Party-finance, electoral, AEP, and postal-voting changes. |
| 2018 | RC-ROU-41 | National judicial status, organization, and CSM changes. |
| 2019 | RC-ROU-42 | National voting-access and administration changes. |

### Screened and rejected non-CCP candidates

| Candidate/window | Disposition |
|---|---|
| Law 124/2011 | Reject as a separate annual event: narrow own-income addition without a new national allocation or checking mechanism. |
| Laws 78 and 183/2016; Law 3/2017 | Reject: private/campaign/reimbursement or expenditure-detail adjustments did not create a new public mechanism or independently change national selection/authority. |
| Law 34/2018 | Reject independently: subsidy amount/formula revision. The accepted 2018 event rests on judicial governance. |
| Law 206/2019 | Reject independently: European-level party implementation. The accepted 2019 event rests on Law 148's national voting-access changes. |
| EU accession ratification Law 157/2005 and 2007 accession | Reject as separate events merely because external obligations changed. The direct domestic anchors are the 2003 constitutional revision and national scrutiny rules. |
| European Parliament-only Law 33/2007 | Reject: it did not independently change selection or authority of Romania's national executive or legislature. |
| 1956 and 1959 territorial/local constitutional amendments | Reject for the specific reasons in the complete CCP disposition. |

## 8. Accepted structural episodes

Dimension labels distinguish: **(a)** allocation or checking of national executive/legislative/judicial authority; **(b)** representative dependence and operative electoral exclusion/selection; **(c)** the relationship between parties and the state, including durable rule-based integration; and **(d)** popular control over continuity. Every accepted episode below has two different effective dimensions, not two restatements of the same institutional change.

| Episode | Process window | Effective pair (start/end) | Dimensions | Principal year | Direction | Confidence |
|---|---|---|---|---:|---|---|
| PS-ROU-01 | 1946–1946 | 1946 / 1946 | (a), (b) | 1946 | Mixed franchise expansion with concentration and party dependence | Medium-high |
| PS-ROU-02 | 1947–1948 | 1948 / 1948 | (a), (b) | 1948 | Concentration and exclusion | High |
| PS-ROU-03 | 1989–1990 | 1989 / 1989 | (a), (c) | 1989 | Institutional reconstitution and party-state separation, despite transitional concentration | High |
| PS-ROU-04 | 1991–1992 | 1992 / 1992 | (a), (b) | 1992 | Stronger checking with a formal exclusion threshold | High |
| PS-ROU-05 | 2006–2008 | 2007 / 2008 | (c), (b) | 2008 | Mixed durable multiparty integration and altered representative dependence | **Medium; review-sensitive** |
| PS-ROU-06 | 2015–2016 | 2016 / 2016 | (a), (b) | 2016 | Stronger autonomous administration but greater party-list dependence; mixed | Medium-high |

### PS-ROU-01 — legislative reconstitution and list representation, 1946

- **Dimension (a), effective 1946:** Royal Decree 2218 abolished the Senate and reconstituted national legislative authority [D1]. The Senate's actual disappearance is confirmed by its institutional history [O1].
- **Dimension (b), effective 1946:** Law 560 replaced the former selection framework with territorial party-list PR [D1, O2]. The November 1946 election was administered under that framework, demonstrating operation [O2].
- **Assessment:** Universal and equal franchise supplies important formal-change content, but franchise expansion alone is not being used as dimension (b). The second dimension is the operative party-list basis of representation. The process and both effective changes fall in 1946, so 1946 is the principal year.

### PS-ROU-02 — concentrated authority and controlled representation, 1947–1948

- **Dimension (a), effective 1948:** Law 32 dissolved the Assembly and transferred legislative authority to the Government; the 1948 Constitution then established the concentrated decree/executive order [D3, D4]. This was operative institutional displacement, not only a constitutional label.
- **Dimension (b), effective 1948:** The March 1948 election operated through the communist-dominated Popular Democratic Front's single controlled list, excluding independent opposition competition [O2]. Actual opposition exclusion and representatives' dependence on the controlled list are the qualifying evidence; seat totals are not the dimension.
- **Assessment:** The 1947 republic belongs to the process history but is not another episode. The legal transfer and controlled representative mechanism both operated in 1948. Direction is concentration and exclusion; confidence is high.

### PS-ROU-03 — revolutionary reconstitution and party-state separation, 1989–1990

- **Dimension (a), effective 1989:** Decree-Law 2 dissolved all old power structures and transferred national legislative, executive, appointment, electoral, and emergency authority to CFSN [D15]. CFSN actually issued decree-laws and constituted the government, so the transfer was operative immediately.
- **Dimension (c), effective 1989:** Decree-Law 8 ended the party monopoly through general party registration and operation [D16]. Multiple independent parties organized and registered immediately; PNL's legal reconstitution in January 1990 and AEP's 1990 election archive corroborate that the new party-state relationship operated [O3, O4].
- **Assessment:** The threshold is dated to **1989**, when the old structures were dissolved and party monopoly ended. The competitive 1990 election corroborates operation but neither moves the threshold nor creates another episode. Transitional CFSN concentration does not erase the distinct party-state separation dimension. Confidence is high.

### PS-ROU-04 — constitutional adjudication and operative electoral exclusion, 1991–1992

- **Dimension (a), effective 1992:** Law 47 organized the Constitutional Court created by the post-1991 framework [D20]. The first judges were appointed and sworn in during June, and the Court delivered its first decisions on 30 June 1992 [O5, O6]. Actual adjudication, rather than enactment alone, establishes operation.
- **Dimension (b), effective 1992:** Law 68 introduced the first operative 3% national electoral threshold and alliance thresholds, applied in the September 1992 parliamentary election [D21, O7]. AEP's research confirms no legal threshold in 1990 and 3% in 1992 [O7].
- **Assessment:** The process begins with the 1991 Constitution, but both effective dimensions are demonstrated in 1992. The principal year is therefore 1992. The episode combines stronger checking with formal electoral exclusion; confidence is high.

### PS-ROU-05 — durable party integration and candidate-centred representation, 2006–2008

- **Dimension (c), effective 2007:** Law 334/2006 changed the existing rule-based annual permanent-party integration regime. It reallocated continuing subsidies across parliamentary and local electoral support, required monthly AEP payments, and established operative reporting and control from 1 January 2007 [D40]. Government Decision 749/2007 supplies implementation and reporting evidence [O8]. Candidate-specific subsidies alone would not qualify; the basis here is the continuing monthly party subsidy and its changed allocation and control.
- **Dimension (b), effective 2008:** Law 35/2008 replaced list voting with candidate-centred territorial single-member colleges while retaining party-linked allocation [D43, O9]. The colleges operated in the 30 November 2008 election, changing the dependence of representatives on the candidate-versus-party selection channel.
- **Assessment:** The effective pair is **2007/2008**, one year apart, within the 2006–2008 process. The later representation change supplies the principal year, 2008. Direction is mixed. Confidence is **medium and expressly review-sensitive** because dimension (c) is a substantive change to an existing permanent-finance regime rather than its initial creation.

### PS-ROU-06 — autonomous electoral administration and renewed list dependence, 2015–2016

- **Dimension (a), effective 2016:** Law 208/2015, especially Articles 5 and 100–102, made AEP an autonomous general electoral authority and transferred appointment of its president to a joint parliamentary majority [D48]. The new legal framework actually administered the 2016 electoral cycle [O10].
- **Dimension (b), effective 2016:** The same statute replaced the 2008 single-member-college vote with list PR, changing representatives' dependence on party leadership [D48]. List PR operated in the 11 December 2016 parliamentary election [O10].
- **Assessment:** Both dimensions operated in 2016, which is the principal year. AEP administration is not relabelled as dimension (c); the second dimension is the distinct party-list basis of representation. Law 113/2015 supplies formal support but is not needed for the pair. No 2015 principal-year alternative is offered because the representation change operated in 2016. Confidence is medium-high.

## 9. Rejected structural windows

| Window | Reason for rejection |
|---|---|
| 1952 and 1965 | Constitutional restatement and entrenchment of existing PMR/PCR dominance and controlled representation continued the 1948 transformation. Neither supplies a new effective two-dimension episode. |
| 1953–1961 | Repeated national executive, Presidium/State Council, and parliamentary changes remain dimension (a). Territorial and local components are excluded, and no second new effective dimension is shown. |
| 1966 and 1968–1975 | The 1966 electoral statute continues Front-controlled nomination. Subsequent national executive, parliamentary, judicial, and checking changes remain (a); no independent (b), (c), or (d) transformation is established. |
| 1974 presidency | Presidential concentration is (a). Indirect presidential selection by the GNA is not a new popular control over continuity, and no second dimension is established. |
| 1979–1986 | Apportionment and referendum allocation are (a) or formal access. Seat arithmetic is not (b), and no second operative dimension is shown. |
| 1990 | Competitive direct elections corroborate the 1989 transition. Persistence or later operation alone does not create a separate episode. |
| 1994–1997 | The 1996 permanent-party finance rules support (c), but higher registration and organizational requirements do not by themselves demonstrate opposition exclusion or a second effective dimension. There is no structural 1996 flag. |
| 1999–2000 | The 2000 threshold change supports (b), but the 1999 emergency statute did not itself demonstrate operative emergency displacement and cannot supply (a) without implementation. |
| 2003–2005 | Constitutional, party-finance, and judicial-checking changes remain (a) or modifications of existing arrangements without a demonstrated second structural dimension. |
| 2010–2012 | Integrity rules, Court decisions, referendum operation, impeachment/suspension, and alternation operate existing controls or remain (a); no two-dimension pair is established. |
| 2014 and 2017–2019 | Technical electoral/finance adjustments, amount revisions, advisory referendums, and ordinary judicial changes do not manufacture rolling episodes. The 2018 judicial changes remain (a); Law 148/2019 changes access but does not establish a second new effective dimension. |

## 10. Annual construction and validation

`RegimeChange` is 1 in exactly the following 42 years and 0 in every other panel year:

```text
1946, 1947, 1948, 1952, 1953, 1954, 1955, 1957, 1958, 1960,
1961, 1964, 1965, 1966, 1968, 1969, 1971, 1972, 1974, 1975,
1979, 1986, 1989, 1990, 1991, 1992, 1994, 1996, 1997, 1999,
2000, 2003, 2004, 2005, 2006, 2007, 2008, 2010, 2012, 2015,
2018, 2019
```

The CSV assigns `RC-ROU-01` through `RC-ROU-42` to those years in order. A zero `regime_change` row has an empty `regime_event_id`.

`StructuralChange` is 1 only in the six principal years, with the corresponding episode ID:

| Principal year | Structural episode ID | Effective pair |
|---:|---|---|
| 1946 | PS-ROU-01 | 1946 / 1946 |
| 1948 | PS-ROU-02 | 1948 / 1948 |
| 1989 | PS-ROU-03 | 1989 / 1989 |
| 1992 | PS-ROU-04 | 1992 / 1992 |
| 2008 | PS-ROU-05 | 2007 / 2008 |
| 2016 | PS-ROU-06 | 2016 / 2016 |

All other rows have `structural_change=0` and an empty `structural_episode_id`. In particular, 2015 is a formal-change year but 2016 is the principal structural year; 2007 is an effective party-finance year but 2008 is the principal structural year. No structural ID is spread across non-principal process or operation years.

The output schema is exactly `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`, with 75 ordered rows for ROU, 1945–2019. Validation checks the schema, row count and order, binary flags, counts, sequential IDs, empty IDs on corresponding zero rows, structural IDs only in principal years, all 24 CCP dispositions, and the rule that each structural effective pair satisfies `end - start <= 2`.

**Validation result: PASS.** Automated assertions confirmed the exact schema, 75 ordered ROU rows, binary flags, 42/6 counts, sequential IDs, empty IDs on corresponding zero rows, the 24-event CCP disposition, reconciliation of all 20 non-CCP additions, and `end - start <= 2` for every structural effective pair.

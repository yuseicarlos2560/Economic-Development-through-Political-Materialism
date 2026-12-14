# France Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** This country file applies the revised
Mexico methodology in `docs/Coding_Protocol.md` §§3–4.1. Annual rows are merged into
`data_clean/regime_structural.csv`. No economic outcome, V-Dem, or Polity evidence
was used, and CHISOLS was not used.

## Result

- `RegimeChange = 1` in **24 country-years**.
- `StructuralChange = 1` in **1958, 1988, and 2009 only**, for **PS-FRA-01**,
  **PS-FRA-02**, and **PS-FRA-03**, respectively.
- CCP records **two new constitutions and 17 amendment years**. Twelve amendment
  years qualify through their constitutional content and five are excluded. The
  excluded CCP year 2003 nevertheless has `RegimeChange = 1` because a separate
  national party-aid statute qualifies.
- The former conditional 1986–88 episode is **resolved and accepted**. Law 88-227
  established annual state support and continuing accounting obligations for
  permanent political parties, not merely candidate reimbursement.
- The annual deliverable is `data_clean/regime_structural.csv`; it contains all 75 years.

## Source register

**S1 and S2 were screened for every row.** S1 supplies the complete CCP event and
non-event chronology; S2 was read with `convert_categoricals=False` and supplies
candidate content fields. The legal texts and institutional records below decide
content and operative effect. In particular, sparse or changed CCP content fields
are not treated as proof that an amendment lacked a qualifying component.

- **S1 — Comparative Constitutions Project, Chronology v6:** local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`, France rows, 1945–2019;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S2 — Comparative Constitutions Project, Content v3:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, France event rows;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — Ordinance 45-1836 of 17 August 1945**, referendum and Constituent
  Assembly, primary-text reproduction:
  https://mjp.univ-perp.fr/france/co1944-5.htm; National Assembly institutional
  record: https://www.assemblee-nationale.fr/dyn/histoire-et-patrimoine/deuxieme-guerre-mondiale/gouvernement-provisoire-de-la-republique-francaise-et-restauration-de-la-legalite-republicaine
- **S4 — Conseil constitutionnel, 1946 Constitution and 1954 constitutional law:**
  https://www.conseil-constitutionnel.fr/les-constitutions-dans-l-histoire/constitution-de-1946-ive-republique
- **S5 — National Assembly, official 1951 electoral-law record:**
  https://www.assemblee-nationale.fr/histoire/suffrage_universel/loi_9mai1951.pdf
- **S6 — National Assembly, 1954 revision:** strengthened Conseil de la République,
  parliamentary shuttle, investiture, censure, and dissolution:
  https://www.assemblee-nationale.fr/dyn/histoire-et-patrimoine/quatrieme-republique/la-loi-de-revision-constitutionnelle-de-1954
- **S7 — Légifrance, Constitution of 4 October 1958:**
  https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356/; Élysée institutional
  history: https://www.elysee.fr/en/french-presidency/constitution-of-4-october-1958
- **S8 — Légifrance, Ordinance 58-945 of 13 October 1958, election of deputies:**
  https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000517357; National Assembly,
  Fifth Republic legislatures and operative electoral systems:
  https://www.assemblee-nationale.fr/histoire/leg5repnew.asp
- **S9 — Conseil constitutionnel, Law 62-1292 of 6 November 1962:**
  https://www.conseil-constitutionnel.fr/les-revisions-constitutionnelles/loi-n-62-1292-du-6-novembre-1962
- **S10 — Conseil constitutionnel, authoritative constitutional-revision chronology
  and full revision records:** https://www.conseil-constitutionnel.fr/la-constitution/quand-la-constitution-a-t-elle-ete-modifiee
- **S11 — Légifrance, Law 74-631 of 5 July 1974**, voting age 18:
  https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000700039
- **S12 — Conseil constitutionnel, Decision 71-44 DC**, effective constitutional
  review: https://www.conseil-constitutionnel.fr/en/decision/1971/7144DC.htm
- **S13 — Légifrance, Law 85-690 of 10 July 1985**, departmental party-list PR:
  https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000317296
- **S14 — Légifrance, Law 86-825 of 11 July 1986**, restoration of single-member
  two-round election: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000317536/
- **S15 — Légifrance, Law 88-227 of 11 March 1988**, especially original Articles
  7–11: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000321646; original
  version with effective dates: https://www.lexbase.fr/texte-de-loi/127281852-autre-version
- **S16 — Senate, 1989 implementation review of the 1988 finance laws:**
  https://www.senat.fr/rap/1989-1990/i1989_1990_0048.pdf; Vie publique, permanent
  party activity distinguished from campaign reimbursement:
  https://www.vie-publique.fr/fiches/24004-comment-fonctionne-le-financement-des-partis-politiques;
  Senate, recurring party-aid mechanism:
  https://www.senat.fr/connaitre-le-senat/role-et-fonctionnement/le-financement-de-la-vie-politique.html
- **S17 — Légifrance, Law 90-55 of 15 January 1990:**
  https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000341734; Conseil
  constitutionnel, Decision 89-271 DC on party financing:
  https://www.conseil-constitutionnel.fr/decision/1990/89271DC.htm
- **S18 — Légifrance, Law 2003-327 of 11 April 2003**, national public aid to
  parties: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000400185; Senate
  legislative review: https://www.senat.fr/rap/l02-192/l02-192_mono.html
- **S19 — Conseil constitutionnel, Constitutional Law 2008-724 of 23 July 2008:**
  https://www.conseil-constitutionnel.fr/les-revisions-constitutionnelles/loi-constitutionnelle-n-2008-724-du-23-juillet-2008
- **S20 — National Assembly, 2009 implementation of opposition/minority rights and
  shared agenda:** https://www.assemblee-nationale.fr/14/rapports/r2381.asp; organic
  QPC law reviewed in Decision 2009-595 DC:
  https://www.conseil-constitutionnel.fr/decision/2009/2009595DC.htm
- **S21 — Légifrance, Organic Law 2014-125 of 14 February 2014**, incompatibilities
  with national parliamentary mandates: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000028600521
- **S22 — Légifrance, Law 2017-1339 of 15 September 2017**, national party and
  campaign financing: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000035567974/

## 1. Revised RegimeChange rule applied to France

A formal event qualifies only when its content directly changes national political
access or authority. Constitutional status is neither necessary nor sufficient.
Thus major national electoral, permanent-party-financing, and constitutional-review
statutes supplement CCP. Routine session dates, constituency administration,
territorial devolution, treaty implementation, rights or policy provisions, and
technical changes do not qualify without a substantive national political component.
Multiple acts in one year receive one sequential annual ID.

## 2. Accepted formal-event ledger

For CCP events, the source pairs are S1+S2 plus the cited primary legal source. For
non-CCP additions, S1 records the non-event year and S2 supplies no amendment event;
the official/primary statute establishes the addition.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-FRA-01 | 1945 | Non-event | Ordinance 45-1836 organized the national referendum and direct election of a Constituent Assembly, ending the provisional consultative arrangement and conferring constituent authority | S1, S2, S3 |
| RC-FRA-02 | 1946 | New | New Constitution: national suffrage, selection and tenure of the Assembly and Conseil de la République, presidential selection, executive responsibility, censure, dissolution, and constitutional adjudication | S1, S2, S4 |
| RC-FRA-03 | 1951 | Non-event | National Assembly selection changed through the *apparentements* law and its list-alliance/seat-allocation rules; this is a selection-rule change, not merely resulting seat arithmetic | S1, S2, S5 |
| RC-FRA-04 | 1954 | Amendment | Revised Articles 7, 9, 12, 14, 20, 22, 45, 49, 50, and 52: emergency declaration, second-chamber legislative power, investiture, censure, immunity, and dissolution | S1, S2, S4, S6 |
| RC-FRA-05 | 1958 | New | New Constitution reorganized national executive/legislative selection, authority, responsibility, emergency powers, and adjudication; Ordinance 58-945 supplied direct single-member territorial election of deputies | S1, S2, S7, S8 |
| RC-FRA-06 | 1962 | Amendment | Article 7 replaced indirect presidential selection with direct universal suffrage | S1, S2, S9, S10 |
| RC-FRA-07 | 1974 | Amendment | Article 61 gave 60 deputies or 60 senators access to constitutional review; Law 74-631 independently lowered national voting age to 18 | S1, S2, S10, S11 |
| RC-FRA-08 | 1976 | Amendment | Article 7 added binding rules for death or incapacity of presidential candidates and resulting election succession | S1, S2, S10 |
| RC-FRA-09 | 1985 | Non-event | Law 85-690 replaced single-member election with departmental party-list proportional election of the national legislature | S1, S2, S13 |
| RC-FRA-10 | 1986 | Non-event | Law 86-825 restored single-member, two-round territorial election of deputies | S1, S2, S14 |
| RC-FRA-11 | 1988 | Non-event | Law 88-227 gave parties legal personality and created recurring public aid, parliamentary-affiliation declarations, annual certified accounts, and eligibility sanctions for permanent national party organizations | S1, S2, S15, S16 |
| RC-FRA-12 | 1990 | Non-event | Law 90-55 substantively recast national party financing, including vote-based and parliamentary fractions, financing associations, and national campaign-competition rules | S1, S2, S17 |
| RC-FRA-13 | 1992 | Amendment | Among mixed EU/language provisions, new Article 61-1 allowed 60 deputies or senators to refer international commitments to constitutional review | S1, S2, S10 |
| RC-FRA-14 | 1993 | Amendment | July revision reorganized the Conseil supérieur de la magistrature and created the Cour de justice de la République for ministerial responsibility; November asylum provision adds no separate annual event | S1, S2, S10 |
| RC-FRA-15 | 1995 | Amendment | Single parliamentary session, expanded Article 11 referendum competence, and changed parliamentary inviolability directly alter national legislative and referendum authority | S1, S2, S10 |
| RC-FRA-16 | 1996 | Amendment | Articles 34-1 and 47-1 created social-security financing acts and a national parliamentary vote on revenue forecasts and expenditure objectives; this is legislative fiscal authority, not social-policy coding | S1, S2, S10 |
| RC-FRA-17 | 1999 | Amendment | The 8 July parity revision directly changed equal access of women and men to national electoral mandates; EU/ICC revisions are collapsed into the same annual event | S1, S2, S10 |
| RC-FRA-18 | 2000 | Amendment | Article 6 reduced presidential tenure from seven to five years | S1, S2, S10 |
| RC-FRA-19 | 2003 | Amendment excluded; statute accepted | Constitutional revisions themselves are excluded below, but Law 2003-327 changed eligibility and allocation of recurring national public aid to parties | S1, S2, S18 |
| RC-FRA-20 | 2007 | Amendment | Title IX revision rewrote Articles 67–68 on presidential criminal responsibility, temporary incapacity, impeachment, and removal | S1, S2, S10 |
| RC-FRA-21 | 2008 | Amendment | February Lisbon revision strengthened parliamentary EU authority; July Law 2008-724 changed presidential term limits, referendum initiative, emergency review, appointments, military authorization, parliamentary agenda/scrutiny, opposition rights, and constitutional adjudication | S1, S2, S10, S19 |
| RC-FRA-22 | 2009 | Non-event | Organic Law 2009-1523 created the general QPC referral, screening, transmission, and decision mechanism implementing Article 61-1; it is a new general adjudication rule, not a dated transition provision | S1, S2, S20 |
| RC-FRA-23 | 2014 | Non-event | Organic Law 2014-125 directly changed incompatibilities and tenure conditions of national deputies and senators, although the incompatible executive offices are local | S1, S2, S21 |
| RC-FRA-24 | 2017 | Non-event | Law 2017-1339 changed financing, donation, loan, and accounting rules governing national parties and electoral competition | S1, S2, S22 |

All other years have `regime_change = 0`.

## 3. CCP amendment-year coverage: accepted or explicitly excluded

| CCP year | Determination and legal reason |
|---|---|
| 1954 | **Accepted — RC-FRA-04:** national legislative, executive-accountability, immunity, emergency, and dissolution rules |
| 1960 | **Excluded:** relations with former African colonies and the Community; no direct change in national political access or authority |
| 1962 | **Accepted — RC-FRA-06:** direct presidential election |
| 1963 | **Excluded:** Article 28 changed only opening and closing dates of ordinary parliamentary sessions; ordinary procedure without a new national authority or check |
| 1974 | **Accepted — RC-FRA-07:** parliamentary standing to obtain constitutional review; separate national voting-age statute in same year |
| 1976 | **Accepted — RC-FRA-08:** presidential-candidate death/incapacity and succession rules |
| 1992 | **Accepted — RC-FRA-13:** parliamentary referral of international commitments for constitutional review; language, EU-ratification, and territorial components alone would not qualify |
| 1993 | **Accepted — RC-FRA-14:** judicial-governance and ministerial-accountability revision; asylum-only November revision does not independently qualify |
| 1995 | **Accepted — RC-FRA-15:** referendum competence and parliamentary inviolability/organization |
| 1996 | **Accepted — RC-FRA-16:** new national social-security financing legislation and parliamentary fiscal authority |
| 1998 | **Excluded:** New Caledonia's territorial institutions and progressive transfers; subnational-only under the national-scope rule |
| 1999 | **Accepted — RC-FRA-17:** equal access of women and men to national electoral mandates; one annual collapse for all three revisions |
| 2000 | **Accepted — RC-FRA-18:** presidential term length |
| 2003 | **CCP amendments excluded:** 25 March enabled the European arrest warrant and 28 March deepened territorial decentralization; neither directly changed national access/authority. Separate Law 2003-327 is accepted as RC-FRA-19 |
| 2005 | **Excluded:** EU treaty ratification provisions and incorporation of the Environmental Charter; no direct national political-access/authority change |
| 2007 | **Accepted — RC-FRA-20:** presidential responsibility/removal; New Caledonia electorate and death-penalty provisions alone would not qualify |
| 2008 | **Accepted — RC-FRA-21:** national executive, parliamentary, referendum, emergency, appointment, and adjudication rules |

This table accounts for **all 17 CCP amendment years**. The two CCP new
constitutions, 1946 and 1958, are accepted as RC-FRA-02 and RC-FRA-05.

## 4. Accepted StructuralChange episodes

### PS-FRA-01 — interval [1958,1958], principal panel year 1958

**Confidence: high.** This records a direction-mixed effective transformation:
stronger executive authority together with direct territorial representation. It
does not assert complete separation of powers or democratic completion.

- **Dimension (a), separation/concentration — formal anchors:** the 1958
  Constitution's executive powers, government appointment and responsibility,
  restricted censure, dissolution, and emergency provisions (S7).
- **Effective date and operative evidence:** the Constitution entered into force in
  October; the first National Assembly convened under the new order on 9 December
  and the new president was elected on 21 December 1958. These institutions actually
  displaced the Fourth Republic's operating executive–legislative arrangement (S7,
  S8). The January 1959 Debré government corroborates operation but does not move
  the date.
- **Dimension (b), independence of representation — formal anchor:** Ordinance
  58-945 replaced Fourth Republic party-list election with direct, single-member,
  two-round voting in territorial districts (S8).
- **Effective date and operative evidence:** voters elected the National Assembly
  in those districts on 23 and 30 November 1958, and the elected Assembly convened
  in December (S8). This is a change in the representative relationship, not a seat-
  share calculation.

Both dimensions were effective in 1958. Later alternation and the 1962 presidential
reform are not needed to establish the episode.

### PS-FRA-02 — interval [1986,1988], principal panel year 1988

**Confidence: medium-high.** The prior conditional status is removed because the
permanent-organizational-integration test is satisfied.

- **Dimension (b), independence of representation — formal anchor:** Law 85-690
  substituted departmental party-list PR for single-member territorial constituencies
  (S13).
- **Effective date and operative evidence:** the 16 March 1986 election was actually
  conducted under that list system and returned the legislature (S8, S13). This is
  the displacement of direct single-member representation, not proportional seat
  arithmetic. Law 86-825 restored single-member districts, operative in June 1988;
  that reversal is also recorded, but is not treated as a second dimension.
- **Dimension (c), party–state relationship — formal anchor:** original Articles
  7–11 of Law 88-227 gave parties legal personality, authorized annual budgetary
  aid, allocated it according to parliamentarians' declarations of party attachment,
  required annual certified accounts, and attached future aid eligibility to those
  accounts (S15).
- **Effective date and operative evidence:** Articles 7–11 took effect on 12 March
  1988. Article 9 expressly supplied a post-dissolution declaration procedure after
  the June 1988 election, and the Senate's 1989 implementation review records the
  operating state-aid and annual-accounting mechanism (S15, S16).
- **Durable-integration finding:** the beneficiaries are continuing parties and
  political groups, aid recurs through annual finance laws, and continuing party
  accounts are certified and published. Vie publique explicitly distinguishes this
  support for parties' permanent expenses from pre-existing candidate reimbursement
  (S16). The test is therefore resolved affirmatively. Direction is mixed: parties
  became durably integrated into a rule-based public financing regime while private
  and discretionary funding was constrained.

The effective years satisfy `1988 - 1986 = 2`. The second dimension became
effective in **1988**, the principal panel year. Later elections and alternation
are corroboration only.

### PS-FRA-03 — interval [2008,2009], principal panel year 2009

**Confidence: high.** The episode combines a self-executing constraint on executive
continuity with separately implemented parliamentary checking capacity.

- **Dimension (d), control of rulers — formal anchor:** Article 3 of Law 2008-724
  inserted “Nul ne peut exercer plus de deux mandats consécutifs” into Article 6
  (S19).
- **Effective date and operative evidence:** Article 3 was not among the provisions
  deferred by Article 46. It therefore took binding effect on promulgation, 23 July
  2008, and immediately removed the legal capacity to serve more than two
  consecutive presidential terms. No third-term attempt or election outcome is used
  as evidence. This self-executing prohibition differs from a mechanism requiring
  later implementing appointments or procedure.
- **Dimension (a), separation/checking — formal anchors:** revised Articles 24, 35,
  42–51-2 and 47-2 concern parliamentary evaluation, shared agenda-setting,
  opposition/minority rights, scrutiny, military authorization, and audit support
  (S19).
- **Effective date and operative evidence:** Article 46(II) made the central
  parliamentary provisions effective on **1 March 2009**. The Assembly then amended
  its standing orders on 27 May 2009 to define opposition/minority groups and operate
  the shared agenda and specific opposition rights (S20). These institutional acts
  demonstrate changed capacity, rather than merely invoking the constitutional text.

The effective years satisfy `2009 - 2008 = 1`; **2009** is the year the second
qualifying dimension became effective. QPC operation in 2010 strengthens dimension
(a) but neither supplies a new dimension nor moves the threshold date.

## 5. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1946 | Referendum, Constituent Assembly, restored multiparty electoral order, and 1946 Constitution | The Liberation party/electoral restoration was already operating before the 1946 settlement; 1945 supplies formal access/constituent change and 1946 a new interinstitutional arrangement. No two new effective dimensions are independently established within the coded 1945–46 process |
| 1951–1954 | *Apparentements*, stronger second chamber, investiture/censure changes | 1951 changes list competition but does not eliminate direct territorial representation; 1954 remains dimension (a). No qualifying pair |
| 1958–1962 | 1958 transformation and direct presidential election | PS-FRA-01 is not repeated. Direct presidential election changes access/control, but no second new dimension effective by 1962 is demonstrated |
| 1963 | Parliamentary session dates | Ordinary procedure; no structural dimension |
| 1971–1976 | Decision 71-44 DC, 1974 parliamentary referrals, voting age, presidential succession | Review changes repeatedly strengthen dimension (a); franchise access is not automatically (b), and a succession rule is not relabelled new control under (d) (S11, S12) |
| 1981 | Presidential and legislative alternation | Operation of existing competitive institutions; corroboration only |
| 1985–1988 | PR election, restoration of districts, permanent party finance | **Accepted as PS-FRA-02**, not a separate rejection; proportional seat effects alone are not dimension (b), but displacement/restoration of direct single-member territorial representation is |
| 1990–1993 | Party-finance revision, treaty review, CSM/CJR reform | 1990 repeats party integration under (c); constitutional review and judicial/checking reforms remain (a). Effective endpoints also fail a defensible two-dimension three-year window |
| 1993–1996 | Judicial/ministerial accountability, referendum/session/immunity, social-security financing acts | Checking, accountability, and legislative authority variants do not establish two distinct effective dimensions; CJR and CSM effects are not duplicated as (a)+(d) by relabelling |
| 1999–2003 | Parity, presidential term reduction, party-aid eligibility | Parity expands candidacy access without establishing independence from party leadership; 2000 supplies (d) only and 2003 repeats (c), outside a qualifying pair with 2000 |
| 2007–2008 | Presidential incapacity/removal, term limit, parliamentary reform | 2007 removal rules were not newly operative through an institutional removal; routine operation cannot establish change. The accepted episode instead uses self-executing 2008 (d) and operative 2009 (a) |
| 2008–2010 | PS-FRA-03 and QPC implementation | QPC is additional dimension-(a) evidence and persistence; it does not generate another episode |
| 2014–2017 | Parliamentary/local-executive incompatibility and party-finance revision | 2014 incompatibility became operative in 2017 but does not by itself establish independent national representation; 2017 repeats (c). No second distinct dimension |

All remaining windows have at most one supported dimension or lack operative
implementation. Elections, parliamentary resistance, court decisions, and
alternation under existing rules were not converted into new structural events.

## 6. Annual construction and interpretation

`data_clean/regime_structural.csv` contains exactly 75 rows, 1945–2019 inclusive:

- `regime_change = 1` for the 24 ledger years, otherwise 0;
- `structural_change = 1` only in 1958, 1988, and 2009;
- `regime_event_id` carries the annual RC-FRA ID and is empty in zero years;
- `structural_episode_id` appears only in the three principal threshold years.

The formal series measures changes in national political rules. The structural
series measures effective two-dimension transformations within three calendar
years. Neither is a democracy score, and no structural persistence year is coded
repeatedly.

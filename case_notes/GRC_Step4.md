# Greece Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status:** calibration pending user review. The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel.
`StructuralChange` is the episode-level label for the panel's `power_structure`
variable. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

## 1. Continuity and legal baseline

`GRC` denotes one continuous Greek state throughout 1945–2019. The starting legal
baseline is the restored 1864/1911 monarchical constitutional order, as modified by
the post-occupation settlement. The 1952 Constitution, the 1967 coup instruments,
the junta texts of 1968 and 1973, the partial restoration of the 1952 Constitution
in 1974, the 1975 republican Constitution, and its later revisions are successive
legal orders or events within this same country series. They do not create new panel
countries.

Formal promulgation and effective operation are kept separate. This matters most for
the junta: its constitutions were formally issued but only partially implemented.
The 1967 suspension and concentration of authority were nevertheless immediately
operative. Conversely, the 1973 presidential-selection arrangements did not operate
normally before the regime collapsed.

## 2. Results

- `regime_change = 1` in **34 country-years**.
- `structural_change = 1` in **5 principal years**: **1947, 1967, 1974, 1985, 1998**.
- Accepted structural episodes:
  - **PS-GRC-01 [1946,1947]**, principal **1947**, effective pair **(a) 1946 + (b) 1947**;
  - **PS-GRC-02 [1967,1967]**, principal **1967**, effective pair **(a) 1967 + (b) 1967**;
  - **PS-GRC-03 [1974,1975]**, principal **1974**, effective pair **(a) 1974 + (b) 1974**;
  - **PS-GRC-04 [1982,1986]**, principal **1985**, effective pair **(c) 1984 + (b) 1985**;
  - **PS-GRC-05 [1996,1998]**, principal **1998**, effective pair **(c) 1997 + (a) 1998**.
- Every effective pair satisfies `end - start <= 2`. The process intervals for
  PS-GRC-03 and PS-GRC-04 extend beyond the effective pair to preserve consolidation
  and an alternative robustness endpoint; they do not create additional panel ones.

The review-sensitive judgments are PS-GRC-01's treatment of the 1946 Parliament as a
reconstituted national legislature, PS-GRC-04's pairing of durable party finance with
closed lists, and PS-GRC-05's pairing of replacement permanent party finance with the
operative Ombudsman. Their alternatives are stated below.

## 3. Source register

- **S1 — Comparative Constitutions Project, Chronology v6:**
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`, Greece rows, 1945–2019; project site
  https://comparativeconstitutionsproject.org/. This supplies candidate chronology and
  CCP event IDs, not substantive acceptance.
- **S2 — CCP constitutional content v3:**
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, read with
  `pandas.read_stata(..., convert_categoricals=False)`; project site
  https://comparativeconstitutionsproject.org/. Greece has 75 in-window rows;
  early content fields are too sparse to substitute for legal texts.
- **S3 — Hellenic Parliament, constitutional history:**
  https://www.hellenicparliament.gr/vouli-ton-ellinon/to-politevma/syntagmatiki-istoria/
  . Used for the unsuccessful 1948 process, the 1952 order, the junta texts' limited
  implementation, the 1974 restoration, and the 1975/1986/2001/2008/2019 revisions.
- **S4 — Hellenic Parliament, official 1952 Constitution (FEK A 1):**
  https://www.hellenicparliament.gr/UserFiles/f3c70a23-7696-49db-9148-f24dce6a27c8/syn16.pdf
- **S5 — Hellenic Parliament, official English Constitution and revision record:**
  https://www.hellenicparliament.gr/UserFiles/f3c70a23-7696-49db-9148-f24dce6a27c8/THE%20CONSTITUTION%20OF%20GREECE.pdf
- **S6 — National Printing House, official FEK PDF service:**
  https://api.et.gr/apiFEK/1/YEAR/ISSUE/pdf (replace `YEAR` and `ISSUE`). Direct examples
  include [AN 1020/1946, A 108](https://api.et.gr/apiFEK/1/1946/108/pdf),
  [CL 509/1947, A 293](https://api.et.gr/apiFEK/1/1947/293/pdf),
  [Law 1878/1951, A 205](https://api.et.gr/apiFEK/1/1951/205/pdf),
  [Law 2159/1952, A 177](https://api.et.gr/apiFEK/1/1952/177/pdf),
  [Law 2800/1954, A 23](https://api.et.gr/apiFEK/1/1954/23/pdf),
  [Law 3457/1955, A 340](https://api.et.gr/apiFEK/1/1955/340/pdf),
  [RD 280, A 58/1967](https://api.et.gr/apiFEK/1/1967/58/pdf),
  [Constitutional Act A, A 66/1967](https://api.et.gr/apiFEK/1/1967/66/pdf),
  [1968 Constitution, A 267](https://api.et.gr/apiFEK/1/1968/267/pdf),
  [1973 revision, A 266](https://api.et.gr/apiFEK/1/1973/266/pdf),
  [1975 Constitution, A 111](https://api.et.gr/apiFEK/1/1975/111/pdf),
  [Law 345/1976, A 141](https://api.et.gr/apiFEK/1/1976/141/pdf),
  [Law 626/1977, A 185](https://api.et.gr/apiFEK/1/1977/185/pdf),
  [Law 1303/1982, A 136](https://api.et.gr/apiFEK/1/1982/136/pdf),
  [Law 1443/1984, A 73](https://api.et.gr/apiFEK/1/1984/73/pdf),
  [1986 revision, A 23](https://api.et.gr/apiFEK/1/1986/23/pdf),
  [Law 1847/1989, A 105](https://api.et.gr/apiFEK/1/1989/105/pdf),
  [Law 1907/1990, A 163](https://api.et.gr/apiFEK/1/1990/163/pdf),
  [Law 2429/1996, A 155](https://api.et.gr/apiFEK/1/1996/155/pdf),
  [Law 2477/1997, A 59](https://api.et.gr/apiFEK/1/1997/59/pdf),
  [Law 3023/2002, A 146](https://api.et.gr/apiFEK/1/2002/146/pdf),
  [Law 3231/2004, A 45](https://api.et.gr/apiFEK/1/2004/45/pdf),
  [Law 3636/2008, A 11](https://api.et.gr/apiFEK/1/2008/11/pdf),
  [Law 3871/2010, A 141](https://api.et.gr/apiFEK/1/2010/141/pdf),
  [Law 4304/2014, A 234](https://api.et.gr/apiFEK/1/2014/234/pdf),
  [Law 4406/2016, A 133](https://api.et.gr/apiFEK/1/2016/133/pdf),
  [Law 4472/2017, A 74](https://api.et.gr/apiFEK/1/2017/74/pdf), and
  [2019 revision, A 211](https://api.et.gr/apiFEK/1/2019/211/pdf).
- **S7 — Syntagma Watch, legal analysis of the 1967–1974 constitutional acts:**
  https://www.syntagmawatch.gr/trending-issues/diktatoria-ton-syntagmatarxon-oi-syntagmatikoi-peiramatismoi-1967-1974/
  . Used with the FEK texts for suspensions, cabinet legislative/constituent authority,
  partial implementation, appointed institutions, and repeal.
- **S8 — Primary-text reproduction of Legislative Decree 59/1974:**
  https://el.wikisource.org/wiki/%CE%9D%CE%BF%CE%BC%CE%BF%CE%B8%CE%B5%CF%84%CE%B9%CE%BA%CF%8C_%CE%94%CE%B9%CE%AC%CF%84%CE%B1%CE%B3%CE%BC%CE%B1_59/1974
  . Its repeal clause says “509/1948”; the official act screened here is CL 509/1947,
  FEK A 293. The discrepancy is documented rather than silently harmonized.
- **S9 — European Commission of Human Rights, *Denmark v. Greece* material:**
  http://www.echr.coe.int/documents/d/echr/Denmark_v_Greece_I . Used as institutional
  corroboration for party/opposition restrictions and junta practice.
- **S10 — Primary-text electoral-law reproductions:**
  [Law 1847/1989](https://www.e-nomothesia.gr/kat-bouli-bouleutes/nomos-1847-1989-phek-105a-27-4-1989.html),
  [Law 3231/2004](http://www.dsanet.gr/Epikairothta/Nomothesia/n3231_04.htm),
  [Law 3636/2008](https://www.e-nomothesia.gr/kat-bouli-bouleutes/ekloges/n-3636-2008.html), and
  [Law 4406/2016](https://www.e-nomothesia.gr/kat-bouli-bouleutes/nomos-4406-2016.html).
- **S11 — Law 1443/1984 text and FEK record:**
  https://www.e-nomothesia.gr/kat-bouli-bouleutes/n-1443-1984.html
- **S12 — Ministry of Interior, official history and payment record for party finance:**
  https://www.ypes.gr/ypomnima-ypoyrgoy-esoterikon-k-tasoy-giannitsi-sti-synedriasi-tis-epitropis-thesmon-kai-diafaneias-tis-voylis-gia-tin-chrimatodotisi-ton-kommaton/
  . Establishes first annual ordinary financing in 1984, implementing decision
  92479/28 December 1984 (FEK B 2), the 1996 replacement and research/training support,
  the 2002 replacement, and actual subsequent payments.
- **S13 — Hellenic Parliament Scientific Service, report on Law 3023/2002:**
  https://www.hellenicparliament.gr/UserFiles/7b24652e-78eb-4807-9d68-e9a5d4576eff/X-XRHMACOM-EPIS.pdf
- **S14 — OECD, *Financing Democracy / Integrity in Political Finance in Greece*:**
  https://www.oecd.org/en/publications/integrity-in-political-finance-in-greece_9789264303768-en/full-report/component-7.html
  . Secondary corroboration for durable financing, disclosure, and audit arrangements.
- **S15 — Ministry of Justice, Code of the Supreme Special Court:**
  https://ministryofjustice.gr/wp-content/uploads/2019/10/%CE%9A%CF%8E%CE%B4%CE%B9%CE%BA%CE%B1%CF%82-%CF%84%CE%BF%CF%85-%CE%91%CE%BD%CF%89%CF%84%CE%AC%CF%84%CE%BF%CF%85-%CE%95%CE%B9%CE%B4%CE%B9%CE%BA%CE%BF%CF%8D-%CE%94%CE%B9%CE%BA%CE%B1%CF%83%CF%84%CE%B7%CF%81%CE%AF%CE%BF%CF%85.pdf
  . Records ratification by Law 345/1976, FEK A 141, entry into force on 10 July 1976,
  composition, election/referendum jurisdiction, and Article 100 review.
- **S16 — Greek Ombudsman, official reproduction of PD 273/1997:**
  https://old.synigoros.gr/?i=stp.en.pd273 . Used for the institution's investigative
  and mediation authority under Law 2477/1997.
- **S17 — Greek Ombudsman, Annual Report 2017 (institution report hosted by IOI):**
  https://www.theioi.org/downloads/3metq/Greek%20Ombudsman%20Office%20Annual%20Report%202017.pdf
  . Records establishment/operation from 1 October 1998 and actual complaint work.
- **S18 — Equinet, Greek Ombudsman institutional profile:**
  https://equineteurope.org/wp-content/uploads/2011/01/PROFILE_GO_GR.pdf . Corroborates
  the 1 October 1998 start and cases handled.
- **S19 — Hellenic Parliament Parliamentary Budget Office, official 2014 publication:**
  https://www.hellenicparliament.gr/userfiles/ebooks/ekdoseis/2014_FISCAL-ADJUSMENT/index.html
  . Identifies Law 3871/2010 and the Standing Orders as its basis and describes its
  reports to the Speaker and parliamentary committees.
- **S20 — Law 3871/2010 consolidated legal text:**
  https://www.kodiko.gr/nomothesia/document/132210/nomos-3871-2010
- **S21 — Law 4472/2017, Article 41 primary-text reproduction:**
  https://logistis.gr/nomothesia/arthro-41-tropopoiiseis-tou-arthrou-16-tou-n-3023-2002-n-4472-2017-syntaxiodotikes-diataxeis-dimosiou-kai-tropopoiisi-diataxeon-tou-n-4387-2016-metra-efarmogis-ton-dimosionomikon-s/
  . Adds annual balance sheets, special election reports, and ten-year record retention
  for parties receiving regular state finance.
- **S22 — National Council for Radio and Television, official institutional history:**
  https://www.esr.gr/information/ . Screened for the 1989 candidate; its creation alone
  did not demonstrate the required transfer of national political checking authority.
- **S23 — Hellenic Parliament, official election results:**
  https://www.hellenicparliament.gr/en/vouli-ton-ellinon/to-politevma/ekloges/eklogika-apotelesmata-new/
  . Used only to establish that elections and reconstituted parliaments operated.
- **S24 — Yale Hellenic Studies, national electoral returns database description:**
  https://macmillan.yale.edu/hellenic/hellenic-studies-program-18 . Identifies 1985 as
  the exceptional closed-list election in the 1974–2000 sequence.
- **S25 — D. Tsiampouris, legal-historical review of Greek electoral systems:**
  https://www.constitutionalism.gr/o-choros-ton-ellinikon-eklogikon-systimaton/ . Used
  with official acts to cross-check the complete national sequence, including AN
  1020/1946, AN 1398/1950, Laws 1878/1951, 2228/1952, 2800/1954, 3457/1955,
  3822/1958, 4173/1961, 4322/1963, DL 65/1974, and Laws 626/1977, 1516/1985,
  1847/1989, 1907/1990, 3231/2004, 3636/2008, and 4406/2016.
- **S26 — University of Athens, study of postal voting and national voting age:**
  https://pergamos.lib.uoa.gr/uoa/dl/object/3459643/file.pdf . Corroborates Law
  1224/1981's reduction of the voting age to 18 and Law 4406/2016's reduction to 17.
- **S27 — Law 4648/2019 primary-text reproduction:**
  https://www.e-nomothesia.gr/kat-bouli-bouleutes/nomos-4648-2019-phek-205a-16-12-2019.html
- **S28 — Hellenic Parliament official proceedings, historical statement on the 1946
  Revisionary Parliament:**
  https://www.hellenicparliament.gr/UserFiles/a08fc2dd-61a9-4a83-b09a-09f4c564609d/SYN040601.pdf

## 4. National-scope application

A formal act is accepted only for a direct substantive national rule: national voting
or candidacy, party legal status or competition, permanent public party finance,
selection or composition of national officers, national emergency/decree authority,
or checks among national institutions. A mixed act qualifies through such a component;
local government, ordinary administration, economic policy, rights without a direct
national political rule, and technical electoral codification do not.

All national electoral-system replacements in the accepted ledger directly govern the
selection of the legislature. Their formal status does not imply a structural
representation effect: seat bonuses, apportionment, and PR arithmetic are separately
screened under dimension (b), and many are rejected there.

For non-CCP rows, CCP records no qualifying constitutional event in that year. The
positive code rests on the separately identified statute, decree, or parliamentary
instrument. Multiple qualifying acts in one year are collapsed to one annual event.

## 5. Accepted formal-event ledger

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-GRC-01 | 1946 | amendment; accepted through separate statute | AN 1020/1946, FEK A 108/2 March: national parliamentary electoral rules for the post-occupation election | S1, S6, S25 |
| RC-GRC-02 | 1947 | amendment; accepted through separate statute | Compulsory Law 509/1947, FEK A 293: exclusion of communist organizations and national state-security/party-competition rules | S1, S6, S8, S9 |
| RC-GRC-03 | 1951 | non-event | Law 1878/1951, FEK A 205/28 July: replacement national electoral system and thresholds for seat allocations | S1, S6, S25 |
| RC-GRC-04 | 1952 | new | 1952 Constitution, FEK A 1; Law 2159/1952, FEK A 177/2 July, establishing women's national voting and candidacy rights; Law 2228/1952 restoring a majoritarian parliamentary-selection system | S1, S3, S4, S6, S25 |
| RC-GRC-05 | 1954 | non-event | Law 2800/1954, FEK A 23: replacement pure-majoritarian national electoral rules and broad constituencies | S1, S6, S25 |
| RC-GRC-06 | 1955 | non-event | Law 3457/1955, FEK A 340/22 December: replacement three-stage national parliamentary-selection system | S1, S6, S25 |
| RC-GRC-07 | 1958 | non-event | Law 3822/1958, FEK A 45/31 March: replacement reinforced-PR national electoral system | S1, S6, S25 |
| RC-GRC-08 | 1961 | non-event | Law 4173/1961, FEK A 104/27 June: changed national seat-allocation and party/coalition threshold rules | S1, S6, S25 |
| RC-GRC-09 | 1963 | non-event | Law 4322/1963, FEK A 104/11 September: amended national parliamentary-selection/allocation rules | S1, S6, S25 |
| RC-GRC-10 | 1967 | non-event; accepted through coup acts | Royal Decree 280, FEK A 58/21 April: siege and constitutional suspensions; Constitutional Act A, FEK A 66/6 May: cabinet appropriation of constituent and legislative authority; related coup acts collapse here | S1, S6, S7, S9 |
| RC-GRC-11 | 1968 | new | Junta Constitution, FEK A 267/15 November: replacement national constitutional order, including national executive, legislature, and judiciary | S1, S3, S6, S7 |
| RC-GRC-12 | 1973 | amendment | Revised junta Constitution, FEK A 266/19 August: republic, strong directly selected presidency, appointed members, and altered national authority | S1, S3, S6, S7 |
| RC-GRC-13 | 1974 | reinstated | Constitutional Act of 1 August restoring most of the 1952 Constitution except monarchy provisions; DL 59/1974 of 23 September legalizing/reactivating parties; DL 65/1974 national electoral rules; December institutional referendum | S1, S3, S7, S8, S23, S25 |
| RC-GRC-14 | 1975 | new | Republican Constitution, FEK A 111, effective 11 June: selection and authority of national executive, legislature, and courts | S1, S3, S5, S6 |
| RC-GRC-15 | 1976 | non-event | Law 345/1976, FEK A 141: Code of the Article 100 Supreme Special Court, including election/referendum adjudication and resolution of national constitutional conflicts | S1, S6, S15 |
| RC-GRC-16 | 1977 | non-event | Law 626/1977, FEK A 185: voting age reduced to 20 and national electoral allocation amended | S1, S6, S25 |
| RC-GRC-17 | 1981 | non-event | Law 1224/1981: national voting age reduced to 18; PD 895/1981 is treated as codification, not a second basis | S1, S6, S26 |
| RC-GRC-18 | 1982 | non-event | Law 1303/1982, FEK A 136: preference votes abolished and closed party lists established for national parliamentary selection | S1, S6, S24, S25 |
| RC-GRC-19 | 1984 | non-event | Law 1443/1984, FEK A 73/22 May: first annual state support for parties' operating and general expenses | S1, S6, S11, S12 |
| RC-GRC-20 | 1985 | non-event | Law 1516/1985, FEK A 20: replacement national electoral system used in June 1985 | S1, S6, S23, S25 |
| RC-GRC-21 | 1986 | amendment | Constitutional revision, FEK A 23: substantial curtailment and transfer of presidential governmental powers | S1, S3, S5, S6 |
| RC-GRC-22 | 1989 | non-event | Law 1847/1989, FEK A 105/27 April: simple PR and restoration of preference voting | S1, S6, S10, S25 |
| RC-GRC-23 | 1990 | non-event | Law 1907/1990, FEK A 163: reinforced PR and first statutory nationwide 3% exclusion threshold | S1, S6, S25 |
| RC-GRC-24 | 1996 | non-event | Law 2429/1996, FEK A 155: replacement permanent party-finance regime, distinguishing regular and election support and adding research/training support | S1, S6, S12, S14 |
| RC-GRC-25 | 1997 | non-event | Law 2477/1997, FEK A 59, and implementing PD 273: national Ombudsman with investigative and mediation authority | S1, S6, S16, S17 |
| RC-GRC-26 | 2001 | amendment | Constitutional revision covering parties, Parliament, judiciary, and constitutionally entrenched independent authorities | S1, S3, S5 |
| RC-GRC-27 | 2002 | non-event | Law 3023/2002, FEK A 146: replacement party-finance, legal-personality/registration, disclosure, and audit regime | S1, S6, S12, S13 |
| RC-GRC-28 | 2004 | non-event | Law 3231/2004, FEK A 45/11 February: replacement national electoral law and 40-seat bonus | S1, S6, S10, S25 |
| RC-GRC-29 | 2008 | amendment | Constitutional revision plus Law 3636/2008, FEK A 11/1 February: replacement electoral allocation and 50-seat bonus | S1, S3, S5, S6, S10, S25 |
| RC-GRC-30 | 2010 | non-event | New Standing Orders and Law 3871/2010, FEK A 141: Parliamentary Budget Office reporting to the Speaker and supplying budget-implementation reports to parliamentary committees | S1, S6, S19, S20 |
| RC-GRC-31 | 2014 | non-event | Law 4304/2014, FEK A 234/23 October: replacement finance, disclosure, and audit rules for parties and elected officials | S1, S6, S12, S14 |
| RC-GRC-32 | 2016 | non-event | Law 4406/2016, FEK A 133/26 July: simple PR and national voting age reduced to 17 | S1, S6, S10, S25, S26 |
| RC-GRC-33 | 2017 | non-event | Law 4472/2017, FEK A 74, Article 41: new annual financial statements, special election reports, and record-retention duties for regularly state-financed parties | S1, S6, S21 |
| RC-GRC-34 | 2019 | amendment | Constitutional revision, FEK A 211/24 December, including presidential election/dissolution, parliamentary inquiry and national institutional rules; Law 4648/2019, FEK A 205/16 December, on overseas national voting | S1, S3, S5, S6, S27 |

All other years have `regime_change = 0`. The 1993 election first used Law 1907/1990
in a general election, and the 2023 election first used Law 4406/2016's simple-PR
rules; neither later operation creates an additional formal event.

## 6. Complete CCP disposition

CCP records 15 actual events in the window. CCP non-event years remain eligible for
separate national statutes, as the ledger shows.

| CCP year / event ID | CCP type | Disposition |
|---|---|---|
| 1945 / 2340 | amendment | **Excluded.** No completed amendment or separate act with sufficiently verified qualifying national content was established; 1945 remains zero. |
| 1946 / 2341 | amendment | **Accepted through separate statute.** The positive year rests on AN 1020/1946; CCP's amendment label alone is not treated as legal-content proof. |
| 1947 / 2342 | amendment | **Accepted through separate statute.** CL 509/1947 supplies the qualifying party-exclusion/national-security content. |
| 1948 / 2343 | amendment | **Excluded.** The constitutional draft/revision process did not produce a completed new general political rule (S3). |
| 1949 / 2344 | amendment | **Excluded.** Constituent/revision procedure and transitional arrangements without a demonstrated completed qualifying rule. |
| 1950 / 2345 | amendment | **Excluded.** The election reused the 1946 electoral system; AN 1398/1950's special military polling arrangements are technical polling administration, without a new substantive selection or access rule (S25). |
| 1952 / 453 | new | **Accepted.** Official 1952 Constitution; separate Laws 2159 and 2228 are in the same annual event. |
| 1968 / 454 | new | **Accepted.** Formal junta Constitution, with implementation limitations reserved for structural coding. |
| 1973 / 455 | amendment | **Accepted.** Revised junta Constitution changed national selection and authority. |
| 1974 / 2346 | reinstated | **Accepted.** Partial 1952 restoration; separate party and electoral acts collapse into RC-GRC-13. |
| 1975 / 456 | new | **Accepted.** Republican Constitution. |
| 1986 / 1210 | amendment | **Accepted.** Presidential and interbranch authority changes. |
| 2001 / 457 | amendment | **Accepted.** National party, parliamentary, judicial, and independent-authority rules. |
| 2008 / 3772 | amendment | **Accepted.** Constitutional revision; separate electoral Law 3636 in the same annual event. |
| 2019 / 10226 | amendment | **Accepted.** Constitutional revision; separate overseas-voting Law 4648 in the same annual event. |

The **1967 CCP non-event** is separately accepted through RD 280 and Constitutional Act
A. No CCP event is left without an accepted or excluded disposition.

## 7. Additional non-CCP candidates and rejected formal acts

| Candidate/year | Determination |
|---|---|
| 1946 institutional referendum | Context for the restored monarchical order; RC-GRC-01 rests on the verified national electoral act, and no additional annual event is created. |
| 1950, AN 1398 | Special military polling stations; technical polling administration, while the underlying electoral system stayed unchanged. |
| 1963 constitutional proposal | Failed proposal, excluded. Law 4322/1963 independently qualifies. |
| 1964 and other ordinary elections/alternations | Operation or succession under existing rules; no new formal event. The 1964 election reused Law 4322/1963. |
| Law 3231/1955 | Tourism legislation, not the electoral act; Law 3457/1955 is the qualifying electoral law. |
| PD 895/1981 | Electoral codification; the substantive voting-age change is Law 1224/1981. |
| Law 1866/1989, NCRT | Created a broadcasting regulator, but the screened record did not establish a direct new allocation of national political authority or checking power; not used as a formal basis (S22). |
| 1993 general election | First general operation of Law 1907/1990, not another promulgation. |
| Law 2190/1994, ASEP | Civil-service selection/administration; not by itself a national political access or checking rule. |
| Annual party-finance appropriations | Implementation of existing mechanisms, not new general rules. |
| Law 3202/2003 | Primarily local elections/administration; no separately verified national component, so 2003 is zero. |
| Law 3434/2006, blank-ballot counting | No substantive change in national selection or access demonstrated; 2006 is zero. |
| PD 96/2007 and PD 26/2012 | Technical electoral codifications without a new substantive general rule. |
| Routine constituency and polling amendments | Constituency maintenance, dates, corrections, or administration alone are excluded. |
| Law 3852/2010, Kallikratis | Local-government components excluded; 2010 qualifies independently through the Standing Orders/PBO. |
| Omnibus non-political components in 2014 and 2017 | Fiscal, pension, labor, and other policy components excluded; only the identified party-finance provisions qualify. |

## 8. Accepted structural episodes

### PS-GRC-01 — [1946,1947], principal panel year 1947

**Confidence: medium; review-sensitive.** Direction is mixed: legislative
reconstitution increased operative separation while party exclusion reduced independent
opposition representation.

- **Dimension (a), legislature reconstituted — effective 1946.**
  - **Legal/institutional anchor:** AN 1020/1946 supplied national election rules for
    the Revisionary Parliament following dictatorship and occupation (S6, S25).
  - **Operative evidence:** the Parliament elected in March 1946 actually convened and
    operated as the national legislature; Parliament's own constitutional history and
    official proceedings identify this Revisionary Parliament and its work (S3, S23, S28).
  - **Direction/limitation:** positive reconstitution of legislative authority, but the
    election occurred amid boycott, violence, and civil-war restrictions. This is not a
    claim of democratic completion.
- **Dimension (b), opposition exclusion — effective 1947.**
  - **Legal anchor:** CL 509/1947, FEK A 293, excluded communist party/organizational
    activity under the national security regime (S6, S9).
  - **Operative evidence:** the exclusion was enforced and communist organizations
    remained outside lawful national competition until the 1974 restoration (S8, S9).
  - **Direction:** negative independence and form of representation.
- **Threshold:** `1947 - 1946 = 1`; two different dimensions became effective within
  three calendar years. Principal year **1947**.
- **Alternative:** reject the episode if review treats the 1946 Parliament as simple
  continuation of the pre-existing 1911 order rather than reconstitution after its
  effective displacement. Under that reading, 1947 supplies only (b), and no second
  dimension is established. This alternative is retained for calibration.

### PS-GRC-02 — [1967,1967], principal panel year 1967

**Confidence: high for (a), medium-high for (b); overall high.** Direction is negative:
national authority was concentrated and organized political competition suspended.

- **Dimension (a), legislature displaced and decree/constituent authority concentrated —
  effective April–May 1967.**
  - **Legal anchor:** RD 280, FEK A 58/21 April, declared siege and suspended constitutional
    provisions; Constitutional Act A, FEK A 66/6 May, vested constituent and legislative
    authority in the coup cabinet (S6, S7).
  - **Operative evidence:** the elected legislature ceased operating and the junta issued
    constitutional acts and decree-laws through the new machinery (S7, S9).
  - **Direction:** negative separation/checking; high confidence.
- **Dimension (b), political association and opposition competition suspended —
  effective 1967.**
  - **Legal/institutional anchor:** the siege and constitutional-act regime suspended the
    rules under which parties and opposition associations had operated (S6, S7).
  - **Operative evidence:** parties ceased normal operation and no lawful competitive
    national elections occurred under the pre-coup rules; contemporaneous international
    institutional findings corroborate the suppression (S7, S9).
  - **Direction:** negative independent representation; medium-high confidence because
    formal party organizations were not all terminated by one single dissolution act.
- **Threshold:** both dimensions were effective in 1967, so `1967 - 1967 = 0`.
  Principal year **1967**. The later junta constitutions do not move this operative date.

### PS-GRC-03 — [1974,1975], principal panel year 1974

**Confidence: high.** Direction is positive: civilian constitutional authority and
organized political competition were restored.

- **Dimension (a), constitutional authority and legislature restored — effective 1974.**
  - **Legal anchor:** the Constitutional Act of 1 August restored the 1952 Constitution
    except its monarchy provisions (S3, S7).
  - **Operative evidence:** civilian constitutional government operated from August, and
    a new national Parliament was elected and reconstituted in November 1974 (S3, S23).
  - **Direction:** positive separation and legislative authority.
- **Dimension (b), parties legalized and admitted to competition — effective 1974.**
  - **Legal anchor:** DL 59/1974 of 23 September legalized/reactivated parties and
    repealed the exclusion regime (S8).
  - **Operative evidence:** legalized parties, including the communist party, competed in
    the November parliamentary election (S3, S23).
  - **Direction:** positive independence and opposition representation.
- **Threshold:** both dimensions were effective in 1974, so `1974 - 1974 = 0`.
  Principal year **1974**.
- **Process/alternative:** the interval ends in 1975 to retain the republican
  Constitution as consolidation and the alternative endpoint of a broader transition
  reading. The 1975 text is not a second structural episode and does not displace the
  operative 1974 pair.

### PS-GRC-04 — [1982,1986], principal panel year 1985

**Confidence: medium-high; review-sensitive party-finance/representation judgment.**
Direction is mixed: parties became durably integrated into public finance; closed lists
increased representatives' dependence on party leadership; the later presidential-power
change increased parliamentary-executive predominance.

- **Dimension (c), durable public financing of permanent parties — effective 1984.**
  - **Legal anchor:** Law 1443/1984, FEK A 73/22 May, introduced annual state support for
    party operating and general expenses (S6, S11).
  - **Operative evidence:** implementing decision 92479 of 28 December 1984 (FEK B 2)
    put the mechanism into the budget/payment cycle; the Interior Ministry identifies
    1984 as the first annual ordinary financing and records actual payments (S12).
  - **Durable-integration finding:** beneficiaries were continuing party organizations;
    support concerned ordinary activity; it was rule-based and recurrent rather than a
    one-off candidate reimbursement. Direction is mixed, satisfying (c).
- **Dimension (b), closed lists and party-leadership dependence — effective 1985.**
  - **Legal anchor:** Law 1303/1982, FEK A 136, abolished preference votes and established
    closed party lists (S6).
  - **Operative evidence:** the June 1985 national election operated under this system;
    official results establish the election and Yale's electoral database identifies
    1985 as the closed-list exception in 1974–2000 (S23, S24).
  - **Direction:** negative independence of individual representatives from party
    leadership. The 1985 allocation arithmetic is not the qualifying effect.
- **Additional same-process (a), presidential powers curtailed — effective 1986.**
  - **Legal/operative anchor:** the 1986 revision removed the President's principal
    governmental powers, after which governmental authority operated through the Prime
    Minister and cabinet under the revised rules (S3, S5).
  - This is additional dimension-(a) evidence within the same continuous reform process,
    not a second dimension paired again to manufacture another episode.
- **Threshold:** (c) was effective in 1984 and distinct (b) in 1985;
  `1985 - 1984 = 1`. Principal year **1985**.
- **Alternative endpoint:** **1986** is defensible for a broader reading pairing durable
  party finance (c) with the effective interbranch transfer (a), `1986 - 1984 = 2`.
  The process interval therefore remains [1982,1986]. The panel uses the earliest
  supported two-dimension threshold, 1985, and does not create adjacent 1985 and 1986
  episodes.

### PS-GRC-05 — [1996,1998], principal panel year 1998

**Confidence: medium-high; review-sensitive party-finance/checking judgment.** Direction
is mixed-positive: replacement permanent finance changed party–state integration while
an operative independent complaint institution added external administrative checking.

- **Dimension (c), replacement permanent party-finance regime — effective 1997.**
  - **Legal anchor:** Law 2429/1996, FEK A 155, replaced Law 1443's financing framework,
    distinguished regular from election support, and added annual research and training
    support (S6, S12).
  - **Operative evidence:** the new regular financing entered the annual payment cycle
    from 1997; the Interior Ministry's official chronology and payment record distinguish
    this replacement from both the 1984 origin and the 2002 replacement (S12, S14).
  - **Direction:** mixed continuation and expansion of durable multiparty integration
    into public finance. It is a new replacement mechanism, not persistence of Law 1443.
- **Dimension (a), operative Ombudsman — effective 1 October 1998.**
  - **Legal anchor:** Law 2477/1997, FEK A 59, and PD 273 created an independent national
    Ombudsman empowered to investigate administrative acts and mediate with public
    authorities (S6, S16).
  - **Operative evidence:** the institution began operating on 1 October 1998 and handled
    complaints; its own annual report and Equinet profile record the date and casework
    (S17, S18).
  - **Direction:** positive external checking of national administration. The relevant
    effect is actual investigative operation, not merely the 1997 promulgation.
- **Threshold:** (c) was effective in 1997 and distinct (a) in 1998;
  `1998 - 1997 = 1`. Principal year **1998**.
- **Alternative midpoint:** **1997** may be retained only as a formal-midpoint
  robustness date. It is not the operative threshold because the Ombudsman did not begin
  work until 1998. Rejecting replacement finance as same-dimension persistence would
  also remove the episode; the explicit replacement provisions and payment cycle are
  why the accepted reading treats it as a new (c) change.

## 9. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1950–1952 | 1951 allocation thresholds, 1952 majoritarian rules, women's franchise, new Constitution | Threshold/selection changes are at most (b); franchise expansion is formal access. No independently demonstrated new operative (a) change from the Constitution establishes a pair. |
| 1954–1958 | Pure majoritarian, three-stage, and reinforced-PR rules | Law 2800 was replaced before operating in a general election; later seat arithmetic did not establish two different dimensions. |
| 1961–1964 | Allocation thresholds and repeated elections | At most (b); 1964 reused the 1963 rules, and elections/alternation supply no second dimension. |
| 1968 and 1973 | Junta constitutional texts, appointed bodies, direct presidential selection | Formal texts lacked full operative implementation. The 1973 presidential arrangements never operated normally and the appointed Constitutional Court was soon abolished (S3, S7). |
| 1975 as separate episode | Presidential tenure, dissolution, and checking provisions | Consolidation of the accepted 1974 restoration; no new pair independent of PS-GRC-03. |
| 1976 | Supreme Special Court begins operating under Article 100 | Dimension (a) candidate only; no second effective dimension within the window. |
| 1977 and 1981 | Voting-age reductions | Formal access expansion, not by itself (b); no second dimension. |
| 1989–1993 | Preference restoration, simple PR, 3% threshold, NCRT | Preference/threshold changes remain (b), and the threshold first operated generally in 1993. NCRT's record did not establish an effective transfer of national political checking authority; no different-dimension pair. |
| 1994 | ASEP | Civil-service selection/administration, not automatically a national political check. |
| 2001–2003 | Constitutional independent authorities and Law 3023 finance replacement | The authorities already existed and constitutionalization did not demonstrate a new operative allocation of power. Party finance continued an existing relationship; no operative two-dimension episode established. |
| 2004–2008 | National allocation and 40/50-seat bonuses | Seat arithmetic without changed independence; no second dimension. |
| 2008–2010 | Constitutional revision, electoral bonus, Standing Orders/PBO | PBO supplies (a) at most; the electoral bonus is arithmetic and no distinct second effective dimension was established. |
| 2014–2017 | Finance-control replacements, simple PR, voting age 17 | Finance changes remain (c); simple PR is seat arithmetic and voting age is access, not automatically (b). First simple-PR general operation in 2023 does not create an in-window pair. |
| 2019 | Presidential-election/dissolution rule, guaranteed opposition inquiries, overseas voting | Dissolution is a possible self-executing (d), but guaranteed opposition inquiries need operative use. The first presidential election under the new rule was in 2020, outside the panel; overseas voting is access. No pair. |

Persistence of party finance, an existing Ombudsman, or other established checks is not
used to create rolling episodes. Likewise, no democracy score, election winner, or
resulting party seat share supplies a structural dimension.

## 10. Annual-file construction and interpretation

The GRC rows in `data_clean/regime_structural.csv` contain exactly 75 ordered rows for 1945–2019 with columns:

```text
iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id
```

- Formal positive years are **1946, 1947, 1951, 1952, 1954, 1955, 1958, 1961, 1963,
  1967, 1968, 1973, 1974, 1975, 1976, 1977, 1981, 1982, 1984, 1985, 1986, 1989,
  1990, 1996, 1997, 2001, 2002, 2004, 2008, 2010, 2014, 2016, 2017, 2019**.
- `regime_event_id` runs sequentially from `RC-GRC-01` through `RC-GRC-34` in those
  years and is empty in formal zero rows.
- `structural_episode_id` is `PS-GRC-01` in 1947, `PS-GRC-02` in 1967,
  `PS-GRC-03` in 1974, `PS-GRC-04` in 1985, and `PS-GRC-05` in 1998; it is empty in
  every other row.
- A formal one records a qualifying national rule change. A structural one records the
  year the second effective dimension of a specific episode became operative. Neither
  field is a democracy score.

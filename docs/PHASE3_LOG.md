# Phase 3 Methods Log

Running record, continuing `docs/PHASE2_LOG.md`. Steps follow `docs/ROADMAP.md`.
Newest entries last.

---

## 2026-11-02 — Step 2 complete: manual datasets acquired (user)

User downloaded the four manual items from DATA_SOURCES.md; moved from
~/Downloads to `data_raw/` and verified:
- ATOP 5.1 (12 CSVs: members, dyads, directed-dyad-years, state-years), 1815–2018.
- GSDB **Release 5** (newer than the planned R4): 1,794 sanction cases, 1949–2025,
  plus GSDB-FS (1,072 rows, 1950–2025), both with codebooks.
- CCP Chronology of Constitutional Events v6 (`ccpcce_v6.csv` + codebook).
- IMF DOTS full bulk CSV (1.6 GB, SDMX format; will be filtered to our 73
  countries × patrons when the Δ-trade-share variable is built).
DATA_SOURCES.md updated: nothing is left on the manual list except the optional
EBRD/CEPALSTAT case-work sources. Step 2 of ROADMAP.md is done.

## 2026-11-02 — Step 1: Turnover variable (`code/build_turnover.py`)

**Task.** Code `Turnover` = 1 in the year the effective leader is replaced, plus an
`irregular_exit` flag for the manner of the outgoing leader's exit, for all
73 countries × 1945–2019. This is β₃ in equation (1) — the H1 control
(draft2.tex:196; Coding_Protocol §2). It must be mechanical: if the control
variable were judgment-coded, the H1 null could not be tested cleanly.

**Source and why it is reliable.** Archigos 4.1 (Goemans, Gleditsch & Chiozza
2009): 3,409 leader spells, 1875–2015, coding the *effective* leader (not the
titular one) with documented entry/exit dates and manner of exit. It fits the
protocol's first principle — observable events (inaugurations, coups, deaths),
not expert ratings. Post-2015 is outside Archigos, so 2016–2019 is hand-coded
in `data_clean/turnover_post2015_checklist.csv` with `verified=False` until each
entry is checked against constitutional records.

**Coding rules.**
- Turnover is a *replacement*: a country's first spell in the record (founding
  leaders, post-1990 first presidents) is an initial condition, not an event.
- `irregular_exit` describes the event's manner = how the *outgoing* leader
  left (Archigos exit in {Irregular, Foreign}); natural death and ill health
  are regular.
- Multiple leaders starting in the same year collapse to one indicator.

**Problems found and fixed (documented honestly):**
1. *Gleditsch–Ward codes ≠ ISO3.* A naive join silently matched 41 of 73 codes —
  but three of those matches were traps: Archigos `KOR` is the historical Korean
  kingdom (last spell 1910), and `VNM`/`MNG` have no post-1900 spells at all.
  Correct mappings: KOR→ROK, VNM→DRV, MNG→MON.
2. *Collision:* Archigos `SLV` is Slovenia, but `SLV` in our sample is El
  Salvador (Archigos: SAL). Fixed: SLV→SAL, SVN→SLV, SVK→SLO.
3. *Other mappings:* DEU→GFR (GDR not in our sample); CZE→CZE+CZR (Archigos
  CZE = Czechoslovakia 1918–92, CZR = Czechia 1993–2015); 26 further GW codes
  mapped one-to-one (full table in the script's CODE_MAP).
4. *Manner bug:* first version attached each incoming leader's own eventual
  exit manner instead of the outgoing leader's. Caught in spot checks (Castro
  1959 showed regular; Pinochet 1973 showed regular). Fixed; spot checks now
  historically correct (Castro 1959 = 1, Allende 1970 = 0, Pinochet 1973 = 1,
  Gorbachev 1985 = 0, Yeltsin 1991 = 1, Moon 2017 = 1).
5. *Switzerland:* Archigos records the annually rotating (ceremonial) Swiss
  president — turnover would be 1 every year, meaningless for a collective
  executive. Decision: CHE coded 0 and flagged for qualitative treatment in
  case notes.
6. *Effective-leader ambiguity (deferred, not guessed):* GEO, LTU, MDA, MNG
  post-2015 entries are left at 0 with a note — the "effective leader" is
  ambiguous (president vs PM) and needs constitutional checking, same for
  Vietnam's collective rotation.

**Result.** `data_clean/turnover.csv`: 904 turnover events across 72 countries
(CHE intentionally zero), 132 with irregular manner; 860 from Archigos, 44
hand-coded post-2015 (unverified). No unmapped countries.

**Pending for this step:**
- User verification of the 44 post-2015 entries and the four deferred countries.
- Merge into the panel happens at step 5 (panel assembly).

## 2026-11-02 — Coalition-change variable (`code/build_coalition.py`)

**Decision.** User rule: adopt DPI only if it does not shrink the sample. Checked
before deciding: DPI2020 covers 182 countries 1975–2020; 73/73 of ours are in it
(Romania coded ROM). Coalition change is a companion variable for the descriptive
layer (CP §2), not a regressor in equation (1), so no sample is lost. **Adopted.**

**Source.** DPI2020 (Cruz, Keefer & Scartascini 2021), downloaded via the IDB
CKAN API after publications.iadb.org returned 403 to scripted access (same class
of problem as ATOP; logged). Added to DATA_SOURCES.md and bib.bib.

**Construction.** `coalition_change` = 1 when the chief executive's party
(`execme`, "Name of Executive Party") differs from the previous year. First
observed year = initial condition (same convention as turnover). -999 treated
as missing, never imputed.

**Result.** `data_clean/coalition.csv`: 372 coalition changes across 67 countries
(1975–2019). Zero-change countries: BLR, CUB, PRK, TKM, VNM (one-party/personalist
systems — exactly what the theory expects) and CHE (no DPI data, same
collective-executive problem as Archigos). Spot checks historically correct:
VEN 1979 (AD→COPEI), 1984, 1994, 1999 (Chávez/MVR), 2007 (MVR→PSUV).

**Honest limitations (documented):**
- 1960–1974 is empty for ALL countries (DPI starts 1975). Filling via Nohlen
  handbooks is feasible but deferred; flagged as a limitation.
- DPI party-name strings can change for spelling/merger reasons (e.g., some GRC
  years), which can overstate changes; to be checked when the variable is used.
- CHE has no coalition variable (documented, consistent with turnover).

## 2026-11-02 — Step 3 begins: calibration episode E001 (Yugoslavia–USSR 1948–49)

Protocol §6.1 (four judgments + non-contamination rule) added to the Coding
Protocol before coding started. E001 coded: severance, imposed, interval
1948–1949, families F1+F2+F3+F4. Evidence: ATOP treaty 3020 (denounced Sep 1949),
GSDB-R5 case 21 (complete trade embargo, formal record Mar 1950–Mar 1955),
Cominform resolution 28 Jun 1948. UN ideal-point validation passes (gap ~0 in
1948 → 2.2 by 1952). Yugoslavia is not in the 73-country panel (dissolved;
successor states not in sample) — the episode serves to fix coding conventions,
exactly as CP §6 prescribes for calibration episodes. Conventions fixed are
listed in `case_notes/YUG_1948.md` (bloc-membership termination counts as a full
family; interval anchored to documentary events, not to the sanctions database's
formal start; expulsion = imposed under R4).

## 2026-11-03 — Calibration episode E002 (Spain–US 1953, entry)

Entry from isolation (Spain was in no sphere 1945–53). F1 bases + F2 aid
established by the Pact of Madrid (26 Sep 1953); F3 corroborates (UN Dec 1955).
Chosen, richer sphere (R5 mechanical: US 16,917 vs Europe median 6,594), R6=0.
UN ideal-point convergence confirmed from 1956.
Important calibration finding: growth breaks +3.9pp from 1961 (timing rule
satisfied) but NO acceleration episode is coded — the 1961–68 window crosses
the Maddison→WDI seam and A4 (within-source levels) correctly excludes it;
fully-WDI windows fail A3 (prior regime already contains the boom). Recorded
honestly as a failed episode test with mean-growth support for H2 — Spain
becomes the entry-side calibration case (mirror of Vietnam for severance).
Code fix: A4 check hardened (all comparison cells must share one source);
re-run leaves the episode list unchanged (69/54). Conventions fixed listed in
case_notes/ESP_1953.md.

## 2026-11-03 — Calibration episodes E003/E004 (Cuba 1959–62, paired severance+entry)

E003 severance from US (imposed; interval 1960–62: embargo 1960, rupture 1961,
OAS expulsion 1962; GSDB-R5 cases 51/59/65/74). E004 entry into Soviet sphere
(1960 point; F2 trade pact Feb 1960 + F1 missions/arms; NO treaty — informal
sphere per Keal/Hast; chosen, balancing under coercion noted). R5 for entry:
USSR richer than LatAm median (6,288 vs 3,572). UN ideal points give the
cleanest validation yet (Cuba=US 1958; Soviet-level by 1961).
Two findings of substance: (1) the imposed US severance produced NO threshold
disruption because the Soviet entry replaced capability flows in the same
window — paired severance+entry must stay separable in the episode table;
(2) the entry's H2 sign (richer sphere → acceleration) is NOT confirmed in the
1960s (stagnation) — recorded as a non-confirming case, not hidden.
Convention fixed: paired episodes get separate rows (E003/E004).

## 2026-11-03 — Calibration episode E005 (Cuba–USSR 1989–91, severance)

Imposed severance by patron collapse (R4 first clause); interval 1989–91; all
three families terminate (subsidies ~23% GDP ended, CMEA dissolved Jun 1991,
brigade withdrawal Sep 1991). R6 systemic-shift flag = 1 (first case carrying
it). UN validation: patron-driven divergence (Russia moved toward the US; Cuba
did not move) — independently supports the *imposed* coding.
Timing-rule examination (important): screen-coded D019 peaks in 1985, BEFORE
the severance; year detail shows 1985–89 flat (rectification) and the collapse
proper 1990–93 (−33% in four years), which FOLLOWS the severance window. New
convention: report peak year and contraction phase separately; the timing rule
is evaluated against the contraction phase. H2 negative sign strongly confirmed
(showcase case). US embargo tightening 1992 (GSDB 443) recorded as context, not
as part of the severance coding.

## 2026-11-03 — Calibration episodes E006/E007 (Egypt 1972–79)

E006 severance from USSR, CHOSEN (client-initiated: Sadat expels the mission
Jul 1972, abrogates the 1971 treaty Mar 1976 — ATOP 3670, renounced). GSDB-R5
case 198 documents Soviet retaliation (1976–84, arms+financial) — coded as an
F4 record, not a voluntariness override (new convention). E007 entry into US
sphere, chosen, interval 1974–79 (relations+aid 1974 → Camp David 1978-79);
informal, no treaty. R5: richer sphere (US 26,286 vs EGY 2,099, 1974).
UN ideal points show both the divergence (from 1972–74) and the convergence
(toward US by 1979–82). Outcome: NO disruption after the severance; growth
accelerates 1975–80 — replicates Cuba 1960's paired logic (severance+entry
within ~2 years ≠ bare severance) and supports H2's entry sign at the
mean-growth level. Egypt not in panel — calibration only.

## 2026-11-03 — Calibration episodes E008/E009 (Vietnam 1989–95)

E008 severance from USSR, imposed (patron collapse), interval 1989–91, R6=1;
families F1+F2+F3 (CMEA member since 1978; Cam Ranh withdrawal; 1978 treaty
lapses 1994 = formal tail, not the severance date). UN validation: patron-driven
divergence again (same signature as Cuba 1989–91). Outcome absorbed below
threshold — the registered threshold-calibration case holds.
E009 US normalization 1994–95 coded as entry (chosen, richer sphere) BUT with
medium confidence and a published validation flag: UN ideal points show NO
convergence to the US through 2000. Vietnam integrated into the US-led economic
order without entering the US security sphere — new explicit subtype
(economic-order vs security-sphere entry). Timing honesty: acceleration A069
(1992–2001) PRECEDES the entry and cannot be attributed to it; it follows
Đổi Mới 1986 (domestic policy change, power structure intact).
New conventions: validation failures are published, not fatal; formal treaty
lapses trailing the effective rupture are noted as formal tails.

## 2026-11-03 — Calibration episodes E010–E015 (Baltics 1990–2004)

Severance from USSR (EST/LVA/LTU): interval 1990–94 (declarations + Soviet
blockade of Lithuania 1990 [GSDB 385] → independence/CMEA/USSR dissolution 1991
→ ruble exit 1992–93 → troops out 1993–94). Voluntariness: CHOSEN with a new
mixed flag (initiative predates the patron's collapse; usable in the
imposed-only robustness variant). Disruptions follow (EST −28.2%, LVA −41.4%,
LTU −43.2%) — H2 negative confirmed 3/3, timing satisfied.
Entry into US/EU sphere: interval 1995–2004 (Europe Agreements 1995 → NATO
26 Mar 2003 [ATOP 3180] + EU 1 May 2004), chosen, richer (R5 verified).
Accelerations begin 1998, INSIDE the entry interval — timing satisfied via the
interval convention (a 2004 point coding would have failed it; entry was a
process). UN ideal points: Western alignment from the first UN session (1991).
New conventions: chosen-with-collapse mixed flag; entry intervals may bracket
an acceleration (timing evaluated against the interval's start).
Note for later: Baltic 2007–10 disruptions are the GFC (year-FE matter), not
realignment-driven.

## 2026-11-03 — Calibration episode E016 (Venezuela–US 2002–17)

Gradual severance, interval [2002, 2017] with endpoint+midpoint robustness.
Families terminate across 15 years (military ties 2004–05, sanctions escalation
GSDB 802/827/1051/1098, Rio Treaty exit 2015 per ATOP, OAS withdrawal 2017).
Voluntariness: chosen (mixed: patron enforcement from 2015) — new convention.
DOTS used quantitatively for the first time: US share of VEN exports 52.1%
(2000) → 36.6% (2017) → 12.0% (2019), confirming the interval and the 2017
endpoint. UN ideal points: country-driven monotone divergence (contrast with
patron-driven Cuba/Vietnam) — consistent with chosen.
CRUX HONESTY: onset of D091 (2014) is the oil-price crash, pre-enforcement;
deepest years (2016–19) follow enforcement. And by Protocol §4 the power
structure was transformed by 2009, so Venezuela 2011–19 sits in Table 1's
bottom row — it must NOT be presented as clean H2 evidence. This is why the
power-structure variable is indispensable.

## 2026-11-03 — Calibration episode E017 (Greece 2015, negative control)

Threatened eurozone exit unconsummated (capital controls Jun, referendum Jul,
third MoU Aug 2015). Zero indicator families terminated -> coded
severance_threat/unconsummated, NOT a severance. UN ideal points flat (no
divergence even in 2015); GSDB empty for Greece 2015; NATO continuous.
Outcome +0.4% in 2015; the existing disruption D031 precedes the threat and
cannot be attributed to it (timing rule both ways). New convention: threat
episodes enter the table but are excluded from the Severance regressor
(robustness may include them). Sub-sphere nuance recorded (eurozone vs EU/US
sphere). CALIBRATION PHASE COMPLETE: 17 episodes, conventions fixed.

## 2026-11-03 — Step 3 full sweep: design decisions registered (CP §6.2)

Before the sweep, four open design questions were put to the user and decided:
1. **Patron set** (CP previously undefined — only calibration episodes gave it
   content): US-led Western sphere as ONE sphere (UK/EU subordinate members,
   Lake 2009; Walt 1987; Buzan & Wæver 2003), USSR/Russia sphere (Waltz 1979;
   Mearsheimer 2001), and China from **2013** (BRI launch; Gilpin 1981;
   sensitivity at 2008 in affected case notes; PRK's 1961 treaty handled in
   its shadow-case note).
2. **EU entries:** all EEC/EU accessions meeting R1–R3 are coded as entry
   episodes (GRC 1981, ESP/PRT 1986, AUT/FIN/SWE 1995, post-socialist waves)
   — R3 is mechanical; excluding them would be selection on convenience.
3. **Working order:** screen first — the CP defined the *coding* methodology
   (§6.1 four judgments) but not candidate generation; a mechanical,
   outcome-blind screen (registered as CP §6.2) now generates the candidate
   list, then region batches are coded with user review per batch.
4. **ALBA / Venezuela-as-patron:** not sphere holders; recorded as context
   only. Cuba–Venezuela 2000s resolved by CONSISTENT EXCLUSION: patron–client
   subsidy relationship documented for the narrative layer (Step 8), not a
   coded sphere entry. Reconciling notes added to `docs/Cases.md` (Cuba
   framework reading and §7 signed-outcome pattern).

All four registered as **CP §6.2**. Next: Phase A construction — DOTS filter
(73 countries × patrons, incl. E002's pending Δ-trade cell), ATOP/GSDB
signals, bloc-date table, R5 regional medians, UN ideal-point distances,
then `code/screen_realignment.py`.

## 2026-11-03 — Step 3 Phase A COMPLETE: inputs built, screen run

Six mechanical inputs built and cross-checked, then the §6.2 screen.

**Outputs.**
- `data_clean/trade_shares.csv` (`code/build_trade_shares.py`): 24,516 rows,
  73 countries × {USA, USSR/RUS, CHN, DEU*, GBR*, FRA*} × 1948–2023; exports
  FOB + imports CIF over World total. E016 pattern reproduced (VEN-USA 45.7%
  2000 → 32.7% 2017 → 12.6% 2019; E016 used export share, this uses total
  trade — same break). E002's pending DOTS cell filled (ESP-USA ~11–15%,
  1952–55). CUB-USA 0.64–0.73 in 1948–57 confirms E003's "~2/3 pre-1959".
- `data_clean/alliance_signals.csv` (`code/build_alliance_signals.py`): 637
  patron-co-membership spells from ATOP 5.1 (COW↔ISO3 via the ideal-points
  file; predecessor fan-out CS→CZE/SVK≤1992, YU→HRV/SVN≤1991, GDR→DEU≤1990;
  post-Soviet republics do NOT inherit USSR memberships — incorporation, not
  alliance). COW cross-check 1945–2012: 99.6% of COW dyad-years (3,263/3,275)
  are inside ATOP; ATOP-only dyads = WWII coalitions and executive agreements
  COW excludes by design (e.g. US–Spain 1963, per E002); COW-only: GEO–USSR,
  TKM–CHN (flagged for region batches).
- `data_clean/sanctions_signals.csv` (`code/build_sanctions_signals.py`): 405
  patron-sender cases vs 62 panel targets (senders USA/USSR-RUS/CHN/EU*/
  US-led regimes; multi-target strings split; "Soviet Union"→RUS continuity).
  Calibration IDs reproduced (VEN 802/827/1051/1098; CUB 51/59/65/74/443;
  LTU 385). GRC has no 2014–16 case — E017 holds. Bloc-target cases
  ("Comecon" 1950–94, incl. CoCom) noted for region batches, not fanned out.
- `data_clean/bloc_membership.csv` (hand-built, treaty-record dates): 113
  rows, 8 blocs (NATO, EU/EEA, WarsawPact, CMEA, OAS, EAEU, CSTO, ALBA[n/a]),
  63 countries; validated (panel-only ISO3, entry<exit).
- `data_clean/r5_reference.csv` (`code/build_r5_reference.py`): regional
  GDP-pc medians (our regions, our panel) + patron series (USA, USSR→RUS
  splice at 1991, CHN), Maddison 1945–2022. Reproduces the calibration
  anchors exactly (E002: 16,917 vs 6,594; E013: 48,493 vs 7,782; E004: USSR
  6,288 in 1960).
- `data_clean/idealpoint_distances.csv`
  (`code/build_idealpoint_distances.py`): 12,572 dyad-years vs the three
  patrons (idealpointfp; COW 2/365/710). Calibration signatures reproduced
  (CUB–USSR 0.12→2.7, 1985–92; EST–USA ~1.5–1.8 from 1991).
- `data_clean/realignment_candidates.csv` + `sphere_roster_screen.csv`
  (`code/screen_realignment.py`): **118 candidates (109 new, 9 calibration
  overlaps)** from 1,016 screened events; roster = 6,747 country-year-sphere
  rows (F1/F3 active basis). New candidates by patron: USA 68, USSR/RUS 40,
  CHN 1 (TKM 2013–14).

**Screen conventions fixed today (ratification requested at Phase B start):**
1. Security blocs (NATO, Warsaw Pact, CSTO) feed **F1, not F3** — one act of
   accession is the security guarantee itself; counting it as two families
   would violate R2/R3's distinct-ties logic. F3 = economic-institutional
   blocs (CMEA, EU/EEA, OAS, EAEU).
2. Omnibus multilateral consultative acts (>30 members, no defense/offense
   obligation — e.g. CSCE 1975) excluded from F1 events.
3. Economic-bloc entries/exits (EU/EEA, CMEA, EAEU) are **auto-candidates**
   (35 of 118): the F2 aid/trade tie is constitutive of membership
   (structural funds/CAP, CMEA transfers), DOTS never shows it, so the
   ≥2-families screen would otherwise miss exactly the cases the user
   ordered coded (EU accessions). Flagged `auto` in the file; the four
   judgments still apply in Phase B. DOTS evidence confirms the point: DEU*
   share shows no break at accession (GRC ~17% flat 1976–85; ESP 8→15%
   gradually 1981–90).
4. F2 break rule: |share_t − share_{t−3}| ≥ 12pp with larger side ≥ 8%;
   Western sphere screened vs USA **and** DEU* (EU-core proxy).
5. CHN events pre-2013 dropped per §6.2 (119 events; 2008–12 sensitivity
   noted where relevant).

**Known blind spots (to be caught in Phase B roster review, not the screen):**
- Informal Soviet-sphere entries (Nicaragua 1979): no treaty/bloc, CMEA
  blindness — roster + case record carry them.
- KOR 1953 entry (Cases.md §7 expects it): single-family F1 at screen level;
  US aid 1953+ is the F2-family tie to document in the East Asia batch.
- LatAm 1947–48 Rio/OAS blocks = hemisphere entry into the US sphere at the
  window edge; Phase B decides initial-condition vs episode treatment.

**Phase A is outcome-blind throughout:** no outcome series was read by any
script above. Next: Phase B region batch 1 — post-Soviet (14 countries).

## 2026-11-03 — Phase A validation: screen vs analytical calibration coding

Systematic contrast of `realignment_candidates.csv` against the 15 panel
calibration episodes (E001/E006/E007 are non-panel by design).

**Reproduced — 9/15:** E003 (screen 1960–63, F1+F3+F4); E005 and E008 (1991,
CMEA exit auto-candidates); E012 (1990–92, F1+F4 — LTU surfaced by the Soviet
blockade GSDB 385); E013–E015 (2003–04, F1+F3); E016 (2015–17 and 2017–21 —
the screen sees the enforcement/consummation phase of the interval, exactly
what interval coding predicts). Direction matches in all nine.

**Missed — 5/15, each with a specific documented cause:**
- E002 (ESP 1953): the Pact of Madrid was an *executive agreement*; ATOP's
  first US–Spain treaty is 1963. Screen F1 is blind to sub-treaty ties;
  F2 aid flows (~1% GDP/yr) are not in DOTS shares.
- E004 (CUB 1960 USSR): informal sphere — no treaty ever existed, CMEA only
  1972, and DOTS is blind to CMEA trade. The Keal/Hast informal-sphere class
  is document-coded by design.
- E009 (VNM 1994–95 USA): economic-order entry — F1 absent *by the episode's
  own coding*; ASEAN is not a sphere bloc; GSDB 201 *ending* is not an event.
  Consistent with the episode's medium-confidence flag.
- E010/E011 (EST/LVA 1990–94): exit from *incorporation*, not from an
  alliance/bloc — no ATOP spell exits, no bloc exits, and the trade collapse
  predates DOTS coverage (EST 1993 opens at 19.7%, already post-collapse, no
  ≥12pp/3yr break). Russian sanctions 1992–93 (GSDB 446–52) give only F4 —
  single family, below the screen rule.

**Correct negative:** E017 (GRC 2015 threat) — no candidate, as coded.

**Interpretation (registered for Phase B):** screen and analytical coding
agree wherever the underlying *databases* carry the ties; misses concentrate
in exactly the classes CP §6 reserves for documentary coding (informal
spheres, incorporation exits, sub-treaty agreements, economic-order entries).
Consequences: (1) the screen is a recall *floor*, not an exhaustive list —
Phase B codes the post-Soviet 1990–91 severances from the documentary record
(independence declarations, CMEA/WP dissolution, troop withdrawals,
ruble-zone exit; R4 imposed-by-collapse is mechanical), with the screen as
corroboration, exactly as E010–E012 were coded in calibration; (2) long
intervals surface in the screen at their consummation phase — interval
coding remains Phase B's job; (3) aid flows (F2-family) are documented per
episode in Phase B, as the screen processes trade shares only.

## 2026-11-03 — Phase B batch 1 (post-Soviet, 15 countries) coded

**Preparatory fix:** bloc table was missing the 1992 Tashkent CST (the
CSTO's predecessor — the AZE/GEO/UZB 1999 non-renewals are
severance-relevant) and the CIS (the institutional-continuity framework that
decides the BLR/KAZ/ARM negative cells). 26 rows added with treaty-record
dates; CST classified security-bloc (F1), CIS institutional (F3); screen
re-run (128 candidates, roster continuity now correct for ARM/KAZ/etc. from
1992).

**New episodes (4):**
- **E018 UKR 2014–16, severance, high.** Kharkiv Pact denounced 2014, CIS
  participation ceased 2014, RUS trade share 27.3%→11.6% (2013–16), GSDB
  1031; chosen (mixed: patron enforcement); 1997 treaty non-renewal 2018–19
  coded as formal tail (E008 convention). Outcome −13.9% peak-to-trough,
  BELOW D1 — sub-threshold recorded honestly.
- **E019 GEO 2006–09, severance, high.** 2006 embargo (GSDB 780/781),
  bases returned 2007, Aug 2008 war, CIS exit 18 Aug 2009. UN divergence
  EARLY (2003–05, country-driven per E016). Outcome 2009 ~−3.7% (GFC
  confound) — sub-threshold recorded honestly.
- **E020 AZE 1991–99, severance, MEDIUM — user decision requested.**
  No bases from 1991, CST 1993→non-renewal 1999, oil reorientation
  (Contract of the Century 1994, BTC 1998); CIS never left (F3 intact);
  **UN validation FAILS** (distance falls 0.81→0.15, Aliyev balancing —
  published per E009 convention). Alternative defensible coding:
  sub-threshold gradual exit (as UZB). Borderline, flagged.
- **E021 TKM 1991–95, severance by neutrality, high (medium on interval
  end).** Own armed forces 1992, never CST, ruble exit 1993, UN-recognized
  neutrality 12 Dec 1995; UN divergence 1992–96 then re-convergence (gas
  normalization). TKM–CHN gas dependence (63.6% by 2019) + consultative
  ATOP 6085 = single-family, NOT consummated entry per R3 — E009 subtype,
  flagged for the reliability subset.

**No-episode determinations (documented in
`case_notes/PostSoviet_batch_note.md`):** BLR, ARM, KAZ, KGZ, TJK = Russian
sphere continuity throughout (UN distances 0.02–0.7, trade shares stable;
screen candidates rejected as continuation signals — entry into successor
institutions is not a realignment). MDA contested but sub-threshold
(Transnistria troops remain; EU AA unconsummated). UZB oscillation within
the sphere (single-family moves only). RUS = the patron (RUS–USA 1991–92
candidate rejected).

**Outcome record (read AFTER dates were fixed):** all no-episode republics
show 1986–99 threshold disruptions (BLR −34.7%, KAZ −37.0%, ARM −51.8%,
MDA −59.6%, UZB −27.6%) — transition collapses without severance inside the
R6 window, recorded neutrally for Step 6 (capability-flows channel, E005
convention; no conclusion drawn here).

**Batch status:** 21 episodes total. Conventions exercised: formal-tail
(E008), country-driven divergence (E016), chosen-mixed voluntariness
(E016/Baltics), unconsummated entries (E017), validation-flag publication
(E009). **User review pending** — particularly E020 (borderline) and the
MDA/UZB sub-threshold determinations. Next batch: Europe.

## 2026-11-03 — Phase B batch 2 (Europe, 29 countries) coded

**New episodes (38): E022–E059**, documented in seven case notes
(`case_notes/EURO_formation_Western.md`, `EURO_formation_Soviet.md`,
`PostSocialist_severance_1989.md`, `ALB_1960.md`, `FIN_1991.md`,
`PostSocialist_entry_Western.md`, `EURO_batch_note.md`).

1. **Western formation block (E022–E033, entries 1947–55, chosen, R6=0,
   medium confidence)** — Truman Doctrine Mar 1947 / ERP+OEEC Apr 1948 /
   Washington Treaty Apr 1949 (ATOP 3180); GRC [1947,1952] (informal F1+F2
   by 1947–48, NATO 1952 formal tail, E002 convention); DEU [1949,1955]
   (occupation guarantee + ERP, NATO 1955; EEC 1957 tail). Block note:
   judgments stated once, deviations per row. R5 richer verified (1947:
   14,312 vs 5,925). Window-edge finding: prior regime pre-1945 undefined →
   episode-level outcome test structurally indeterminate; registered
   pre-Step-6 (not ex-post selection). ISL/LUX/PRT/IRL A-episodes checked,
   unrelated.
2. **Soviet formation block (E034–E040, entries 1945–49, R6=0)** —
   bilateral treaties (ATOP 3025/3120/3115/3135/2563), Cominform 1947, CMEA
   Jan 1949 (ALB Feb 1949; WP 1955 = formal tail). **R4 imposed-entry class,
   first use** (occupation + takeovers); E040 ALB the chosen exception
   (indigenous partisan victory, no Soviet troops). **R5=0 poorer sphere
   (1949: 4,181 vs 5,426) — coded, outside the H2 sign test.** ROU D070
   (−36.7%, 1948–53) FOLLOWS the imposed entry — adverse-flows pattern
   recorded neutrally. GDR recorded as context (not in panel; screen
   fan-out artifact documented).
3. **Post-socialist severances (E041–E046, 1989–92, R6=1)** — WP dissolved
   1 Jul 1991 (military structures 25 Feb 1991), CMEA dissolved 28 Jun
   1991, world-price shift 1 Jan 1991, troops out 1991–93 (tails noted).
   UN validation passes 4/4 with data (POL 0.18→1.34, HUN 0.17→1.15, ROU
   0.01→1.14, BGR 0.17→1.03, 1990→91; convergence to USA 1980s→91);
   CZE/SVK validation-limited (ideal points from 1993; SVK Mečiar-era
   Russia-proximity corroborates E052's delayed interval). Voluntariness:
   chosen-mixed for POL/HUN/CZE/SVK/ROU; **BGR IMPOSED** (loyalist
   republic — BSP won the Jun 1990 election; exit driven by the patron's
   dissolution). Outcomes follow (POL D3 hyperinflation 568% 1990 ✓; HUN/
   SVK/ROU/BGR transition recessions ✓ per E005 convention); **CZE honest
   exception: no threshold disruption (~−12% < D1) — sub-threshold
   recorded, not adjusted** (non-confirming severance-side case for Step 6).
4. **E047 ALB 1960–68 severance, chosen (mixed: patron enforcement)** —
   GSDB-R5 56/64 (specialists/credits withdrawn 1960–61), Vlora base Jun
   1961, CMEA participation ends end-1961, WP denounced 13 Sep 1968
   (formal tail, E001 convention). UN passes (~0.01→0.15→0.39,
   country-driven). No disruption 1960–68 (Chinese replacement, E003/E006
   class); D001 (1986–94) NOT attributable. Sub-threshold recorded. China
   pre-2013 = context (§6.2).
5. **E048 FIN 1991–92 severance (imposed, patron collapse, R6=1) + E058
   FIN 1991–95 entry (chosen, R6=1), paired note** — membership coded as
   constraint set (YYA, ATOP 3140); replaced 20 Jan 1992 (military articles
   dropped); Soviet trade collapse 1991. UN patron-driven convergence
   (E005 convention). D030 timing mixed, recorded honestly (banking channel
   flagged for Step 7). E058: EEA 1994 → EU Jan 1995; F1 absent by design —
   E009 subtype; A019 inside ✓.
6. **Post-socialist entries (E049–E057, E059; chosen, richer)** — EA/SAA
   anchor → NATO → EU. **Consummation rule registered** (association F2/F3
   + security guarantee F1 = consummated: ALB/HRV 2009; association alone
   = unconsummated: UKR/GEO/MDA). SVK interval starts 1993 (Mečiar delay,
   UN-corroborated); SVN 1996 (succession-delayed EA). R6=1 for E049–E051
   and E057 (process opens inside the shift window), else 0. Accelerations
   inside intervals for 8/10 episodes with A-episodes; **HRV A026
   (1998–2007) precedes [2001,2013] — NOT attributable (E009 honesty)**;
   MLT A042/A043 not attributable. **E059 MLT medium confidence, flagged**:
   re-entry coding (Mintoff-era distancing 1971–87, discrete 1987–90
   return), E009 subtype, CYP asymmetry documented.

**New conventions (registered, user ratification pending):**
(1) deepening ≠ entry — EU/NATO accession by a country already inside the
Western sphere is intra-sphere deepening, no episode (ESP 1986, GRC 1981,
PRT 1986, DNK/IRL/GBR 1973, AUT/SWE 1995, CYP 2004, NOR-EEA 1994, CHE
never; FRA 1966 = single-family partial, no episode);
(2) succession ≠ sphere severance — Yugoslavia not a sphere holder
post-1948 → SVN/HRV 1991 = succession context (war collapses D041,
D077/D078 recorded as context);
(3) window-edge formation blocks = interval entries with structurally
indeterminate episode-level outcome test, registered pre-Step-6;
(4) R4 imposed class extended to imposed entries (Soviet block);
(5) R5=0 poorer-sphere entries coded but outside the H2 sign test;
(6) entry consummation rule (association + security guarantee).

**Rejected screen candidates** (batch note): NOR–RUS 2013–14 (pressure on
a NATO member), POL–USA 1961–62 (wrong-direction dyad), ROU–USA 1988–90
(MFN suspension), DEU–USSR 1990 (GDR fan-out artifact), DEU–USA 1975–77
(Ostpolitik diversification), FRA/BEL/etc. 1949–51 (WWII/CSCE noise; the
formation block covers the real event).

**Batch status:** 59 episodes total (E001–E059). **User review pending** —
E059 MLT (medium confidence), E020 AZE (carried from batch 1), MDA/UZB
determinations, formation-block conventions (3)–(6). Next batch: Latin
America (24 countries).

## 2026-11-03 — Phase B batch 3 (Latin America, 24 countries) coded

**New episodes (9): E060–E068**, documented in five case notes
(`case_notes/LATAM_formation_initial_condition.md`, `NIC_1979.md`,
`Caribbean_entries.md`, `CHL_1970.md`, `LATAM_batch_note.md`).

1. **1947–48 Rio/OAS block (20 screen candidates) → initial condition, no
   episodes.** ATOP shows F1 *continuity* (Act of Chapultepec 1945 [3010] →
   Rio Treaty 1947 [3075] + OAS Charter 1948 [3150]); trade dominance vs
   USA already in place at the window edge (CUB 0.64–0.73, Phase A). The
   acts institutionalize a pre-existing informal sphere (Keal/Hast class) —
   deepening, not entry. Roster: all 20 = US-sphere members from 1945.
   Consistent with Europe (there the acts constituted NEW memberships) and
   with CUB E003's presupposed membership. **Convention 7 registered.**
2. **E060–E063 NIC 1979–93, the showcase cycle of the batch.** E060 entry
   USSR [1979,1981] — the Phase-A-registered ROSTER CATCH (informal class:
   no treaty/bloc ever; missions/arms + credits/oil; chosen; R5 richer:
   10,316 vs 6,385). E061 severance USA [1981,1985] — imposed
   (patron-initiated rupture, E003 class): aid suspended Apr 1981, Contra
   Dec 1981, total embargo May 1985 (GSDB 296/306), harbor mining 1984 =
   guarantee inverted; Rio Treaty formal tail to 2014. E062 severance USSR
   [1990,1991] — imposed (patron collapse, R6=1). E063 re-entry USA
   [1990,1993] — chosen (embargo lifted Mar 1990, aid resumes, share
   0.02→0.31 by 1993; R6=1). UN validation passes on all four (NIC–USSR
   3.16→0.04 by 1987; NIC–USA 1.22→3.80 by 1986; full reversal 1990–93).
   Outcome honesty: D059 peak (1974) predates E060; E060's entry sign NOT
   confirmed (no acceleration — war/severance confound, recorded); the
   1983–89 collapse coincides with E061 but is WAR-CONFOUNDED (Step 7
   flag); contraction ends 1992 with the reversal (indeterminate).
3. **Caribbean accessions E064–E067** (entries from colonial status,
   chosen, R5 richer, R6=0): TTO [1962,1967] (Rio+OAS), JAM [1962,1969]
   (OAS charter only — NOT Rio, recorded exactly), SUR [1975,1977] (same),
   GUY [1985,1991] — **medium confidence, flagged**: 1966–85 non-alignment
   (UN-corroborated drift to the Soviet position without consummation) vs
   persistent Western economic ties (IMF 1978); borderline with the
   deepening convention. GUY A022 (1989–2000) overlaps the interval end ✓
   (E013 convention). JAM's Manley drift 1972–80 = within-sphere politics,
   no severance (zero families terminated).
4. **E068 CHL 1970–73 severance_threat (unconsummated)** — the region's
   negative control, E017 convention. Zero families terminated (no bloc
   exit, no Soviet treaty; the trade collapse was US-enforced — GSDB 147).
   UN shows the drift AND its reversal post-coup (USA 1.08, USSR 3.35,
   1974). Excluded from the Severance regressor. Coup = hierarchy
   enforcement, context. D015 (1970–76) attributed to polarization +
   destabilization + coup, not severance. **Convention 8 (threat
   threshold) registered.**
5. **Rejections** (batch note): DOM 1960–64, HTI 1986–87/2000–02, CRI
   1999–2003 (pressure within the sphere; **convention 9 made explicit —
   F4 is not an R2 family**); TIAR withdrawal wave BOL/NIC 2014, ECU 2016,
   MEX 2004 (single-family in the R2 set; NIC drift flagged for the
   reliability subset); drifts without consummation (GTM 1951–54, PER
   1968–75, SUR 1982–83); hierarchy-enforcement events (BRA 1964, ARG
   1976, PAN 1989, ARG 1982); ALBA = context per §6.2. CUB 1972 CMEA =
   deepening of E004. Calibration overlaps (CUB 1991, VEN 2015–21) already
   coded.

**Batch status:** 68 episodes total (E001–E068). Conventions 7–9 added to
`docs/OPEN_ISSUES.md` with E067 GUY for user ratification; earlier items
(E020 AZE, E059 MLT, MDA/UZB, batch-2 conventions) remain open. Next
batch: East Asia (4 countries — JPN/KOR entries, MNG severance, PRK shadow
case + VNM candidates per Phase A blind-spot notes), then Phase C audit.

## 2026-11-03 — Phase B batch 4 (East Asia, 5 countries) coded — PHASE B COMPLETE

**New episodes (5): E069–E073**, documented in five case notes
(`case_notes/EA_formation_entries.md`, `VNM_1975.md`, `MNG_1990.md`,
`PRK_1990.md`, `EA_batch_note.md`).

1. **E069 JPN entry USA [1945,1952]** — occupation guarantee + aid
   (GARIOA/EROA, Korean-War procurement) → Security Treaty 1951 (ATOP
   3220) in force with the peace treaty Apr 1952; 1960 revision (3375).
   Chosen (occupation constraint noted). R5 richer (16,125 vs 1,034; thin
   median n=4 caveat). Window-edge: outcome test indeterminate (convention
   3); D049 = defeat collapse (causes the entry); **no threshold
   A-episode for Japan — the 1955–73 miracle fails the episode screen,
   recorded honestly as mean-growth support (E002 class)**. Screen F2
   "break" 1951 = occupation-imports normalization, not severance.
2. **E070 KOR entry USA [1948,1954]** — ROSTER CATCH (the Phase-A-flagged
   blind spot): screen sees single-family F1 only; F2 is the aid tie
   (~$4bn grants 1945–61; share 0.70–0.82 aid-financed imports). ROK
   founding 1948 → Mutual Defense Treaty Oct 1953, in force Nov 1954
   (ATOP 3240, defense=1). Chosen (armistice-for-treaty bargain). R5
   richer (16,917 vs 1,226). UN validation impossible (ROK joined UN
   1991) — validation-limited, recorded. A036/A037 follow — mean-growth
   support with the Park-policy domestic attribution stated (E002/E007
   class). **KOR 1959–61 screen candidate rejected**: grant-aid
   conversion/reduction + GSDB 67 pressure within the sphere (convention
   9); treaty and troops untouched.
3. **E071 VNM entry USSR [1975,1978]** — completes the E008 pair
   (severance 1989–91 presupposed this membership). Soviet aid/trade
   dominant from 1975–76 → CMEA Jun 1978 + treaty Nov 1978 (ATOP 3825).
   Chosen (Chinese coercion context). R5 RICHER (10,455 vs 3,697) — H2
   sign test applies; **outcome NON-CONFIRMING (E004 class): no
   acceleration follows** (Cambodia war, mid-80s crisis; A069 belongs to
   Đổi Mới) — recorded honestly. UN passes (1.48→0.44, 1977–80). Pre-1975
   China alignment = context per §6.2.
4. **E072 MNG severance USSR [1990,1993]** — initial condition documented
   (ATOP 2370 pacts from 1936/1946; CMEA 1962 = deepening, no entry).
   Aid ends 1990–91, CMEA dissolved, troops out by 1992–93, 1966 defense
   pact (3535) replaced by weak treaty (4395) 1993. Imposed (patron
   collapse; mixed flag — democratic opening overlaps; cooperative
   separation). R6=1. UN passes (0.01→1.66 by 1993). Third-neighbor
   opening = unconsummated entry (MNG–USA flat ~3.0–3.5; E009 logic, no
   entry coded). D058 contraction 1990–93 coincides (E005 convention);
   A044 follows — mining boom, indeterminate.
5. **E073 PRK severance USSR [1990,1991], shadow case** — the patron
   initiated the break (USSR–ROK normalization 30 Sep 1990) and then
   collapsed: aid terminated, hard-currency switch Jan 1991. Imposed —
   cleanest imposed case of the batch. R6=1. 1961 treaty (3440) lapses
   1996 = formal tail; weak successor (4940) 2000. **CHN 1961 treaty
   (3445, defense=1, continuous) = context per §6.2** — documented as the
   extant Chinese defense commitment. UN: patron-driven divergence from
   first data (2.03→2.99, 1991–94; E005 class). D067 (1990–98, −26.1%)
   follows — famine era, domestic channel noted.

**New convention (10) registered** — source-dataset country-continuity
artifacts: the VNM–USA 1962–66 candidate (SEATO + share→1.00) describes
SOUTH Vietnam, not the panel's DRV series (UN data from 1977; DRV under
embargo — share 1.00 impossible). Rejected as artifact (GDR→DEU class).
Added to `docs/OPEN_ISSUES.md`.

**PHASE B COMPLETE** — five region batches done (calibration →
post-Soviet → Europe → Latin America → East Asia). **73 episodes total
(E001–E073)**: 46 entry, 25 severance, 2 severance_threat. Open items
awaiting user ruling are collected in `docs/OPEN_ISSUES.md` (conventions
1–10; E020 AZE, E059 MLT, E067 GUY; MDA/UZB). Next: Phase C audit —
coverage statement (every panel country has episodes or a documented
no-realignment determination), consistency checks across the episode
table, ROADMAP/log updates closing Step 3.

---

## Sourcing pass — annotated sources for all manual checks (3 Nov 2026)

**Task.** Before Phase C: ensure every judgment-coded determination (four judgments +
intervals of all 73 episodes; batch-note negative determinations) has annotated sources,
primary preferred. Deliverables:

1. **`docs/EPISODE_SOURCES.md`** — anchor register: M-series (13 multilateral instruments),
   B-series (37 bilateral instruments/events), N-series (12 national acts), U-series (UN acts),
   C-series (GSDB-R5 coercion case IDs), D-series (7 datasets); per-episode mapping table
   (73 rows, auto-generated); weak-spots list (10 items); verification log.
2. **`data_clean/episode_sources.csv`** — one row per episode: anchors per judgment area,
   quality grade, verification status. Generated by `code/build_episode_sources.py`
   (fails closed on mapping mismatch). `episodes.csv` unchanged — the register is the
   annotation layer, coded state preserved.

**Web verification (two rounds, ~15 searches).** Confirmed to day precision: EO 12513
(1 May 1985) / EO 12707 (13 Mar 1990); Guyana OAS accession Jan 1991; CZE/SVK Europe
Agreements 4 Oct 1993 (EUR-Lex); Mongolia–Russia treaty 20 Jan 1993; Vietnam CMEA
approval 29 Jun 1978 (32nd Session, Bucharest); Egypt treaty abrogation 14 Mar 1976;
Sadat expulsion announced 18 Jul / effective 17 Jul 1972 (NATO doc C-M(72)56); Gorbachev
Cuba brigade 11 Sep 1991; Ukraine CIS decree 19 May 2018 (NSDC 2 May); CMEA dissolution
protocol Budapest 28 Jun 1991; Mexico TIAR deposited 6 Sep 2002 / effective 6 Sep 2004;
Russia–DPRK treaty 9 Feb 2000; Venezuela OAS denunciation 27 Apr 2017; Baltic troop
completions (LTU 31 Aug 1993; EST/LVA 31 Aug 1994); Albania WP withdrawal 13 Sep 1968;
DPRK 1961 treaties (USSR 6 Jul / PRC 11 Jul); Finland–Russia treaty Jan 1992; WP 1991
acts (25 Feb Budapest / 1 Jul Prague). 24 episodes carry V-2026-11 tags.

**Grade distribution.** A (primary-instrument anchored) 64; B (dataset+acts, secondary
dating or pending flag) 7 — E007, E009, E020, E059, E063, E067, E073; C (qualitative by
construction) 2 — E004, E060. B-grades on E020/E059/E067 coincide with the OPEN_ISSUES
flags; E073 carries the shadow-case caveat.

**Remaining imprecisions (recorded, not repaired)** — 10 weak spots in the register:
USSR–YUG denunciation day (month kept); CMEA founding day (month kept); Cuba CMEA
"11 July" not re-verified (month verified); GEO CIS effective day 17 vs 18 Aug 2009;
Finland 1992 treaty English name varies; PRK shadow-case estimates; E004/E060 grade-C
construction; GSDB case details not re-pulled (IDs cited as carried); E020 validation
flag open; UN admission days standard-reference.

---

## Phase C audit — Step 3 closed (3 Nov 2026)

**Script:** `code/audit_episodes.py` — exit 0 (16 PASS, 0 FAIL, 3 warning classes).
**Report:** `docs/STEP3_AUDIT.md`.

**Coverage.** 73/73 panel countries accounted for: 44 with coded episodes (E001–E073),
29 with documented no-realignment determinations (PostSoviet/EURO/LATAM batch notes +
formation note; RUS = patron), 2 calibration-only (EGY, YUG). Screen candidates:
**128/128 resolved** — 53 episode-matched, 75 documented rejections, 0 orphans.

**Consistency.** IDs contiguous; vocabularies clean (type, patron ∈ CP §6.2 set,
voluntariness, confidence); intervals valid and matched to year columns; R2 family rule
holds on all 71 consummated episodes; the 2 threat episodes carry the required
zero-termination record; chain logic (entry↔severance per country × patron-side) holds
with no same-side overlaps; R6=1 flags (23) all start 1989–91, the designed window class.

**Warning classes (manually confirmed, not errors).** 16 first-event severances — every
one has a documented initial condition (formation rosters, 1940 incorporation,
1945–48 treaties, CIS record). 8 cross-patron transition overlaps — the designed
overlapping exit/entry intervals.

**Audit-time fix (documentation only).** GEO–USSR/RUS 1993 candidate was undocumented;
determination added to `PostSoviet_batch_note.md` (rejected: re-engagement with a sphere
never left; it is E019's documented prior condition). No coded values touched anywhere.

**Deferred.** OPEN_ISSUES.md unchanged: conventions 1–10; E020/E059/E067 flags; MDA/UZB;
turnover checklist — resolve before Step 6. **Step 3 is DONE pending those rulings.**
Next: Step 4 (RegimeChange and PowerStructure coding).

---

## 2026-11-04 — Step 4 calibration: Spain, UK, US, France and Trevijano

**Task and non-contamination.** User requested a four-country calibration using the
Step 4 methodology, followed by a separate comparison with García-Trevijano. CCP and
primary legal/institutional records were evaluated first; Trevijano sources were read
second. No outcomes, V-Dem, or Polity were used. Full report:
`case_notes/Step4_Trevijano_calibration.md`. This is a calibration record, not a
country-year build or panel merge.

**Operational rulings incorporated.** A political system baseline does not require a
codified constitution (UK/Westminster); the effective panel date is the year the second
qualifying dimension/component becomes operative, with the interval retained;
apparatus restructuring requires >=2 distinct components among coercive,
administrative, judicial, and fiscal machinery within 3 calendar years; one act cannot
satisfy 2 dimensions/components through relabelling.

**Calibration determinations.** Power-structure episodes accepted: Spain 1976–78
(threshold 1977); UK 1948–50 (threshold 1950); France 1958, 1986–88 (threshold 1988),
and 2008–09 (threshold 2009); none accepted for the US in the calibration record.
Apparatus episodes accepted: Spain 1977; UK 2005–09 (threshold 2007); US 1947–49 and
1977–78; France 1958–59. Formal changes were coded separately. Spain 2011 and the US
27th Amendment were rejected under the access/organization-of-power definition;
UK 1998–2000 and France 1971–74 were rejected as separate power-structure episodes;
US Watergate was treated as operation of existing checks.

**Trevijano contrast.** His own statements distinguish: Spain's one-party to
multi-state-party transition without democratic representation/separation/control;
UK district representation and effective control without separation; France's
uninominal representation and direct presidency without complete separation; and US
representation plus separation. The binary event rule detects partial change, not
arrival at his democratic ideal. Later MCRC articles applying his theory to France
were explicitly identified as secondary authors, not direct Trevijano quotations.

**Issues exposed for user review before the full sweep.** (1) Party financing:
France 1988 accepted as systematic state support for parties, while US candidate
subsidies were not treated as equivalent; this boundary needs review. (2) Vertical
devolution alone was not counted as UK independence of representation. (3) The
calibration detects partial transformation and must not be written as democratic
completion. (4) Ministry creation/reorganization counts as apparatus evidence only
when the organizational change and component are explicit. No existing Step 1–3
values were changed.

## 2026-11-04 — Step 4 calibration: operational update after review

Coding Protocol §§3–4.1 and 5 now register the calibration clarifications:
uncodified-order baselines; formal versus effective dates; change without democratic
completion; franchise versus independence of representation; vertical devolution;
durable organizational party–state integration versus candidate subsidies; normal
checks versus new control; and substantive administrative reorganization versus
renaming/routine agency creation. The four dimensions, three-year windows, two-
dimension/component thresholds, and outcome-blind rules are unchanged.

PS-FRA-02 (France 1986–88) is now **conditional**, not accepted: its dimension (b)
evidence is clear, but dimension (c) depends on demonstrating that the 1988 law
integrated permanent party organizations into the state rather than merely subsidizing
candidates or campaigns. The US candidate-financing rejection is subject to exactly
the same test. No other calibration determination changed. The calibration note and
this log were updated; no panel or Step 1–3 coded data were touched.

---

## 2026-12-13 — Step 1 complete: post-2015 turnover verified and corrected

**Task and coverage.** Completed the 2016–2019 extension for the full 73-country
roster. The audit used the Archigos 4.1 codebook's effective-leader and exit-manner
rules, national government/constitutional records, contemporaneous reporting or CRS
country reports, and REIGN's August 2021 leader-month file as an independent
cross-check. REIGN explicitly presents its leader series as an Archigos extension.
The temporary audit extract was not added as a rebuild dependency.

**Source register.** `data_clean/turnover_post2015_checklist.csv` now has 62 rows:
56 event country-years across 44 countries and six explicit no-turnover
determinations (CHE, CUB, POL, ROU, VEN, VNM). Every row has `verified=True` and
populated `source1` and `source2` fields with named sources and URLs. The builder
fails on unverified rows, missing basis/source fields, unknown countries, duplicate
event country-years, and events outside 2016–2019. Merged events are labelled
`hand_verified`.

**Missing events added (16).** AUT 2016/2019; BRA 2016; GEO 2018/2019; HTI 2016;
ISL 2016; ITA 2016; KOR 2016; LTU 2019; LVA 2016; MDA 2016/2019; MNG 2017;
PER 2016; PRT 2016. Acting and caretaker leaders were also restored inside annual
rows for ARM, AUT, BGR, FIN, HRV, HTI, and ISL. Multiple replacements in a year
remain one panel event, with the sequence retained in `leader_in`.

**Office-consistency corrections.** Removed CUB 2018: Díaz-Canel became state
president, but Raúl Castro remained Communist Party first secretary and effective
leader until 2021. Removed POL 2017 and ROU 2017/2018: the Archigos/REIGN
presidential series continued under Duda and Iohannis, so prime-ministerial changes
are not substituted into those series. LTU and MNG likewise retain their presidential
series, adding Nausėda 2019 and Battulga 2017. GEO follows the post-restructuring
prime-ministerial executive, adding Bakhtadze 2018 and Gakharia 2019. CHE remains
zero because the Federal Council is a collective executive. VEN and VNM retain
Maduro and Nguyễn Phú Trọng respectively.

**Exit-manner corrections.** KOR 2017 is regular: Park's removal followed National
Assembly impeachment and Constitutional Court adjudication. PER 2018 is regular:
Kuczynski resigned and Vice President Vizcarra constitutionally succeeded him,
matching the Archigos Nixon precedent. Post-2015 irregular events are ARM 2018
(popular revolt), BOL 2019 (military-pressure removal), and MDA 2019 (the June
rival-government/dual-authority phase). MDA's later November no-confidence change
is regular but shares the annual event row.

**Result and verification.** `data_clean/turnover.csv` has 916 turnover events
across 72 countries, 131 irregular exits, 860 Archigos events, and 56 verified manual
events. Validation confirmed 5,475 unique country-year rows, exact equality of all
pre-2016 values with the prior output, a 56/56 key match between the checklist and
merged manual events, no `hand_unverified` rows, three post-2015 irregular events,
and zero CHE turnover. Step 1's checklist-verification deferral is closed; the panel
merge remains Step 5.

---

## 2026-12-13 — Step 4 rule revision and full-period Mexico example

**Task.** Revised the formal `RegimeChange` and effective `StructuralChange`
(`power_structure`) rules and applied them to Mexico for every year 1945–2019.
No economic outcomes, V-Dem, or Polity evidence was used. Deliverables:
`case_notes/MEX_Step4_example.md` and `data_clean/regime_structural.csv`.
The example remains calibration material pending user review and is not panel-merged.

**RegimeChange revision.** CCP identifies an amendment candidate; the legal text must
establish direct national political content. Qualifying content is national voting or
candidacy, national party competition, selection/composition/tenure/removal of national
executive or legislative officers, national emergency powers, or checks among national
institutions. Subnational devolution/local offices, rights, economic/social policy,
ordinary criminal procedure, labor rules, public administration, technical renaming,
and transitional implementation do not qualify by themselves. Mixed decrees qualify
through one substantive national component. Multiple acts collapse to one annual
indicator. The UK calibration note now records that devolution alone is excluded under
this national-scope clarification.

**StructuralChange revision.** `StructuralChange` is the episode label and
`power_structure` remains the panel field. Each dimension needs an authoritative act
plus implementation and operative evidence. The three-year test uses effective years,
with `end-start <= 2`; delayed implementation cannot create an event retroactively.
Electoral governance can support dimension (a) only when authority actually leaves
executive control. PR-seat or seat-share changes alone are arithmetic representation,
not dimension (b): exclusion or party-dependence must change. Rule-based financing of
permanent ordinary party activities can satisfy dimension (c)'s durable-integration
test; replacing discretionary ruling-party capture with multiparty state integration
is direction-mixed change. Elections and alternation corroborate operation but cannot
supply a dimension or move the threshold date.

**Mexico formal audit.** CCP records 60 amendment years. The revised content review
accepts 36 RegimeChange years and excludes 24, with every accepted event and every
exclusion reason listed in the case note. The 1988 foreign-policy-principles amendment
is excluded because it did not change institutional authority. The 2016 Mexico City
reform is excluded under the subnational/renaming boundary. All accepted rows use CCP
plus the Cámara de Diputados decree/article record, with additional INE, judicial,
and legal sources for load-bearing judgments.

**Accepted StructuralChange.** PS-MEX-01 [1994,1997], principal year **1997**,
medium-high confidence. Dimension (a) is the 31 December 1994 judicial redesign,
implemented 1 February 1995, with expanded Supreme Court constitutional review and
Federal Judicial Council; operative review is independently documented. Dimension (c)
is the 22 August 1996 electoral/party-finance reform, effective in the 1997 federal
election: permanent party organizations received rule-based public financing while
discretionary PRI-state capture declined. IFE autonomy supplies additional (a), not a
new dimension. Effective years 1995 and 1997 satisfy the three-year rule. The 1997
Chamber result and 2000 presidential alternation corroborate operation; neither is a
new event or dimension.

**Rejected combinations.** The note explicitly rejects or holds below threshold
1951, 1953, 1960–63, 1966–67, 1969, 1972–74, 1977–82, 1982, 1985–87, 1990–93,
1993–95, 1999–2004, 2007–09, 2011–14, 2013–16, and 2019. The main grounds are one
dimension only, seat arithmetic without changed independence, continued executive
control, no operative second dimension, or effective dates outside the window. Thus
the annual example has 36 formal ones and a single structural one in 1997.

---

## 2026-12-13 — CHISOLS v5.0 acquired

Downloaded the official CHISOLS v5.0 state-year and leader-level CSV/DTA files,
user manual, paired country narratives, and master bibliography from chisols.org into
`data_raw/CHISOLS/`. The state-year file has 11,338 rows and 113 fields for
1919–2018; the leader file has 2,746 spells. Coverage is 69/73 panel countries;
ISL, LUX, MLT, and SUR are absent. `docs/DATA_SOURCES.md` now records exact paths,
variables, continuity rules, and limitations, and `paper/bib.bib` adds Mattes, Leeds
& Matsumura (2016). CHISOLS is available for Turnover reconciliation and SOLS
robustness. Its Polity/CGV/GWF-derived regime fields are validation inputs only and
do not replace legal-event RegimeChange or effective StructuralChange coding.

---

## 2026-12-19 — Step 4 ten-country sweep completed with Cuba and Vietnam

**Workflow.** Completed the requested ten-country sweep in five two-agent waves:
ESP/FRA, DEU/RUS, GBR/ITA, POL/VEN, and CUB/VNM. Agents wrote country-specific notes
and staging CSVs; the parent reviewed legal/operative reasoning, validated IDs and
windows, and performed each canonical merge. Interrupted agents were resumed with
their original context. The exact end-to-end procedure and reasoning are registered
in `docs/STEP4_CODING_WORKFLOW.md`.

**Final wave.** CUB has 19 RegimeChange years and six StructuralChange episodes with
principal years 1952, 1959, 1961, 1976, 1993, and 2019. PS-CUB-03 (1961) is medium
confidence with 1962 as a consolidation-based alternative endpoint. VNM has 30
RegimeChange years and one StructuralChange episode, PS-VNM-01 in 1946. VNM maintains
DRV-to-unified-Vietnam continuity, date-corrects the 1959 Constitution, excludes
South Vietnamese legal events, and does not code Đổi Mới as a structural event by
itself. Both countries' annual rows are merged into
`data_clean/regime_structural.csv`, with named sources and rejected candidates in
`case_notes/CUB_Step4.md` and `case_notes/VNM_Step4.md`.

**Requested sweep totals.** Including the earlier MEX example, the eleven countries
coded under this workflow have 825 annual rows, 342 formal RegimeChange events, and
54 StructuralChange threshold events. Country counts are: MEX 36/1, ESP 24/3,
FRA 24/3, DEU 30/5, RUS 30/4, GBR 42/6, ITA 34/3, POL 39/11, VEN 34/11,
CUB 19/6, VNM 30/1 (formal/structural). All are calibration pending user review.

**Canonical scope.** ARG and BRA were added in a separate committed wave and are
preserved. The complete canonical file therefore has 13 countries and 975 rows.
BOL and CHL have separate case notes/staging files but were not part of this merge.
The final audit checks annual spines, sequential IDs, structural threshold placement,
case-note linkage and source registers, CCP dispositions, effective windows, and
preservation of pre-existing canonical rows.

---

## 2026-12-20 — Step 4 continuation: Bolivia and Chile merged

Audited the pre-existing BOL and CHL case notes/staging files with two agents against
`docs/STEP4_CODING_WORKFLOW.md`, then merged both into
`data_clean/regime_structural.csv`.

BOL has 41 RegimeChange years and 12 StructuralChange episodes, with principal years
1951, 1956, 1966, 1974, 1979, 1980, 1982, 1997, 2000, 2008, 2009, and 2019. The audit
corrected the note's CCP summary: eight CCP events qualify directly; 2002 and 2005
are positive through separate statutes. No annual coded value changed.

CHL has 38 RegimeChange years and six StructuralChange episodes, with principal years
1973, 1977, 1987, 1990, 2006, and 2016. The audit corrected RC-CHL-29's description:
Law 19.806 Article 20 extended party-affiliation ineligibility to Public Ministry
personnel. No annual coded value changed.

Both audits confirmed 75-row spines, sequential IDs, named sources, complete CCP
dispositions, distinct effective dimensions, three-year windows, and no rolling
persistence. The canonical file now contains 15 countries and 1,125 rows. All 975
pre-existing rows were preserved exactly. Results remain calibration pending user
review.

---

## 2026-12-20 — Step 4 continuation: Colombia and Peru merged

Completed COL and PER with two agents using `docs/STEP4_CODING_WORKFLOW.md`, reviewed
the interpretation-sensitive episodes, validated the annual files, and merged both
into `data_clean/regime_structural.csv`.

COL has 33 RegimeChange years and six StructuralChange episodes, with principal years
1956, 1958, 1974, 1991, 2006, and 2018. PS-COL-03 retains the long 1957–1974 National
Front process interval, but its two effective dimensions—open presidential competition
and the end of mandatory partisan alternation—both operate in 1974. PS-COL-01 is medium
confidence. The 1994 permanent party-finance mechanism is distinguished from the 2003
amount revision.

PER has 31 RegimeChange years and nine StructuralChange episodes, with principal years
1948, 1962, 1968, 1980, 1992, 1995, 1997, 2000, and 2006. PS-PER-06 records 1996 as an
alternative endpoint if Constitutional Court installation rather than CNM operation is
required. PS-PER-09 is medium confidence: its party–state dimension rests on recurring
non-electoral state-media support beginning in 2004, not the unimplemented direct cash
fund. A strict cash-only interpretation removes that episode. The 2019 candidate window
is rejected because the JNJ/finance machinery lacked operative implementation and only
one self-executing dimension was established.

Both country notes contain named URL sources, complete CCP dispositions, non-CCP acts,
operative evidence, rejected windows, and confidence judgments. Validation confirmed
75-row spines, sequential IDs, structural threshold placement, and source linkage. The
canonical file now has 17 countries and 1,275 rows; all 1,125 pre-existing rows were
preserved exactly. Results remain calibration pending user review.

---

## 2026-12-20 — Step 4 continuation: Greece and Hungary merged

Completed GRC and HUN with two agents using `docs/STEP4_CODING_WORKFLOW.md`, resumed
the interrupted Greece agent with its original context, reviewed the substantive
judgments, validated both annual files, and merged them into
`data_clean/regime_structural.csv`.

GRC has 34 RegimeChange years and five StructuralChange episodes, with principal years
1947, 1967, 1974, 1985, and 1998. PS-GRC-01 is medium confidence because its checking
dimension treats the 1946 Parliament as reconstituted after dictatorship and occupation;
rejecting that interpretation removes the 1947 episode. PS-GRC-04 uses durable party
finance in 1984 and closed-list representation in 1985, with 1986 retained as the
alternative endpoint based on the presidential-power transfer. PS-GRC-05 pairs the 1997
replacement permanent-party finance cycle with the Ombudsman's operation in 1998;
rejecting replacement finance as mere persistence removes that episode. All 15 CCP
constitutional events have recorded dispositions, and the 1967 CCP non-event is accepted
through the coup instruments.

HUN has 38 RegimeChange years and four StructuralChange episodes, with principal years
1946, 1949, 1990, and 2011. PS-HUN-01 is medium-high confidence and pairs the operative
1945 party-list election with the 1946 republican allocation of checking authority.
PS-HUN-04 is medium confidence: the principal reading pairs the 2010 constitutional-review
restriction with operative public-media appointment capture in 2011; 2012 is retained as
an alternative endpoint using judicial-administration implementation. The 2017–2019
candidate is rejected because the separate administrative courts never operated and
campaign/KESMA evidence did not establish a second qualifying dimension. All 32 CCP event
years have dispositions, including the documented 1995 CCP/official-record discrepancy.

Both notes contain named URL source registers, accepted formal ledgers, non-CCP statutes,
operative evidence, rejected windows, confidence judgments, and annual-ID linkage.
Validation confirmed 75-row spines, exact schemas, binary indicators, sequential IDs,
structural threshold placement, source-key coverage, and effective pairs satisfying the
three-year rule. The canonical file now has 19 countries and 1,425 rows, with 656 formal
and 121 structural events; all 1,275 pre-existing rows were preserved byte-for-byte.
Results remain calibration pending user review.


---

## 2026-12-27 — Step 4 continuation: Portugal, Ireland, Estonia, and Latvia merged

Completed PRT/IRL and EST/LVA in successive parallel-agent waves, then reviewed and
merged all four into `data_clean/regime_structural.csv`. For EST/LVA the parent prepared
compact country-specific CCP packs: complete annual chronologies with explicit coverage
flags and event-only content rows. This reduced repeated full-file reads while preserving
the legal-content, operative-evidence, complete-disposition, and independent-validation
requirements. CCP covers EST/LVA only from 1991; earlier years were screened through
relevant union-republic and restoration legal records rather than treated as non-events.

PRT has 48 RegimeChange years and five StructuralChange episodes in 1974, 1977, 1990,
1998, and 2005. PS-PRT-01 retains 1975 and 1976 as alternative transition endpoints.
PS-PRT-03, PS-PRT-04, and PS-PRT-05 are medium-high confidence and review-sensitive
because each pairs a replacement permanent-party financing mechanism with a separately
documented checking change; treating the financing replacement as persistence removes
the corresponding episode. All 14 CCP events have sourced dispositions.

IRL has 40 RegimeChange years and three StructuralChange episodes in 1998, 2012, and
2016. PS-IRL-01 is medium-high confidence and pairs independent constituency review
with permanent party finance. PS-IRL-02 is medium confidence, pairing the six-month
Dáil by-election backstop with actual judicial-remuneration reductions; 2011 is an
alternative endpoint. PS-IRL-03 is medium confidence and depends on treating the 2016
gender-balance condition on recurring party funding as a new party–state relationship,
paired with the operative Oireachtas inquiry framework. All 21 CCP amendments are
dispositioned, including three exclusions.

EST has 28 RegimeChange years and two high-confidence StructuralChange episodes in
1990 and 1993. The first pairs the end of the Communist Party monopoly with competitive
territorial candidate representation; the second pairs party-list/exclusion-threshold
representation with operative constitutional review. The 2007 preamble-only and 2015
local-voting-age amendments are excluded, while both years remain formally positive
through separate national statutes. The first durable party-funding cycle began in 1996
but did not create an episode because no second timely dimension was established.

LVA has 31 RegimeChange years and four StructuralChange episodes in 1990, 1993, 1999,
and 2010. PS-LVA-02 is medium-high confidence; the others are high confidence. The 1999
threshold follows the transitional text that made the presidential term limit effective
at the next election. The 2010 threshold pairs operative judicial self-governance with
the new voter-initiated Saeima recall capacity; permanent party subsidies began in 2012
but were not reused for a rolling episode. All 15 CCP event years have dispositions,
including four substantive exclusions with separate qualifying statutes.

All four notes contain named URL source registers, accepted formal ledgers, CCP and
non-CCP dispositions, operative evidence, rejected windows, and confidence judgments.
Independent validation confirmed 75-row spines, exact schemas, binary indicators,
sequential IDs, source keys, structural threshold placement, and effective windows.
The canonical file now has 23 countries and 1,725 rows, with 803 formal and 135
structural events; all 1,425 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-28 — Step 4 continuation: Lithuania, Belarus, Ukraine, and Moldova merged

Completed LTU/BLR and UKR/MDA through parallel agents using compact CCP inputs and the
unchanged substantive protocol. The interrupted UKR agent was resumed with its original
context after the usage-window interruption. All four countries were independently
reviewed, validated, and merged into `data_clean/regime_structural.csv`.

LTU has 26 RegimeChange years and four StructuralChange episodes in 1990, 1993, 1997,
and 2000. PS-LTU-03 and PS-LTU-04 are medium-high confidence, with alternative endpoints
1996 and 1999 respectively. The content-only 1990 CCP event is preserved and adjudicated
from official restoration instruments. The 1996 and 2002 CCP amendments are excluded for
property/local content while separate national statutes qualify; the 2006 central-bank
amendment is excluded and 2006 is zero.

BLR has 25 RegimeChange years and four StructuralChange episodes in 1990, 1991, 1994,
and 1996. PS-BLR-01 and PS-BLR-02 are medium-high confidence; the latter depends on the
actual 1991 Communist Party organizational suspension rather than persistence of the
1990 multiparty reform. PS-BLR-04 is medium-high confidence and codes the officially
promulgated text separately from actual institutional operation despite the contested
1996 referendum; 1997 is retained as an alternative endpoint based on the National
Assembly's first session. All three CCP events are accepted, and the different CCP
country labels are documented without altering the underlying chronology.

UKR has 35 RegimeChange years and six StructuralChange episodes in 1990, 1991, 1998,
2006, 2012, and 2016. PS-UKR-01, PS-UKR-02, PS-UKR-05, and PS-UKR-06 are medium-high
confidence. PS-UKR-02 avoids rolling persistence by pairing the new 1991 presidency with
the Communist Party suspension/prohibition rather than reusing 1990 sovereignty. The
1994 CCP amendment is excluded for Crimea/local content while separate national statutes
qualify. The 2000 referendum is rejected because no constitutional amendment was enacted.
The content-only 1978, 1989, and 1990 events and all 13 chronology events are adjudicated.

MDA has 31 RegimeChange years and five StructuralChange episodes in 1990, 1991, 1994,
2000, and 2016. PS-MDA-01 and PS-MDA-05 are medium-high confidence. Parent review
corrected PS-MDA-02's effective pair to 1991–1991 because both independence and direct
presidential electoral control were effective in 1991; 1990 remains the process start
and the principal year is unchanged. The content-only 1978 event is accepted, the
chronology-only 2013 event lacks a corresponding official amendment but has separate
qualifying statutes, and the chronology-only 2018 event is excluded. The 2019 mixed
system supplies dimension (b) but no second effective dimension, so 2019 is structurally
zero.

Each note contains named URL sources, a complete formal ledger, all CCP dispositions,
non-CCP screening, operative evidence, rejected windows, confidence judgments, and
annual-ID linkage. Validation confirmed exact schemas, 75-row spines, binary indicators,
sequential IDs, structural placement, source keys, and effective windows. The canonical
file now has 27 countries and 2,025 rows, with 920 formal and 154 structural events;
all 1,725 rows preceding this four-country group were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-28 — Step 4 continuation: Uzbekistan and Turkmenistan merged

Completed UZB and TKM with parallel agents using compact CCP inputs, independently
reviewed their substantive judgments, and merged both into
`data_clean/regime_structural.csv`.

UZB has 30 RegimeChange years and seven StructuralChange episodes in 1990, 1991, 1997,
2005, 2009, 2011, and 2019. PS-UZB-01, PS-UZB-02, PS-UZB-03, PS-UZB-05, and PS-UZB-06
are medium-high confidence. The overlapping 1990–1991 episodes use new operative
changes rather than recycling the presidency. The 1997 episode uses the Constitutional
Court's 1996 operation and the party-access regime's 1997 effective date. PS-UZB-05
rests on operative opposition checking and the distinct ecological/corporate selection
channel, not seat totals. PS-UZB-06 uses the self-executing prospective presidential-term
rule. The chronology-only 2018 amendment is excluded as local-only while a separate
national public-control statute qualifies; chronology-only 2019 is accepted on official
constitutional texts.

TKM has 22 RegimeChange years and five StructuralChange episodes in 1992, 2003, 2008,
2013, and 2017. PS-TKM-01 and PS-TKM-02 are medium-high confidence; PS-TKM-04 is medium
confidence because the second party was government-aligned and exile opposition remained
excluded. PS-TKM-02's party–state dimension depends on ex officio incorporation of party
and public-organization leaders into the operative supreme People's Council. PS-TKM-05
uses actual Ombudsman constitution and operation in 2017, not merely its 2016 formal
creation. The 1995 neutrality amendment is excluded while a separate parliamentary
statute qualifies; chronology-only 2017 is accepted on the official constitutional text.
The 2012 Party Act's media/premises/election reimbursement provisions do not satisfy the
permanent-party financing test.

Both notes contain named URL sources, complete formal and CCP ledgers, pre-1991 and
non-CCP screening, operative evidence, rejected structural windows, and confidence
judgments. Validation confirmed 75-row spines, sequential IDs, source linkage, binary
flags, and effective windows. The canonical file now has 29 countries and 2,175 rows,
with 972 formal and 166 structural events; all 2,025 pre-existing rows were preserved
byte-for-byte. Results remain calibration pending user review.


---

## 2026-12-28 — Step 4 continuation: Kazakhstan and Kyrgyzstan merged

Completed KAZ and KGZ with parallel agents using compact CCP inputs, independently
reviewed all proposed episodes, and merged both into
`data_clean/regime_structural.csv`.

KAZ has 23 RegimeChange years and eight StructuralChange episodes in 1990, 1991, 1993,
1995, 1999, 2004, 2007, and 2012. PS-KAZ-04 is medium-high confidence with 1996 as an
alternative endpoint if bicameralism is dated to its first sitting. PS-KAZ-01, PS-KAZ-04,
PS-KAZ-05, PS-KAZ-06, PS-KAZ-07, and PS-KAZ-08 retain review-sensitive institutional,
representation, or party-finance judgments. The 2004 episode documents actual but unequal
implementation of party-nominated electoral commissions. The 2007 First President-specific
tenure exemption is explicitly flagged. Permanent-party financing becomes structurally
effective in the 2010 budget cycle and pairs with the electoral admission rule operating
in 2012. The 2019 capital-renaming amendment is excluded.

KGZ has 28 RegimeChange years and eight StructuralChange episodes in 1990, 1991, 1993,
1995, 2005, 2007, 2010, and 2017. PS-KGZ-04 is medium confidence with 1996 as an
alternative endpoint if the contested 1994 displacement is not accepted as an operative
new allocation. PS-KGZ-08 is medium confidence and fails if the amended executive/judicial
provisions are judged to lack operative reallocation in 2017. The 2005 revolution supplies
no structural dimension; PS-KGZ-05 instead pairs the 2003 institutional redesign with the
2005 removal of nationwide-list representation. The 2001 language-only CCP amendment is
excluded while separate electoral amendments qualify. No permanent-party public-finance
mechanism was established through 2019.

Both notes contain named URL sources, complete formal and CCP ledgers, pre-1991/non-CCP
screening, operative evidence, rejected windows, and confidence judgments. Validation
confirmed 75-row spines, sequential IDs, source linkage, binary flags, and effective
windows. The canonical file now has 31 countries and 2,325 rows, with 1,023 formal and
182 structural events; all 2,175 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-28 — Step 4 continuation: Tajikistan and South Korea merged

Completed TJK and KOR with parallel agents using compact CCP inputs, independently
reviewed their formal and structural judgments, and merged both into
`data_clean/regime_structural.csv`.

TJK has 31 RegimeChange years and five StructuralChange episodes in 1990, 1991, 1996,
2000, and 2016. PS-TJK-01, PS-TJK-02, and PS-TJK-03 are medium-high confidence. The 1996
episode uses actual Constitutional Court adjudication rather than the 1994 Constitution
or 1995 Court formation; 1995 is retained as a less conservative alternative. The peace
process is consolidated into PS-TJK-04 in 2000, and a separate 2001–2003 structural
episode is rejected. PS-TJK-05 pairs the incumbent term-count reset with the new
religious/atheistic party-access exclusion. All four CCP events are accepted on official
legal content, and no party-finance dimension is inferred from candidate funds or private
resources.

KOR has 55 RegimeChange years and twelve StructuralChange episodes in 1946, 1948, 1960,
1961, 1963, 1971, 1972, 1980, 1981, 1988, 1992, and 2004. The high formal count rests on
a complete national statutory ledger rather than CCP amendments alone. PS-KOR-01 is
medium-high confidence because the 1946 Interim Legislative Assembly had real but
subordinate delegated authority. PS-KOR-06 uses the 1969 term change and the electoral
exclusion rule's actual 1971 operation. PS-KOR-08 and PS-KOR-09 are separated by new 1980
and 1981 effective changes, not rolling persistence. PS-KOR-10 uses actual Constitutional
Court constitution/operation in 1988 with 1989 as a first-ruling robustness endpoint.
PS-KOR-11 and PS-KOR-12 are medium-high confidence because of the electoral-enforcement
and party-primary interpretation. The 2019 election bill is excluded because it was
promulgated in 2020; 2019 remains formally positive through a separate parliamentary
petition/checking amendment. All nine CCP events are dispositioned and 1945–1947 are
explicitly outside CCP coverage.

Both notes contain named URL sources, accepted formal ledgers, CCP and non-CCP screening,
operative evidence, rejected structural windows, and confidence judgments. Validation
confirmed 75-row spines, sequential IDs, source linkage, binary flags, and effective
windows. The canonical file now has 33 countries and 2,475 rows, with 1,109 formal and
199 structural events; all 2,325 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-28 — Step 4 continuation: Armenia and Azerbaijan merged

Completed ARM and AZE with parallel agents using compact CCP inputs, independently
reviewed their substantive judgments, and merged both into
`data_clean/regime_structural.csv`.

ARM has 23 RegimeChange years and four StructuralChange episodes in 1990, 1991, 1995,
and 2018. PS-ARM-01 is medium-high confidence and PS-ARM-04 is medium-high confidence.
The latter uses the actual 2018 operation of parliamentary government and indirect
presidential selection rather than the 2015 formal amendment. The content-only 1978 and
1990 CCP events are adjudicated from official instruments. No party-finance structural
episode is dated because actual support is documented but its first-payment year remains
unresolved; the 2016–2017 CEC alternative is also rejected on operative-independence
grounds. Turnover in 2018 is corroboration only.

AZE has 30 RegimeChange years and four StructuralChange episodes in 1990, 1991, 2004,
and 2016. PS-AZE-02 and PS-AZE-04 are medium-high confidence. PS-AZE-02 uses new 1991
sovereign/parliamentary arrangements and actual Communist Party dissolution/asset
transfers rather than persistence of the 1990 presidency. PS-AZE-03 uses territorial
representation operating in 2003 and individual constitutional complaints actually
adjudicated in 2004. PS-AZE-04 retains 2017 as an alternative endpoint if vice-presidential
operation is dated from its first appointment. The 2009 removal of presidential term
limits is dimension (d) alone and supplies no structural episode. All five CCP events
are accepted on official legal content.

Both notes contain named URL sources, complete formal and CCP ledgers, non-CCP screening,
operative evidence, rejected structural windows, and confidence judgments. Validation
confirmed 75-row spines, sequential IDs, source linkage, binary flags, and effective
windows. The canonical file now has 35 countries and 2,625 rows, with 1,162 formal and
207 structural events; all 2,475 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-28 — Step 4 continuation: Georgia and Japan merged

Completed GEO and JPN with parallel agents using compact CCP inputs, independently
reviewed their substantive judgments, and merged both into
`data_clean/regime_structural.csv`.

GEO has 25 RegimeChange years and seven StructuralChange episodes in 1990, 1991, 1992,
1995, 2004, 2006, and 2008. PS-GEO-03, PS-GEO-06, and PS-GEO-07 are medium confidence.
The 1992 representation dimension uses the primary State Power law plus Transparency
International and IPU because the official CEC historical PDF was inaccessible; that
limitation is explicit. PS-GEO-06 pairs new 2005 executive/judicial rules with actual
2006 permanent-party payments. Deferred full-PR and indirect-presidential rules in the
2017–2018 reforms are not backdated. The chronology-only 1978 event is accepted from its
primary text; excluded constitutional amendments in 2000, 2003, 2009, and 2018 have
separate qualifying statutory bases.

JPN has 22 RegimeChange years and two StructuralChange episodes in 1947 and 1996.
PS-JPN-01 preserves the 1946 constitutional promulgation and 1947 operative date and
pairs restored opposition competition with the operative parliamentary/judicial order.
PS-JPN-02 is medium-high confidence and pairs recurring permanent-party subsidies in
1995 with the replacement electoral system's first operation in 1996; 1995 is retained
as an alternative legal-capacity endpoint. Occupation authority is not separately
relabeled as a domestic structural dimension, and private-finance regulation is not
treated automatically as party–state integration. CCP's sole 1946 event is accepted,
and all 74 non-event years are screened for national statutes.

Both notes contain named URL sources, complete formal and CCP ledgers, non-CCP screening,
operative evidence, rejected structural windows, and confidence judgments. Validation
confirmed 75-row spines, sequential IDs, source linkage, binary flags, and effective
windows. The canonical file now has 37 countries and 2,775 rows, with 1,209 formal and
216 structural events; all 2,625 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-28 — Step 4 continuation: Mongolia and North Korea merged

Completed MNG and PRK with parallel agents using compact CCP inputs, independently
reviewed their judgments, normalized structural IDs to the project convention, and
merged both into `data_clean/regime_structural.csv`.

MNG has 36 RegimeChange years and two StructuralChange episodes in 1990 and 1992.
PS-MNG-01 is high confidence and pairs the end of the MPRP's constitutional monopoly
with the new presidency's term constraint; additional Baga Hural and representative
changes do not create another episode. PS-MNG-02 is medium-high confidence and pairs
the new all-territorial legislature with direct, term-limited presidential selection.
Early publication/procedural disputes are disclosed, the invalidated 1999 amendment is
excluded, and the 2001, 2013, and 2019 formal/effective dates remain distinct. Recurring
party-finance text is not used structurally without actual payment or appropriation
evidence. All 12 CCP events are dispositioned, including two local-only exclusions.

PRK has 15 RegimeChange years and one StructuralChange episode, PS-PRK-01 in 1948.
The episode is medium confidence because authenticated early gazette coverage is
incomplete; 1947 is retained as an alternative endpoint pairing the 1946 centralization
with the indirect central Assembly. The retained 1948 pair uses actual SPA operation and
direct territorial representation. All 12 CCP events are dispositioned, with 2013
excluded for preamble/education content. The non-CCP 1946, 1947, 1956, and 1990 acts are
sourced, while 2010 is excluded as court renaming. Leader succession, famine, economic
outcomes, and regime ratings do not decide either variable.

Both notes contain named URL sources, complete formal and CCP ledgers, non-CCP screening,
operative evidence, rejected structural windows, and confidence judgments. Validation
confirmed 75-row spines, sequential IDs, source linkage, binary flags, and effective
windows. The canonical file now has 39 countries and 2,925 rows, with 1,260 formal and
219 structural events; all 2,775 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-28 — Step 4 continuation: Bulgaria and Romania merged

Completed BGR and ROU with parallel agents using compact CCP inputs, independently
reviewed their formal and structural judgments, and merged both into
`data_clean/regime_structural.csv`.

BGR has 30 RegimeChange years and six StructuralChange episodes in 1949, 1990, 1991,
2004, 2009, and 2014. PS-BGR-01, PS-BGR-04, and PS-BGR-06 are medium-high confidence.
The 1949 episode depends on operative opposition/nomination exclusion and organizational
dependence rather than seat arithmetic. PS-BGR-04 pairs party subsidies operating in 2002
with the judicial amendment effective in 2004. PS-BGR-05 pairs the operational judicial
Inspectorate in 2008 with single-member districts operating in 2009. PS-BGR-06 pairs the
partial CEC selection transfer with newly operative preference voting and records
continuing party influence. All 12 CCP events are accepted after content review.

ROU has 42 RegimeChange years and six StructuralChange episodes in 1946, 1948, 1989,
1992, 2008, and 2016. PS-ROU-01 is medium-high confidence. PS-ROU-05 is medium confidence
and expressly review-sensitive because its party–state dimension is a substantive change
to an existing permanent-finance regime, paired with candidate-centred territorial
representation operating in 2008. PS-ROU-06 pairs autonomous electoral administration
with the restoration of list dependence in 2016. The revolutionary threshold is dated to
1989 from the operative CFSN transfer and party legalization, with 1990 elections as
corroboration. All 24 CCP events are dispositioned, including local/territorial exclusions
in 1956 and 1959, and 20 non-CCP years have independent legal bases. The note uses inline
named source keys D1–D51 and O1–O10 rather than S-prefixed keys.

Both notes contain named URL sources, complete formal and CCP ledgers, non-CCP screening,
operative evidence, rejected structural windows, and confidence judgments. Validation
confirmed 75-row spines, sequential IDs, source linkage, binary flags, and effective
windows. The canonical file now has 41 countries and 3,075 rows, with 1,332 formal and
231 structural events; all 2,925 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-29 — Step 4 continuation: Costa Rica and Dominican Republic merged

Completed CRI and DOM with parallel agents using compact CCP inputs, independently
reviewed their formal and structural judgments, and merged both into
`data_clean/regime_structural.csv`.

CRI has 32 RegimeChange years and six StructuralChange episodes in 1948, 1949, 1969,
1975, 1998, and 2003. PS-CRI-03, PS-CRI-05, and PS-CRI-06 are medium-high confidence.
The 1948 Junta concentration/opposition exclusion and 1949 independent electoral
administration/restored representation remain distinct episodes. PS-CRI-03 depends on
documented operation of the treaty-consent rule. PS-CRI-05 retains 2002 as an alternative
endpoint if completed Treasury payment is required rather than the 1998 TSE verification
cycle. The 2003 court-driven restoration of nonconsecutive presidential eligibility is a
structural anchor but is excluded from RegimeChange as a judgment under existing review
authority. All 38 CCP events are dispositioned.

DOM has 31 RegimeChange years and five StructuralChange episodes in 1962, 1966, 1998,
2004, and 2012. PS-DOM-04 is medium confidence because its accepted audit-effective
reading rests on the 2004 implementing regulation and commencement of operation; a 2005
full-reporting-cycle reading would fail the 2002–2005 window. Alternatives 1963 and 1965
are retained for the first two episodes, and installation-year 2011 is retained against
adjudication-year 2012 for PS-DOM-05. PS-DOM-03 records mixed party–state direction from
actual 1998 permanent-party payments. All ten CCP events are accepted, and the 1959,
1960, and 1965 acts omitted by CCP are independently sourced.

Both notes contain named URL sources, complete formal and CCP ledgers, non-CCP screening,
operative evidence, rejected structural windows, and confidence judgments. Validation
confirmed 75-row spines, sequential IDs, source linkage, binary flags, and effective
windows. The canonical file now has 43 countries and 3,225 rows, with 1,395 formal and
242 structural events; all 3,075 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-29 — Step 4 continuation: Ecuador and El Salvador merged

Completed ECU and SLV with parallel agents using compact CCP inputs, independently
reviewed their formal and structural judgments, and merged both into
`data_clean/regime_structural.csv`.

ECU has 37 RegimeChange years and nine StructuralChange episodes in 1947, 1963, 1968,
1979, 1984, 1996, 1998, 2009, and 2018. PS-ECU-01 is medium confidence and records a
rejection alternative if functional-representation changes are treated as arithmetic
alone. PS-ECU-05 retains 1986 as an alternative operative endpoint. The 1984 and 1993
codifications are excluded as technical while 1984 remains structural through the
party-fund termination and electoral-tenure change. The 1992–1995 pairing fails the
effective-window rule and 1996 supplies the valid pair. The 2002 provincial-council
amendment is excluded as local-only while the Organic Comptroller Law qualifies. Early
CCP rows without an event-specific official act are evidence-bounded zeros. All 29 CCP
events are dispositioned.

SLV has 39 RegimeChange years and eight StructuralChange episodes in 1950, 1961, 1977,
1982, 1992, 2000, 2012, and 2016. PS-SLV-03 is medium confidence, with 1978 as an
alternative based on the Inter-American Commission's operational record of prosecutions
under Decree 407. PS-SLV-06 is medium confidence, with 2004 as an alternative based on
party-cancellation proceedings. PS-SLV-07 is medium-high confidence, with 2013 as an
alternative. PS-SLV-08 is medium-high confidence, with 2017 as an alternative based on
the completed reporting cycle. The 1982 transition retains 1983 only as robustness.
Party-finance rules qualify formally where appropriate but are not used as durable
permanent-party integration without the required operation. All 17 CCP events are
dispositioned.

Both notes contain named URL sources, complete formal and CCP ledgers, non-CCP screening,
operative evidence, rejected structural windows, and confidence judgments. Validation
confirmed 75-row spines, sequential IDs, source linkage, binary flags, and effective
windows. The canonical file now has 45 countries and 3,375 rows, with 1,471 formal and
259 structural events; all 3,225 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-29 — Step 4 continuation: Guatemala and Haiti merged

Completed GTM and HTI with parallel agents using compact CCP inputs, independently
reviewed their formal and structural judgments, and merged both into
`data_clean/regime_structural.csv`.

GTM has 29 RegimeChange years and twelve StructuralChange episodes in 1945, 1948, 1954,
1956, 1963, 1966, 1982, 1983, 1986, 1989, 2004, and 2017. PS-GTM-02, PS-GTM-10, PS-GTM-11,
and PS-GTM-12 are medium or medium-high confidence and depend on statutory rather than
coup-only pairings. PS-GTM-12 is medium confidence and has an explicit zero alternative
if the 2016 judicial reform and permanent-organ financing are treated as persistence.
The unsupported 1986 CCP amendment is excluded while separate constitutional statutes
qualify. The 1993 reform is date-corrected to its 1994 referendum/conditioned entry into
force, with Serrano's separate 1993 dissolution decree retained formally. All ten CCP
events are dispositioned.

HTI has 34 RegimeChange years and fourteen StructuralChange episodes in 1946, 1950,
1957, 1964, 1986, 1987, 1988, 1990, 1991, 1994, 2000, 2004, 2006, and 2018. Review-
sensitive judgments include the 1991 military suspension, the 2004 Consensus transition,
and coercive removals treated as removal of existing electoral control in 1988, 1991, and
2004. PS-HTI-10 retains 1995 as an alternative if fresh legislative elections are required;
PS-HTI-14 retains a zero alternative if LEELF is treated as ordinary fiscal procedure.
The 2018 party-finance episode uses the first documented ordinary financing payment,
not the 2015 campaign subsidy. All 13 CCP events are dispositioned, including the failed
1949 revision and the actual emergency/full-powers statutes in 1958, 1977, and 1978.

Both notes contain named URL sources, complete formal and CCP ledgers, non-CCP screening,
operative evidence, rejected structural windows, and confidence judgments. Validation
confirmed 75-row spines, sequential IDs, source linkage, binary flags, and effective
windows. The canonical file now has 47 countries and 3,525 rows, with 1,534 formal and
285 structural events; all 3,375 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-29 — Step 4 continuation: Guyana, Honduras, and Jamaica merged

Completed GUY and HND/JAM through successive parallel-agent waves, independently
reviewed their judgments, and merged all three into
`data_clean/regime_structural.csv`.

GUY has 28 RegimeChange years and seven StructuralChange episodes in 1953, 1961,
1964, 1978, 1980, 1991, and 2000. PS-GUY-04, PS-GUY-05, and PS-GUY-06 are medium-high
confidence; PS-GUY-06 retains 1992 as an alternative endpoint if effectiveness is measured
at the first election under the new electoral allocation. The 1978 and 1980 episodes
remain separate because each uses new legal effects. The 2003 formal event rests on the
Fiscal Management and Accountability Act, while the 1990 property amendment and 1971
unsupported CCP entry are excluded. The 2007 party-list recall rule does not produce a
structural episode because the security committee was not operative within the window.
Pre-1966 legal instruments are independently sourced rather than treated as CCP non-events.

HND has 48 RegimeChange years and eight StructuralChange episodes in 1954, 1957, 1965,
1982, 1985, 1999, 2005, and 2017. PS-HND-01 and PS-HND-05 are medium confidence;
PS-HND-08 is medium-high confidence. PS-HND-05 uses the ratified 1984 military-command
change and the 1985 candidate-selection reform, with an explicit zero alternative if the
command change is treated as persistence. PS-HND-07 uses administered preference voting
in 2005 rather than 2004 promulgation, with 2004 as an alternative. PS-HND-08 pairs the
2015 continuity judgment with actual 2017 permanent-party financing and has an explicit
zero alternative. The 1977 electoral body is treated as pre-existing background and does
not produce an erroneous 1981 threshold. All 35 CCP events are dispositioned.

JAM has 32 RegimeChange years and three StructuralChange episodes in 1953, 1958, and
2018. PS-JAM-02 and PS-JAM-03 are medium-high confidence. The federal order is included
in JAM's continuous national order, with a domestic-only alternative documented that
would remove the formal and structural events. PS-JAM-03 uses operative party-registration
rules in 2018, with 2019 as an alternative based on admission of an additional party.
Annual permanent-party funding is not used structurally because no first-payment or
appropriation record was established. The unsupported 2009 CCP entry is excluded, as
are failed CCJ/republic/term-limit proposals. Pre-1962 instruments are independently
sourced rather than treated as CCP non-events.

All three notes contain named URL sources, complete formal and CCP ledgers, non-CCP
screening, operative evidence, rejected windows, and confidence judgments. Validation
confirmed 75-row spines, sequential IDs, source linkage, binary flags, and effective
windows. The canonical file now has 50 countries and 3,750 rows, with 1,642 formal and
303 structural events; all 3,525 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-29 — Step 4 continuation: Panama and Nicaragua merged

Completed PAN and NIC with parallel agents using compact CCP inputs, independently
reviewed their judgments, and merged both into
`data_clean/regime_structural.csv`.

PAN has 33 RegimeChange years and twelve StructuralChange episodes in 1946, 1951, 1969,
1972, 1978, 1984, 1988, 1989, 1999, 2009, 2013, and 2017. PS-PAN-01 and PS-PAN-08 are
medium-high confidence; PS-PAN-12 is medium confidence. PS-PAN-08 retains 1990 as an
alternative if legislative installation is required, PS-PAN-11 retains 2014 as an
alternative, and PS-PAN-12 has an explicit zero alternative if judicial reform and
lowered party barriers are treated as continuity. The 1993/1994 Canal reforms are
excluded from the political variables. Constitutional acts requiring second approval are
date-corrected to 1965, while separate statutes preserve qualifying earlier events. All
11 CCP events are dispositioned.

NIC has 42 RegimeChange years and ten StructuralChange episodes in 1963, 1972, 1974,
1980, 1984, 1988, 1995, 2001, 2009, and 2014. PS-NIC-08 is medium-high confidence and
retains 2000 as an alternative endpoint plus zero if ex officio legislative membership is
treated as composition alone. PS-NIC-09 is medium confidence and uses Law 520's effective
2008 implementation rather than its 2005 enactment; it has an explicit zero alternative
if the restored checking rule was never used. PS-NIC-06 and PS-NIC-10 retain 1987 and
2015 as alternatives respectively. The 2012 candidate-list quota is rejected as
independent representation, and campaign/election-cost financing is rejected as durable
permanent-party integration. All 18 CCP events are dispositioned.

Both notes contain named URL sources, complete formal and CCP ledgers, non-CCP screening,
operative evidence, rejected structural windows, and confidence judgments. Validation
confirmed 75-row spines, sequential IDs, source linkage, binary flags, and effective
windows. The canonical file now has 52 countries and 3,900 rows, with 1,717 formal and
325 structural events; all 3,750 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.


---

## 2026-12-29 — Step 4 continuation: Suriname and Trinidad and Tobago merged

Completed SUR and TTO with parallel agents using compact CCP inputs, independently
reviewed their judgments, and merged both into
`data_clean/regime_structural.csv`.

SUR has 24 RegimeChange years and six StructuralChange episodes in 1949, 1975, 1980,
1985, 1987, and 2007. PS-SUR-02 and PS-SUR-06 are medium-high confidence. PS-SUR-02
rests on the sovereign parliamentary order and self-executing presidential term limit.
PS-SUR-04 uses the appointed corporatist Assembly's actual 1985 commencement rather than
its 1984 formal promulgation. PS-SUR-06 pairs party recall with appellate prosecution of
political officeholders. The ineffective 1981 proposed constitution is excluded, while
1982 is accepted through separate governing decrees rather than the rights-only A-11.
No structural episodes are coded for 1992 or 2019 because second dimensions were absent
or unimplemented. Chronology/content country-label differences are documented.

TTO has 19 RegimeChange years and one StructuralChange episode, PS-TTO-01 in 1995.
The episode pairs independent civilian police oversight, operative from 16 October 1995,
with the Speaker-removal mechanism invoked on 7 August. It is medium-high confidence
because Speaker removal is treated as dimension (d); 1996 is retained as an alternative
if a completed oversight reporting cycle is required. All 22 CCP events are dispositioned,
including 11 accepted, nine excluded, and date corrections 1999→2000 and 2006→2007. Act
15 of 1978 is excluded because the Privy Council held it invalid. Pre-independence legal
instruments are independently sourced rather than treated as CCP non-events.

Both notes contain named URL sources, complete formal and CCP ledgers, non-CCP screening,
operative evidence, rejected structural windows, and confidence judgments. Validation
confirmed 75-row spines, sequential IDs, source linkage, binary flags, and effective
windows. The canonical file now has 54 countries and 4,050 rows, with 1,760 formal and
332 structural events; all 3,900 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.



---

## 2026-12-29 — Step 4 continuation: Uruguay merged

Completed and independently reviewed URY, then merged its 75 validated rows into
`data_clean/regime_structural.csv`.

URY has 31 RegimeChange years and eight StructuralChange episodes in 1952, 1967,
1973, 1976, 1982, 1985, 1999, and 2010. The 1966-approved Constitution is coded in
1967, when it was published and brought into force. PS-URY-01 and PS-URY-02 treat
constitutionally guaranteed party quotas in the national executive as party–state
integration and record the rejection condition if that application is not accepted.
PS-URY-05 uses controlled three-party internal competition in 1982 while recording
the continuing exclusion of Frente Amplio. PS-URY-08 pairs operative judicial/data
checking with the first permanent-party payment cycle in 2010; 2012 is retained as
an alternative endpoint using INDDHH installation. The proposed 1977 structural
episode is rejected for lacking a second dimension. All 15 CCP events are
dispositioned, including the 1966 date correction and exclusions in 1979, 1980, and
2004.

The case note contains named URL sources, a complete formal ledger and CCP
disposition, non-CCP screening, operative evidence, rejected windows, and confidence
judgments. Validation confirmed the 75-row spine, sequential IDs, source linkage,
binary flags, and effective windows. The canonical file now has 55 countries and
4,125 rows, with 1,791 formal and 340 structural events; all 4,050 pre-existing rows
were preserved byte-for-byte. Results remain calibration pending user review.



---

## 2026-12-29 — Step 4 continuation: Albania merged

Completed and independently reviewed ALB, then merged its 75 validated rows into
`data_clean/regime_structural.csv`.

ALB has 32 RegimeChange years and five StructuralChange episodes in 1946, 1991,
1992, 2009, and 2017. PS-ALB-01 is medium confidence because the exclusive-slate
evidence is historically documented but the early legal package is less accessible
than the modern QBZ record. PS-ALB-04 uses the valid 2008–2009 window; waiting for
the 2012 presidential election would exceed the effective-window rule. PS-ALB-05
uses constitution of the vetting bodies in 2017, with their first case in 2018 as a
documented alternative endpoint. CCP rows for 1953, 1954, 1955, and 1983 are
excluded because their content is imputed and independent primary evidence did not
establish a qualifying national rule. All 17 CCP events are dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP
disposition, non-CCP screening, operative evidence, rejected windows, and confidence
judgments. Validation confirmed the 75-row spine, sequential IDs, source linkage,
binary flags, and effective windows. The canonical file now has 56 countries and
4,200 rows, with 1,823 formal and 345 structural events; all 4,125 pre-existing rows
were preserved byte-for-byte. Results remain calibration pending user review.



---

## 2026-12-29 — Step 4 continuation: Austria merged

Completed and independently reviewed AUT, then merged its 75 validated rows into
`data_clean/regime_structural.csv`.

AUT has 51 RegimeChange years and seven StructuralChange episodes in 1946, 1949,
1963, 1975, 1987, 1993, and 2014. PS-AUT-02 rests on voter-dependent candidate
selection rather than seat arithmetic. PS-AUT-03 distinguishes the first permanent
parliamentary-club finance mechanism from later replacements. PS-AUT-05 uses the
budget framework's legal effective year 1987, with 1986 retained as the alternative
budget-preparation interpretation. PS-AUT-06 uses the 1991 administrative-review
change and preference voting effective in 1993; the 1994 election corroborates
operation without moving the endpoint. PS-AUT-07 pairs the replacement party-
finance regime with administrative courts operative in 2014. The 1971 electoral
replacement retained the loosely bound list and therefore does not establish a new
representation dimension. The 2000 party amendment is an amount revision and leaves
that year at zero. The 2015 norm-review expansion cannot create a rolling episode
and falls three years after the 2012 finance change. All 55 CCP events are
dispositioned.

The case note contains named official URL sources, a complete formal ledger and CCP
disposition, non-CCP screening, operative evidence, rejected windows, and confidence
judgments. Validation confirmed the 75-row spine, sequential IDs, source linkage,
binary flags, and effective windows. The canonical file now has 57 countries and
4,275 rows, with 1,874 formal and 352 structural events; all 4,200 pre-existing rows
were preserved byte-for-byte. Results remain calibration pending user review.



---

## 2026-12-29 — Step 4 continuation: Belgium merged

Completed and independently reviewed BEL, then merged its 75 validated rows into
`data_clean/regime_structural.csv`.

BEL has 30 RegimeChange years and seven StructuralChange episodes in 1985, 1988,
1991, 1996, 2000, 2003, and 2014. PS-BEL-01 treats repeal of the special Senate
eligibility categories as changed representative independence and records the
rejection alternative. PS-BEL-02 uses the 1987 Brabant candidate/territorial rule
and the Court's expanded adjudication in 1988 without recycling that Court change
in 1989. PS-BEL-03 requires actual recurring permanent-party payments. PS-BEL-04
uses observed application of candidate-list rules in 1996 and retains 1995 as the
immediate-self-execution alternative. PS-BEL-06 uses actual operation of the 5%
mandate-exclusion threshold in 2003. PS-BEL-07 pairs the operative Ombudsman
integrity mandate with indirect Senate selection in 2014. Formal dating uses 2002
for Article 157 while the separate Court statute remains positive in 2003. All 30
CCP events are dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP
disposition, non-CCP screening, operative evidence, rejected windows, and confidence
judgments. Validation confirmed the 75-row spine, sequential IDs, source linkage,
binary flags, and effective windows. The canonical file now has 58 countries and
4,350 rows, with 1,904 formal and 359 structural events; all 4,275 pre-existing rows
were preserved byte-for-byte. Results remain calibration pending user review.



---

## 2026-12-29 — Step 4 continuation: Cyprus merged

Completed and independently reviewed CYP, then merged its 75 validated rows into
`data_clean/regime_structural.csv`.

CYP has 27 RegimeChange years and six StructuralChange episodes in 1960, 1965,
1998, 2012, 2016, and 2019. The 1945–1959 colonial order was researched directly
because CCP coverage begins in 1960. Northern Turkish Cypriot administrations and
their constitutions remain separate legal orders and are not merged into the
Republic's series. PS-CYP-02 treats the unified electoral roll as effective in
1965, with the 1968 election as corroboration; requiring implementation in 1968
would defeat the pair. PS-CYP-03 uses the first documented Ombudsman appointment
under the 1995 House-consent rule, with 1996 as the textual-capacity alternative.
PS-CYP-04 requires recurring operating support and audit rather than one-off
campaign reimbursement. PS-CYP-05 pairs the higher party-exclusion threshold with
the Administrative Court's actual 2016 commencement. PS-CYP-06 pairs operative
2017 accountability reforms with the self-executing 2019 executive term limit.
Four official 2019 amendments absent from CCP make that year formally positive.
All nine CCP events are dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP
disposition, non-CCP screening, operative evidence, rejected windows, and confidence
judgments. Validation confirmed the 75-row spine, sequential IDs, source linkage,
binary flags, and effective windows. The canonical file now has 59 countries and
4,425 rows, with 1,931 formal and 365 structural events; all 4,350 pre-existing rows
were preserved byte-for-byte. Results remain calibration pending user review.



---

## 2026-12-29 — Step 4 continuation: Czechia merged

Completed and independently reviewed CZE, then merged its 75 validated rows into
`data_clean/regime_structural.csv`.

CZE has 36 RegimeChange years and ten StructuralChange episodes in 1946, 1948,
1954, 1971, 1990, 1994, 2004, 2009, 2013, and 2018. The note establishes
Czechoslovak-to-Czech continuity, independently researches the 48 pre-CCP years,
and excludes Slovak-only acts. PS-CZE-02 rests on the effective KSČ takeover and
single National Front list. PS-CZE-03 uses operative prosecutorial supervision and
single-member territorial representation, excluding seat arithmetic. PS-CZE-07
depends on treating the first direct MEP delegation as a new representative channel
and records the rejection alternative. PS-CZE-08 uses actual Lisbon treaty review
and the valid general Act 319/2009; the annulled one-off Act 195/2009 is excluded.
PS-CZE-10 pairs the oversight office's 2017 operation with recurring political-
institute payments documented in 2018. Act 113/1967 remains formal despite never
being used but supplies no structural dimension. All eight CCP events are
dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP
disposition, non-CCP screening, operative evidence, rejected windows, and confidence
judgments. Validation confirmed the 75-row spine, sequential IDs, source linkage,
binary flags, and effective windows. The canonical file now has 60 countries and
4,500 rows, with 1,967 formal and 375 structural events; all 4,425 pre-existing rows
were preserved byte-for-byte. Results remain calibration pending user review.



---

## 2026-12-29 — Step 4 continuation: Denmark merged

Completed and independently reviewed DNK, then merged its 75 validated rows into
`data_clean/regime_structural.csv`.

DNK has 27 RegimeChange years and four StructuralChange episodes in 1953, 1965,
1978, and 1988. PS-DNK-01 pairs actual unicameral reconstitution with Greenland's
new direct national parliamentary representation, not the seat total. PS-DNK-02
pairs the 1964 ministerial-responsibility regime with recurring parliamentary-party
support from 1965. PS-DNK-03 uses Rigsrevisionen's 1976 operation and the statutory
commencement of direct European representation in 1978; requiring the first election
in 1979 would exceed the effective window. PS-DNK-04 pairs direct party-organization
finance from 1987 with candidate-selection changes first demonstrated in the 1988
election, with 1987 retained as the immediate-commencement alternative. Territorial
home-rule instruments are excluded unless they independently change national rules.
The sole CCP event, the 1953 Constitution, is accepted, and 26 additional statutory
years are sourced independently.

The case note contains named official URL sources, a complete formal ledger and CCP
disposition, systematic non-CCP screening, operative evidence, rejected windows, and
confidence judgments. Validation confirmed the 75-row spine, sequential IDs, source
linkage, binary flags, and effective windows. The canonical file now has 61 countries
and 4,575 rows, with 1,994 formal and 379 structural events; all 4,500 pre-existing
rows were preserved byte-for-byte. Results remain calibration pending user review.




---

## 2026-12-30 — Step 4 continuation: Iceland merged

Resumed the interrupted country agent, independently reviewed ISL, and merged its 75
validated rows into `data_clean/regime_structural.csv`.

ISL has 36 RegimeChange years and three StructuralChange episodes in 1987, 2003,
and 2007. PS-ISL-01 dates the 1984 exclusion threshold to its first electoral use in
1987 and pairs it with the transfer of national audit to Althingi; immediate legal
effectiveness in 1984 and a possible 1985 endpoint remain review alternatives.
PS-ISL-02 dates candidate-order choice to the first election under Act 24/2000 and
pairs it with the 2003 emergency-administration transfer; immediate effectiveness
in 2000 paired with the 1998 judicial-governance reform is the alternative.
PS-ISL-03 requires documented recurring party finance and operative committee
checking. The 1971–1972 assistance window is rejected for insufficient evidence of
actual recurring payments. The 1995 rights amendment alone is excluded; a separate
parliamentary-audit amendment qualifies. Seat arithmetic, the unimplemented 2013
amendment route, and continuation of party finance after 2007 supply no additional
structural episodes. All seven CCP events are dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP
disposition, non-CCP screening, operative evidence, rejected windows, and confidence
judgments. Validation confirmed the 75-row spine, sequential IDs, source linkage,
binary flags, and effective windows. The canonical file now has 62 countries and
4,650 rows, with 2,030 formal and 382 structural events; all 4,575 pre-existing rows
were preserved byte-for-byte. Results remain calibration pending user review.




---

## 2026-12-30 — Step 4 continuation: Finland merged

Resumed the interrupted country agent, independently reviewed FIN, and merged its 75
validated rows into `data_clean/regime_structural.csv`.

FIN has 46 RegimeChange years and six StructuralChange episodes in 1967, 1975,
1988, 1992, 1996, and 2000. PS-FIN-01 uses documented 1967 appropriation-based party
support and 1966 parliamentary questioning; dating party finance only to the general
1969 statute would defeat the episode. PS-FIN-02 treats the 1973 defection-based
grant reallocation as a durable party–state rule, not an amount revision, and pairs
it with member-controlled candidate selection in 1975. PS-FIN-03 uses actual mixed
direct/elector presidential voting in 1988, with immediate legal effectiveness in
1987 as the alternative. PS-FIN-04 uses the self-executing 1991 term limit and 1992
budget/emergency checking, retaining 1994 for an election-operation interpretation.
PS-FIN-05 depends on accepting direct European representation as a new channel.
PS-FIN-06 treats constrained executive lawmaking and parliamentary executive
selection/control as independent 2000 effects; treating them as one relabelled
transformation defeats the episode. All 36 CCP events are dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP
disposition, non-CCP screening, operative evidence, rejected windows, and confidence
judgments. Validation confirmed the 75-row spine, sequential IDs, source linkage,
binary flags, and effective windows. The canonical file now has 63 countries and
4,725 rows, with 2,076 formal and 388 structural events; all 4,650 pre-existing rows
were preserved byte-for-byte. Results remain calibration pending user review.




---

## 2026-12-30 — Step 4 continuation: Malta merged

Completed and independently reviewed MLT, then merged its 75 validated rows into
`data_clean/regime_structural.csv`.

MLT has 25 RegimeChange years and seven StructuralChange episodes in 1947, 1959,
1962, 1987, 1996, 2004, and 2016. The 19 pre-1964 years are missing CCP coverage,
not non-events, and were researched through colonial legal instruments. The 1964
Independence Order's revocation of the 1961 order establishes continuity into the
independent state. PS-MLT-03 retains 1962 because representative and responsible
internal government both operated then; a full-independence 1964 endpoint is a
substitute interpretation. PS-MLT-04 depends on treating electoral-foreign-
interference jurisdiction and the injustice Commission as substantive checking.
The 1987 and 1996 corrective mandates qualify through operative rules governing
access to national mandates, not seat arithmetic alone. PS-MLT-07 pairs judicial
appointment/discipline with registration-based party nomination in 2016, with 2017
first-election use as an alternative. Party regulation without durable public
financing supplies no dimension (c). CCP's unsupported 1992 candidate is excluded;
1991, 1995, and 2014 qualify through separate statutes. All 29 CCP events are
dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP
disposition, colonial and non-CCP screening, operative evidence, rejected windows,
and confidence judgments. Validation confirmed the 75-row spine, sequential IDs,
source linkage, binary flags, coverage flags, and effective windows. The canonical
file now has 64 countries and 4,800 rows, with 2,101 formal and 395 structural
events; all 4,725 pre-existing rows were preserved byte-for-byte. Results remain
calibration pending user review.




---

## 2026-12-30 — Step 4 continuation: Luxembourg merged

Completed and independently reviewed LUX, then merged its 75 validated rows into
`data_clean/regime_structural.csv`.

LUX has 25 RegimeChange years and three StructuralChange episodes in 1946, 1991,
and 2009. PS-LUX-01 pairs the actual 1945 restoration of direct national
representation with delegated executive powers demonstrably used in 1946; the 1945
election orders are not separate formal events. PS-LUX-02 pairs 1989 constitutional
judicial irremovability with completed expansion of durable parliamentary-group
support in 1991, retaining 1990 as the alternative endpoint and medium confidence
because the official history reports the reforms jointly. PS-LUX-03 requires actual
annual party-organizational payments in 2008 and abolition of royal legislative
sanction in 2009. A broader reading of the 2006 parliamentary-immunity amendment
could instead support 2008 and would require removing, rather than supplementing,
the retained 2009 episode. Campaign reimbursement, seat arithmetic, rights/policy
alone, technical electoral administration, and the 2014 petition-debate mechanism
do not create additional structural dimensions. All 22 CCP events are dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP
disposition, non-CCP screening, operative evidence, rejected windows, and confidence
judgments. Validation confirmed the 75-row spine, sequential IDs, source linkage,
binary flags, and effective windows. The canonical file now has 65 countries and
4,875 rows, with 2,126 formal and 398 structural events; all 4,800 pre-existing rows
were preserved byte-for-byte. Results remain calibration pending user review.




---

## 2026-12-30 — Step 4 continuation: Netherlands merged

Resumed the interrupted country agent, independently reviewed NLD, and merged its 75
validated rows into `data_clean/regime_structural.csv`.

NLD has 34 RegimeChange years and four StructuralChange episodes in 1979, 1998,
2000, and 2019. PS-NLD-01 pairs expanded national audit operating in 1977 with direct
European representation first used in 1979; statutory commencement supports 1978 as
the alternative. PS-NLD-02 pairs the emergency framework effective in 1997 with the
preference-vote rule first applied nationally in 1998. PS-NLD-03 requires actual
permanent party-organizational grants in 1999 and the new Article 100 advance-
information duty in 2000; if information-only oversight is insufficient for dimension
(a), this episode fails and the 2002 reforms are outside the permitted window.
PS-NLD-04 pairs operative binding intelligence review in 2018 with Caribbean Senate
electoral colleges first operating in 2019, retaining 2018 legal capacity as the
alternative. The 1954 Kingdom Charter's national scope, the 1975 recurring subsidy
extension, and the narrow 1989 party-label registration component are documented
review judgments. All 17 CCP events are dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP
disposition, non-CCP screening, operative evidence, rejected windows, and confidence
judgments. Validation confirmed the 75-row spine, sequential IDs, source linkage,
binary flags, and effective windows. The canonical file now has 66 countries and
4,950 rows, with 2,160 formal and 402 structural events; all 4,875 pre-existing rows
were preserved byte-for-byte. Results remain calibration pending user review.




---

## 2026-12-30 — Step 4 continuation: Paraguay merged

Resumed the interrupted country agent, independently reviewed PRY, required a further
source review, and merged its revised 75 validated rows into
`data_clean/regime_structural.csv`.

PRY has 33 RegimeChange years and five StructuralChange episodes in 1948, 1989,
1991, 1993, and 1997. The initial 1964 PRF-recognition acceptance failed parent
source review because neither the competent authority's decision nor an official
or primary legal text was recovered. A targeted follow-up confirmed the limitation;
1964 was removed, subsequent formal IDs renumbered, and the candidate retained as
an explicit zero pending archival evidence. PS-PRY-01 requires durable Colorado–
military capture in 1947 and actual single-party national representation in 1948.
PS-PRY-03 treats the elected Constituent Assembly's independent operative authority
as distinct from its representative channel; rejecting that interpretation removes
the episode. PS-PRY-05 dates permanent party finance to its first full annual cycle
in 1997, retaining 1996 legal-entitlement and 1998 payment/audit alternatives. The
1954 citizenship–suffrage link, 1998 electoral-governance allocation, 2003 removal
of audit jurisdiction, and 2005 parliamentary checking rules remain review-sensitive.
All four CCP events and all 71 non-event years are dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP/non-event
dispositions, operative evidence, rejected windows, and confidence judgments.
Validation confirmed the 75-row spine, revised sequential IDs, source linkage,
binary flags, and effective windows. The canonical file now has 67 countries and
5,025 rows, with 2,193 formal and 407 structural events; all 4,950 pre-existing rows
were preserved byte-for-byte. Results remain calibration pending user review.




---

## 2026-12-30 — Step 4 continuation: Croatia corrected and merged

Completed HRV, conducted an extended parent review, required corrections, and merged
its revised 75 validated rows into `data_clean/regime_structural.csv`.

HRV has 45 RegimeChange years and ten StructuralChange episodes in 1946, 1953, 1964,
1974, 1990, 1992, 1994, 1997, 2000, and 2013. Parent review removed the proposed 2011
structural episode because fixing the existing diaspora channel at three seats is
apportionment/seat arithmetic without changed exclusion, representative relationship,
or party dependence. The note's dimension definitions were aligned with protocol §9,
including dimension (d) as capacity to control rulers. Parent review also removed the
1950 formal acceptance: a scholarly account reports individual candidacy in NN
48/1950, but targeted archival searches recovered no readable official or authoritative
primary legal text. Subsequent formal and structural IDs were renumbered and all
references reconciled.

The 47 pre-1992 years are missing CCP coverage, not non-events, and were researched
through Yugoslav and Croatian instruments. The content-only 1991 event remains a
documented chronology/content discrepancy. Review judgments include federal versus
republican scope, the 1971/1972 Sabor Presidency date, the 1986 judicial component,
1994 finance operation, the 1995–1997 electoral pair, and the 2013 European Parliament
classification. All six CCP content events are dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP
disposition, uncovered/covered-year reconciliation, operative evidence, rejected
windows, and confidence judgments. Validation confirmed the 75-row spine, sequential
IDs, source linkage, binary flags, different dimensions, and effective windows. The
canonical file now has 68 countries and 5,100 rows, with 2,238 formal and 417
structural events; all 5,025 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.




---

## 2026-12-30 — Step 4 continuation: Norway merged

Completed and independently reviewed NOR, then merged its 75 validated rows into
`data_clean/regime_structural.csv`.

NOR has 46 RegimeChange years and four StructuralChange episodes in 1952, 1970,
1989, and 2006. PS-NOR-01 uses the immediately effective 1952 territorial-representation
reform and permanent parliamentary questioning from 1950; requiring first-election
operation in 1953 would fail the permitted window. PS-NOR-02 pairs expanded Ombudsman
jurisdiction in 1968 with actual recurring party-organizational support from 1970;
the initial appropriation remains formal zero. PS-NOR-03 depends on treating the new
Riksvalgstyre as general national electoral authority, paired with the first operative
directly elected Sameting. PS-NOR-04 pairs legislative-audit replacement effective in
2004 with the comprehensive statutory party-finance framework and actual payments in
2006; treating the latter only as persistence of the 1970 mechanism defeats the
episode. The 1948 primary text corrects Lovdata's article label, and CCP's 1975 event
is date-corrected to the rule's 1972 adoption. All 32 CCP events and 43 non-event years
are dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP/non-event
dispositions, operative evidence, rejected windows, and confidence judgments.
Validation confirmed the 75-row spine, sequential IDs, source linkage, binary flags,
and effective windows. The canonical file now has 69 countries and 5,175 rows, with
2,284 formal and 421 structural events; all 5,100 pre-existing rows were preserved
byte-for-byte. Results remain calibration pending user review.




---

## 2026-12-30 — Step 4 continuation: Slovakia merged

Completed and independently reviewed SVK, then merged its 75 validated rows into
`data_clean/regime_structural.csv`.

SVK has 45 RegimeChange years and eight StructuralChange episodes in 1946, 1948,
1954, 1971, 1990, 1993, 1999, and 2004. Czechoslovak federal acts enter only when
they govern the shared state or Slovak institutions; Czech-only and local rules are
excluded. The 1945–1992 period lacks CCP coverage and was researched directly. The
content-only 1992 new Constitution, raw `Slovak Republic` label, imputed content,
and absent chronology counterpart are preserved without forcing agreement. PS-SVK-06
pairs actual Slovak Constitutional Court operation with durable party finance in the
1993 budget/payment cycle, retaining 1992 federal-Court/immediate-entitlement as the
alternative. PS-SVK-07 depends on nationwide PR/exclusion rules as changed territorial
representation paired with direct presidential electoral control. PS-SVK-08 depends on
direct European Parliament representation paired with operative EU checking. Later
party-finance recasting does not create rolling episodes. All 13 chronology amendments,
14 covered non-events, and the content-only event are dispositioned.

The case note contains named URL sources, a complete formal ledger and CCP/coverage
reconciliation, operative evidence, rejected windows, and confidence judgments.
Validation confirmed the 75-row spine, sequential IDs, source linkage, binary flags,
different dimensions, and effective windows. The canonical file now has 70 countries
and 5,250 rows, with 2,329 formal and 429 structural events; all 5,175 pre-existing
rows were preserved byte-for-byte. Results remain calibration pending user review.




---

## 2026-12-31 — Step 4 continuation: Slovenia merged

Completed and independently reviewed SVN, then merged its 75 validated rows into
`data_clean/regime_structural.csv`.

SVN has 36 RegimeChange years and nine StructuralChange episodes in 1946, 1953, 1964,
1974, 1990, 1992, 1995, 2001, and 2004. The continuous republican/sovereign series uses
Yugoslav federal acts only when they directly bound Slovene institutions. The 47
pre-1992 years are missing CCP coverage, not non-events. The content-only 1991 event is
coded in 1991 through the Basic Constitutional Charter, implementation act, Constitution,
and implementation act; it was not moved to the first chronology year. The 2012 audit and
Constitutional Court amendments were excluded because their operative provisions concern
post-office compensation. The 1964 structural-only row marks actual Constitutional Court
operation under the 1963 legal anchor. Review-sensitive judgments include the narrow 1995
candidate-name rule, 1969 chamber apportionment as a formal but non-structural change,
the 1992 selection-operation endpoint, the 1995 finance/Ombudsman pairing, the 2001
performance-audit expansion, and direct European Parliament selection in 2004.

The case note contains named URL sources, a complete formal ledger, dispositions for all
eight CCP content events, uncovered/covered-year reconciliation, operative evidence,
rejected windows, and confidence judgments. Validation confirmed the 75-row spine,
sequential IDs, source linkage, binary flags, different dimensions, and effective windows.
The canonical file now has 71 countries and 5,325 rows, with 2,365 formal and 438
structural events; all 5,250 pre-existing rows were preserved byte-for-byte. Results
remain calibration pending user review.




---

## 2026-12-31 — Step 4 continuation: Switzerland merged

Completed and independently reviewed CHE, required a source-register correction, and
merged its 75 validated rows into `data_clean/regime_structural.csv`.

CHE has 32 RegimeChange years and one StructuralChange episode in 1974. PS-CHE-01 pairs
rule-based recurring parliamentary-group finance effective in 1972, dimension (c), with
additional sessions and small-question checking effective in 1974, dimension (a). Its
window is two years and confidence is medium-high; official histories establish annual
payments and operation, but no itemized 1972 appropriation ledger was recovered. The
medium-confidence formal judgments are civil defence in 1959, independent and parliamentary
intelligence oversight in 2015, and parliamentary disclosure/document-access reforms in
2018. The 1974 standing-order replacement has an explicit routine-consolidation alternative
that would defeat the structural episode.

All 67 unique CCP event years are dispositioned. Content-only 2007, 2008, and 2018 are
positive through separate official statutes, while content-only 2016 remains zero.
Chronology-only 2019 is positive through the Treaty Competence Act. The 2011
chronology/content ID mismatch and reused `evntid 10175` in 2018/2019 are preserved.
Parent review corrected reversed CCP chronology/content source paths before merge. The
case note contains named URL sources, a complete formal ledger and non-event screen,
operative evidence, rejected windows, confidence judgments, and alternatives. Validation
confirmed the 75-row spine, sequential IDs, source linkage, binary flags, flag/ID agreement,
and the structural window. The canonical file now has 72 countries and 5,400 rows, with
2,397 formal and 439 structural events; all 5,325 pre-existing rows were preserved
byte-for-byte. Results remain calibration pending user review.




---

## 2026-12-31 — Step 4 continuation: Sweden merged and country sweep completed

Completed and independently reviewed SWE, required two corrections, and merged its 75
validated rows into `data_clean/regime_structural.csv`. This completes the 73-country
annual sweep.

SWE has 41 RegimeChange years and six StructuralChange episodes in 1966, 1971, 1975,
1995, 1998, and 2011. PS-SWE-01 is medium confidence because recurring party support began
through an appropriation in 1965 with actual payments in 1966, rather than through the
later 1972 general statute. The other episodes are medium-high. Alternative endpoints are
1976 for first government-formation use under the 1975 order and 1997 for immediate
commencement of personal preference voting; requiring first use of the lowered personal-vote
threshold in 2014 would fail the permitted structural window. The 1995 episode depends on
treating direct European Parliament representation as an independent representative channel.

All 44 CCP events and 31 non-events are dispositioned. Swedish constitutional dating uses
the final of two required parliamentary decisions, with separate official statutes allowed
to qualify in pending or non-event years. Parent review corrected the 1995 structural flag
to agree with PS-SWE-04 and corrected reversed CCP chronology/content source paths before
merge. The case note contains named URL sources, a complete formal ledger and non-event
screen, operative evidence, rejected windows, confidence judgments, alternatives, and source
limitations. Validation confirmed the 75-row spine, sequential IDs, source linkage, binary
flags, flag/ID agreement, and structural windows. The canonical file now has all 73 panel
countries and 5,475 rows, with 2,438 formal and 445 structural events; all 5,400
pre-existing rows were preserved byte-for-byte. Results remain calibration pending user
review.




---

## 2026-12-31 — Step 4 final 73-country audit

The final audit matched `data_clean/regime_structural.csv` exactly to the 73-ISO3 roster in
`data_clean/countries.csv` and to 73 sourced country case notes. Mexico's note remains
`case_notes/MEX_Step4_example.md`; the other notes use `case_notes/ISO_Step4.md`.

Validation confirmed 5,475 unique country-years, with every country covering the ordered
1945–2019 spine; binary indicators; exact flag/ID agreement; sequential and globally unique
formal and structural IDs; and blank IDs on corresponding zero rows. The final totals are
2,438 RegimeChange events and 445 StructuralChange episodes. Every country note contains
named URL sources, screening/rejection reasoning, and confidence or calibration text, and
every canonical structural ID appears in its country note. Individual country reviews also
checked formal-ledger source linkage, CCP dispositions, effective structural dimensions,
window lengths, and alternatives.

The audit identified 38 medium-confidence structural episodes for user review, in addition
to episodes carrying medium-high confidence or explicit coding-failure alternatives. Numeric
alternative principal years and endpoint-failure interpretations remain documented in the
relevant episode sections. Argentina and Brazil's stale staging references were corrected.
Twelve remaining staging CSVs were compared row-for-row with the canonical data and removed
after exact matches were confirmed. The SVN, CHE, and SWE staging files and candidate packs
were removed after their merges, leaving `.step4_work/` empty. No temporary staging
references remain in the Step 4 notes. Results remain calibration pending user review.

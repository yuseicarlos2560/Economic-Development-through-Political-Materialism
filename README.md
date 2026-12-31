# Economic Development through Political Materialism

Research repository for Carlos Gustavo Salas Flores's master's thesis at Beijing Normal University. The project investigates whether major economic disruptions and accelerations are explained better by changes in a country's international position than by domestic government or regime change.

The repository contains the LaTeX manuscript, a country-year panel spine, mechanically screened economic episodes, hand-coded external-realignment episodes, source annotations, case notes, and the Python scripts used to build and audit those data.

> **Work in progress:** the realignment coding and its audit are complete, subject to the deferred rulings in `docs/OPEN_ISSUES.md`. Step 4 (regime-change, power-structure, and state-apparatus coding) is at the calibration stage. The final panel, descriptive analysis, regressions, robustness checks, comparative case analysis, and results chapters have not yet been completed. Current episode counts are research inputs, not final empirical findings.

## Research design

The central question is: **which political and international changes produce sharp, sustained breaks in a country's economic trajectory?**

The three working hypotheses are:

- **H1 — domestic change:** government turnover, and even nominal regime change, does not by itself cause a major economic discontinuity when the effective power structure and external alignment remain unchanged.
- **H2 — external realignment:** severance from a dominant power's sphere produces disruption, while entry into a richer sphere produces acceleration.
- **H3 — interaction:** domestic political change coincides with major economic discontinuities only when accompanied by external realignment; realignment can produce discontinuities with or without domestic change.

The empirical design separates government turnover, coalition change, formal regime change, effective power-structure transformation, state-apparatus restructuring, policy change, and external realignment. It deliberately avoids expert-coded indices such as V-Dem and Polity as explanatory variables.

| Design element | Current scope |
|---|---|
| Countries | 73: 24 Latin American, 29 European, 15 post-Soviet, and 5 East Asian |
| Exclusion | China-related cases are excluded from the design |
| Coding window | 1945–2019; case narratives may extend later |
| Intended regression window | 1960–2019, constrained by WDI availability |
| Units | Country-year panel plus separate economic and realignment episode tables |
| Methods | Matched comparative cases, descriptive event analysis, and planned country/year fixed-effects regressions |

The full theory and hypotheses are in `paper/draft2.tex`; definitions are collected in `docs/Core_Concepts.md`, and the operational rules are in `docs/Coding_Protocol.md`.

## Repository layout

```text
.
├── code/          Python data builders, episode screens, and audit
├── data_raw/      Original source files; ignored by Git and required for rebuilds
├── data_clean/    Tracked generated datasets and curated coding inputs
├── case_notes/    Episode narratives, regional batch decisions, and calibration notes
├── docs/          Protocols, source manifest, thresholds, logs, audits, and open issues
├── paper/         LaTeX drafts, bibliography, PDFs, and figures
└── presentations/ Presentation materials
```

### Main data products

All paths below are relative to the repository root. Row counts describe the currently tracked files.

| File | Rows | Contents |
|---|---:|---|
| `data_clean/countries.csv` | 73 | Curated country roster, regions, coding bounds, and notes |
| `data_clean/panel_spine.csv` | 5,475 | Balanced 73-country × 75-year scaffold; analysis columns are still empty |
| `data_clean/outcomes.csv` | 5,475 | GDP per capita, growth, inflation, source provenance, and source-seam flags |
| `data_clean/disruption_episodes.csv` | 93 | Mechanically screened disruption episodes in 60 countries |
| `data_clean/acceleration_episodes.csv` | 69 | Mechanically screened acceleration episodes in 54 countries |
| `data_clean/turnover.csv` | 5,475 | Leader turnover and irregular-exit indicators |
| `data_clean/coalition.csv` | 5,475 | Executive-party/coalition-change indicator, principally 1975–2019 |
| `data_clean/regime_structural.csv` | 5,475 | Calibration country-year RegimeChange and StructuralChange coding for all 73 panel countries, with sourced case notes and user review pending |
| `data_clean/episodes.csv` | 73 | Curated realignments: 46 entries, 25 severances, and 2 severance threats |
| `data_clean/realignment_candidates.csv` | 128 | Outcome-blind mechanical candidates subsequently accepted or rejected in case notes |
| `data_clean/sphere_roster_screen.csv` | 5,034 | Screening roster of country-year-sphere memberships from formal signals |
| `data_clean/episode_sources.csv` | 73 | Machine-readable source anchors, verification status, and quality grades |

Supporting inputs in `data_clean/` are:

- `trade_shares.csv`: IMF DOTS goods-trade shares with patrons and Western-sphere context countries.
- `alliance_signals.csv`: ATOP alliance spells with patrons, plus a COW cross-check in the builder.
- `sanctions_signals.csv`: GSDB-R5 patron-sender sanctions against panel countries.
- `bloc_membership.csv`: curated security- and economic-bloc entry/exit dates.
- `idealpoint_distances.csv`: UN General Assembly ideal-point distances used for validation, not candidate generation.
- `r5_reference.csv`: regional GDP-per-capita medians and patron series for the richer-sphere test.
- `turnover_post2015_checklist.csv`: hand-coded post-Archigos turnover entries and their verification flags.

`panel_spine.csv` is a schema and merge target, **not the finished regression panel**. The country, ISO3, region, and year fields are populated; its event and outcome columns remain empty pending Step 5.

## Method in brief

- Outcome thresholds were registered before episode coding in `docs/thresholds.md`.
- GDP levels use WDI first and Maddison for gaps; growth uses WDI, then Maddison, then WEO. Inflation uses WDI, then WEO. Source and seam fields preserve provenance.
- Disruptions are screened through output drawdown, sustained deceleration, or hyperinflation rules. The qualitative sudden-stop rule is not yet populated.
- Accelerations require all four registered conditions: at least 3.5% average growth over eight years, a two-percentage-point improvement over the prior regime, and the within-source output-level check.
- Realignment candidates are generated without reading outcomes. Formal candidate generation uses security ties, trade-share breaks, bloc membership, and sanctions; documentary coding also captures informal spheres and other known screen blind spots.
- Consummated realignments require at least two qualifying ties within a three-year window. Gradual episodes retain intervals rather than being forced into a single year.
- UN ideal-point convergence or divergence is a validation layer, not an input to the mechanical screen.
- Realignment dates must not be adjusted to fit outcomes. Non-confirming and sub-threshold cases remain in the record.

See `docs/Coding_Protocol.md` for the authoritative decision rules and `docs/EPISODE_SOURCES.md` for episode-level evidence.

## Setup and reproduction

### Requirements

- Python 3 with `pandas` and `numpy`
- A LaTeX installation with `latexmk` and `biber` for the manuscript
- CJK LaTeX support for `paper/proposal.tex`

There is no pinned dependency manifest in the repository. A local environment can be created with:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install pandas numpy
```

The existing project environment can be invoked directly as `venv/bin/python` on macOS or Linux.

### Restore raw data

`data_raw/` is excluded by `.gitignore` because the files are large and re-downloadable; the IMF DOTS file alone is about 1.6 GB. A clean clone therefore contains the processed data but not the inputs needed for a full rebuild.

Follow `docs/DATA_SOURCES.md` for source versions, coverage, original filenames, citations, and known gaps. Restore the files under the exact paths used by the scripts. Do not modify the originals: curated decisions belong in the tracked coding files and case notes.

### Run scripts

Run every command **from the repository root**, because paths such as `data_raw/...` and `data_clean/...` are relative to the current working directory.

The following order rebuilds the mechanical outputs after the curated inputs and raw data are in place:

```bash
python code/build_outcomes.py
python code/screen_disruptions.py
python code/screen_accelerations.py

python code/build_turnover.py
python code/build_coalition.py

python code/build_trade_shares.py
python code/build_alliance_signals.py
python code/build_sanctions_signals.py
python code/build_idealpoint_distances.py
python code/build_r5_reference.py
python code/screen_realignment.py

python code/build_episode_sources.py
python code/audit_episodes.py
```

Important reproduction details:

- There is no master build script or one-command pipeline.
- Builders overwrite their output CSVs. `build_episode_sources.py` also replaces the marked episode table in `docs/EPISODE_SOURCES.md`.
- `countries.csv`, `panel_spine.csv`, `episodes.csv`, `regime_structural.csv`, `bloc_membership.csv`, and `turnover_post2015_checklist.csv` contain curated input and are not generated from raw data by these scripts.
- `screen_realignment.py` reads the curated `episodes.csv` to label calibration overlaps; it does not adjudicate candidates. Acceptance and rejection decisions live in `episodes.csv` and `case_notes/`.
- Rebuilding against a different source vintage can change results. Record any such update in the methods logs.

### Audit the realignment coding

The audit requires only the Python standard library and the tracked files:

```bash
python code/audit_episodes.py
```

It checks episode IDs and vocabularies, date intervals, evidence-family rules, entry/severance chains, source mappings, candidate resolution, country coverage, and case-note coverage. The recorded Step 3 result is 16 passing checks, no failures, and three expected warning classes; details are in `docs/STEP3_AUDIT.md`. Warnings document designed interval overlaps and initial conditions rather than automatically indicating errors.

## Build the papers

From `paper/`:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error draft2.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error proposal.tex
```

The paper sources are:

- `paper/draft2.tex`: the main detailed thesis draft, including theory, hypotheses, methodology, and data plans.
- `paper/proposal.tex`: the bilingual Beijing Normal University thesis proposal; requires CJK support.
- `paper/main.tex`: an earlier, shorter draft retained for reference.
- `paper/bib.bib`: the shared BibLaTeX bibliography.

Tracked PDFs are available for `draft2.tex` and `proposal.tex`. LaTeX intermediate files are ignored by Git.

## Documentation map

| Path | Purpose |
|---|---|
| `docs/ROADMAP.md` | Completed phases and remaining Steps 4–9 |
| `docs/Core_Concepts.md` | Concept definitions and theoretical references |
| `docs/Coding_Protocol.md` | Operational rules for every planned variable |
| `docs/STEP4_CODING_WORKFLOW.md` | End-to-end RegimeChange/StructuralChange candidate, evidence, dating, agent, and validation workflow |
| `docs/thresholds.md` | Pre-registered disruption and acceleration thresholds |
| `docs/DATA_SOURCES.md` | Raw-data manifest, versions, coverage, and citations |
| `docs/EPISODE_SOURCES.md` | Source-anchor register and per-episode evidence mapping |
| `docs/Cases.md` | Exploratory matched-case survey and case-selection logic |
| `docs/PHASE2_LOG.md` | Outcome construction and screening decisions |
| `docs/PHASE3_LOG.md` | Turnover, coalition, realignment, sourcing, audit, and Step 4 calibration log |
| `docs/STEP3_AUDIT.md` | Realignment audit results and deferred items |
| `docs/OPEN_ISSUES.md` | Judgment calls requiring resolution before evidence counts and modeling |

When changing coding decisions, update the relevant case note and methods log, preserve the non-contamination rule, and rerun the audit. Threshold changes must be logged in `docs/thresholds.md` and rerun as robustness checks rather than made silently.

## Current limitations and next steps

The immediate work is to complete Step 4, resolve the deferred coding rulings, assemble the final panel, and only then calculate descriptive and regression results. In particular:

- Post-2015 turnover is a sourced manual extension of Archigos: 56 event country-years, all checklist rows verified with two recorded sources.
- Coalition data begin in 1975, and Switzerland requires separate treatment because of its collective executive.
- North Korean outcomes rely on Maddison estimates; Cuba has indicator gaps; post-Soviet series generally begin around 1990.
- COW alliances end in 2012 and ATOP in 2018. DOTS does not adequately observe pre-1991 CMEA trade, so historical evidence is required for those relationships.
- Source-specific outcome robustness screens and qualitative sudden-stop coding remain pending.
- Several realignment conventions and borderline cases remain explicitly open in `docs/OPEN_ISSUES.md`; these must be settled before Step 6 evidence counts.

These limitations are part of the research record and should not be silently imputed, smoothed, or removed.

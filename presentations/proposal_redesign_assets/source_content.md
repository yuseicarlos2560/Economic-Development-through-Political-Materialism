# ThesisProposal.pdf — source content record

This file records the visible content of the 19-slide source deck for the redesign. Chart values and the country table are regenerated from the project CSV files without changing the underlying data.

## Slide 1
- Economic Development,
  a Political Materialism perspective
- Carlos Gustavo Salas Flores
- Beijing Normal University
- Oct 2026
- Link to Github project: https://github.com/yuseicarlos2560/Economic-Development-through-Political-Materialism/tree/main
- Two university marks from the source title slide are retained.

## Slide 2
- MOTIVATION
- Cuba’s economy collapsed after losing Soviet support; Colombia’s continued after a presidential election
- Cuba: Soviet severance
- 1989–91 / Soviet withdrawal
- Colombia: government turnover
- 2002 / Turnover
- Annual growth (%)
- Year
- Source: The World Bank

## Slide 3
- RESEARCH QUESTION
- The study separates domestic political change and international relations
- Which changes in a country's political and international situation produce major economic discontinuities?
- The project separates rulers, political reforms, and relations to great powers using observable events.

## Slide 4
- FINDINGS PREVIEW
- Early results show lower growth after severance and higher growth after richer entry
- Mean annual real GDP-per-capita growth, years 1–5 after interval start
- 1 / Severance / -3.28% / 20 country-years
- 2 / Richer entry / +3.43% / 20 country-years
- 3 / No realignment / +2.23% / 4,335 country-years
- Preliminary descriptive statistics

## Slide 5
- ROADMAP
- Agenda
- 01 Literature
- 02 Framework & Hypotheses
- 03 Data & Measurement
- 04 Empirical Design
- 05 Results
- 06 Robustness & Limitations
- 07 Conclusion

## Slide 6
- LITERATURE
- Three issues motivate the research design
- 01 Political measurement: Polity scores contain measurement error that can distort inference. Recent backsliding trends also differ between expert-coded and objective indicators.
- Treier & Jackman 2008; Little & Meng 2024
- 02 Institutional classifications: Inclusive/extractive categories rely partly on property rights and expropriation outcomes. An unspecified time horizon also makes delayed failure difficult to falsify.
- Acemoglu et al. 2001, 2005; Acemoglu & Robinson 2012
- 03 Democracy and growth: Existing estimates do not separately identify government turnover, power-structure transformation, and external realignment as distinct events.
- Acemoglu et al. 2019
- This project compares observable domestic and international events with separately coded outcomes.

## Slide 7
- THEORETICAL FRAMEWORK
- The framework separates domestic political change from international position
- AJR 2012: Political Institutions → Economic Institutions → Economic outcomes
- This project: Who rules → How power is organized → Through what apparatus → International position → Economic outcomes
- External realignment changes international position; material capabilities link that change to economic outcomes.
- Market access · capital · technology · energy · security guarantees

## Slide 8
- HYPOTHESES
- Three hypotheses connect domestic and international change
- H1: Turnover or nominal regime change alone produces no major economic discontinuity. / Domestic events
- H2: Severance produces disruption; entry into a richer sphere produces acceleration. / International position → outcomes
- H3: Domestic change produces discontinuity only with realignment; realignment produces the predicted outcome with or without domestic change. / Domestic × international

## Slide 9
- DATA AND MEASUREMENT
- The dataset links observable events to economic outcomes
- 73 / countries
- 1945–2019 / event-coding window
- 73 / realignment episodes
- 64 / 7 / 2 / source grades A/B/C
- 46 entries · 25 severances
- Realignment: ≥2 of 4 indicator families within 3 years
- Security · economic dependence · bloc membership · coercion
- Every episode has a source trail · coding rules and sources in B2–B3

## Slide 10
- The 73-country panel, 1945–2019
- One row per panel country, grouped by region · cell shading scales with each column's maximum
- Legend: Latin America; Europe; Post-Soviet; East Asia, including each region's country count.
- Realignments = coded episodes E001–E073 · Disruptions = output collapse, sustained deceleration, or hyperinflation
- Accelerations = sustained take-offs (HPR-style filter)
- Table columns: ISO3; Country; Region; Coding window; Realignments; Disruptions; Accelerations.
- All 73 country rows are retained from data_clean/countries.csv and the three episode/outcome CSV files.
- Sources: data_clean/{countries, episodes, disruption_episodes, acceleration_episodes}.csv · Egypt & Yugoslavia calibration-only · China excluded by design

## Slide 11
- EMPIRICAL DESIGN
- The empirical design uses three complementary tests
- 01 / Descriptive event screen / Done —preliminary / Compare growth and discontinuity rates across event cells.
- 02 / Panel models / Next / Use country and year fixed effects for domestic and external events.
- 03 / Matched cases and process tracing / Next / Trace events, capability flows, and outcomes; double-code a subset.
- This talk reports Layer 1 · Empirical model on the next slide

## Slide 12
- EMPIRICAL MODEL
- The panel model separates domestic and international events
- gᵢₜ = αᵢ + λₜ + β₁ Severanceᵢₜ + β₂ Entryᵢₜ + β₃ Turnoverᵢₜ + β₄ RegimeChangeᵢₜ + β₅ PowerStructureᵢₜ + γ′Xᵢₜ + εᵢₜ
- H1: β₃ = 0 · H2: β₁ < 0, β₂ > 0 · H3: domestic × realignment
- OUTCOME & TERMS
  - gᵢₜ: annual real GDP-per-capita growth.
  - αᵢ: stable country traits.
  - λₜ: common year shocks.
  - εᵢₜ: unobserved factors.
- DOMESTIC EVENTS
  - 1 = event year; 0 = other years.
  - Turnover: new leader.
  - Regime: new rules.
  - PowerStructure: ≥2 of 4 power dimensions change within 3 years.
- EXTERNAL EVENTS & X
  - Severance: 1 if ≥2 ties end within 3 years; 0 otherwise.
  - Entry: 1 if ≥2 ties begin; H2 uses richer entry.
  - Xᵢₜ: oil rents (% GDP), population, investment (% GDP).
- Event lags · Binary models: disruption (5 years), acceleration onset (8 years)

## Slide 13
- PRELIMINARY RESULTS
- Effects of GDP-growth before and after realignment
- GDP-pct-change relative to the previous year from t-5 to t+5 from realignment episode
- Country-event trajectory
- Average across observed episodes
- Severance / 23 episodes · 21–23 observed per event year
- Richer entry / 23 episodes · 23–23 observed per event year
- Annual real GDP-per-capita growth (%)
- Years from realignment start

## Slide 14
- Five-year growth after realignment and in comparison periods
- 46 realignment episodes and 46 sampled comparison periods; interval-start coding, 1960–2019
- Observations
- Mean annual real GDP-per-capita growth, years t+1 to t+5 (%)
- No realignment / no turnover (46)
- Severance (23)
- Entry (23)
- PRELIMINARY • Descriptive, non-causal outcomes. Gray bars are a reproducible random sample of 46 no-realignment, no-domestic-event country-years (seed 20261119). Colored bars count each event type; three paired transitions appear in both series. Growth requires a complete five-year window.

## Slide 15
- PRELIMINARY RESULTS
- Five-year growth is lower after severance and higher after richer entry
- Mean annual real GDP-per-capita growth, years 1–5 after interval start
- Mean annual growth (%)
- Severance / -3.28% / 20 country-years
- Richer entry / +3.43% / 20 country-years
- No realignment / +2.23% / 4,335 country-years
- preliminary

## Slide 16
- Five-year growth with and without leader turnover
- No realignment in either group; interval-start coding, 1960–2019
- Share within group (%)
- Mean annual real GDP-per-capita growth, years t+1 to t+5 (%)
- No realignment / no turnover (2,119)
- Turnover only / no realignment (417)
- PRELIMINARY • Descriptive, non-causal outcomes. Bars show within-group percentages in common 2.5-point bins. The baseline excludes all observed domestic events. Turnover-only requires leader turnover, no formal regime change, and known absence of power/apparatus transformation. Growth requires a complete five-year forward window.

## Slide 17
- PRELIMINARY RESULTS
- Turnover-only growth and disruption are near baseline
- No realignment; turnover-only excludes formal regime change; interval-start coding
- Five-year forward growth (%): No domestic event 2.19%, 2,119 valid N; Turnover only 2.41%, 417 valid N.
- Disruption within five years (%): No domestic event 22.8%, 2,262 valid N; Turnover only 17.7%, 417 valid N.
- Acceleration onset: 13.1% baseline; 15.1% turnover only.
- preliminary

## Slide 18
- ROBUSTNESS AND LIMITATIONS
- Three limitations guide the next stage
- LIMITATION / NEXT STEP
- 01 Endogeneity / Examine other possible domestic indicators for robustness checks e.g. ruling-party alignment.
- 02 Sample selection / Either broaden the sample or narrow it down further.
- 03 Explanatory variables refinement / Same as L1
- Anomalous cases remain in the data; open coding judgments remain documented.

## Slide 19
- CONCLUSION
- The project links domestic political change to international position
- QUESTION / Which domestic and international changes coincide with major economic discontinuities?
- EVIDENCE / Start-date associations match H2; H1 is near baseline for growth and disruption, with an acceleration qualification.
- CONTRIBUTION / A replicable event taxonomy and a comparative test of domestic power and international position.
- International realignment matters when it changes the material capabilities available to the state.

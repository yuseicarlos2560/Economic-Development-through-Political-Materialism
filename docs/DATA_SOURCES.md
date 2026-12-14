# Data Sources Manifest — Phase 0/1

Compiled: 2026-10-30. All downloaded files live in `data_raw/` (originals kept untouched).
Project-generated files: `data_clean/countries.csv` (73 countries, 4 regions, China excluded),
`data_clean/panel_spine.csv` (5,475 country-year rows, 1945–2019), `data_clean/episodes.csv`
(header only, to be filled in Phase 2), `docs/thresholds.md` (registered event thresholds).

## Downloaded and ready

| Source | File(s) | Version/vintage | Coverage | Purpose | Bib key |
|---|---|---|---|---|---|
| World Bank WDI | `data_raw/WDI/WDICSV.csv` (+ country/series metadata) | Oct 2025 release | 1960–2024, 217 economies | Outcomes: GDP pc (constant), growth, CPI inflation, oil rents, trade shares, FDI, exchange rate | worldbank_wdi |
| Maddison Project Database 2023 | `data_raw/mpd2023_web.xlsx`, `mpd2023_full.csv` (131,144 rows) | MPD 2023 | 1–2022 AD, 169 countries | Long-run GDP pc; covers Cuba and North Korea where WDI is absent; post-Soviet series start 1990 | bolt_vanzanden_2024 |
| IMF WEO (IMF Data Portal API, `IMF.RES:WEO` v9.0.0) | `data_raw/WEO/weo_{NGDP_RPCH,PCPIPCH,LP,NGDPDPC}.csv` | Oct 2026 API pull | 1980–2019, our 73 countries | Real GDP growth, CPI inflation, population, GDP pc (USD); includes staff estimates for Venezuela's recent collapse years | imf_weo |
| Archigos 4.1 (leaders) | `data_raw/Archigos_4.1_stata14.dta`, `archigos_4_1.csv` (3,409 leader spells) | v4.1 | 1875–2015 | Leader entry/exit/manner of exit: domestic-leadership-change control | goemans_gleditsch_chiozza_2009 |
| CHISOLS (Change in Source of Leader Support) | `data_raw/CHISOLS/state_year/CHISOLSstyr5_0/CHISOLSstyr5_0.csv` and `leader_level/CHISOLSll5_0/CHISOLSll5_0.csv`; manual, narratives, and bibliography under `data_raw/CHISOLS/` | v5.0, downloaded 2026-12-13 | 1919–2018; COW states above 500,000; 69/73 panel countries | Turnover reconciliation and societal-support-coalition robustness; regime fields for validation only | mattes_leeds_matsumura_2016 |
| COW Formal Interstate Alliances v4.1 | `data_raw/version4.1_csv/*.csv` | v4.1 | 1816–2012 | Alliance membership: binary realignment coding (severance/entry) | gibler_sarkees_2004 |
| DPI2020 (Database of Political Institutions) | `data_raw/DPI2020.csv` (+ dictionary) | DPI2020 via IDB CKAN API, downloaded 2026-11-02 | 1975–2020, 182 countries; 73/73 of ours covered (Romania = ROM) | Coalition change: party of chief executive (`execme`) and orientation (`execrlc`) | cruz_keefer_scartascini_2021 |
| ATOP (Alliance Treaty Obligations and Provisions) v5.1 | `data_raw/ATOP/ATOP 5.1 (.csv)/*.csv` (12 files: members, dyads, directed-dyad-years, state-years) | v5.1, downloaded 2026-11-02 | 1815–2018 | Extends alliance coding past COW's 2012 endpoint; obligation detail | leeds_etal_2002 |
| GSDB Release 5 (Global Sanctions Data Base) | `data_raw/GSDB-R5/GSDB-R5.csv` (1,794 cases) + codebook | Release 5, downloaded 2026-11-02 | 1949–2025 | Sanctions episodes: treatment intensity, severance enforcement (indicator family F4) | felbermayr_etal_2020 |
| GSDB-FS | `data_raw/GSDB-FS/GSDB-FS.csv` (1,072 rows) + codebook | downloaded 2026-11-02 | 1950–2025 | Complementary sanctions file (see its codebook) | felbermayr_etal_2020 |
| CCP Chronology of Constitutional Events v6 | `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv` (+ codebook) | v6, downloaded 2026-11-02 | 1789–present | Constitutional replacement/amendment/suspension events: `RegimeChange` coding (Protocol §3) | elkins_ginsburg_melton_2009 |
| IMF DOTS (Direction of Trade Statistics) | `data_raw/IMF_DOT.csv` (1.6 GB, SDMX format) | downloaded 2026-11-02 | 1947–present | Bilateral trade shares with patron before/after episodes: the Δ-trade-share variable in episodes.csv | imf_dots |

## Previously manual — now resolved

All four items formerly listed here (ATOP, GSDB, DOTS, CCP) were downloaded on
2026-11-02 and moved to the table above. GSDB arrived as Release 5 (newer than
the Release 4 originally planned).

## Remaining optional sources (grab as needed during case coding)

| Source | How to get it | Purpose | Bib key |
|---|---|---|---|
| EBRD Transition Reports | ebrd.com (annual PDFs, free) | Transition indicators for post-socialist cases; qualitative corroboration | ebrd_transition |
| ECLAC CEPALSTAT | cepalstat.cepal.org (web query) | Cuban and Latin American series where WDI/WEO have gaps | eclac_cepalstat |

## Known coverage gaps (to flag during coding)

- North Korea: absent from WDI and WEO. Outcomes come from Maddison only (estimates; low confidence).
- Cuba: partial in WDI (GDP pc present, many indicators missing); absent from WEO. Supplement with CEPALSTAT/Maddison.
- Post-Soviet states: no data before 1990 (Maddison/WDI); episodes before independence use USSR aggregates where relevant.
- Archigos ends 2015: post-2015 leadership changes must be hand-coded (small number in our window).
- COW alliances end 2012; ATOP (manual) covers to 2018; UN ideal points cover the whole window and are the fallback for post-2012 alignment.
- Venezuela: WEO figures for 2015–2019 are staff estimates, not official statistics — treat with care in coding.


### Additional downloaded data: CHISOLS v5.0

Official site: https://www.chisols.org/ . Downloaded 2026-12-13:

- State-year CSV/DTA: `data_raw/CHISOLS/state_year/CHISOLSstyr5_0/` —
  11,338 rows and 113 columns, 1919–2018.
- Leader-level CSV/DTA: `data_raw/CHISOLS/leader_level/CHISOLSll5_0/` —
  2,746 leader spells, with `interim` and `archigosobsid` identifiers.
- `chisolsusermanualv5.0.pdf` — operational rules, limitations, reliability, and
  variable descriptions; manual last revised 27 February 2021.
- `narratives/CHISOLS_Narratives_5_0/` — paired Rice/Vanderbilt country narratives
  explaining coding decisions and sources.
- `chisolsmasterbibliography.pdf` — master source bibliography. Original ZIP files
  are retained under `data_raw/CHISOLS/`.

Coverage is 69 of our 73 countries. ISL, LUX, MLT, and SUR are absent under
CHISOLS's population/system-membership rules. Russia is treated as USSR successor,
Germany as FRG continuation, and Vietnam as DRV/unified-Vietnam continuation; these
continuity conventions must be checked when merging.

Key state-year fields are `leadertrans` (new effective leader assumes power),
`totalldrtrans` (number of transitions), `solschange`/`solschdum` (change in societal
support coalition), `solschange30`/`solsch30dum` (30-day specification), and
`solsminchange`/`solsminchdum` (minor support-coalition change). `regtrans`,
`demtrans`, `auttrans`, and `autend` are classified regime-transition fields. Their
regime inputs include Polity IV, Cheibub-Gandhi-Vreeland, and Geddes-Wright-Frantz;
they are validation sources for this project, not replacements for formal
`RegimeChange` or effective `StructuralChange`.

CHISOLS uses Archigos for leaders and manually coded 2016–2018 extensions, so it is
not an independent validation of Archigos itself. Major SOLS changes are assessed at
leadership transitions, not continuously through a leader's tenure. Interim leaders,
rotating executives, party renames/splits, and minor coalition changes have explicit
rules in the manual. Cite Mattes, Leeds & Matsumura (2016), *Journal of Peace
Research* 53(2): 259–267.

### Candidate data sources

# ATOP (specifically Dyad-Year subset, v5.1)

### 1. How the Dataset Looks (Dyad-Year Format)
In the Dyad-Year file (`atop5_1dy.csv` or `.dta`), each row tracks whether a pair of independent states shares a formal military alliance in a given calendar year (1815–2018). Key columns include:

* **`mem1` & `mem2`.** Correlates of War (COW) numeric country codes for the two states in the pair (e.g., `2` for the United States and `70` for Mexico).
* **`year`.** Calendar year.
* **`atopally`.** Coded `1` if the two states share *any* active formal military alliance in that year; `0` otherwise.
* **`defense` & `offense`.** Coded `1` if the treaty obligates members to intervene militarily to defend (`defense`) or assist in attacking (`offense`); `0` otherwise.
* **`neutral` & `nonagg`.** Coded `1` if the treaty requires neutrality during a partner's war (`neutral`) or promises nonaggression (`nonagg`).
* **`consul`.** Coded `1` if the treaty mandates policy consultation during a military crisis.
* **`econ`.** Coded `1` if the underlying military alliance *also* includes secondary economic aid or trade provisions.

---

### 2. Example: United States & Mexico (1945–2006)
The U.S.–Mexico security relationship illustrates how ATOP captures both the entry into a multilateral defense pact—the **Inter-American Treaty of Reciprocal Assistance (Rio Pact / TIAR)**—and a formal treaty withdrawal:

* **1947 (Signing of the Rio Pact).** Both the U.S. and Mexico ratify the Rio Pact, establishing mutual defense, nonaggression, and crisis consultation obligations (`atopally = 1`, `defense = 1`, `consul = 1`).
* **2002–2004 (Mexico's Withdrawal).** Mexico formally denounces the Rio Pact in September 2002; following the treaty's two-year notice period, Mexico's obligations legally expire in **September 2004**, dropping the dyad back to `0` from 2005 onward.

Here is a simplified representation of how those rows look in the **Dyad-Year** table for U.S.–Mexico (`mem1 = 2`, `mem2 = 70`):

| year | pair (context) | treaty (context) | atopally | defense | nonagg | consul | econ |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **1945–1946** | USA – Mexico | None | `0` | `0` | `0` | `0` | `0` |
| **1947–2003** | USA – Mexico | Rio Pact (TIAR) | **`1`** | **`1`** | **`1`** | **`1`** | `0` |
| **2004** | USA – Mexico | Rio Pact (Active until Sept) | **`1`** | **`1`** | **`1`** | **`1`** | `0` |
| **2005–2006** | USA – Mexico | None (Post-withdrawal) | `0` | `0` | `0` | `0` | `0` |

*(Note: In the raw [ATOP v5.1](https://atopdata.org) file, states are identified strictly by numeric COW codes rather than text names, and multiple overlapping treaties between the same pair are aggregated into summary obligation columns.)*

---

### 3. Informal Alignments and Post-2018 Pacts Are Invisible
Even when two countries coordinate closely on defense, ATOP **only codes formal, written treaties ratified between 1815 and 2018**.

* **Examples:** Deep security partnerships that rely on Memoranda of Understanding (MOUs), joint declarations, or domestic legislation—such as the **U.S.–Israel strategic relationship**, **the Quad** (U.S., Japan, India, Australia), or **Five Eyes**—are coded identically to having no alliance at all (`atopally = 0`).
* **Why ATOP misses this:** By design, ATOP requires a binding written security treaty within its 1815–2018 window, meaning both informal alignments and major post-2018 agreements (such as **AUKUS** in 2021 or the **2024 Russia–North Korea defense pact**) are absent unless manually coded.

---

# DESTA (Design of Trade Agreements, v2.3)

### 1. How the Dataset Looks (Treaty / Dyadic Format)
In the [DESTA](https://www.designoftradeagreements.org/) database (1945–present), agreements are structured at the treaty level (`treaties.csv`) and can be expanded into dyadic country-pair tables. Key columns include:

* **`number` & `base_treaty`.** Unique treaty identifier and group ID linking original treaties to later accessions or protocols.
* **`iso1` & `iso2` (or `country1`, `country2`).** Country identifiers for the signatory states.
* **`year` & `entryforceyear`.** Year the trade agreement was signed (`year`) and the year it legally entered into force (`entryforceyear`).
* **`typememb`.** Indicates agreement structure (e.g., bilateral, plurilateral, or region-to-region).
* **`depth_index` & `depth_rasch`.** Summary scores measuring institutional depth across seven core areas (tariff reductions, services, investment, intellectual property, standards, public procurement, and competition).
* **`invest` & `dispute`.** Binary indicators flagging whether the trade treaty includes binding investment rules (`invest`) or formal dispute settlement (`dispute`).

---

### 2. Example: Mexico & United States Trade Agreements (1990–2022)
Comparing **NAFTA** and **USMCA** shows how DESTA tracks the evolution and deepening of formal Preferential Trade Agreements (PTAs):

* **1994 (NAFTA Enters into Force).** Mexico, the U.S., and Canada implement NAFTA, creating a deep regional trade bloc (`depth_index = 6` out of 7) with investment and dispute settlement chapters.
* **2020 (USMCA Replaces NAFTA).** Signed in 2018 and entering into force in July 2020, USMCA updates NAFTA with digital trade, stricter rules of origin, and stronger labor/environmental provisions (`depth_index = 7`).

Here is a simplified representation of how those agreements appear in a **Dyadic PTA** table for Mexico (`MEX`) and the United States (`USA`):

| year | dyad | treaty_name (context) | pta_active | depth_index | invest | dispute |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **1990–1993** | MEX – USA | None | `0` | `0` | `0` | `0` |
| **1994–2019** | MEX – USA | NAFTA | **`1`** | **`6`** | **`1`** | **`1`** |
| **2020–2022** | MEX – USA | USMCA | **`1`** | **`7`** | **`1`** | **`1`** |

---

### 3. Unilateral Tariffs and Trade Wars Are Not Captured
DESTA measures **cooperative, reciprocal trade treaties** that lower barriers—it does not track unilateral executive trade actions or punitive tariff hikes.

* **Examples:** Recent unilateral measures—such as the **2025 U.S. "fentanyl tariffs"** on Mexico, Canada, and China, **Trump's 2025–2026 second-term global tariffs**, or the **2024 EU countervailing duties on Chinese EVs**—do not appear in DESTA.
* **Why DESTA misses this:** Because unilateral tariffs are domestic executive orders or trade-remedy rulings rather than negotiated treaties, a country pair can simultaneously have `pta_active = 1` in DESTA while engaging in an active tariff dispute (which must be tracked separately via databases like **Global Trade Alert**).

---

# UNCTAD IIA Navigator (Investment Agreements)

### 1. How the Dataset Looks (Treaty-Level Format)
Maintained by the UN Conference on Trade and Development, the **International Investment Agreements (IIA) Navigator** tracks global investment protection treaties from 1959 to the present. Key columns include:

* **`Short title` & `Type`.** Treaty name and legal classification—either a standalone **BIT** (Bilateral Investment Treaty) or a **TIP** (Treaty with Investment Provisions, such as an FTA with an investment chapter).
* **`Parties`.** Signatory states or regional blocs (e.g., `Germany`, `Mexico`).
* **`Status`.** Current legal standing (`In force`, `Signed (not in force)`, or `Terminated`).
* **`Date of signature` & `Date of entry into force`.** Exact dates when the treaty was signed versus when legal protections took effect.
* **`ISDS` (Investor-State Dispute Settlement).** Coded variables from UNCTAD's IIA Mapping Project indicating whether foreign investors can sue host governments in international arbitration.

---

### 2. Example: Mexico's Investment Treaties with Germany vs. the United States
Looking at Mexico's investment treaties highlights the critical distinction between a **BIT** and a **TIP**:

* **Mexico–Germany BIT (1998 / 2001).** Signed solely to protect bilateral foreign direct investment, this is coded as a standalone **BIT** that entered into force in 2001.
* **Mexico–United States (NAFTA 1994 / USMCA 2020).** Mexico and the U.S. never signed a standalone BIT; instead, investor protections were embedded inside NAFTA (Chapter 11) and later USMCA (Chapter 14), so UNCTAD logs them as **TIPs**.

Here is a simplified representation of how those entries appear in the **UNCTAD IIA** table:

| short_title | parties | type | status | signature_year | in_force_year | isds_included |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: |
| **Germany–Mexico BIT** | Germany; Mexico | **`BIT`** | In force | `1998` | `2001` | **`Yes`** |
| **NAFTA** | Canada; Mexico; USA | **`TIP`** | Terminated (2020) | `1992` | `1994` | **`Yes`** |
| **USMCA** | Canada; Mexico; USA | **`TIP`** | In force | `2018` | `2020` | **`Yes (Limited)`** |

---

### 3. Major Overlap with DESTA (Double-Counting Risk)
Because modern free trade agreements routinely bundle investment chapters alongside tariff cuts, **UNCTAD's `TIP` category directly overlaps with DESTA**.

* **Example:** Agreements like **USMCA**, **CPTPP**, and **RCEP** are coded as trade agreements in DESTA *and* as `TIP` agreements in UNCTAD IIA.
* **Why researchers must filter carefully:** If you merge DESTA and UNCTAD into a single dyad-year dataset and sum their treaty counts, every modern FTA with an investment chapter will be counted twice. To keep trade and investment variables mutually exclusive, researchers filter UNCTAD to **`Type == "BIT"`** when pairing it with DESTA.

---

# AidData (Global Chinese Development Finance Dataset, v3.0)

### 1. How the Dataset Looks (Project / Commitment-Level Format)
Unlike treaty datasets, [AidData v3.0](https://aiddata.org) tracks individual state-backed financial commitments (20,985 projects across 165 low- and middle-income countries from **2000 to 2021**, with implementation tracked through **2023**). Key columns include:

* **`AidData Record ID`.** Unique project identifier.
* **`Recipient` & `Recipient ISO-3`.** Borrowing/recipient country name and ISO code (e.g., `IDN` for Indonesia, `PAK` for Pakistan).
* **`Commitment Year`.** Year the loan, grant, or financial commitment was formally signed (2000–2021).
* **`Flow Class`.** Distinguishes between concessional foreign aid (**`ODA-like`**) and commercial/semi-concessional state loans (**`OOF-like`**, Other Official Flows, which make up the bulk of Belt and Road infrastructure lending).
* **`Adjusted Amount (Constant USD 2021)`.** Standardized dollar value of the financial commitment.
* **`Status`.** Project lifecycle stage (`Completion`, `Implementation`, `Pipeline: Commitment`, or `Cancelled`).

---

### 2. Example: Belt and Road Infrastructure in Indonesia (2015–2023)
Under China's **Belt and Road Initiative (BRI)**, major infrastructure deals appear as specific project-level loan commitments rather than state-to-state treaties:

* **2015–2017 (Jakarta–Bandung High-Speed Railway).** China Development Bank commits multi-billion-dollar commercial-rate loans (`OOF-like`) to finance Southeast Asia's first high-speed rail line, reaching completion in **2023**.
* **Non-binding BRI MOUs.** Bilateral diplomatic MOUs expressing general support for the BRI do *not* appear unless tied to a concrete financial transaction.

Here is a simplified representation of how project rows look in **AidData v3.0**:

| record_id | recipient_iso | commitment_year | title (context) | flow_class | amount_usd_2021 | status |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| **`54812`** | IDN | `2017` | Jakarta–Bandung High-Speed Rail Loan | **`OOF-like`** | `$4,550,000,000` | `Completion` |
| **`61904`** | PAK | `2016` | Sukkur–Multan Motorway (CPEC) | **`OOF-like`** | `$2,890,000,000` | `Completion` |
| **`73105`** | KEN | `2014` | Mombasa–Nairobi Standard Gauge Rail | **`OOF-like`** | `$3,600,000,000` | `Completion` |

---

### 3. Single-Donor Scope and High-Income Country Exclusions
AidData's Global Chinese Development Finance dataset measures **only official financial flows from China to low- and middle-income recipients**—it is not a global bilateral investment or aid matrix.

* **Examples:** Chinese corporate acquisitions or infrastructure stakes in **high-income economies** (such as Germany, the UK, or the United States) are excluded, as are Western development programs (such as the **U.S. DFC**, **World Bank**, or **EU Global Gateway**).
* **Why AidData differs from treaty data:** To combine AidData with dyad-year datasets like ATOP or DESTA, you must first aggregate project rows to the **recipient-year** level (e.g., summing total Chinese `OOF-like` dollars per country per year) and pair it with OECD data if you need Western donor flows.

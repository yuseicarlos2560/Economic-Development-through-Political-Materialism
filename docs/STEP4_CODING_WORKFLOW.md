# Step 4 Coding Workflow — RegimeChange and StructuralChange

**Purpose.** This is the exact operational workflow used for the Mexico example and
the country sweep. It expands `docs/Coding_Protocol.md` §§3–4.1 with the sequence of
decisions, reasoning standards, file conventions, and validation checks. Country
codings remain calibration results pending user review; this document describes how
they were produced.

## 1. Fix the object being coded

The coding window is **1945–2019**, producing 75 annual rows per country.

Two different events are measured:

- **RegimeChange:** a new general formal rule directly governing national political
  access or authority. It is coded in the formal promulgation or entry-into-force
  year, following the country's formal dating convention.
- **StructuralChange:** an effective transformation of political power. It requires
  two different effective dimensions within three calendar years. The episode label
  is `StructuralChange`; the panel variable is `power_structure`.

Neither variable measures democracy, democratic quality, policy change, government
turnover, or state-apparatus restructuring. Those may coexist with either event but
are separate determinations.

### Why the distinction comes first

A constitutional amendment can change formal rules without changing effective power.
Conversely, an operative party purge or institutional transfer can contribute to
structural change without a constitutional replacement. Mixing those questions would
make H1's distinction between nominal regime change and effective structural change
untestable.

## 2. Fix country continuity and the legal baseline before screening events

Write down which state and legal order the panel's ISO3 code represents. Do this
before accepting any CCP event.

Examples applied in the sweep:

- **MEX:** continuous 1917 constitutional order.
- **ESP:** Franco Fundamental Laws supply an authoritative baseline; absence of a
  single codified constitution is not a constitutional vacuum.
- **FRA:** Fourth Republic followed by the Fifth Republic; 1946 and 1958 are distinct
  replacement orders.
- **DEU:** Federal Republic of Germany and its post-1990 continuation. GDR events are
  excluded. Reunification through accession does not create a new DEU baseline.
- **RUS:** USSR to Russian Federation succession. The all-Union order is the national
  baseline before the sovereignty transition; RSFSR acts enter when they constitute
  the successor Russian order in 1990–1992.
- **GBR:** uncodified Westminster order composed of statutes, conventions,
  parliamentary rules, succession arrangements, and authoritative practice.
- **ITA:** transition from the late-monarchy provisional order to the Constituent
  Assembly and the 1948 republican constitutional order.
- **POL:** continuous country through communist and postcommunist constitutional
  orders; constitutional replacements are events rather than new panel countries.
- **VEN:** continuous country through successive constitutions, coups, provisional
  orders, and the 1999 Bolivarian Constitution.

For pre-period institutions, record them as baseline rather than redating them into
1945. For a legal order whose authority changes during the window, explain precisely
when union, republic, occupation, or successor acts become nationally relevant.

### Reasoning

Country continuity errors create false events. Examples include assigning South
Vietnamese or GDR records to a different panel series, treating reunification as a
new constitution, or counting a union-republic restatement as a second national
constitution.

## 3. Assemble the source layers

Use the following layers in order, without confusing their functions.

### Layer A — candidate chronology

Read every country-year in:

- `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`
- `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`

The content file is read with `pandas.read_stata(...,
convert_categoricals=False)` when coded values are compared.

The chronology answers: **did CCP record an amendment, new constitution,
reinstatement, suspension, or non-event?** It does not answer whether the event meets
our substantive definition.

### Layer B — authoritative legal content

Consult official constitutional texts, amendment decrees, statutes, parliamentary
resolutions, standing orders, or authoritative primary-text reproductions. This layer
answers: **what rule actually changed?**

CCP content fields and article numbers are navigation aids. They can be sparse,
imputed, or updated inconsistently. An amendment label, an article number, or a CCP
non-event cannot override the legal text.

### Layer C — operative institutional evidence

For StructuralChange, consult institutional histories, official decisions, actual
appointments, first sessions, budgets/payments, administrative implementation, court
records, election administration records, and documented organizational acts. This
layer answers: **did authority or capacity actually begin to operate differently?**

### Layer D — secondary corroboration

Use scholarly studies, CRS/OAS/OSCE reports, and reputable institutional reviews to
clarify implementation, direction, and contested facts. Secondary interpretation does
not replace a primary legal anchor.

### Evidence excluded from coding

Do not use economic outcomes, V-Dem, Polity, or CHISOLS regime classifications to
decide either variable. CHISOLS may later be used for reconciliation or robustness,
but it is not a substitute for legal-event or effective-power coding.

## 4. Build the complete formal candidate universe

The candidate universe must include more than accepted constitutional amendments.

1. List every CCP event year, including non-events.
2. Inspect the legal content of every CCP amendment/new/reinstatement/suspension.
3. Screen national statutes and parliamentary instruments in CCP non-event years.
4. Include national electoral laws, party laws, party-finance laws, constitutional-
  court statutes, judicial-governance laws, emergency laws, impeachment/accountability
  laws, and substantive parliamentary rules.
5. For uncodified orders, screen authoritative conventions and parliamentary rules as
  well as statutes.
6. Record rejected candidates as well as accepted ones.

The purpose is symmetric coverage: a CCP amendment is not automatically accepted, and
a CCP non-event is not automatically a zero year.

## 5. Apply the RegimeChange national-content test

Accept a formal act when at least one component directly and substantively changes
one of the following national rules.

### 5.1 National political access

- National voting rights or national candidacy/eligibility.
- National party registration, legalization, suspension, dissolution, or competition.
- National public party-finance mechanisms that govern continuing organizations or
  electoral competition.
- National rules for initiatives or referendums when they alter access to lawmaking or
  constitutional decisions.

### 5.2 Selection and tenure of national officers

- Selection, composition, apportionment, tenure, succession, incapacity, or removal of
  the national executive or legislature.
- Direct versus indirect election and territorial/list selection rules.
- Presidential term length, legislative terms, and national candidate succession.

### 5.3 National institutional authority and checks

- Allocation of authority among national executive, legislative, and judicial organs.
- National emergency or decree powers.
- Constitutional adjudication and standing to invoke it.
- Impeachment, ministerial/presidential responsibility, legislative audit, national
  ombudsman or inquiry powers, and substantive parliamentary checking authority.
- National electoral administration when a general institutional authority is created
  or transferred.

### 5.4 Mixed acts

A mixed decree qualifies through one substantive national component. Record the
qualifying component separately from excluded components in the same act. Example:
overseas parliamentary representation can qualify while territorial devolution in the
same year does not.

## 6. Exclude formal acts that do not meet the national-content test

Exclude the following when they occur by themselves:

- Subnational devolution, municipal autonomy, local offices, and local suffrage.
- Territorial boundaries and accession/renaming without a new national political rule.
- Economic, fiscal, social, education, labor, environmental, or regulatory policy.
- General rights provisions without a direct national access or checking change.
- Ordinary criminal, civil, penitentiary, or routine judicial procedure.
- Routine public administration, ministry inventories, and technical agency changes.
- Technical electoral administration, constituency maintenance, dates, or corrections
  without a substantive selection/access change.
- Individual appointments, successions, government formation, or alternation under
  existing rules.
- Annual appropriations implementing an existing rule without creating a new general
  mechanism.
- Failed proposals and rejected constitutional reforms.
- Transitional implementation that does not create a new general rule.
- Court judgments operating existing authority; these may be operative evidence but
  are not automatically a new formal rule.

### Reasoning

Without these exclusions, RegimeChange becomes a count of constitutional and
legislative activity. With them, it remains a formal national political-event series.

## 7. Date and collapse formal events

1. Use the official promulgation or formal entry-into-force year required by the legal
   order's dating convention.
2. Keep formal dates separate from effective implementation dates.
3. If CCP and the official text disagree, document the discrepancy and use the
   supported official year.
4. Record every qualifying act in the country ledger.
5. Collapse all qualifying acts in a country-year to one `regime_change = 1` and one
   sequential annual `regime_event_id`.
6. Do not code persistence or repeated operation as a new annual formal event.

## 8. Build the formal-event ledger before considering StructuralChange

Each accepted formal row must contain:

- sequential ID: `RC-ISO-01`, `RC-ISO-02`, etc.;
- year;
- CCP status: new/amendment/non-event/other;
- formal act and qualifying national content;
- named source keys.

For CCP events, retain CCP plus the official/primary legal source. For non-CCP acts,
state that CCP records no qualifying constitutional event and cite the official act.

Separately list every CCP event disposition: accepted, excluded, date-corrected, or
accepted through a separate statute. This makes the accepted/excluded partition
auditable.

## 9. Identify structural dimensions independently of the formal code

A formal event is only a candidate anchor for StructuralChange. Evaluate effective
power using the four dimensions below. Direction can be positive, negative, or mixed;
there is no democratic-completion threshold.

### Dimension (a) — separation, concentration, or checking in practice

Possible qualifying changes:

- Executive decree legislation actually displacing ordinary legislative authority.
- Legislature dissolved, displaced, or reconstituted with new authority.
- Constitutional adjudication created or materially changed and operating.
- Judicial-governance appointment or disciplinary authority actually transferred.
- Electoral administration or adjudication actually removed from executive control.
- New operative legislative audit, inquiry, oversight, or treaty-consent capacity.
- Emergency institutions instituted with a new allocation of authority.

Do not count routine court decisions, parliamentary resistance, or ordinary operation
of an existing check as a new transformation. Repeated checking changes remain
dimension (a), not multiple dimensions.

### Dimension (b) — independence and form of representation

Possible qualifying changes:

- Opposition organizations banned, excluded, legalized, or admitted to competition.
- Direct territorial representation introduced, removed, or restored.
- Party-list replacement of single-member territorial constituencies, or the reverse.
- Candidate-choice or preference rules that change representatives' dependence on
  party leadership.
- Exclusion thresholds when they directly govern access of parties/lists to national
  representative mandates and actually operate.
- Corporatist or appointed selection replacing general direct national selection.

Seat totals, PR-seat additions, apportionment, and resulting party shares alone are
arithmetic representation. They qualify only when the legal rule changes exclusion,
the representative relationship, or party dependence.

### Dimension (c) — party–state relationship

Possible qualifying changes:

- Constitutional or organizational establishment/end of a ruling party's monopoly.
- Dissolution of party organizations or transfer of party assets/apparatus.
- Ruling-party capture of appointments to a durable state apparatus, such as a central
  state enterprise or public-media governing machinery.
- Durable public financing or tax support for permanent party organizations.
- Termination or replacement of such permanent party financing.
- Rule-based parliamentary-party support such as continuing opposition/policy grants.

Candidate reimbursement, one campaign subsidy, a one-off grant, or an amount revision
does not suffice. For party finance ask:

1. Is the beneficiary a continuing party organization?
2. Does support concern permanent/ordinary activity or a recurring institutional role?
3. Is the relationship rule-based and durable?
4. Did it actually operate through payments, appropriations, tax mechanisms, or audit?

The direction may be mixed: reducing discretionary ruling-party capture while
integrating multiple permanent parties into public finance is still dimension (c).

### Dimension (d) — capacity to control rulers

Possible qualifying changes:

- Introduction, extension, or abolition of executive term limits.
- New operative recall or constituency-removal mechanism.
- New statutory dissolution/early-election or confidence mechanism replacing a ruler's
  discretionary power.
- Removal of an existing electoral control over executive continuity.

Routine elections, incumbent defeat, succession under existing rules, impeachment
threats, or removals under pre-existing mechanisms do not establish a new dimension.

## 10. Require a legal anchor and operative evidence for every dimension

For each candidate dimension record:

1. **Legal/institutional anchor:** the act creating or changing the capacity.
2. **Effective date:** when the new rule or organization became operative.
3. **Operative evidence:** how actual operation is known.
4. **Direction and confidence:** including limitations and contested legality.

Examples of operative evidence:

- A court begins work, decides cases, or exercises new jurisdiction.
- A committee is constituted and performs its new function.
- An electoral body administers a process under its new authority.
- A financing mechanism makes actual payments or enters an operative budget cycle.
- A president actually issues decree-laws under delegated authority.
- Party or media organizations are dissolved, appointed, dismissed, or reconstituted.
- A self-executing term limit or prohibition immediately changes legal capacity.

A later election may show that a new electoral rule was implemented. The legal rule,
not the resulting winner or seat share, supplies the dimension.

## 11. Pair dimensions using effective years

1. List candidate dimensions in effective-date order.
2. Pair only **different** dimensions: (a)+(b), (a)+(c), (a)+(d), (b)+(c), (b)+(d),
   or (c)+(d).
3. Require `effective_end_year - effective_start_year <= 2`.
4. Use effective years, not formal promulgation years, for this calculation.
5. Do not split one substantive effect into two dimensions by relabelling.
6. One act can support two dimensions only when independent substantive effects are
   demonstrated—for example, separately replacing representative selection and
   removing electoral control over presidential continuity.
7. Do not reuse persistence of an old dimension to manufacture a rolling new episode.
   Each accepted episode needs new effective changes, not merely continued operation.
8. Additional changes within an already used dimension are same-dimension
   strengthening, not a second dimension.

### Why operative dates control

Delayed implementation can otherwise create false pairs or retroactive events. A
recall law whose operating rules arrive years later, a constitutional court not yet
appointed, or an anticorruption system awaiting legislation cannot be paired solely by
promulgation dates.

## 12. Date the StructuralChange episode

For each accepted episode record:

- **Process interval:** earliest formal/institutional act through consummation or the
  retained robustness interval. This interval may exceed three years when an anchor
  required later implementation.
- **Effective pair:** the two operative dimension years, which must satisfy the
  three-year rule.
- **Principal panel year:** the year the second qualifying dimension became effective.
- **Confidence:** high, medium-high, or medium, with the reason.
- **Alternative endpoint/midpoint:** where another defensible operative interpretation
  exists.

Place `structural_change = 1` only in the principal panel year. Do not set it to 1 in
every interval year or in later persistence years.

## 13. Record rejected structural combinations

For every serious candidate window, record why it fails. Standard reasons are:

- one supported dimension only;
- formal text without operative implementation;
- two labels for the same substantive dimension;
- seat arithmetic without changed independence;
- candidate/campaign finance without permanent organizational integration;
- routine election, court decision, or alternation under existing rules;
- subnational change outside the national structural variable;
- effective dates separated by more than two years;
- persistence of a prior transformation rather than a new change.

This step is essential for falsification and for showing that a high number of formal
events does not automatically produce many structural events.

## 14. Construct the annual country file

Use exactly these columns:

```text
iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id
```

Construction rules:

- 75 rows, one for every year 1945–2019.
- `regime_change` and `structural_change` are binary.
- Formal IDs are sequential and appear only in formal positive years.
- Structural IDs appear only in principal threshold years.
- IDs are empty in the corresponding zero rows.
- Multiple formal acts in one year receive one annual ID; details remain in the note.

The canonical storage file is:

```text
data_clean/regime_structural.csv
```

## 15. Write the country case note

Each `case_notes/ISO_Step4.md` must contain, in this order or an equivalent clear
structure:

1. Calibration status and continuity statement.
2. Result counts and structural threshold years.
3. Named source register with URLs.
4. National-scope application and special continuity reasoning.
5. Accepted formal-event ledger with sources.
6. Complete CCP accepted/excluded disposition.
7. Additional non-CCP candidates and rejected formal acts.
8. Accepted structural episodes with legal anchors, operative evidence, effective
   dates, confidence, direction, and principal years.
9. Rejected structural windows and reasons.
10. Annual-file construction and interpretation.

Sources are stored in the case note; annual IDs link back to that evidence.

## 16. Run the two-agent country workflow without write conflicts

The sweep uses **two country agents at a time**.

1. Assign one country to each agent.
2. Give both the same protocol, continuity instructions, schema, and source standards.
3. Each agent writes only:
   - `case_notes/ISO_Step4.md`;
   - a staging file `.step4_work/ISO.csv`.
4. Agents do not edit the canonical file or shared documentation.
5. If an agent stops, resume that same agent so its context and prior research are
   retained.
6. The parent reviews both case notes, especially unexpected structural counts and
   party-finance/representation judgments.
7. The parent validates schema, IDs, source links, and effective windows.
8. Only then are the two countries merged into the canonical file.
9. Update the note to state that its rows are merged and point to the canonical file.
10. Begin the next two-country wave.

For token-efficient country waves, the parent may prepare compact CCP inputs before
dispatch. The chronology extract must retain all 75 panel years and an explicit
`ccp_coverage` flag; missing coverage is not a non-event. The content extract must
retain every event row, including content-only events and chronology/content
discrepancies rather than forcing the two files to agree. Agents use targeted official
repositories for legal content and operative evidence. Case notes cite the original
raw CCP paths, and temporary extracts are removed only after canonical validation.
This changes input handling and search order, never the substantive coding tests.

### Reasoning

Unique country files prevent concurrent-write conflicts. Parent review prevents a
country coder's unexpected interpretation from silently becoming a shared coding rule.

## 17. Validate every country before merging

At minimum, assert:

- exact six-column schema;
- exactly 75 rows;
- years equal to 1945–2019 in order;
- one ISO3 throughout;
- no duplicate country-year;
- binary `regime_change` and `structural_change`;
- reported formal and structural counts match the annual rows;
- formal IDs are sequential and match the case-note ledger;
- zero rows have empty corresponding IDs;
- structural IDs appear in the case note and only in principal years;
- all CCP events have accepted or excluded dispositions;
- every structural effective pair satisfies `end-start <= 2`;
- every accepted formal row and structural dimension has named sources.

After merging, assert no duplicate `iso3 + year` across the canonical file and verify
that pre-existing countries' rows are unchanged.

## 18. Interpret the resulting series correctly

- A formal one means a qualifying national rule changed that year.
- A structural one means the second effective dimension of a specific episode became
  operative that year.
- A formal zero can coexist with structural one when earlier legislation became
  effective in that year.
- A formal one can coexist with structural zero when no operative two-dimension pair
  is established.
- A later election or alternation can be zero for both variables because it operates
  within existing rules.
- Multiple structural episodes are possible when new legal/organizational changes
  create new effective pairs; persistence alone cannot create them.
- Direction and confidence belong in the case note and later robustness analysis.
- These are event series, not democracy scores.

## 19. Final sweep audit

After all country waves:

1. Confirm every requested country has exactly 75 canonical rows and one case note.
2. Reconcile all country counts and IDs.
3. Search for stale staging paths and claims that the canonical file was not merged.
4. Check that all case notes retain named sources and rejected-candidate records.
5. Remove staging files only after canonical validation succeeds.
6. Update the roadmap, methods log, and repository documentation.
7. Report total formal/structural counts and all episodes with medium confidence or
   alternative endpoints for user review.

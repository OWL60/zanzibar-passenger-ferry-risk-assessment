# Annex A — Schedule of records requested from the Zanzibar Maritime Authority (v1)

**Status:** Discussion draft accompanying the data request letter (`01_data_request_letter_v1.md`). Not issued.
**Prepared:** 30 December 2026.
**Candidate:** Abdulrahim Muhammad Hassan, MMEM, Dar es Salaam Maritime Institute (DSM/MMEM/25/004815).
**Supervisor:** Dr Michael M. Matonya.

> **What this document is.** A written statement of the records the study asks the Zanzibar Maritime Authority (ZMA) to provide or to confirm, with the reason each field is needed, so that the request is concrete and so that the Authority can answer item by item, including by declining.
>
> **What this document is not.** It is not a statement of what ZMA holds. The field names below are the study's *expectations* (concept note, Table 2), not the Authority's own field labels; the Authority's labels should replace them in the returned schedule. Nothing here has been agreed with ZMA. Every item marked `[TO BE CONFIRMED]` must be settled by the candidate and the supervisor before issue.

## 1. Why the Authority's data decide the study's feasibility

The study models a recorded inspection outcome at the level of a **vessel–inspection event**. Before any model is fitted, the concept note applies a feasibility gate (Section 8.3) built on two numbers:

- the **number of usable events** in the less frequent outcome class; and
- the **number of candidate predictors** in the pre-specified specification.

The rule is at least **ten events per variable**. If the counts do not support the specification, the study descends a documented fallback ladder rather than enlarging the model (concept note, Section 8.7). This is why the schedule asks for **counts as well as fields**: the counts, not the field lists, are what the feasibility decision turns on.

## 2. How to read the schedules

Each record family below is given as a table with four columns:

| Column | Meaning |
| --- | --- |
| Requested field | The field the study would like, described in plain terms. The Authority's own field name should be written beside it. |
| Why the study needs it | The role the field plays: outcome, predictor, grouping, or quality check. |
| Period | The span of records requested (concept note, Table 2). |
| Priority | **Core** = needed for the feasibility test; **Model** = needed to fit the model if the feasibility test passes; **Optional** = useful if held, not required. |

The Authority is asked to mark each row as *held*, *not held*, *held under another name*, or *cannot be released*, and to add any field the study has not anticipated. A negative answer is a finding of the study and remains useful.

## 3. Record family A — survey and inspection records

| Requested field | Why the study needs it | Period | Priority |
| --- | --- | --- | --- |
| Inspection date | Places the event in time; ordering for temporal validation | 5–10 most recent years | Core |
| Vessel identifier | Links the event to the vessel; replaced by a pseudonym before use | As above | Core |
| Inspection type | Distinguishes survey from inspection and the statutory basis | As above | Model |
| Deficiencies, by category | The substance of the recorded outcome and its candidate predictors | As above | Core |
| Deficiencies, by severity | Severity grading, where the Authority records one | As above | Model |
| Non-conformities | Non-conformity findings distinct from deficiencies, if separately kept | As above | Model |
| Detention or condition rating | A candidate outcome or outcome component | As above | Core |
| Outcome code | The Authority's recorded outcome for the event, if a coded field exists | As above | Core |
| Previous inspection outcome for the same vessel | The deficiency history at *previous* inspections — the strongest candidate predictor | As above | Model |

The recorded outcome must be a field populated **when the inspection is closed**, so that outcome and predictor can be separated in time. If several outcome fields exist, the Authority is asked to say which is treated as the definitive record of the outcome.

## 4. Record family B — vessel register and certificates

| Requested field | Why the study needs it | Period | Priority |
| --- | --- | --- | --- |
| Vessel type | Candidate predictor; defines the population in scope | Current register | Core |
| Year of build (or age) | Candidate predictor; vessel age is a repeated factor in the literature | Current register | Core |
| Gross tonnage | Candidate predictor; size proxy | Current register | Core |
| Length overall | Candidate predictor | Current register | Model |
| Passenger capacity | Candidate predictor; defines "passenger ferry" in scope | Current register | Core |
| Engine power | Candidate predictor | Current register | Model |
| Hull material | Candidate predictor | Current register | Optional |
| Class society | Candidate predictor; classification status | Current register | Model |
| Route or area of operation | Stratification (Dar es Salaam–Unguja corridor; Unguja–Pemba) | Current register | Core |

## 5. Record family C — registration and licensing

| Requested field | Why the study needs it | Period | Priority |
| --- | --- | --- | --- |
| Operator identifier | Groups vessels under one operator; replaced by a pseudonym before use | 5–10 most recent years | Model |
| Licence status | Candidate predictor | As above | Model |
| Certificate expiry dates | Whether a certificate was in date at the inspection | As above | Model |
| Manning or crew fields, **as aggregated by the Authority** | Crew-related predictors only in aggregate form; no individual crew records | As above | Optional |

## 6. Record family D — accident and incident records

Requested only if held by ZMA; whether they are available directly, or only via TASAC, is to be confirmed [TO BE CONFIRMED].

| Requested field | Why the study needs it | Period | Priority |
| --- | --- | --- | --- |
| Date of event | Places the event in time | 2011–2026 | Optional |
| Vessel identifier | Links the event to the vessel | As above | Optional |
| Accident type | Descriptive and comparative analysis | As above | Optional |
| Severity | Descriptive and comparative analysis | As above | Optional |
| Fatalities | Descriptive analysis | As above | Optional |
| Reported causal factors | Qualitative comparison against the factor taxonomy | As above | Optional |

The accident and incident records serve the study's **descriptive** objectives only. The study does not model accident probability; the modelled outcome is the recorded inspection outcome (concept note, Section 5).

## 7. The counts needed for the feasibility test

The feasibility gate (concept note, Section 8.3) can be applied only once the following counts are known. The Authority is asked to supply each count for the period requested, or to state that it cannot be derived.

| Count required | Why it is needed | Value |
| --- | --- | --- |
| Passenger ferries in scope (number of vessels) | Denominator of the case; defines the fleet | [TO BE CONFIRMED] |
| Vessel–inspection events recorded in the period (total) | Event count; the numerator of events per variable | [TO BE CONFIRMED] |
| Vessels contributing at least one event | Grouping for cross-validation by vessel | [TO BE CONFIRMED] |
| Events per vessel — minimum, median, maximum | Repeated events per vessel; leave-one-vessel-out sensitivity | [TO BE CONFIRMED] |
| Distribution of the recorded outcome (categories and counts) | Settles the usable outcome and its definition | [TO BE CONFIRMED] |
| Prevalence of the outcome | Fixes the events per variable for the pre-specified specification | [TO BE CONFIRMED] |
| Coverage by year (events per year) | Completeness; whether a temporal hold-out is possible | [TO BE CONFIRMED] |
| Missingness by field (number or percentage blank) | Record-quality audit; imputation planning | [TO BE CONFIRMED] |

The arithmetic the counts feed is: **usable events in the less frequent outcome class ≥ 10 × number of candidate predictors in the pre-specified specification.** The counts, not an assumption, will be inserted at the feasibility gate; no value has been assumed here.

## 8. Format, extraction and quality assurance

- **Format.** Machine-readable tabular export preferred (for example CSV or spreadsheet) [TO BE CONFIRMED: the format the Authority can release]. Where only paper or scanned records exist, the candidate will code them under supervision.
- **Extraction.** On the Authority's premises, or under its supervision, at a time of its choosing [TO BE CONFIRMED].
- **No raw record leaves the Authority** except in a pseudonymised, approved form.
- **Pseudonymisation.** Vessel and operator identifiers are replaced with `V001`, `OP001`, … before analysis; the mapping key is held outside the repository; no personal data are recorded.
- **Quality check.** A 10 per cent sample of the coding will be double-checked and the discrepancy rate reported.
- **Storage.** Encrypted, access-controlled, local only; no cloud service, external artificial-intelligence service, API, online notebook or third-party tool.

## 9. Data dictionary template

The written data dictionary is a deliverable in its own right (milestone M2). For every variable requested above, the study will record the following. The Authority is asked to fill the definition, type, permitted range and source columns from its own records.

| Data dictionary column | Meaning |
| --- | --- |
| Variable name | Short identifier used in the analysis dataset |
| Definition | What the Authority records in the field, in its own words |
| Data type | Numeric, categorical (with the category list), date, or free text |
| Unit | The unit of measurement, where numeric |
| Permitted range | The values the field can legitimately take |
| Source record | The register, form or database the field comes from |
| Recorded at | Whether the field is recorded at, before, or after the inspection outcome |
| Missingness | Number or percentage blank in the period |
| Provenance note | Any change of definition, coding or system during the period |

The **Recorded at** column is decisive for the study's leakage control: a field recorded after or during the outcome cannot be used as a predictor (concept note, Section 8.4).

## 10. What is excluded from this request

- Names of crew, passengers, individual operators or officers.
- Commercially sensitive figures attributable to an identified operator.
- Free text that identifies a person; where narrative is held, only a form that does not identify an individual would be requested [TO BE CONFIRMED].
- Any record not listed above.

## 11. Completion block (for the Authority)

| Item | Authority's response |
| --- | --- |
| Record family A — survey and inspection records | [TO BE CONFIRMED: held / partly held / not held] |
| Record family B — vessel register and certificates | [TO BE CONFIRMED] |
| Record family C — registration and licensing | [TO BE CONFIRMED] |
| Record family D — accident and incident records | [TO BE CONFIRMED] |
| Counts in Section 7 | [TO BE CONFIRMED] |
| Fields held under a different name | [TO BE CONFIRMED] |
| Fields that cannot be released | [TO BE CONFIRMED] |
| Conditions the Authority attaches to release | [TO BE CONFIRMED] |
| Officer completing this schedule — name and title | [TO BE CONFIRMED] |
| Signature and date | [TO BE CONFIRMED] |

## 12. Status of this draft

- Prepared as **Enclosure A** to `01_data_request_letter_v1.md`; not yet issued.
- The field lists restate the record families in the concept note (Table 2) and the predictors described in the concept note (Section 8.4). They are the study's expectations and imply nothing about ZMA's records.
- No approval, policy, address, contact or legal provision is asserted in this document. Items that depend on the Authority's answer are marked `[TO BE CONFIRMED]`.
- A shortfall in any item is recorded in the written inventory and becomes, with the feasibility gate, an input to the choice of fallback tier (concept note, Section 8.7).

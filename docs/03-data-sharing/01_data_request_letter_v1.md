# Data request letter: Zanzibar Maritime Authority survey and inspection records (v1)

**Draft status:** Discussion draft for review by the candidate and the supervisor. **Not yet issued.**
**Prepared:** 30 December 2026.
**Candidate:** Abdulrahim Muhammad Hassan, Master of Marine Engineering Management (MMEM), Dar es Salaam Maritime Institute (DMI), registration no. DSM/MMEM/25/004815.
**Supervisor:** Dr Michael M. Matonya, DMI.
**Addressee:** Zanzibar Maritime Authority (ZMA) [TO BE CONFIRMED: office, directorate or officer to whom the letter is addressed].
**Enclosure A:** `02_data_request_schedule_v1.md` — schedule of records requested.
**Enclosure B:** `03_data_sharing_agreement_outline_v1.md` — discussion draft of a data-sharing agreement (not an executed agreement).

> **Placeholders.** Every item marked `[TO BE CONFIRMED]` must be completed or verified by the candidate and the supervisor before the letter is issued. This draft does not invent an approval, an institutional policy, an address or contact detail, a reference number, a legal provision, or any commitment on the part of ZMA. Where the letter refers to something ZMA may hold or may do, it asks rather than asserts.

---

## Letter to be issued

Dar es Salaam Maritime Institute
[TO BE CONFIRMED: institutional address and letterhead used for correspondence]

[TO BE CONFIRMED: date of issue]

The Director General
Zanzibar Maritime Authority
[TO BE CONFIRMED: postal address]

Our reference: [TO BE CONFIRMED: DMI outward correspondence reference]

**Subject: Request for access to survey and inspection records for a Master's research study on passenger ferry risk assessment in Zanzibar**

Dear [TO BE CONFIRMED: name and title of the officer addressed],

### 1. Introduction and identity of the researcher

I am a candidate in the Master of Marine Engineering Management (MMEM) programme at the Dar es Salaam Maritime Institute (DMI), registration number DSM/MMEM/25/004815. I am writing in respect of my research study, provisionally titled *Data-Constrained Risk Assessment for Passenger Ferry Operations in Tanzania: An Interpretable Machine-Learning Framework and a Zanzibar Case Study*, which is supervised at DMI by Dr Michael M. Matonya.

The study concerns passenger ferries operating from Zanzibar Port (Malindi/Mtoni), principally the Dar es Salaam (Kivukoni)–Unguja corridor and the Unguja–Pemba routes. The concept note for the study has been revised in response to the supervisor's comments [TO BE CONFIRMED: date of supervisor sign-off on version 2], and institutional research ethics clearance will be obtained before any data are collected [TO BE CONFIRMED: ethics clearance reference].

### 2. Purpose of this letter

I am writing to request the Authority's assistance in three respects:

1. a short meeting, at the Authority's convenience, at which I may explain the study and ask what records the Authority holds [TO BE CONFIRMED: proposed date or period for the meeting];
2. the Authority's completion, or confirmation, of a written inventory of the survey and inspection records described in Enclosure A, so that the feasibility of the proposed analysis can be assessed in writing; and
3. the Authority's consideration, in principle, of a data-sharing agreement along the lines of the discussion draft at Enclosure B.

Enclosure B is a discussion draft only. It is offered so that the Authority can see what is being proposed and can comment on it. It creates no obligation on the Authority. Any conditions the Authority would wish to add are welcome.

### 3. What the study does

The study follows the IMO Formal Safety Assessment sequence and is designed around the records a maritime administration already holds:

- the unit of analysis is a *vessel–inspection event* drawn from the Authority's survey and inspection records;
- the outcome studied is the recorded inspection outcome for that event — a deficiency count, a non-conformity class or a condition rating, as the Authority records it;
- predictors are restricted to information recorded at or before the inspection;
- the analyses are interpretable statistical and machine-learning models, validated so that the same vessel does not appear in both the training and the test data.

The study estimates **risk propensity and relative priority**. It is not an accident investigation, not a stability or naval-architecture calculation, not a real-time prediction system, and not an evaluation of the conduct of any individual or operator. The study does not estimate the probability of an accident: the outcome is a recorded inspection outcome, and this distinction is stated throughout the concept note.

### 4. Records requested

The request covers the four record families set out in the concept note (Table 2). The detail — every field, why it is needed and the period requested — is in Enclosure A.

| Record family | What is requested | Period requested |
| --- | --- | --- |
| Survey and inspection records | inspection date; vessel identifier (to be pseudonymised); inspection type; deficiencies by category and severity; non-conformities; detention or condition rating; outcome code | 5–10 most recent years |
| Vessel register and certificates | vessel type; year of build or age; gross tonnage; length; passenger capacity; engine power; hull material; class society; route or area of operation | current register |
| Registration and licensing | operator identifier (to be pseudonymised); licence status; certificate expiry dates; manning or crew fields as aggregated by the Authority | 5–10 most recent years |
| Accident and incident records | date; vessel; accident type; severity; fatalities; reported causal factors | 2011–2026 |

Where a record family is held by another authority, I would be grateful for the Authority's guidance on whether it can be provided by ZMA or whether a separate request should be made [TO BE CONFIRMED: whether accident and incident records are available directly from ZMA or only through TASAC].

I should make clear that I do not know what the Authority holds. The purpose of Enclosure A is to ask. A field that the Authority does not keep, keeps under a different name, or cannot release is a finding of the study, not a defect in the request (see Section 7).

### 5. What is not requested

To remove any ambiguity about the scope of the request:

- **No personal data.** No names of crew members, passengers, individual operators or officers are requested, and none will be recorded if they appear in a source field.
- **No commercially sensitive figures for an identifiable operator.** Operator identifiers are requested only so that records can be grouped; they will be pseudonymised.
- **No free text that identifies a person.** Where a narrative field is held, I would ask whether it can be released in a form that does not identify any individual; if it cannot, the field is simply left out.
- **Nothing beyond what the study requires.** The schedule in Enclosure A is the limit of the request.

### 6. Undertakings offered

I offer the following undertakings, which are also reflected in the clause outline at Enclosure B:

1. **Purpose limitation.** The records will be used for this study only and for no other purpose.
2. **Pseudonymisation before use.** Vessel and operator identifiers will be replaced with pseudonyms (`V001`, `OP001`, …) before any record is used in analysis. The mapping key will be held separately, in encrypted form, outside the study repository [TO BE CONFIRMED: who holds the key and where].
3. **Extraction on site or under supervision.** I am willing to carry out extraction at the Authority's premises or under its supervision, so that no raw record leaves the Authority except in the pseudonymised form the Authority approves.
4. **Local processing only.** No record will be placed on any cloud service, external artificial-intelligence service, application programming interface, online notebook or third-party analysis tool. Processing is carried out on a single local machine.
5. **Access control.** Records and extracts will be held on encrypted, access-controlled storage available only to the researcher [TO BE CONFIRMED: the storage arrangement to be described in the agreement].
6. **Disclosure-checked outputs only.** Nothing is published, presented or shared except aggregated results that have passed a disclosure-risk check, including a minimum cell-size rule [TO BE CONFIRMED: the threshold to be agreed with the Authority].
7. **No re-identification.** No attempt will be made to identify a vessel, operator or person, and no linkage to other data will be sought without the Authority's written agreement.
8. **Destruction at the end of the study.** The records and all copies of them will be destroyed when the study is concluded, and written confirmation will be given to the Authority.

### 7. Feasibility, and what happens if the records are limited

The study is deliberately designed around the possibility that the records are thinner than hoped, and its concept note says so. Availability of the records is **not** assumed in advance.

The crucial test is quantitative. For a pre-specified set of candidate predictors, the analysis requires at least ten usable events per predictor, in the less frequent outcome class, before a model of that size is attempted. The written inventory is the point at which the test is applied. Enclosure A therefore asks for counts as well as fields: the number of vessels in scope, the number of vessel–inspection events recorded in the period, how many events each vessel contributes, the recorded outcome and its prevalence, and the coverage of the records by year.

If the counts show that the records cannot support a model of the intended size, the study does not proceed regardless. It descends the fallback ladder stated in the concept note: a more parsimonious specification, or — if the records cannot carry a model at all — a written data-availability and feasibility analysis whose main output is the inventory and the data dictionary themselves. Either way the outcome is a documented and useful result. A partial response to this request therefore remains of value to the study, and I would be grateful to receive the Authority's answer even where it is negative on some items.

### 8. What the study will produce

The expected outputs are the Master's thesis; a written data-availability assessment and data dictionary; a validated interpretable risk model or priority instrument (or, on the feasibility result, the documented fallback); prioritised risk-control recommendations mapped to the IMO Formal Safety Assessment risk-control options; and, subject to the Authority's agreement, a short policy brief for ZMA and TASAC and at least one conference or journal article. Only aggregated, disclosure-checked results would appear in any of them. I would be glad to discuss how the Authority would like the findings to be made available to it [TO BE CONFIRMED: dissemination arrangements].

### 9. Conclusion

I would be grateful for the Authority's response to this request and for the opportunity to discuss it. I am available at the Authority's convenience and can provide any further information or documentation it requires [TO BE CONFIRMED: candidate's telephone and email for the letter; DMI postal address].

Yours faithfully,

[signature]
Abdulrahim Muhammad Hassan
MMEM candidate, Dar es Salaam Maritime Institute
Registration no. DSM/MMEM/25/004815

---

**Enclosures**

- Enclosure A: `02_data_request_schedule_v1.md` — schedule of records requested.
- Enclosure B: `03_data_sharing_agreement_outline_v1.md` — discussion draft of a data-sharing agreement (not an executed agreement).

**c.c.:** Dr Michael M. Matonya (supervisor, DMI).

---

## Before the letter is issued

The following must be completed or verified by the candidate and the supervisor. None of them is decided by this draft.

| # | Item | Status |
| --- | --- | --- |
| 1 | DMI letterhead, institutional address and outward correspondence reference | [TO BE CONFIRMED] |
| 2 | Date of issue | [TO BE CONFIRMED] |
| 3 | Name and title of the officer at ZMA to whom the letter is addressed; the office or directorate handling data requests | [TO BE CONFIRMED] |
| 4 | Postal address of ZMA | [TO BE CONFIRMED] |
| 5 | Date of supervisor sign-off on concept note version 2 | [TO BE CONFIRMED] |
| 6 | DMI institutional ethics clearance reference and any conditions attached to it | [TO BE CONFIRMED] |
| 7 | Whether a copy should go to the supervisor and to the DMI programme office | [TO BE CONFIRMED] |
| 8 | Whether accident and incident records are held by ZMA, by TASAC, or by both | [TO BE CONFIRMED] |
| 9 | Candidate's contact details for the letter | [TO BE CONFIRMED] |
| 10 | Any additional formality the Authority is likely to require (counter-signature, courier, covering note) | [TO BE CONFIRMED] |

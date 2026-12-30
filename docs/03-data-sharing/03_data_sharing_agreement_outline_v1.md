# Data-sharing agreement — discussion draft outline (v1)

**Status: discussion draft only.** This document is an outline of the clauses a data-sharing agreement between the Dar es Salaam Maritime Institute (DMI) and the Zanzibar Maritime Authority (ZMA) might contain. It is offered so that ZMA can see what is proposed and comment on it. **It is not an executed agreement, creates no obligation on either institution, and is not legal advice.** Any agreement would be settled by the two institutions with the advice of the legal officers they nominate [TO BE CONFIRMED: who reviews the agreement on each side].

**Prepared:** 30 December 2026.
**Candidate (the Researcher):** Abdulrahim Muhammad Hassan, MMEM, DMI, DSM/MMEM/25/004815.
**Supervisor:** Dr Michael M. Matonya, DMI.
**Accompanies:** `01_data_request_letter_v1.md` (the request letter) and `02_data_request_schedule_v1.md` (the records schedule).

> **Nothing is asserted here about the law, the institutions' policies or anyone's authority to sign.** Where a point depends on a legal provision, an institutional rule or an officer's decision, the clause is left open and marked `[TO BE CONFIRMED]`. The wording below is an outline for discussion, not binding drafting.

---

## Part A — The agreement in outline

### Recitals (background)

The recitals would record: that the Researcher is a candidate on the Master of Marine Engineering Management programme at DMI; that the study concerns passenger ferries operating from Zanzibar Port and is described in the concept note (version 2) and the request letter; that ZMA is asked to release the records described in Schedule 1; that DMI institutional ethics clearance is to be obtained before any data collection [TO BE CONFIRMED: reference]; and that the Authority is willing to consider releasing records subject to the terms of the agreement [TO BE CONFIRMED: whether the Authority is willing in principle].

### 1. Parties

- **Dar es Salaam Maritime Institute**, [TO BE CONFIRMED: address], represented by [TO BE CONFIRMED: officer and title].
- **Zanzibar Maritime Authority**, [TO BE CONFIRMED: address], represented by [TO BE CONFIRMED: officer and title].
- The **Researcher** is named as the only person authorised to use the records, with the supervisor [TO BE CONFIRMED: whether the supervisor is an authorised person] named for oversight only.

### 2. Definitions

The agreement would define at least: *Data*, *Confidential Data*, *Personal Data*, *Derived Data*, *Results*, *Pseudonymisation*, *Mapping Key*, *Authorised Persons*, *Study*, *Retention Period*, *Destruction*.

### 3. Purpose and purpose limitation

The Data are disclosed for the Study only. They are not to be used for any other research, teaching, commercial or administrative purpose. The Study is defined by reference to the concept note (version 2), which is annexed.

### 4. Data to be disclosed

The Data are the records in **Schedule 1** (the schedule of records requested, `02_data_request_schedule_v1.md`), as agreed item by item between the parties. Any record not listed is not disclosed. Where the Authority keeps a field under a different name, the Authority's name governs.

### 5. Legal basis and authority to disclose

The clause would state the basis on which ZMA may release the records and identify the officer who authorises the release [TO BE CONFIRMED: legal basis; authorising officer]. This draft asserts no legal provision.

### 6. Conditions precedent

No Data are transferred until: (i) DMI institutional ethics clearance is in place [TO BE CONFIRMED: reference]; (ii) this agreement is executed by both institutions; and (iii) the Authorised Persons are listed in Schedule 2. [TO BE CONFIRMED: any further condition the Authority requires.]

### 7. Permitted use

Use of the Data is limited to: the analysis described in the concept note; the production of the Results for the thesis and other outputs listed in clause 15; and the written data-availability assessment and data dictionary. Any other use requires the Authority's written agreement.

### 8. Prohibited uses

The agreement would prohibit, at least:

- any attempt to re-identify a vessel, operator or person, or to link the Data to another dataset without the Authority's written agreement;
- disclosure of the Data, or of any derivative that could identify a vessel or operator, to any third party;
- use of the Data for any commercial purpose;
- **processing the Data on any external artificial-intelligence service, application programming interface, cloud service, online notebook or third-party analysis tool** — all processing to be carried out locally;
- any use of the Data in litigation or for enforcement purposes [TO BE CONFIRMED: whether the Authority wishes this restriction].

### 9. Confidentiality

The Researcher would agree to keep the Data confidential, to use it only as permitted, and to impose the same obligations on anyone given access (clause 11). Confidentiality would survive the end of the agreement for as long as the Data remain in existence.

### 10. Pseudonymisation, the mapping key, and anonymity

- Vessel and operator identifiers are replaced by pseudonyms (`V001`, `OP001`, …) **before any analysis**, with the Authority's own identifier being omitted from all analysis files.
- The **mapping key** is held separately, encrypted, outside any repository [TO BE CONFIRMED: held by whom, and where].
- The parties acknowledge that **pseudonymisation is not anonymity**: a vessel may still be recognisable from its route, age, tonnage, operator or inspection dates, and a small cell count can single a vessel out. The disclosure controls in clause 16 therefore apply regardless of pseudonymisation.
- The mapping key is never sent to any remote service and never placed in any publication, log or repository.

### 11. Access control

- Only the Authorised Persons listed in Schedule 2 may access the Data [TO BE CONFIRMED: the list; whether the supervisor is included; whether any DMI officer is included].
- Access is by the Researcher's individual account only; accounts are not shared.
- Records are held on encrypted, access-controlled storage available only to the Researcher [TO BE CONFIRMED: the storage to be described].
- The Data are not copied to any personal device, removable medium, personal email or messaging account except as the Authority approves [TO BE CONFIRMED].
- A written record of who accessed the Data, and when, is kept [TO BE CONFIRMED: whether the Authority requires an access log to be produced].

### 12. Processing location and tools

- All processing is carried out on a single local machine inside the Researcher's control.
- No Data, extract, sample, screenshot or row is uploaded to, or processed by, any cloud service, external artificial-intelligence service, API, online notebook or third-party plotting or reporting tool.
- Software used is the open-source analysis stack named in the concept note (Python; pandas, scikit-learn, SHAP). No new software is added to the processing chain without [TO BE CONFIRMED: whether the Authority needs to be notified].

### 13. Data retention

- The Data are retained for the period needed to complete the Study and no longer [TO BE CONFIRMED: the length of the retention period, and the date on which it starts and ends].
- Retention beyond that period requires the Authority's written agreement [TO BE CONFIRMED: whether any extension is contemplated].
- Records retained during the period stay under the access controls in clause 11.

### 14. Deletion and destruction

- At the end of the retention period the Data and **all copies** — including working extracts, interim files and backups — are destroyed.
- Destruction is confirmed in writing to the Authority, using the certificate at Schedule 3, within [TO BE CONFIRMED: number of days].
- The mapping key is destroyed at the same time [TO BE CONFIRMED: whether the key is destroyed or retained].
- **Derived Data** — for example a coded analysis dataset — is destroyed at the same time, unless the Authority agrees that a de-identified derivative may be retained for verification [TO BE CONFIRMED].
- The study repository is arranged so that deleting the data directory destroys the Data without affecting code or documents (the `data/` directory is separate and is not version-controlled).

### 15. Ownership

- The source records remain the property of the Authority [TO BE CONFIRMED: whether the Authority wishes to state this expressly].
- Ownership of the Derived Data and of the Results [TO BE CONFIRMED: ownership of derived data; ownership of the thesis; licensing of the thesis and of the accompanying software are separate questions and are not asserted here].
- Nothing in the agreement would transfer ownership of the Authority's records.
- Where ownership of the thesis and its figures lies with the Researcher or the Institute, that does not license publication of anything beyond the disclosure-checked Results (clause 16).

### 16. Publication and dissemination

- Only **aggregated Results that have passed a disclosure-risk assessment** may leave the Researcher's control — in the thesis, in publications, in presentations, in the policy brief, or in any other output.
- The disclosure-risk assessment considers, for each table or figure: cell counts small enough to identify a vessel or operator (with a minimum cell-size rule [TO BE CONFIRMED: the threshold to be agreed]); unique combinations of vessel attributes; free text from source records; and residual re-identifiability. The assessment and its outcome are recorded alongside the result.
- If a residual re-identification risk cannot be removed by aggregation, that result is not released.
- The Authority is to be given the opportunity to review a draft output before submission or publication [TO BE CONFIRMED: whether review is required, the form it takes, and the time allowed for it].
- The Authority is to be acknowledged as the source of the records.
- The thesis is deposited in the Institute's thesis collection [TO BE CONFIRMED: the deposit requirement and whether the Authority's comments are a condition].
- No raw record, extract or screenshot of a record appears in any output.

### 17. Data incidents

- The Researcher notifies the Authority without undue delay of any loss, unauthorised access or other incident affecting the Data, and states the steps taken [TO BE CONFIRMED: the period within which notice must be given, and the officer to whom].
- The parties would agree how the incident is to be recorded and resolved [TO BE CONFIRMED].

### 18. Changes to the study

The Researcher notifies the Authority in writing of any change to the study's scope, variables, outcome definition or retention that affects the Data, and no change is made without the Authority's agreement [TO BE CONFIRMED: whether notice or agreement is required].

### 19. Term, suspension and termination

- The agreement runs from signature until the destruction certificate is issued [TO BE CONFIRMED: term].
- The Authority may suspend or terminate access where the terms are not observed [TO BE CONFIRMED: the procedure and notice period].
- On termination, clauses 9, 14 and 16 continue to apply for as long as the Data exist.

### 20. Points of contact

Each party nominates an officer for notices [TO BE CONFIRMED: names, titles, and addresses — none is supplied in this draft].

### 21. Dispute resolution and governing law

[TO BE CONFIRMED: the governing law and the dispute-resolution procedure are to be settled by the two institutions; this draft asserts no legal provision and offers no consent to any jurisdiction.]

### 22. Variation and counterparts

Variation in writing signed by both institutions [TO BE CONFIRMED: the form]; counterparts and signature by exchange of signed copies [TO BE CONFIRMED].

### Signature page

| For the Dar es Salaam Maritime Institute | For the Zanzibar Maritime Authority |
| --- | --- |
| Name: [TO BE CONFIRMED] | Name: [TO BE CONFIRMED] |
| Title: [TO BE CONFIRMED] | Title: [TO BE CONFIRMED] |
| Signature: | Signature: |
| Date: | Date: |
| Witness name and signature: [TO BE CONFIRMED] | Witness name and signature: [TO BE CONFIRMED] |

---

## Part B — Schedules

### Schedule 1 — Data to be disclosed

The records in `02_data_request_schedule_v1.md` (record families A–D), as agreed item by item. Records not listed are not disclosed.

### Schedule 2 — Authorised persons

| Name | Role | Basis of access |
| --- | --- | --- |
| Abdulrahim Muhammad Hassan (DSM/MMEM/25/004815) | MMEM candidate, DMI | Researcher; sole analyst [TO BE CONFIRMED] |
| Dr Michael M. Matonya | Supervisor, DMI | Oversight only [TO BE CONFIRMED: whether the supervisor requires access to the Data or only to the Results] |
| [TO BE CONFIRMED: any further authorised person] | | |

### Schedule 3 — Destruction certificate (template)

| Item | Entry |
| --- | --- |
| Agreement reference | [TO BE CONFIRMED] |
| Date of destruction | [TO BE CONFIRMED] |
| Records destroyed (which extracts, files and backups) | [TO BE CONFIRMED] |
| Mapping key destroyed (yes/no) | [TO BE CONFIRMED] |
| Method of destruction | [TO BE CONFIRMED] |
| Certificate signed by | [TO BE CONFIRMED] |
| Date signed | [TO BE CONFIRMED] |

---

## Part C — How this outline matches the study's own rules

The clauses are consistent with the study's concept note and with the repository's governance rules. The mapping is given so that the Authority can see where each undertaking comes from.

| Clause | Requirement | Study's source |
| --- | --- | --- |
| 3, 7 | Purpose limitation: the records are used for this study only | Concept note §8.9 |
| 8, 12 | No external artificial-intelligence service, API or cloud notebook processes the records; processing is local | Concept note §8.9 |
| 10 | Pseudonymisation in all outputs; mapping key held outside the repository; pseudonymisation is not anonymity | Concept note §8.9; repository rule on pseudonymisation |
| 11 | Encrypted, access-controlled storage available only to the researcher | Concept note §8.9 |
| 14 | Copies destroyed after the study; data directory separable so deletion is complete | Concept note §8.2, §8.9 |
| 16 | Only aggregated, disclosure-checked results appear in the thesis and any publication | Concept note §8.9 |
| 6 | Ethics clearance precedes any data collection | Concept note §8.2, §8.9 |
| 4 | The request is itemised: record families, expected variables, period, access arrangement | Concept note §8.2, Table 2 |

---

## Part D — Points the two institutions may wish to settle

These are the questions this outline cannot answer on its own. None has been decided here.

1. The lawful basis, if any, on which the Authority would release records, and the officer authorised to release them (clause 5).
2. The disposition of the mapping key and who holds it (clause 10).
3. The retention period and the date on which destruction begins (clauses 13–14).
4. Ownership of derived data, and any licence for the thesis text or its figures (clause 15).
5. Whether the Authority requires prior review of any output, in what form, and within what period (clause 16).
6. The minimum cell-size rule for disclosure control (clause 16).
7. Whether the Authority wishes to restrict use in litigation or enforcement (clause 8).
8. The governing law and dispute-resolution route (clause 21).
9. The authorised persons and their access (Schedule 2).
10. The completion of the record schedule (`02_data_request_schedule_v1.md`), on which the scope of Schedule 1 depends.

---

**This is a discussion draft. It has not been agreed, signed or reviewed by either institution.** No approval, policy, contact, legal provision or commitment by ZMA is stated or implied.

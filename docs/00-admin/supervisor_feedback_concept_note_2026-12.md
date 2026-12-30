# Supervisor feedback on the Research Concept Note and the response made to it

**Record created:** 30 December 2026
**Candidate:** Abdulrahim Muhammad Hassan (DSM/MMEM/25/004815)
**Supervisor:** Dr. Michael M. Matonya
**Document under review:** Research Concept Note, version 1 (`docs/01-proposal/Concept_Note_MMEM_Matonya.docx`, 18 December 2026)
**Response document:** `docs/01-proposal/Concept_Note_MMEM_Matonya_v2.docx` (version 2, 30 December 2026)

## 1. Feedback as received

The feedback was received by the candidate as an email message and transcribed here in full. The text below is the supervisor's text, not the candidate's.

> Dear Abdulrahim,
>
> I have reviewed your Research Concept Note on developing an interpretable machine-learning framework for passenger ferry risk assessment in Tanzania.
>
> Your proposed research demonstrates a promising engineering and problem-solving direction. Unlike studies that primarily identify factors affecting performance, your concept proposes the development and evaluation of a practical analytical solution.
>
> However, the proposed methodology is technically demanding, and its successful implementation depends on the availability, quality and quantity of relevant data.
>
> Before proceeding, I expect you to strengthen the following aspects:
>
> 1. Diagnose: Clearly establish the specific operational risk-management problem and demonstrate the limitations of existing inspection and risk-prioritisation practices. What measurable baseline will you use?
> 2. Develop: Clearly define the proposed model or decision-support framework, its inputs, expected outputs and intended practical application.
> 3. Validate: Confirm the availability of sufficient and appropriate inspection records. Explain how the model will be trained, tested and validated while avoiding data leakage, overfitting and unreliable predictions.
> 4. Evaluate: Explain how model performance will be compared against existing practices, simpler statistical approaches or an appropriate benchmark.
>
> Scope and Data Feasibility: Please establish whether the Zanzibar Maritime Authority can provide the required historical inspection and operational records. Specify the expected number of variables, data period and access arrangements.
>
> You must also distinguish clearly between predicting inspection deficiencies and predicting actual ferry accident probabilities.
>
> If sufficient data cannot be obtained, what alternative technical approach will allow you to deliver a credible and validated research outcome?
>
> Please ensure that the proposed work is achievable within the MSc research period. I would prefer a properly developed and validated practical model over an unnecessarily complex methodology that cannot be implemented.
>
> Your research direction is promising, but approval will depend on demonstrating that the proposed solution is technically feasible, measurable and capable of meaningful validation.

## 2. Response matrix

Each numbered item is the supervisor's requirement; the entry states what version 2 of the concept note now contains and where.

| # | Supervisor's requirement | Response in Concept Note v2 | Location in v2 |
| --- | --- | --- | --- |
| 1 | **Diagnose** - establish the operational risk-management problem, show the limitations of existing inspection and risk-prioritisation practice, and state a measurable baseline | Section 2 is rewritten around the operational decision (allocating finite surveyor effort across the fleet). It sets out what existing practice does - statutory/periodic survey scheduling plus surveyor judgement, with no documented quantitative prioritisation rule - and fixes the measurable baseline as the prevalence of the recorded outcome under the current scheduling rule, with three candidate comparator rules and the metric reported against each | Sections 2.1-2.3, 8.6 |
| 2 | **Develop** - define the model or decision-support framework, its inputs, expected outputs and intended practical application | Section 8.4 defines the framework as a pipeline: inspection-time predictors only; outputs are a predicted probability of the recorded inspection outcome and a priority rank per vessel; the decision rule (rank vessels, inspect top-k given surveyor capacity) and its users (ZMA, TASAC, operators) are stated | Section 8.4 |
| 3 | **Validate** - confirm availability of inspection records; explain training, testing and validation and how leakage, overfitting and unreliable predictions are avoided | Section 8.2 states the records sought, the expected variable count and the data period, and flags that availability is not yet confirmed. Section 8.5 specifies the protocol: preprocessing inside a scikit-learn Pipeline so it refits in every fold; grouped cross-validation by vessel; nested cross-validation for any headline score; events-per-variable check (at least 10) and VIF screen before modelling; calibration curve and Brier score alongside discrimination metrics; bootstrap confidence intervals; temporal hold-out where records permit | Sections 8.2-8.5 |
| 4 | **Evaluate** - explain comparison against existing practice, simpler statistical approaches or an appropriate benchmark | Section 8.6 names the four comparators used in the literature: uniform selection; a count-based rule; a logistic regression on vessel attributes; and a rule-based risk profile of the Paris MoU type. It also states how the Said et al. (2026) expert-Bayesian benchmark will be compared - on interpretation, not as a metric column, because it estimates a different quantity | Section 8.6 |
| 5 | **Scope and data feasibility** - whether ZMA can provide the records; expected number of variables, data period, access arrangements | Section 8.2 gives the data request in tabular form: record families, expected variables (range, to be confirmed in the inventory), data period, format of release, and the access arrangement (formal letter, data-sharing agreement, supervised extraction on site, pseudonymisation before any record leaves the authority, mapping key held outside the repository) | Section 8.2 |
| 6 | **Distinguish** predicting inspection deficiencies from predicting ferry accident probability | Section 5 states the distinction explicitly and it is repeated in Sections 2 and 9: the label is a recorded inspection outcome; the study does not estimate accident probability; the external evidence linking the two (Heij & Knapp, 2018; Prieto et al., 2025; Eliopoulou et al., 2023) is cited as association for a different fleet under a different inspection regime | Sections 2.4, 5, 9 |
| 7 | **Fallback** - what technical approach delivers a credible validated outcome if sufficient data cannot be obtained | Section 8.7 sets out a three-tier fallback, each tier still validated: (a) parsimonious specification on the strongest taxonomy variables if the sample fails the EPV check; (b) a documented data-availability and feasibility study reporting what the authority holds, with the taxonomy as its output; (c) an expert-elicited Bayesian network validated against the small number of cases available (as in Said et al., 2026 and Vojković et al., 2021) | Section 8.7 |
| 8 | **Achievable within the MSc period** - prefer a properly developed and validated practical model over unnecessary complexity | Section 10 restates the seven-month plan with two explicit gates (M2 data feasibility; M4 modelling scope freeze). Deep learning is excluded in Section 5 with the reason stated; the model ladder is defined so complexity increases only if the data can support it | Sections 5, 8.8, 10 |

## 3. What was deliberately not changed

- **Research objectives (Section 3) and research questions (Section 4) are unchanged from version 1.** The instruction for the present assignment is that objectives follow the research-gap and engineering-problem framing, so the objectives already in the concept note were left intact rather than rewritten, and the gap analysis was done first (`docs/04-thesis/02_literature_synthesis_v1.md`, Section 5).
- **Scope boundaries** (not an accident investigation, not a stability study, not a real-time prediction system, not an evaluation of individual blame) are unchanged.

## 4. Documents produced in response

| Document | Purpose |
| --- | --- |
| `docs/01-proposal/Concept_Note_MMEM_Matonya_v2.docx` | Corrected concept note (version 2) |
| `docs/04-thesis/01_literature_matrix_v1.csv` / `.docx` | 30-paper literature matrix (metadata, DOI, full-text link, problem, aim, method, findings, limitations, unresolved issues, relevance, critical appraisal) |
| `docs/04-thesis/02_literature_synthesis_v1.md` / `.docx` | Critical comparison, methodological appraisal and the ten evidence-backed gaps on which the v2 problem statement rests |
| `references/library.bib` | 27 new citations added (42 entries in total) |

## 5. Status note

The Zanzibar Maritime Authority data have **not** been received. Nothing in version 2 assumes that they will be. Milestone M2 of the work plan is the gate at which availability, completeness and the feasible modelling scope are settled in writing.

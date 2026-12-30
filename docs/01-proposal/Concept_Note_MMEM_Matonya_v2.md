# RESEARCH CONCEPT NOTE (VERSION 2 - REVISED)

**Dar es Salaam Maritime Institute**

**Master of Marine Engineering Management (MMEM)**

| | |
| --- | --- |
| Candidate | Abdulrahim Muhammad Hassan |
| Registration No. | DSM/MMEM/25/004815 |
| Institution | Dar es Salaam Maritime Institute (DMI), Tanzania |
| Research supervisor | Dr. Michael M. Matonya |
| Title | Data-Constrained Risk Assessment for Passenger Ferry Operations in Tanzania: An Interpretable Machine-Learning Framework and a Zanzibar Case Study |
| Version 1 submitted | 18 December 2026 |
| Version 2 (revised) | 30 December 2026 |

## Revision note

This is version 2 of the concept note. It responds point by point to the supervisor's feedback received in December 2026. The eight changes are:

1. the statement of the problem is rebuilt around the operational risk-management decision, states what existing inspection and prioritisation practice does and does not do, and fixes a measurable baseline (Section 2);
2. the framework is defined in terms of inputs, expected outputs, decision rule and intended users (Section 8.4);
3. data scope is set out: record families, expected number of variables, data period and access arrangements, with availability explicitly unconfirmed (Section 8.2);
4. the validation protocol is specified, including the leakage, overfitting and reliability controls (Section 8.5);
5. the evaluation and benchmarking strategy is stated with named comparators (Section 8.6);
6. the distinction between predicting a recorded inspection outcome and predicting accident probability is made explicit (Section 5);
7. a three-tier fallback is defined for the case in which sufficient data cannot be obtained (Section 8.7);
8. the seven-month plan is restated with two hard gates and a complexity ladder (Sections 8.8 and 10).

The research objectives (Section 3) and research questions (Section 4) are **unchanged** from version 1, as instructed: objectives follow the research-gap and engineering-problem framing, and the gap analysis is now documented separately in `docs/04-thesis/02_literature_synthesis_v1.md` on the evidence of the 30-paper literature matrix.

## 1. Introduction and background

Domestic passenger ferries are essential infrastructure in Tanzania. The Zanzibar archipelago (Unguja and Pemba) depends on sea crossings for residents, students, workers and tourists, and the busiest passenger corridor is the Dar es Salaam (Kivukoni) - Unguja (Malindi/Mtoni) route, alongside the Unguja - Pemba routes. A disruption or accident on these routes has immediate economic and social consequences.

The safety record of the sector is poor. Three of the deadliest ferry disasters of the last two decades occurred in Tanzania: MV Spice Islander I (Unguja - Pemba, 10 September 2011), MV Skagit (Dar es Salaam - Unguja, 18 July 2012) and MV Nyerere (Lake Victoria, 20 September 2018). Across these events the repeatedly reported causal pathway is loading and stability: overloading, free-surface effects from cargo and passengers, and loss of stability. The published record confirms the pattern beyond Tanzania - overloading featured in 22 per cent of 232 major ferry accidents worldwide (Golden & Weisbrod, 2016), and instability, cargo shift and capsizing dominate the sinking and capsizing casualties of passenger ships and ro-ro ferries in Indonesia (Sunardi et al., 2026). An expert-elicited Bayesian model built specifically for Tanzanian domestic operations puts the largest single risk reduction on the removal of improper loading and places the stability/capsize pathway at the centre of the network (Said et al., 2026).

The institutional framework is split. The Zanzibar Maritime Authority (ZMA) administers maritime safety and transport in the Isles; the Tanzania Shipping Agencies Corporation (TASAC) regulates maritime transport for the Union, including accident reporting and investigation. Internationally, the IMO Formal Safety Assessment (FSA) provides the standard logic of hazard identification, risk analysis and risk control options, and the SOLAS and IMO model regulations provide the standards against which domestic vessels are surveyed.

The sector is not short of identified hazards - it is short of an evidence base that links what is recorded at inspection to the condition of the fleet. Recent comprehensive reviews of the domestic ferry sector identify a systematic disparity between the challenges documented and the availability of viable, evaluated solutions (Baig et al., 2024a; Baig et al., 2025). Similar reviews for developing-country ferry systems reach the same conclusion (Sajib, 2025). Tanzania is one of seven countries identified as high-risk for domestic ferry safety in a World Maritime University scoping study (Hebbar et al., 2022), and Tanzanian studies of human factors and maritime accidents point to the same gaps (Kikuruzo & Meli, 2024).

Machine learning is now applied widely to maritime risk internationally, and the reviews of that literature are consistent about both the promise and the constraint: prediction of accident occurrence, severity, ship detention and collision risk is feasible (Rawson & Brito, 2023; Lin et al., 2025), but the binding constraint in a developing-country ferry system is not the algorithm, it is the data (Baig et al., 2024a; Said et al., 2026). Where inspection records exist, they carry real information: Heij and Knapp (2018) estimate, on 376,508 vessel-year observations, that accident risk rises with an inspection deficiency index by a factor of about 6 for total loss and about 1.3 for less-serious accidents; Prieto et al. (2025) conclude that the association between port-state control deficiencies and ship risk is robust and consistent. That evidence, however, comes from port-state control of the global commercial fleet. No comparable evidence exists for a national administration inspecting its own domestic passenger fleet, and none exists for Tanzania.

This study is a quantitative, single-embedded-case study of passenger ferries operating from Zanzibar Port. It follows the IMO FSA sequence in four phases (factor identification; ZMA data request, audit and extraction; model development, validation and benchmarking; sensitivity analysis, interpretation and risk-control recommendations) and it is deliberately designed to remain useful if the data turn out to be thinner than hoped - which is why the feasibility gate and the fallback plan in Sections 8.3 and 8.7 are part of the design and not an afterthought.

## 2. Statement of the problem

### 2.1 The operational risk-management problem

A maritime administration has a fleet to cover and a fixed number of surveyors. In any planning period it must decide which vessels to inspect, in what order, and how to defend that allocation. In Tanzania the routine evidence about the condition of a domestic passenger vessel is what the surveyor records at inspection: deficiencies found, non-conformities raised, the condition rating given, and the statutory status of certificates. Those records are the only systematic, recurring source of condition information the administration holds.

The problem this study addresses is therefore **an allocation problem under uncertainty**: how to order a fleet by expected inspection outcome using only what the administration records at inspection time, so that surveyor effort is directed where the expected condition is worst. The problem is operational, not academic; the decision it informs is the scheduling of inspections.

The practical consequence of having no defensible ordering is threefold. First, vessels are treated as equivalent until a surveyor opens a file, so a deteriorating vessel is not seen until its next scheduled inspection. Second, the administration cannot demonstrate that its inspection effort is allocated to risk - either to its own board or to an international assessment. Third, a change in condition over time cannot be detected because there is no quantitative expectation against which to compare it.

### 2.2 What existing inspection and risk-prioritisation practice does and does not do

Existing practice records a great deal and prioritises very little. The working statement of version 1 - that survey scheduling follows the statutory interval and surveyor judgement, so prioritisation is qualitative, implicit and undocumented - is made explicit here. **This is treated as an assumption to be verified, not a finding**: documenting what ZMA actually holds and what rule it actually applies is task 1 of the data inventory in Section 8.3.

Outside Tanzania, comparable regimes do prioritise, quantitatively but coarsely. The Paris MoU Ship Risk Profile and the Tokyo MoU regimes assign vessels to risk categories using ship type, age, flag performance, company performance and previous detentions. Shen et al. (2021) take as their explicit premise that the standard-risk category is too broad to catch ships that in fact carry many deficiencies, and report a multi-criteria screen that identifies 83.3 per cent of such hidden-risk ships at the next inspection. Prieto et al. (2025) review the field and record a progression from descriptive statistics and regression to Bayesian networks and machine learning, driven by the search for finer discrimination. Several studies show that a data-driven alternative can improve targeting: Yang et al. (2018) construct a data-driven Bayesian network on Paris MoU data; He et al. (2021) report a SMOTE-XGBoost model that outperforms random forest, support vector machine and logistic regression for flag-state detention; Tsou (2025) reports a random forest model with 81.75 per cent accuracy on 10,736 port-state control records from the Port of Singapore; Tian and Wang (2022) address the same task with a cost-sensitive semi-supervised logistic regression.

What the international literature does **not** do defines the limitations of existing practice:

- it does not address a national administration inspecting its own domestic passenger fleet - every inspection-record study in the reviewed corpus uses port-state or flag-state control data from Asia or Europe;
- it does not report calibration, so the probabilities produced cannot be read as probabilities;
- it does not control for the same vessel appearing in several inspection events, so reported performance is likely to be optimistic;
- it does not quantify what record quality does to performance, although the record-quality problem is documented: 47.9 per cent of 265 Indonesian passenger-ship sinking and capsizing records lacked enough narrative to assign an initiating trigger (Sunardi et al., 2026), and less-serious accidents are systematically under-reported (Hassel et al., 2011; Heij & Knapp, 2018).

These four points are evidenced in `docs/04-thesis/02_literature_synthesis_v1.md`, Section 4.

### 2.3 The measurable baseline

A baseline has to be something that can be computed from the records and reported as a number. Because no documented quantitative prioritisation rule is known to exist in ZMA at the time of writing, the baseline is defined as follows.

**Primary baseline.** The prevalence of the recorded outcome among all inspected vessels in the analysis window - that is, what a rule that inspects vessels without discrimination would achieve (the no-information rate). It is computable from any inspection dataset, requires no assumption about current practice, and fixes the floor against which any model must be judged.

**Candidate comparators**, whichever the records support, to be fixed at milestone M2:

| Comparator | Definition | Why it is the right kind of comparator |
| --- | --- | --- |
| C1 - uniform selection | Inspect vessels at random (equivalently, in statutory order) | Represents current practice if no risk rule exists |
| C2 - count rule | Rank by total deficiencies recorded at the previous inspection | The strongest single variable in the deficiency index of Heij and Knapp (2018) |
| C3 - simple statistical model | Logistic regression on attributes recorded before the inspection (age, gross tonnage, vessel type, route) | The "simpler statistical approach" the feedback asks for; the standard benchmark in He et al. (2021), Zhang et al. (2022) and Tian and Wang (2022) |
| C4 - existing risk rule | The rule ZMA actually applies, if the inventory finds one | The true incumbent practice |

**Metric reported against each comparator.** Not accuracy. The recorded outcome is imbalanced - detention prevalence is 3.3 per cent in Tian and Wang (2022), 13.3 per cent in Boko et al. (2025b), and 2.3 per cent in the Asia-Pacific port-state control statistics quoted by Tian and Wang (2022) - so accuracy is dominated by the majority class. The headline quantity is **precision-recall AUC reported against the prevalence baseline**, together with sensitivity and specificity at a fixed alarm rate, balanced accuracy, F1, the Brier score and a calibration curve. Where the records permit a ranked use, the decision-relevant quantity is **lift at a fixed inspection budget**: how much better the top-k vessels ranked by the model are than k vessels chosen at random.

### 2.4 What the problem is not

The problem is not the prediction of accident probability. The outcome the administration records per inspection event is an inspection outcome, and a model trained on those records estimates a recorded condition. The link between recorded deficiencies and later accident risk is real but is evidenced externally, on a different fleet and a different inspection regime (Heij & Knapp, 2018; Prieto et al., 2025), and is discussed in Section 5. Confusing the two is the error the supervisor's feedback warns against, and Section 5 states the boundary explicitly.

## 3. Objectives

### 3.1 General objective

To develop and evaluate a data-constrained, interpretable machine-learning framework for assessing the operational risk of passenger ferries operating from Zanzibar Port, and to derive risk-control priorities for ZMA, TASAC and operators.

### 3.2 Specific objectives

1. To identify and structure the operational, human, vessel and environmental risk factors associated with serious passenger ferry accidents in Tanzania, consistent with IMO FSA.
2. To determine the availability, completeness, quality and accessibility of relevant ZMA data (accident and incident records, survey and inspection records, registration and licensing records) and establish what can legitimately be modelled from them.
3. To develop and evaluate an interpretable machine-learning model that estimates operational risk using ZMA's recorded inspection outcomes as the label, and to benchmark its performance against alternative models, including the expert-Bayesian model of Said et al. (2026).
4. To test the robustness of the model's outputs under alternative specifications and translate its results into prioritised risk-control and data-governance recommendations mapped to IMO FSA risk-control options.

*These objectives are unchanged from version 1.*

## 4. Research questions

- **RQ1.** Which operational, human, vessel and environmental factors are associated with serious passenger ferry accidents and incidents in Tanzania?
- **RQ2.** What relevant data exist for passenger ferries operating from Zanzibar Port, how complete and representative are they, and what can legitimately be modelled from them?
- **RQ3.** What analytical model best estimates operational risk under this data constraint, how well does it perform and calibrate, and how does it compare with the expert-Bayesian benchmark of Said et al. (2026) and with simpler alternatives?
- **RQ4.** What risk-control and data-governance actions follow for ZMA, TASAC and operators, and how robust are the resulting priorities under alternative specifications?

Table 1. Alignment of research questions, objectives, methods and outputs

| RQ | Objective | Method | Output |
| --- | --- | --- | --- |
| RQ1 | SO1 | Structured literature review of the 2016-2026 literature; accident-investigation documents; FSA-based taxonomy | FSA-consistent factor taxonomy |
| RQ2 | SO2 | Data request to ZMA; written inventory and quality audit; feasibility check (at least 10 events per variable) | Data-availability assessment and data dictionary |
| RQ3 | SO3 | Interpretable ML (logistic baseline to regularised and ensemble models; SHAP; calibration; nested, vessel-grouped CV), benchmarked against Said et al. (2026) and simpler comparators | Validated model, performance table, driver explanations |
| RQ4 | SO4 | Sensitivity and robustness (leave-one-vessel-out, alternative specifications); mapping to FSA risk-control options | Prioritised recommendations, scoring instrument, sensitivity report |

## 5. Scope and delimitation

**Geographic scope.** Passenger ferries operating from Zanzibar Port (Malindi/Mtoni), principally the Dar es Salaam (Kivukoni) - Unguja corridor and the Unguja - Pemba routes. Findings will be discussed for their relevance to the wider Tanzanian domestic fleet.

**Unit of analysis and outcome.** The unit of analysis is a vessel-inspection event drawn from ZMA's survey and inspection records. The outcome (label) is the recorded inspection outcome - deficiency count, non-conformity class or condition rating - of that event; the exact operational definition is frozen at milestone M4 once the inventory shows what is recorded consistently. Where the same vessel appears in several inspection events, records are grouped by vessel in validation (Section 8.5).

**The distinction between the two predictions.** This study predicts a recorded inspection outcome. It does **not** predict the probability that a ferry will have an accident. Three points define the boundary:

1. the label is what a surveyor recorded at an inspection, not an accident event;
2. the quantities are related but different - Heij and Knapp (2018) show a prospective association between a deficiency index and later accident risk for the global commercial fleet (risk multipliers of about 6, 2, 1.5 and 1.3 by accident severity), and Prieto et al. (2025) conclude the association is consistent across studies, but neither estimates accident probability for a domestic passenger fleet under national survey;
3. results will therefore be reported as risk propensity and relative priority, never as accident probability. Said et al. (2026) adopt the same convention in the Tanzanian context, describing their 72.40 per cent as an expert-informed measure of risk propensity rather than an observed voyage-level frequency.

**Thematic scope.** Risk factors in five FSA-consistent families: vessel condition and maintenance; loading, stability and manning; human factors and crew competence; safety equipment and procedures; weather and sea state.

**Temporal scope.** Accident and incident evidence from 2011 to 2026; survey, inspection and registration records for the most recent period released by ZMA under the data-sharing agreement (expected to be five to ten years; to be confirmed in the inventory).

**Delimitation.** The study is **not** an accident investigation, **not** a naval-architecture stability study, **not** a real-time prediction system, **not** an evaluation of individual blame, and **not** a voyage-level accident-frequency model. Deep learning is excluded deliberately: with the expected sample size it would be unidentifiable and uninterpretable, and the supervisor's instruction is to prefer a properly validated practical model over unnecessary complexity.

## 6. Literature review (summary)

The review is documented in full in `docs/04-thesis/01_literature_matrix_v1` (30 papers, 2016-2026, all read in full text) and synthesised in `docs/04-thesis/02_literature_synthesis_v1`. Three groups of work are relevant.

### 6.1 Domestic ferry and passenger-vessel safety

Domestic ferry safety has a distinct risk profile: short voyages, high passenger loads, mixed cargo, low-cost operators and weak enforcement (Baig et al., 2024a; Baig et al., 2024b). Reviews identify a wide gap between the challenges documented and the solutions actually evaluated (Baig et al., 2024a; Baig et al., 2025). Empirical studies converge on the same causal families: weather (Golden & Weisbrod, 2016; Uğurlu et al., 2018), loading and stability (Sunardi et al., 2026; Said et al., 2026), human and organisational factors (Uğurlu et al., 2018), and compliance and condition (Eliopoulou et al., 2023). FSA-based studies show that the FSA chain can be applied at operator level, including cost-benefit assessment of risk control options (Wang et al., 2020; Ahmad Rafii et al., 2026), but they depend on expert HAZID and on accident frequencies borrowed from wider passenger-ship populations. Where the data are truly scarce the literature falls back on expert elicitation: fuzzy AHP and continuous risk matrices for ferry navigation safety (Hsu et al., 2022), fuzzy Best-Worst Method risk matrices (Pham & Hoang, 2024), governance indicators (Baig et al., 2025), a fault-tree/fuzzy-Bayesian network for Tanzania (Said et al., 2026), and monitoring concepts (Nurwahyudy et al., 2024). None of these uses the inspection records of the fleet it describes.

### 6.2 Inspection, deficiency and detention modelling

Inspection records are an information source with demonstrated predictive value. Prieto et al. (2025) review the association between port-state control deficiencies and ship risk and find it robust and consistent, with ISM, fire safety, navigation safety and life-saving appliances recurring as critical categories. Heij and Knapp (2018) quantify the association on a global vessel-year panel. The methods have progressed from association mining (Fu et al., 2020) and statistical process control (Yuan et al., 2020) to probabilistic networks (Yang et al., 2018; Wang et al., 2021) and supervised learning (He et al., 2021; Tsou, 2025; Boko et al., 2025b), with explicit treatment of rare events and unlabelled ships (Tian & Wang, 2022) and unsupervised alternatives (Hou et al., 2022). The characteristic pathologies are low prevalence of the positive class, small samples, single-port or single-country scope, no calibration, and no control for repeat inspections of the same vessel. Two review papers state that no comparative assessment of these models has been performed (Boko et al., 2025a; Prieto et al., 2025).

### 6.3 Interpretable machine learning for maritime risk

Interpretability is now expected rather than optional in this literature: SHAP for accident prediction (Zhang et al., 2022), global and local explanation with data balancing (Cao et al., 2026), interpretable prediction systems with user evaluation (Kim & Lim, 2022), variable-importance analysis on deliberately reduced variable sets (Maceiras Tajes et al., 2024), and Bayesian networks with an explicit validation measure for data-poor settings (Vojković et al., 2021). The general reviews place risk assessment within this wider movement (Paltrinieri et al., 2019; Rawson & Brito, 2023; Lin et al., 2025; Li et al., 2023), and operational applications include leading-indicator models (Kretschmann, 2020) and weather-integrated and severity models (Brandt et al., 2024; Feng et al., 2024). Two features are consistent: explanation is post hoc, and calibration is almost never reported.

### 6.4 Preliminary research gap

On the evidence of the 30-paper matrix (gaps G1-G10 in the synthesis), five statements can be made.

1. **No interpretable predictive model has been built on domestic passenger-ferry inspection records.** The inspection-record literature and the ferry-safety literature do not intersect; the only Tanzania-specific model is expert-elicited (Said et al., 2026).
2. **The deficiency-to-accident link is established for the global commercial fleet under port-state control, not for a domestic passenger fleet under national survey** (Heij & Knapp, 2018; Prieto et al., 2025; Eliopoulou et al., 2023).
3. **Evaluation practice is the weakest link.** No study in the corpus uses vessel-grouped validation, nested validation or reports calibration, although the panel structure of inspection data - repeated events per vessel - makes grouped validation necessary (Heij & Knapp, 2018 report a vessel-year panel).
4. **Record quality is documented but its effect on model performance is never quantified** (Sunardi et al., 2026; Hassel et al., 2011; Yuan et al., 2020).
5. **No benchmark against incumbent practice is reported**, and the incumbent rules are known to be coarse (Shen et al., 2021; Prieto et al., 2025; Hou et al., 2022).

## 7. Significance

**Academic.** The study would provide the first documented, data-constrained, interpretable risk model for a domestic passenger ferry fleet under national survey, and the first in Tanzania. It also contributes a validation protocol that answers the weaknesses identified in the reviewed literature: grouped and nested validation, calibration, bootstrap uncertainty and record-quality sensitivity.

**Policy and practice.** A vessel-level priority ordering that ZMA and TASAC surveyors can compute from records they already hold, with the drivers of that ordering made explicit, gives the administration a defensible basis for inspection allocation and a way to monitor change over time.

**Methodological transfer.** A documented framework for producing a validated outcome when the data are thin is transferable to other data-poor domestic ferry systems in the region.

## 8. Methodology

### 8.1 Research design

A quantitative study with a single embedded case (passenger ferries operating from Zanzibar Port). The design mirrors the IMO FSA sequence and consists of four phases: (1) factor identification; (2) ZMA data request, audit and extraction; (3) model development, validation and benchmarking; (4) sensitivity analysis, interpretation and recommendations. Analysis software: Python (pandas, scikit-learn, SHAP). All scripts and dataset versions are versioned.

### 8.2 Data source, scope, feasibility and access

ZMA is the sole primary data source. **Availability is not assumed**: the written data inventory produced under the data-sharing agreement is milestone M2 and is the gate for the modelling phase. The request covers the record families in Table 2.

Table 2. Records requested from ZMA and the expected analytical variables

| Record family | Expected variables | Variables (n) | Period requested |
| --- | --- | --- | --- |
| Survey and inspection records | inspection date; vessel identifier (pseudonymised); inspection type; deficiencies recorded by category and severity; non-conformities; detention or condition rating; outcome code | 15-25 | 5-10 most recent years |
| Vessel register and certificates | vessel type; year of build or age; gross tonnage; length; passenger capacity; engine power; hull material; class society; route or area of operation | 10-15 | current register |
| Registration and licensing | operator identifier (pseudonymised); licence status; certificate expiry dates; manning or crew-related fields as aggregated by the authority | 5-10 | 5-10 most recent years |
| Accident and incident records (ZMA, and TASAC where accessible) | date; vessel; accident type; severity; fatalities; reported causal factors | 8-12 | 2011-2026 |

**Expected total: approximately 25-40 candidate variables** before screening, of which 8-15 are expected to survive the events-per-variable and collinearity screens (Section 8.5). The range is deliberately stated rather than a single number because the inventory has not yet been carried out; the figure will be replaced by the counted value at M2.

**Access arrangements.** (i) a formal request letter from DMI to ZMA stating purpose, scope and data-protection terms; (ii) a data-sharing agreement specifying the records to be released, the lawful basis, purpose limitation and the destruction of copies after the study; (iii) extraction carried out on site or under supervision, with no raw record leaving the authority's premises; (iv) pseudonymisation before any record is used in analysis, with the mapping key held outside this repository; (v) no personal data (no names of crew, passengers or individual operators); (vi) institutional ethics clearance before any data collection.

**If the request is only partly met**, the inventory records what was refused or is missing, and the study proceeds on the tier of the fallback in Section 8.7 that the available evidence supports. A shortfall is itself a finding for RQ2.

### 8.3 Data audit and the feasibility gate

The audit proceeds in five steps, each producing a written record: (1) inventory of every field held, with its definition, type, permitted range, missingness and provenance; (2) documentation of the existing inspection and prioritisation rule, if any; (3) counting of vessel-inspection events and of vessels, and of repeated events per vessel; (4) counting of the usable outcome and its prevalence; (5) the feasibility check - **events per variable of at least 10** for the pre-specified specification, and a variance inflation factor screen for collinearity. The outcome of step 5 fixes the modelling scope and is the M2 gate. If it fails, the study descends the ladder in Section 8.7 rather than enlarging the model.

### 8.4 The framework: inputs, outputs and intended application

**Inputs.** Predictors restricted to what was recorded **at or before** the inspection: vessel attributes (type, age, gross tonnage, length, passenger capacity, engine power, class society), route or area of operation, operator-level aggregates where lawful, inspection type and interval, and the deficiency history of the vessel at *previous* inspections. Any field recorded after or during the outcome - the outcome itself, its category, the surveyor's free-text conclusion, any field populated only once the inspection is closed - is excluded as a leak.

**Outputs.** For each vessel-inspection event: (i) a predicted probability of the recorded outcome (primary label, frozen at M4); (ii) a priority rank derived from that probability; (iii) the drivers of the prediction expressed as SHAP values and as odds ratios for the logistic baseline.

**Decision rule.** Given a surveyor capacity of k inspections per period, inspect the top-k ranked vessels. The rule is stated so that the output is an ordering, not a verdict; it does not replace the surveyor, it orders the queue.

**Intended users.** ZMA (survey and inspection planning), TASAC (coordination and oversight), and operators (their own vessels' relative position, on a need-to-know basis).

**What the framework is not.** It is not a real-time prediction system, not a detention decision, and not an estimate of accident probability (Section 5).

### 8.5 Model development, validation and the control of leakage, overfitting and unreliable predictions

**Model ladder.** (M0) prevalence baseline; (M1) one-variable rule on previous deficiencies; (M2) logistic regression on a pre-specified limited variable set; (M3) regularised logistic regression (elastic net); (M4) tree ensemble (random forest or gradient boosting). Complexity is increased only if the next level improves out-of-sample performance beyond its own uncertainty, and only if the EPV check allows it. Deep learning is excluded.

**Leakage controls.** (i) predictors restricted to inspection-time information (Section 8.4); (ii) all preprocessing - imputation, encoding, scaling - inside a scikit-learn Pipeline so that it refits inside every fold; (iii) **grouped cross-validation by vessel** wherever a vessel contributes more than one inspection event, so no vessel appears on both sides of a split; (iv) any resampling for class imbalance applied inside the training fold only, never before the split; (v) outcome definitions frozen and versioned at M4; (vi) the audit trail of the variable exclusion list recorded in the data dictionary.

**Overfitting controls.** (i) **nested cross-validation** - inner loop for hyper-parameter tuning, outer loop for performance estimation, because a single flat CV score is not an acceptable headline result; (ii) the events-per-variable check of at least 10 for the pre-specified specification; (iii) a collinearity screen (VIF) and a parsimonious specification as the documented fallback if either check fails; (iv) bootstrap confidence intervals on every headline metric.

**Unreliable-prediction controls.** (i) **calibration is part of the result, not an afterthought** - calibration curve and Brier score reported alongside AUC-ROC, PR-AUC, sensitivity, specificity, balanced accuracy and F1; (ii) class imbalance handled by a documented strategy (for example class weights) and reported, never by silently oversampling before the split; (iii) an explicit reliability check on the predicted probabilities at the prevalence observed in the data; (iv) where the record period permits, a temporal hold-out - train on earlier years, test on later years - because deficiency behaviour has been shown to be time-dependent (Yuan et al., 2020); (v) leave-one-vessel-out sensitivity to show whether the ranking of drivers depends on one vessel.

**Reporting.** Every figure and table will regenerate from a committed script and a documented dataset version; seeds and library versions are pinned.

### 8.6 Evaluation and benchmarking

Every model on the ladder is evaluated against the comparators of Section 2.3 on the same folds and the same metric set. Three comparisons are reported separately, because they answer different questions.

**Against existing practice.** C1 (uniform selection) and C4 (the incumbent rule, if one exists) answer "would this change the allocation?" The metric is lift at a fixed inspection budget: how much more often the recorded outcome occurs among the top-k vessels than among k vessels chosen at random, reported with bootstrap confidence intervals.

**Against simpler statistical approaches.** C2 (previous deficiency count) and C3 (logistic regression on vessel attributes) answer "does complexity earn its place?" A more complex model is reported as an improvement only if it beats C3 on the same folds with non-overlapping confidence intervals.

**Against the published benchmark.** Said et al. (2026) is the only published Tanzania-specific risk model, and it is compared **on interpretation, not on identical metrics**, because it estimates a different quantity: an expert-elicited probability of a serious accident (72.40 per cent baseline; 54.83 per cent with all five root risks removed; sensitivity dominated by the stability/capsize pathway). The comparison asks whether the factors that a data-driven model of inspection outcomes identifies are the same factors, and in the same order, as the expert model's dominant pathway. Agreement, disagreement and the possible reasons are reported.

**Additional reporting.** Performance is reported overall and by class; calibration is reported for the chosen model; and the confusion matrix at the operating threshold implied by the surveyor's capacity is reported so that the trade-off is visible.

### 8.7 Fallback if sufficient data cannot be obtained

If the M2 gate shows that the records cannot support the full model, the study descends the following ladder. Every tier still produces a validated, documented outcome; none is a null result.

**Tier A - parsimonious specification.** If the event count supports only a few predictors, the specification is reduced to the strongest three to five taxonomy variables (for example vessel age, gross tonnage, vessel type, deficiencies at the previous inspection) and estimated with a regularised logistic regression, vessel-grouped validation and calibration. The claim is correspondingly narrow, and is stated as such.

**Tier B - data-availability and feasibility study.** If the records cannot carry a model at all, the study delivers the written inventory, the data dictionary, the quality audit and the quantified record-quality profile (missingness by field, coverage by year, outcome definition stability) as its main output. RQ2 is answered in full; the claim that the modelling phase is data-blocked is evidenced rather than asserted.

**Tier C - expert-elicited model validated on the available cases.** If a small number of cases exists but too few for statistical learning, the design falls back to an expert-elicited Bayesian network following Said et al. (2026), with validation against the cases that are available in the manner of Vojković et al. (2021). The FSA-consistent taxonomy and the risk-control recommendation structure remain the same; what changes is the source of the probabilities.

The choice between tiers is made at M2, recorded in writing, and reported to the supervisor.

### 8.8 Complexity discipline

The instruction was to prefer a properly developed and validated practical model over an unnecessarily complex methodology. Three rules follow. (i) The simplest model that achieves the required discrimination and calibration is preferred; complexity is admitted only when it earns its place (Section 8.6). (ii) Deep learning is excluded. (iii) No model is reported without its calibration, its uncertainty and its validation design.

### 8.9 Ethics and data governance

Institutional research ethics clearance from DMI will be obtained before any data collection. Written permission and a data-sharing agreement from ZMA will precede extraction. No personal data are collected. Vessels and operators are pseudonymised in all outputs; the mapping key is held outside this repository. Records are stored on encrypted, access-controlled storage available only to the researcher, are not published or shared, and are destroyed after the study. Only aggregated, disclosure-checked results appear in the thesis. No external AI service, API or cloud notebook will process the confidential records; all processing is local. Purpose limitation applies: the data are used for this study only.

### 8.10 Limitations

- **Data availability.** The study is data-constrained by design; Sections 8.2 and 8.7 state the consequence.
- **Label validity.** The label is a recorded inspection outcome and is therefore partly a record of the surveyor's decision as well as of the vessel's condition; this is discussed explicitly and is the reason the results are reported as recorded-outcome risk and not as accident risk.
- **Generalisation.** A single-embedded case in Zanzibar Port; findings will be discussed for transferability, not asserted as general.
- **Record quality.** Under-reporting and missing fields are expected (Sunardi et al., 2026; Hassel et al., 2011) and are quantified rather than ignored.
- **Causality.** Associations only; SHAP values describe model behaviour, not causes.
- **Time.** Conditions, regulations and the fleet change; a temporal hold-out is reported where the records permit.

## 9. Expected outputs and outcomes

1. A verified, FSA-consistent factor taxonomy for passenger ferry risk in Tanzania.
2. A data-availability assessment and data dictionary for the ZMA records, written and public-good in itself.
3. A validated interpretable risk model or priority instrument, with its performance reported against the baselines of Section 2.3 - or, on the evidence of Section 8.7, the tier the data support.
4. Prioritised risk-control recommendations mapped to the IMO FSA risk-control options, plus a vessel risk-scoring instrument and a sensitivity report.
5. The MMEM thesis, a policy brief for ZMA and TASAC, and at least one conference or journal manuscript.

Every output is reported as risk propensity and relative priority, never as accident probability (Section 5).

## 10. Work plan

Table 3. Seven-month work plan (X = activity running)

| Activity | M1 | M2 | M3 | M4 | M5 | M6 | M7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Revised concept note (v2); supervisor sign-off | X | | | | | | |
| Ethics clearance; data request letter to ZMA; data-sharing agreement | X | X | | | | | |
| ZMA data audit; written data inventory and data dictionary | | X | | | | | |
| Data extraction, coding and quality check (10 per cent sample) | | | X | | | | |
| Cleaning, exploratory analysis, descriptive results | | | | X | | | |
| Model development, validation, benchmarking, SHAP | | | | | X | | |
| Sensitivity analysis; scoring instrument; recommendations | | | | | | X | |
| Thesis writing, revisions, plagiarism check | | | | | X | X | X |
| Submission and defence (optional manuscript) | | | | | | | X |

Table 4. Gates and milestones

| Milestone | Gate | Decision |
| --- | --- | --- |
| M1 | Supervisor sign-off on the revised concept note; ethics clearance; request logged | Proceed to data request |
| M2 | Written data inventory and data dictionary completed | **Gate 1 - feasibility**: full model, tier A (parsimonious), tier B (feasibility study) or tier C (expert-elicited model) |
| M3 | Coded analysis dataset, 10 per cent double-checked | Feasibility check documented; if EPV fails, parsimonious specification adopted |
| M4 | Clean dataset, codebook, exploratory analysis | **Gate 2 - freeze**: outcome definition and modelling scope fixed and versioned |
| M5 | Model results table, calibration, SHAP | Benchmarking reported |
| M6 | Sensitivity report, scoring instrument, recommendations | Draft policy brief |
| M7 | Thesis submitted, plagiarism check passed | Defence |

## 11. Budget (indicative)

Table 5. Indicative budget (TZS), unchanged from version 1

| Item | Amount (TZS) |
| --- | --- |
| Transport and field travel (Zanzibar / Dar es Salaam) | 1,200,000 |
| Printing, stationery, photocopying of records | 300,000 |
| Communication, internet data, airtime | 400,000 |
| Software, cloud storage, data security (Python is free) | 200,000 |
| Open-access publication charge (if applicable; waiver to be requested) | 5,000,000 |
| Contingency (10 per cent) | 710,000 |
| Total | approximately 7,810,000 |

Currency and unit costs to be adjusted to the current DMI schedule.

## 12. References

APA 7 style. Every DOI was resolved on 30 December 2026. All entries are held in `references/library.bib`.

Ahmad Rafii, A. R., Asmara, I P. S., & Widiana, D. R. (2026). Safety analysis of ferry passenger vessels using the Formal Safety Assessment (FSA) method. *International Journal of Marine Engineering Innovation and Research, 11*(3), 925-940. https://doi.org/10.12962/j25481479.v11i3.10055

Baig, M. Z., Lagdami, K., & Mejia, M. Q. (2024a). Enhancing maritime safety: A comprehensive review of challenges and opportunities in the domestic ferry sector. *Maritime Technology and Research, 6*(3), 268911. https://doi.org/10.33175/mtr.2024.268911

Baig, M. Z., Lagdami, K., & Mejia, M. Q. (2024b). Safeguarding maritime transport: Disclosing the paradox of safety in domestic ferry operations. *Australian Journal of Maritime & Ocean Affairs, 17*(3), 496-525. https://doi.org/10.1080/18366503.2024.2354558

Baig, M. Z., Lagdami, K., & Iqbal, K. M. J. (2025). Maritime governance analysis for domestic ferry safety and sustainability by employing principles, criteria and indicators (PCIs) framework. *Sustainability, 17*(21), 9426. https://doi.org/10.3390/su17219426

Boko, Z., Skoko, I., Sanchez-Varela, Z., & Milin, V. (2025a). Advancing maritime safety: A literature review on machine learning and multi-criteria analysis in PSC inspections. *Journal of Marine Science and Engineering, 13*(5), 974. https://doi.org/10.3390/jmse13050974

Boko, Z., Stanivuk, T., Radanović, N., & Skoko, I. (2025b). Machine learning-driven prediction of offshore vessel detention: The role of neural networks in port state control. *Journal of Marine Science and Engineering, 13*(3), 472. https://doi.org/10.3390/jmse13030472

Brandt, P., Munim, Z. H., Chaal, M., & Kang, H.-S. (2024). Maritime accident risk prediction integrating weather data using machine learning. *Transportation Research Part D: Transport and Environment, 136*, 104388. https://doi.org/10.1016/j.trd.2024.104388

Cao, W., Wang, X., Feng, Y., Zhou, J., & Yang, Z. (2026). Improving maritime accident severity prediction accuracy: A holistic machine learning framework with data balancing and explainability techniques. *Reliability Engineering & System Safety, 266*, 111648. https://doi.org/10.1016/j.ress.2025.111648

Eliopoulou, E., Alissafaki, A., & Papanikolaou, A. D. (2023). Statistical analysis of accidents and review of safety level of passenger ships. *Journal of Marine Science and Engineering, 11*(2), 410. https://doi.org/10.3390/jmse11020410

Feng, Y., Wang, X., Chen, Q., Yang, Z., Wang, J., Li, H., Xia, G., & Liu, Z. (2024). Prediction of the severity of marine accidents using improved machine learning. *Transportation Research Part E: Logistics and Transportation Review, 188*, 103647. https://doi.org/10.1016/j.tre.2024.103647

Fu, J., Chen, X., Wu, S., Shi, C., Wu, H., Zhao, J., & Xiong, P. (2020). Mining ship deficiency correlations from historical port state control (PSC) inspection data. *PLoS ONE, 15*(2), e0229211. https://doi.org/10.1371/journal.pone.0229211

Golden, A., & Weisbrod, R. E. (2016). Trends, causal analysis, and recommendations from 14 years of ferry accidents. *Journal of Public Transportation, 19*(1), 17-27. https://doi.org/10.5038/2375-0901.19.1.2

Hassel, M., Asbjørnslett, B. E., & Hole, L. P. (2011). Underreporting of maritime accidents to vessel accident databases. *Accident Analysis & Prevention, 43*(6), 2053-2063. https://doi.org/10.1016/j.aap.2011.05.027

He, J., Hao, Y., & Wang, X. (2021). An interpretable aid decision-making model for flag state control ship detention based on SMOTE and XGBoost. *Journal of Marine Science and Engineering, 9*(2), 156. https://doi.org/10.3390/jmse9020156

Hebbar, A., Schröder-Hinrichs, J.-U., Yildiz, S., & Kahlouche, N. (2022). *Safety of domestic ferries: A scoping study of seven high-risk countries*. https://doi.org/10.21677/rep0123

Heij, C., & Knapp, S. (2018). Predictive power of inspection outcomes for future shipping accidents - an empirical appraisal with special attention for human factor aspects. *Maritime Policy & Management, 45*(5), 604-621. https://doi.org/10.1080/03088839.2018.1440441

Hou, Z., Yan, R., & Wang, S. (2022). On the K-means clustering model for performance enhancement of port state control. *Journal of Marine Science and Engineering, 10*(11), 1608. https://doi.org/10.3390/jmse10111608

Hsu, W.-K. K., Chen, J.-W., Huynh, N. T., & Lin, Y.-Y. (2022). Risk assessment of navigation safety for ferries. *Journal of Marine Science and Engineering, 10*(5), 700. https://doi.org/10.3390/jmse10050700

Kikuruzo, H. O., & Meli, B. M. (2024). Hazard analysis and the role of personal protective equipment in preventing maritime accidents in Tanzania. *Research Journal of Pure Science and Technology, 7*(3), 14-32. https://doi.org/10.56201/rjpst.v7.no3.2024.pg14.32

Kim, G., & Lim, S. (2022). Development of an interpretable maritime accident prediction system using machine learning techniques. *IEEE Access, 10*, 41313-41329. https://doi.org/10.1109/ACCESS.2022.3168302

Kretschmann, L. (2020). Leading indicators and maritime safety: Predicting future risk with a machine learning approach. *Journal of Shipping and Trade, 5*(1), 19. https://doi.org/10.1186/s41072-020-00071-1

Li, H., Ren, X., & Yang, Z. (2023). Data-driven Bayesian network for risk analysis of global maritime accidents. *Reliability Engineering & System Safety, 230*, 108938. https://doi.org/10.1016/j.ress.2022.108938

Lin, Y., Li, X., & Yuen, K. F. (2025). Machine learning applications for risk assessment in maritime transport: Current status and future directions. *Engineering Applications of Artificial Intelligence, 155*, 110959. https://doi.org/10.1016/j.engappai.2025.110959

Maceiras Tajes, C., Cao-Feijóo, G., Pérez-Canosa, J. M., & Orosa, J. A. (2024). Application of machine learning in the identification and prediction of maritime accident factors. *Applied Sciences, 14*(16), 7239. https://doi.org/10.3390/app14167239

Nurwahyudy, A., Pitana, T., & Nugroho, S. (2024). Domestic RoRo ferry safety performance level monitoring based on risk assessment model using IoT: A literature review and application. *TransNav, the International Journal on Marine Navigation and Safety of Sea Transportation, 18*(4), 785-793. https://doi.org/10.12716/1001.18.04.04

Paltrinieri, N., Comfort, L., & Reniers, G. (2019). Learning about risk: Machine learning for risk assessment. *Safety Science, 118*, 475-486. https://doi.org/10.1016/j.ssci.2019.06.001

Pham, L. T., & Hoang, L. V. (2024). A navigational risk evaluation of ferry transport: Continuous risk management matrix based on fuzzy Best-Worst Method. *PLoS ONE, 19*(9), e0309667. https://doi.org/10.1371/journal.pone.0309667

Prieto, J. M., Almorza Gomar, D., Amor-Esteban, V., & Endrina, N. (2025). Review of ship risk analyses through deficiencies found in port state inspections. *Journal of Marine Science and Engineering, 13*(9), 1688. https://doi.org/10.3390/jmse13091688

Rawson, A., & Brito, M. P. (2023). A survey of the opportunities and challenges of supervised machine learning in maritime risk analysis. *Transport Reviews, 43*(1), 108-130. https://doi.org/10.1080/01441647.2022.2036864

Said, S. K., Dong, C., Zhang, X., & Gong, Y. (2026). A hybrid fault tree-fuzzy Bayesian network framework for ferry accident risk assessment in Tanzania: Lessons from the 2018 MV Nyerere disaster. *Applied Sciences, 16*(21), 10740. https://doi.org/10.3390/app162110740

Sajib, S. H. (2025). Risk factors contributing to inland water transport passenger ferry accidents in Bangladesh. *Journal of Safety and Sustainability, 2*(2), 113-126. https://doi.org/10.1016/j.jsasus.2025.05.002

Shen, J.-H., Liu, C.-P., Chang, K.-Y., & Chen, Y.-W. (2021). Ship deficiency data of port state control to identify hidden risk of target ship. *Journal of Marine Science and Engineering, 9*(10), 1120. https://doi.org/10.3390/jmse9101120

Sunardi, Nurwahyudy, A., Sulkhany, E., Supomo, H., & Asmara, I P. S. (2026). Causal drivers of sinking and capsizing accidents involving passenger ships and roll-on/roll-off ferries in Indonesia. *International Journal of Safety and Security Engineering, 16*(2), 365-376. https://doi.org/10.18280/ijsse.160211

Tian, X., & Wang, S. (2022). Cost-sensitive Laplacian logistic regression for ship detention prediction. *Mathematics, 11*(1), 119. https://doi.org/10.3390/math11010119

Tsou, M.-C. (2025). A machine learning-based model for predicting high deficiency risk ships in port state control: A case study of the Port of Singapore. *Journal of Marine Science and Engineering, 13*(8), 1485. https://doi.org/10.3390/jmse13081485

Uğurlu, Ö., Yıldız, S., Loughney, S., & Wang, J. (2018). Modified human factor analysis and classification system for passenger vessel accidents (HFACS-PV). *Ocean Engineering, 161*, 47-61. https://doi.org/10.1016/j.oceaneng.2018.04.086

Vojković, L., Kuzmanić Skelin, A., Mohović, D., & Zec, D. (2021). The development of a Bayesian network framework with model validation for maritime accident risk factor assessment. *Applied Sciences, 11*(22), 10866. https://doi.org/10.3390/app112210866

Wang, H., Boulougouris, E., Theotokatos, G., Priftis, A., Shi, G., Dahle, M., & Tolo, E. (2020). Risk assessment of a battery-powered high-speed ferry using Formal Safety Assessment. *Safety, 6*(3), 39. https://doi.org/10.3390/safety6030039

Wang, Y., Zhang, F., Yang, Z., & Yang, Z. (2021). Incorporation of deficiency data into the analysis of the dependency and interdependency among the risk factors influencing port state control inspection. *Reliability Engineering & System Safety, 206*, 107277. https://doi.org/10.1016/j.ress.2020.107277

Yang, Z., Yang, Z., & Yin, J. (2018). Realising advanced risk-based port state control inspection using data-driven Bayesian networks. *Transportation Research Part A: Policy and Practice, 110*, 38-56. https://doi.org/10.1016/j.tra.2018.01.033

Yuan, C.-C., Chung, W.-H., Cai, C., & Sung, S.-T. (2020). Application of statistical process control on port state control. *Journal of Marine Science and Engineering, 8*(10), 746. https://doi.org/10.3390/jmse8100746

Zhang, C., Xiong, Z., & Lin, C. (2022). Fusing XGBoost and SHAP models for maritime accident prediction and causality interpretability analysis. *Journal of Marine Science and Engineering, 10*(8), 1154. https://doi.org/10.3390/jmse10081154

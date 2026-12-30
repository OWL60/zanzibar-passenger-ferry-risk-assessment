# Critical comparison, methodological appraisal and evidence-backed research gaps

**Companion to `01_literature_matrix_v1` (30 full-text papers, 2016-2026)**

MMEM research project, Dar es Salaam Maritime Institute. Candidate: Abdulrahim Muhammad Hassan (DSM/MMEM/25/004815). Version 1, 30 December 2026.

## 1. Purpose and status of this document

This document answers the second half of the supervisor's instruction: after reading the 30 papers, *critically compare them, assess their methodological strengths and weaknesses, and identify evidence-backed potential research gaps*.

Three things it deliberately does **not** do. It does not formulate research objectives, hypotheses or a proposed model; the supervisor has asked that objectives follow the gap analysis and the engineering-problem framing, and that sequencing is respected here. It does not re-state the matrix - every claim below is attributed to the paper (row number in the matrix) on which it rests. And it does not treat the 30 papers as a representative sample of all maritime-risk literature: it is a purposive sample, selected for relevance to the corrected topic, and its limits are set out in Section 8.

## 2. How the corpus was assembled and what it covers

### 2.1 Search procedure (reproducible)

- Source: OpenAlex API, queried 30 December 2026. Crossref and Semantic Scholar were rate-limiting on the query date, so record retrieval rests on OpenAlex alone; all 30 retained DOIs were afterwards matched in Semantic Scholar (batch check, 30/30) and their metadata cross-checked against Crossref. That cross-check also fixed two publication years, because for these two Elsevier articles the DOI string and the OpenAlex record carry the online-first year while the assigned issue (Crossref `published-print`) is dated later: row 16 (Wang et al.) is 2021, not 2020 (vol. 206, February 2021), and row 28 (Cao et al.) is 2026, not 2025 (vol. 266, February 2026). Rows are cited by row number throughout, so the labels are unaffected.
- Date filter: publication 1 January 2016 - 31 December 2026. Document types: journal article or review. Ranked by relevance.
- Four query batches: (i) domestic ferry safety; passenger ferry accident risk factors; maritime accident risk prediction machine learning; port state control deficiency machine learning; ship inspection deficiency risk assessment; interpretable machine learning SHAP maritime safety; formal safety assessment; ferry safety developing countries; Tanzania maritime safety; Zanzibar ferry. (ii) 25 further queries on Bayesian networks, underreporting, inspection targeting, explainable AI, Lake Victoria, Bangladesh, Indonesia, overloading, Paris MoU risk profile, flag state inspection, near-miss reporting, vessel risk scoring, small-vessel inspection, calibration, class imbalance, fatigue, safety management systems, African casualty statistics, deficiency prioritisation. (iii) 19 queries on Tanzania/Zanzibar ferry accidents, accident-underreporting, ferry safety in the Philippines and Greece, ro-ro passenger ships, inspection data quality, small-sample ML, grouped cross-validation, SMOTE, fuzzy Bayesian networks. (iv) 6 queries on underreporting and East African ferry disasters.
- Yield: about 1,500 records, de-duplicated and screened on maritime vocabulary. After screening, 339 candidate titles remained; 40 were shortlisted on relevance to the three themes below; 30 were retained because a full-text PDF could be retrieved and read (the access condition that the supervisor's instruction imposes).
- Read: for each retained paper the methods and the conclusions/limitations sections were extracted from the full text and checked against the abstract. Numbers quoted in this document come from the full text.
- Exclusions: deep-learning-only studies; autonomous-ship design; naval-architecture stability calculation; oil-spill hydrodynamics; generic machine-learning papers without a maritime application; non-English items; conference abstracts.

### 2.2 Shape of the corpus

The 30 papers fall into three groups which are the three functional layers any inspection-record risk study must join:

| Group | Focus | Rows | n | Years |
| --- | --- | --- | --- | --- |
| T1 | Domestic ferry and passenger-vessel safety | 1-12 | 12 | 2016-2026 |
| T2 | Inspection, deficiency and detention modelling | 13-25 | 13 | 2018-2025 |
| T3 | Interpretable machine learning and accident prediction | 26-30 | 5 | 2021-2026 |

Publication years: 2016 (1), 2018 (3), 2020 (3), 2021 (4), 2022 (5), 2023 (1), 2024 (4), 2025 (5), 2026 (4). Nine of the 30 appeared in 2025-2026, so the field is moving quickly and the search date matters.

### 2.3 Analytical strategy and evidence base

Classified by the reviewer (not by the authors):

| Strategy | Rows | n |
| --- | --- | --- |
| Narrative or structured review | 1, 13, 21 | 3 |
| Descriptive statistics on accident or inspection records | 2, 4, 5, 7, 17, 25 | 6 |
| Expert-elicited risk model (FSA, fuzzy MCDA, Bayesian network) | 3, 6, 8, 10, 11, 12, 16, 18, 22, 30 | 10 |
| Supervised machine learning | 14, 15, 19, 20, 23, 26, 27, 28, 29 | 9 |
| Unsupervised learning | 24 | 1 |
| Conceptual framework | 9 | 1 |

By primary evidence base: port-state or flag-state inspection records (12 studies: rows 13-25); accident reports or casualty databases (rows 2, 4, 5, 7, 12, 26, 27, 28, 29, 30); expert judgement (rows 3, 6, 8, 10, 11, 18, 30); aggregate fleet or production statistics (rows 9, 12). The datasets are overwhelmingly European or Asian: Paris MoU and Tokyo MoU inspection data, national administrations of China, Korea, Singapore, Hong Kong and the United States, Spanish search-and-rescue reports, and Indonesian and Taiwanese casualty records. **One paper is Tanzania-specific (row 3, Said et al., 2026) and it uses documentary evidence plus 15 experts, not inspection records.** No paper in the corpus analyses Zanzibar Maritime Authority inspection data.

## 3. Critical comparison within the three groups

### 3.1 Domestic ferry and passenger-vessel safety (rows 1-12)

**Where the papers agree.** Four conclusions recur independently across very different designs:

1. *Loading and stability are the dominant pathway.* Golden and Weisbrod (row 2) find overcrowding as an at least partial cause in 22% of 232 major ferry accidents; Sunardi et al. (row 7) trace a cascade from a technical trigger through loss of manoeuvring control and environmental loading to stability loss in 265 Indonesian sinking/capsizing cases; Said et al. (row 3) find that removing "improper loading" produces the largest single reduction in the top-event probability and that the stability/capsize pathway dominates their sensitivity analysis.
2. *Weather matters mostly through interpretation and decision-making, not only as a hazard.* Golden and Weisbrod (row 2) attribute 50% of accidents at least partly to hazardous weather; Ugurlu et al. (row 5) find weather in 30 of 70 passenger-vessel collision/contact cases, 12 of them in strong wind, largely from incorrect interpretation of forecasts.
3. *Condition and compliance are associated with consequence.* Eliopoulou et al. (row 4) show accident frequency falling over 2000-2021 while total losses and fatalities rose, with fatality rates driven largely by ships not compliant with safety regulations.
4. *Human and organisational factors cut across all other factors.* Baig et al. (rows 1, 8) place the human element and policy/enforcement alongside operations and technology; Ugurlu et al. (row 5) code active and latent failures at five levels.

**Where they disagree - and why the disagreement matters.** The papers do not estimate the same quantity, and the difference is not merely terminological:

- Golden and Weisbrod (row 2) count accidents; Eliopoulou et al. (row 4) estimate accident frequency per fleet-year and consequences; Hsu et al. (row 6) and Pham and Hoang (row 10) compute expert-weighted risk scores (fuzzy AHP, fuzzy BWM) with no frequency content; Said et al. (row 3) explicitly label their 72.40% as an expert-informed measure of risk propensity rather than an observed voyage-level accident frequency; Wang et al. (row 12) and Ahmad Rafii et al. (row 11) produce FSA probabilities whose frequencies are borrowed from IMO/Sea-Web passenger-ship data and then tailored to ferries.
- Consequence: the 72.40% of row 3, a fuzzy-BWM risk score (row 10) and a measured frequency (row 4) cannot be placed in one comparison column. Any benchmark comparison in the thesis must state which quantity each comparator estimates. This is a direct, evidence-backed reason for the supervisor's instruction to distinguish predicting inspection deficiencies from predicting accident probability.

**Methodological contrast inside the group.**

- *Evidence hierarchy.* Sunardi et al. (row 7) use official investigation records (NTSC) - the strongest documentary evidence available - and still find that 47.9% of the 265 cases (n = 127) lack enough narrative to assign an initiating trigger. Golden and Weisbrod (row 2) compile from secondary sources and say so. Ugurlu et al. (row 5) code 70 reports from 22 countries with no coding-reliability statistic. Said et al. (row 3) replace documentary evidence with 15 experts and report competence weighting but no inter-rater agreement.
- *Validation.* Said et al. (row 3) is the only T1 paper with a layered validation protocol (baseline, forward, backward, sensitivity, behavioural) plus a retrospective case check (MV Nyerere; posterior 96.8% for Loss of Stability). Hsu et al. (row 6) validate only by applying the model to one region; Pham and Hoang (row 10) only by consistency ratio; Wang et al. (row 12) and Ahmad Rafii et al. (row 11) through expert HAZID and AHP.
- *Governance.* Baig et al. (row 8) is the only attempt to measure governance adequacy, but through a 48-country perception survey with Cronbach alpha and Pearson correlation - reliability, not validity against outcomes.
- *Monitoring.* Nurwahyudy et al. (row 9) propose IoT-fed F-N monitoring for Indonesian domestic ro-ro ferries; it is explicitly a concept with no estimation and no validation.

**What T1 leaves open.** Every T1 paper treats the fleet as the unit of analysis or the expert as the source of probability. None uses the inspection record of an individual vessel as the unit; none produces an outcome a national administration could compute for a named fleet from records it already holds. Said et al. (row 3) state that empirical priors from route- and voyage-level exposure data are the outstanding need, and that the detailed investigation report they wanted was unavailable.

### 3.2 Inspection, deficiency and detention modelling (rows 13-25)

**The central construct and its support.** Prieto et al. (row 13) conclude that there is robust and consistent evidence that more and/or more severe deficiencies are associated with higher ship risk - both detention likelihood and accident propensity - with ISM, fire safety, safety of navigation and life-saving appliances recurring as critical indicators. Heij and Knapp (row 19) supply effect sizes on 376,508 vessel-year observations: accident risk rises with the deficiency index by a factor of about 6 for total loss, 2 for very serious, 1.5 for serious and 1.3 for less-serious accidents. This pair is the empirical licence for treating inspection deficiencies as a risk proxy - and it is a licence for the global commercial fleet under port state control, not for a domestic ferry fleet under national survey.

**A visible methodological evolution.** The group reads as a sequence:

| Stage | Papers | What changed |
| --- | --- | --- |
| Descriptive / association mining | 17 (Apriori), 25 (SPC control charts) | Structure without prediction |
| Probabilistic networks | 22 (TAN Bayesian network, Paris MoU), 16 (Bayesian network, 30 deficiency types) | Dependency between factors modelled |
| Multi-criteria scoring | 18 (F-IPA + TOPSIS, 83.3% hit rate at next inspection) | Rule-based scoring validated against the next inspection |
| Supervised ML | 14 (Random Forest, 10,736 records, accuracy 81.75%), 15 (SMOTE-XGBoost-SHAP), 23 (neural networks, 421 records / 56 detentions) | Prediction from inspection records |
| Learning under data pathologies | 20 (cost-sensitive semi-supervised LR: 3,026 records, 100 detentions), 24 (k-means, about 50% accuracy) | Explicit treatment of rare events, unlabelled ships, small samples |
| Synthesis | 13, 21 | What has been compared and what has not |

**The comparison the literature has not made.** Boko et al. (row 21) state that their review does not provide a comparative assessment of model performance and "lays the groundwork for future qualitative studies". Prieto et al. (row 13) describe the shift from regression to ML and Bayesian networks but do not place the methods on a common benchmark. The corpus therefore contains many models of the same construct and no head-to-head comparison of them on the same data. That is a gap in the literature, not a gap in effort.

**Baselines implicitly available in the corpus.** The supervisor asked how performance will be compared with existing practice. The corpus supplies candidate comparators, although no paper evaluates them directly:

- Uniform or random selection of vessels (the naive comparator in Hou et al., row 24, where k-means reaches about 50% accuracy, and the reference in Boko et al., row 23, for targeting).
- A rule-based risk profile of the kind the Paris MoU Ship Risk Profile embodies, discussed in Prieto et al. (row 13) and shown to be coarse by Shen et al. (row 18), whose motivation is that the standard-risk category is too broad to catch deficient ships.
- A simple count-based rule (total deficiencies), which is the essence of the Heij and Knapp (row 19) deficiency index and the strongest single variable in several of the ML studies.
- A logistic regression on vessel attributes, the explicit benchmark in He et al. (row 15), Zhang et al. (row 26) and Tian and Wang (row 20).

**Data pathologies visible in the numbers.** Detention prevalence is low wherever it is reported: 100 of 3,026 inspections (3.3%) in Tian and Wang (row 20); 56 of 421 (13.3%) in Boko et al. (row 23); 526 detained ships among 22,730 inspections (2.3%) in the Asia-Pacific annual report quoted in Tian and Wang (row 20). Small datasets are combined with flexible models: 421 inspections with 26 variables and four neural network variants (row 23); 3,026 records with 100 positives (row 20). Yuan et al. (row 25) show that deficiency behaviour is not a stable process over time (2015-2018; 17 deficiency types tracked over 12 months), a direct threat to any model pooled across years; Yang et al. (row 22) had to use pre-New Inspection Regime Paris MoU data (2005-2008) because the regime changed afterwards.

### 3.3 Interpretable machine learning and accident prediction (rows 26-30)

**Five different answers to "interpretable".**

- Zhang et al. (row 26): XGBoost with SHAP on 2016-2021 Zhejiang Maritime Bureau data; accuracy, precision and recall all 97.14%.
- Kim and Lim (row 27): an end-to-end prediction system on 12,584 Korean accident logs (7,871 used), with interpretable ML and a SERVQUAL user evaluation (N = 31).
- Cao et al. (row 28): six balancing techniques x eight models, SHAP for global and LIME for local explanation; best combination RandomOverSampler + CatBoost at 86.45% accuracy, F1 86.81%, ROC AUC 93.69%; code released.
- Maceiras Tajes et al. (row 29): 276 Spanish SAR accidents reduced to 11 variables, variable importance, clustering and a neural network with a coefficient of determination above 0.60.
- Vojkovic et al. (row 30): a Bayesian belief network whose interpretation is validated by a Lyapunov-based divergence measure applied to two real grounding cases.

**The most important comparison in the corpus is a negative one.** The paper reporting the highest accuracy (97.14%, row 26) has the smallest and least independently validated data; the paper with the most careful protocol (row 28) reports 86.45% and publishes its code; the paper that treats its own data most parsimoniously (row 29) reports an explanatory power of about 0.60. In this group, reported accuracy is inversely related to the rigour of the evaluation. No paper in T3 reports a calibration curve, a Brier score, a bootstrap confidence interval, vessel-grouped cross-validation or a temporal hold-out. That pattern is the strongest single piece of evidence that evaluation practice - not model choice - is the limiting factor in this literature.

Interpretability is post hoc everywhere (SHAP, LIME, variable importance). Zhang et al. (row 26) label their SHAP analysis "causality interpretability", but the method supports association, not causation. Only Vojkovic et al. (row 30) ask the meta-question that matters when data are scarce - how do you validate at all - and only Kim and Lim (row 27) ask whether the output is useful to a human user.

## 4. Cross-cutting methodological appraisal

| Criterion | What the corpus does | Evidence (rows) | Consequence |
| --- | --- | --- | --- |
| Label definition and validity | Labels differ: deficiency count, high-deficiency-risk binary, detention binary, accident severity, accident type, expert risk score | 13, 14, 15, 19, 20, 26, 28 | Results are not comparable across studies unless the label is defined and justified |
| Leakage control | Oversampling and balancing applied before evaluation in at least two ML papers; no pipeline described in most | 15, 28 | Reported gains may be optimistic |
| Validation design | Held-out split or flat cross-validation; no vessel-grouped CV, no nested CV, no temporal hold-out anywhere | 14, 15, 23, 26, 28 | Repeat inspections of the same vessel can appear in both train and test; performance is likely overstated |
| Class imbalance | Handled explicitly by SMOTE (row 15), cost-sensitive learning (row 20), six balancing methods (row 28), or not at all | 15, 20, 28 | Prevalence of 2-13% makes accuracy a misleading headline metric |
| Calibration | No calibration curve or Brier score reported in any of the 30 papers | all | Probabilities cannot be used as probabilities; decision thresholds are unjustified |
| Sample size and EPV | Rarely stated; one paper reduces variables to respect data limits (276 accidents, 11 variables) | 29 (good), 23 (421 records, 26 variables) | Events-per-variable checks are the exception, not the rule |
| Interpretability | SHAP, LIME, variable importance, or inherently interpretable models (logistic regression, decision trees) | 15, 20, 26, 27, 28, 30 | Explanation is post hoc and its stability is never tested |
| Data quality and under-reporting | 47.9% of accident records lack enough detail to assign a trigger; less-serious accidents under-reported; weather missing in 24 cases | 2, 4, 7, 19 | Record quality, not algorithm, may be the binding constraint |
| External validity | Almost all single-country or single-port; regime change invalidates older Paris MoU models | 14, 22, 24, 25, 26 | Transferability across administrations is untested |
| Reproducibility | One paper publishes code; data are rarely shareable | 28 | Results cannot generally be re-derived |
| Expert dependence | Ten papers rest on expert elicitation; only one reports a competence weighting; none reports inter-rater agreement | 3, 6, 10, 11, 12, 18, 30 | Subjective priors are the main input and the main untested assumption |
| Uncertainty quantification | Logistic models carry standard errors; most ML papers report point metrics only | 19, 23, 26, 28 | No confidence intervals on headline performance |

## 5. Evidence-backed research gaps

Each gap states the gap, the evidence that it exists, and what remains unknown. Gaps are statements about the literature, not about what this study will do; no objective is derived here.

**G1. No interpretable predictive model has been built on domestic passenger-ferry inspection records.**
*Evidence.* All 12 inspection-record studies (rows 13-25) use port-state or flag-state control data from Asia or Europe. All 12 ferry and passenger-vessel studies (rows 1-12) use accident records, expert elicitation or reviews. The only Tanzania-specific paper (row 3) uses documentary evidence and 15 experts and explicitly reports the absence of exposure data. Rows 1 and 8 document the sector's evidence deficit at governance level. No paper intersects the two sets.
*Unknown.* Whether inspection records held by a national maritime administration - not a port state control regime - contain learnable signal about recorded deficiency outcomes in a small domestic passenger fleet.

**G2. The deficiency-to-accident link is established for the global commercial fleet under port state control, not for domestic passenger ferries.**
*Evidence.* Row 19 measures the link (deficiency index; risk multipliers of 6, 2, 1.5 and 1.3 by severity) on 376,508 vessel-year observations of the global fleet; row 13 reviews the evidence and finds it consistent; row 4 shows compliance status is associated with fatality outcomes for passenger ships. Rows 2, 7 and 3 show that ferry accidents are dominated by overloading, stability and weather - mechanisms that map onto a different set of deficiencies than those used in PSC studies.
*Unknown.* Whether the PSC-derived deficiency construct carries the same meaning when the inspecting body is the flag state of a domestic fleet, and what the corresponding effect sizes would be.

**G3. Evaluation practice is the weakest link: no vessel-grouped validation, no nested validation, no calibration.**
*Evidence.* Rows 14, 15, 23, 26 and 28 report held-out or flat cross-validation accuracy; none reports a calibration curve or Brier score; none accounts for the same vessel appearing in several inspection events - a design issue that follows directly from the panel structure reported in row 19, where vessels contribute multiple vessel-year observations. Row 28 is the most careful study in the corpus and still reports no calibration. Rows 13 and 21 name data quality and interpretability as persistent problems.
*Unknown.* How large the optimism is when this literature's models are re-estimated with grouped and nested validation, and what a calibrated expected outcome looks like for a rare-event inspection label in a small fleet.

**G4. Rare-event and unlabelled-data strategies are applied inconsistently and sometimes leak.**
*Evidence.* Row 15 applies SMOTE before model evaluation; row 28 compares six balancing techniques using cross-validation described without a pipeline; row 20 reports prevalence of 3.3% and treats unlabelled ships explicitly, the only paper that does; row 23 fits four neural network variants to 421 records with 56 positives.
*Unknown.* Which combination of imbalance handling and validation is defensible at the prevalence levels found in a national inspection dataset.

**G5. Record quality is documented, but its effect on model performance is never quantified.**
*Evidence.* Row 7: 47.9% of 265 cases cannot be assigned an initiating trigger. Row 19: less-serious accidents are under-reported in commercial databases. Row 4: weather information missing for 24 accidents. Row 2: the incident record is incomplete by construction. Row 25: deficiency behaviour is not a stable process over time.
*Unknown.* What proportion of usable inspection records a national administration holds, how many variables are populated per record, and how much model performance changes when missingness is handled one way rather than another.

**G6. Temporal transfer is untested.**
*Evidence.* Row 25 shows deficiency patterns are time-dependent (2015-2018); row 22 works on pre-2008 Paris MoU data because the inspection regime changed; rows 14, 26 and 28 pool several years without a temporal hold-out.
*Unknown.* Whether a model trained on earlier years of a national inspection series transfers to later years, and what the minimum usable period is.

**G7. No benchmark against current practice exists in the literature.**
*Evidence.* Row 13 identifies the Paris MoU Ship Risk Profile as the incumbent approach; row 18's premise is that the profile's standard-risk category is too coarse; row 24 reports about 50% accuracy for an unsupervised alternative, the only near-baseline result in the corpus; row 21 states that no comparative assessment of models has been made.
*Unknown.* What the measurable baseline is in a national administration, and by how much a data-driven model would have to improve on it to be worth adopting.

**G8. Explanation is post hoc and its stability is never examined; causal language is used where only association is supported.**
*Evidence.* Rows 15, 26, 27 and 28 explain after fitting (SHAP, LIME, variable importance); row 26 describes SHAP as a causality analysis; row 13 calls interpretability a persistent challenge. None reports the stability of explanations across resamples or specifications.
*Unknown.* Whether the factors ranked important by SHAP-like methods remain important when the data are resampled, the specification is changed, or one vessel is left out.

**G9. Expert-elicited priorities are never validated against observed inspection outcomes in the same fleet.**
*Evidence.* Rows 3, 6, 10, 11, 12, 18 and 30 rest on expert elicitation; row 3 reports competence weighting but no inter-rater agreement; row 30 proposes a validation measure for exactly this problem but applies it to two cases; row 13 shows that data-driven models exist for comparable constructs.
*Unknown.* How closely expert-derived factor priorities agree with priorities estimated from inspection records, and which should govern when they disagree.

**G10. Predicting deficiencies and predicting accident probability are conflated in policy discussion although the constructs differ.**
*Evidence.* Row 19 relates the deficiency index to accident risk prospectively and quantifies the gap; row 13 distinguishes detention likelihood from accident propensity; row 3 insists that its 72.40% is a risk propensity, not a frequency; row 4 reports frequencies. No study estimates both an inspection-outcome model and an accident-probability model for the same fleet with the same data.
*Unknown.* Whether one label is a defensible proxy for the other in a domestic passenger fleet, and how the two must be reported so that neither is read as the other.

## 6. What the corpus cannot answer

- The expected number of inspection events and variables in the Zanzibar records, and therefore whether a ten-events-per-variable rule can be met.
- Whether the recorded inspection outcome in those records is a deficiency count, a compliance class or a condition rating, and how consistent its definition is over time.
- Whether the administration has any current quantitative risk-prioritisation rule that could serve as the measurable baseline the supervisor asks for. Rows 13 and 18 suggest comparable regimes use coarse risk categories, but this has not been documented for ZMA.
- Whether a small national fleet has enough repeated inspections per vessel for a vessel-grouped validation design to be feasible.
- Whether the inspection records contain predictors recorded before the outcome, as distinct from during or after the inspection - the leakage question the supervisor raises and which no paper in the corpus addresses explicitly.

## 7. Consequences for framing the engineering problem

Three framing statements follow from the evidence above and are recorded only to keep the sequence visible. They are not objectives and imply no methodology yet.

1. The operational decision to be supported is the allocation of a national administration's finite inspection effort across a domestic passenger fleet - the same decision that rows 13, 14, 18 and 22-24 address for port state control, but at flag-state level and on a much smaller fleet.
2. The only outcome a national administration records per inspection event is itself an inspection outcome, so any model built on those records estimates a recorded condition, not an accident probability. Row 19 is the only evidence that the two are linked, and it is linked for a different fleet and a different inspection regime (gaps G2 and G10).
3. The evidence base available to the study is of unknown size and quality (gap G5); the corpus shows that in comparable settings the record, not the algorithm, has been the limiting factor.

## 8. Limitations of this review

- A single database (OpenAlex) was searched, so non-indexed grey literature is under-represented, including World Maritime University dissertations such as the 2017 analysis of domestic passenger ferry safety in Kenya.
- English-language only.
- Full-text availability was an inclusion criterion, which introduces an access bias towards open-access journals and open repositories.
- The corpus is purposive, not exhaustive: 30 papers chosen for direct relevance. It cannot support quantitative claims about the literature as a whole.
- The appraisal was performed by one reviewer with no second coder and no formal quality-scoring instrument; the critical appraisal column is argument, not measurement.
- The search date is 30 December 2026; nine of the 30 papers appeared in 2025-2026, so the picture will change.

## 9. Note for the supervisor

The gaps in Section 5 are the evidence base used by the corrected Concept Note (v2) in its problem statement and research-gap section. In line with the instruction, no research objectives have been formulated here: they follow the gap analysis and the engineering-problem framing.

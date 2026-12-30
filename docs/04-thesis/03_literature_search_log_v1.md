# Literature search log (v1)

**Date of search:** 30 December 2026. **Database:** OpenAlex REST API.
**Date filter:** 2016-01-01 to 2026-12-31. **Types:** article, review. **Ranking:** relevance. **Per query:** 25 records.

The recorded queries were executed against OpenAlex only. Crossref and Semantic Scholar were rate-limiting (HTTP 429) on the search date, so neither contributed records. Both endpoints were re-tested afterwards, were reachable, and were used for verification only: all 30 retained DOIs matched in Semantic Scholar (batch check, 30/30), and publication metadata was cross-checked against Crossref. No additional record was added from either source, so every retained DOI resolves to the record retrieved through OpenAlex. Where the verification sources disagreed with the matrix on a year, the assigned-issue date (Crossref `published-print`) was adopted, because the DOI string and the OpenAlex record carry the online-first year: that changed row 16 (Wang et al.) from 2020 to 2021 and row 28 (Cao et al.) from 2025 to 2026.

## Query batches

### Batch q1 (10 queries)

1. domestic ferry safety
2. passenger ferry accident risk factors
3. maritime accident risk prediction machine learning
4. port state control deficiency machine learning
5. ship inspection deficiency risk assessment
6. interpretable machine learning SHAP maritime safety
7. formal safety assessment maritime risk
8. ferry safety developing countries
9. Tanzania maritime safety
10. Zanzibar ferry

### Batch q2 (25 queries)

1. ferry accident Bayesian network risk
2. maritime accident underreporting
3. risk-based ship inspection targeting
4. explainable artificial intelligence shipping maritime
5. machine learning maritime safety review
6. accident severity prediction shipping gradient boosting
7. human error maritime accident analysis
8. safety culture passenger ferry
9. Lake Victoria ferry safety
10. Bangladesh ferry accident
11. Indonesia ferry accident safety
12. ferry overloading stability accident
13. port state control risk profile Paris MoU
14. flag state inspection safety performance ship
15. formal safety assessment risk control options IMO
16. near miss reporting maritime
17. vessel risk scoring model maritime administration
18. small vessel safety inspection developing country
19. East Africa maritime transport safety
20. calibration prediction risk model Brier score
21. class imbalance machine learning accident data
22. seafarer fatigue human factors ferry
23. safety management system ferry implementation
24. marine casualty statistics analysis Africa
25. risk prioritisation ship deficiencies

### Batch q3 (20 queries)

1. ferry accident Tanzania Zanzibar
2. marine accident reporting system developing country
3. under-reporting accidents shipping statistics
4. ferry safety Philippines
5. ferry safety Greece Mediterranean
6. ro-ro passenger ship accident analysis
7. ship inspection data quality completeness
8. safety management system implementation shipping company
9. risk factors ship detention deficiency
10. predicting ship deficiency count
11. interpretable machine learning classification risk factors SHAP application
12. feature selection small sample machine learning survey
13. sample size events per variable logistic regression
14. grouped cross validation data leakage machine learning
15. machine learning imbalanced data oversampling SMOTE risk
16. Bayesian network maritime accident risk factors developing
17. fuzzy Bayesian network ferry
18. maritime risk assessment Africa country
19. passenger ship accident statistics analysis
20. human factor analysis classification system maritime accident

### Batch q4 (6 queries)

1. underreporting maritime accidents
2. non-reporting of accidents ships
3. maritime accident reporting system data quality
4. Tanzania Zanzibar ferry accident analysis
5. M/V Spice Islander ferry accident
6. ferry disaster East Africa

Total queries: 61

## Screening funnel

| Stage | Count |
| --- | --- |
| Records retrieved (queries x 25) | about 1,500 |
| After de-duplication and maritime-term screen | 339 candidate titles |
| Shortlisted on relevance to the three themes | 40 |
| Retained after full-text retrieval | 30 |

Decision key: R = retained in the matrix (row number); N = no full text obtainable on the search date; X = full text obtained but excluded on relevance grounds.

| DOI | Decision | Paper |
| --- | --- | --- |
| 10.33175/mtr.2024.268911 | R (1) | Baig et al. 2024, MTR |
| 10.5038/2375-0901.19.1.2 | R (2) | Golden & Weisbrod 2016 |
| 10.1016/j.jsasus.2025.05.002 | N | Sajib 2025 - ScienceDirect 403; already in library.bib |
| 10.3390/app162110740 | R (3) | Said et al. 2026 |
| 10.3390/jmse11020410 | R (4) | Eliopoulou et al. 2023 |
| 10.1016/j.oceaneng.2018.04.086 | R (5) | Ugurlu et al. 2018 |
| 10.3390/jmse10050700 | R (6) | Hsu et al. 2022 |
| 10.18280/ijsse.160211 | R (7) | Sunardi et al. 2026 |
| 10.3390/su17219426 | R (8) | Baig et al. 2025 |
| 10.12716/1001.18.04.04 | R (9) | Nurwahyudy et al. 2024 |
| 10.3390/jmse13091688 | R (13) | Prieto et al. 2025 |
| 10.3390/jmse13081485 | R (14) | Tsou 2025 |
| 10.3390/jmse9020156 | R (15) | He et al. 2021 |
| 10.1016/j.marpol.2022.105123 | N | Chen et al. 2022 - ScienceDirect 403 |
| 10.1016/j.ress.2020.107277 | R (16) | Wang et al. 2021 |
| 10.1371/journal.pone.0229211 | R (17) | Fu et al. 2020 |
| 10.3390/jmse9101120 | R (18) | Shen et al. 2021 |
| 10.1016/j.oceaneng.2025.121686 | N | Wu et al. 2025 - no OA full text |
| 10.1080/03088839.2018.1440441 | R (19) | Heij & Knapp 2018 |
| 10.1016/j.oceaneng.2026.127170 | N | Zhao et al. 2026 - ScienceDirect 403 |
| 10.3390/math11010119 | R (20) | Tian & Wang 2022 |
| 10.1016/j.jocs.2020.101257 | N | Yan et al. 2020 - no OA full text |
| 10.1016/j.ress.2024.110558 | N | Wang et al. 2024 - repository 403 |
| 10.3390/jmse10081154 | R (26) | Zhang et al. 2022 |
| 10.1109/access.2022.3168302 | R (27) | Kim & Lim 2022 |
| 10.1080/01441647.2022.2036864 | N | Rawson & Brito 2023 - T&F 403; already in library.bib |
| 10.1016/j.ress.2024.110148 | N | Munim et al. 2024 - ScienceDirect 403 |
| 10.1080/03088839.2023.2209788 | N | Knapp & van de Velden 2023 - T&F 403 |
| 10.1007/s13437-024-00337-6 | N | Medda et al. 2024 - Springer 503 |
| 10.3390/jmse13050974 | R (21) | Boko et al. 2025a |
| 10.1016/j.ait.2025.100032 | N | Knapp & van de Velden 2025 - no OA full text |
| 10.1016/j.tre.2023.103331 | N | Yang et al. 2023 - no OA full text |
| 10.1016/j.trc.2024.104731 | N | Yang et al. 2024 - no OA full text |
| 10.3390/jmse13050939 | X | Balas & Balas 2025 - hydrodynamic simulation, furthest from the design |
| 10.1016/j.ress.2025.111648 | R (28) | Cao et al. 2026 |
| 10.1186/s41072-020-00071-1 | N | Kretschmann 2020 - Springer 503; already in library.bib |
| 10.3850/978-981-18-8071-1_p191-cd | N | Dugan & Utne 2023 - 403 |
| 10.1111/poms.13581 | N | Merrick et al. 2022 - no OA full text |
| 10.1016/j.tra.2018.01.033 | R (22) | Yang et al. 2018 |
| 10.1080/18366503.2024.2354558 | N | Baig et al. 2024b - no OA full text; already in library.bib |

## Eight further items that entered the matrix

| DOI | Row | Paper |
| --- | --- | --- |
| 10.1371/journal.pone.0309667 | 10 | Pham & Hoang 2024 |
| 10.12962/j25481479.v11i3.10055 | 11 | Ahmad Rafii et al. 2026 |
| 10.3390/safety6030039 | 12 | Wang et al. 2020 |
| 10.3390/jmse13030472 | 23 | Boko et al. 2025b |
| 10.3390/jmse10111608 | 24 | Hou et al. 2022 |
| 10.3390/jmse8100746 | 25 | Yuan et al. 2020 |
| 10.3390/app14167239 | 29 | Maceiras Tajes et al. 2024 |
| 10.3390/app112210866 | 30 | Vojkovic et al. 2021 |

## Method note

For each retained paper the full text was downloaded, the methods and conclusions sections were extracted, and every number quoted in the matrix and the synthesis was taken from the full text rather than from the abstract. The PDF link recorded for each matrix row is the URL that resolved on the search date.

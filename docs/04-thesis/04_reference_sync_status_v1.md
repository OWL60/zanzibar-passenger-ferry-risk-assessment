# Reference sync status (v1)

**Run date:** 30 December 2026. **Source of record:** `references/library.bib` (42 entries). **Verifiers:** OpenAlex REST API and Semantic Scholar Graph API; Zotero (local API at http://localhost:23119/api/users/0), compared by DOI.

Every DOI in the bibliography was resolved in both external indexes and the returned metadata was compared field by field with the entry: title (0.90 similarity), author family names (count and order), year, venue, volume, issue and first page. A one-year difference is recorded as `info` because it is the normal online-first versus issue-date shift; every other difference is a `warning`, and a disagreement raised by only one index while the other confirms the entry on the same field is downgraded to `info`. A field a source leaves empty is never treated as a disagreement. The bibliography itself is not modified by this check.

## Summary

| Measure | Count |
| --- | --- |
| Entries checked | 42 |
| Resolved in OpenAlex | 42 |
| Resolved in Semantic Scholar | 42 |
| Resolved in both external indexes | 42 |
| Present in Zotero | 15 (local API at http://localhost:23119/api/users/0) |
| Verdict: verified | 32 |
| Verdict: verified with notes | 8 |
| Verdict: disputed | 2 |
| Verdict: unverified | 0 |

## Disagreements

| # | Citation key | Field | Severity | Source | library.bib | Source value |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | kikuruzo2024 | authors | warning | openalex | kikuruzo; meli | kikuruzo |
| 2 | kikuruzo2024 | year | warning | openalex | 2024 | 2026 |
| 3 | kikuruzo2024 | authors | warning | semantic_scholar | kikuruzo; meli | kikuruzo |
| 4 | kikuruzo2024 | year | warning | semantic_scholar | 2024 | 2026 |
| 5 | li2023 | year | info | openalex | 2023 | 2022 |
| 6 | li2023 | year | info | semantic_scholar | 2023 | 2022 |
| 7 | rawson2023 | year | info | openalex | 2023 | 2022 |
| 8 | rawson2023 | year | info | semantic_scholar | 2023 | 2022 |
| 9 | worldwideferrysafetyassociation2016 | authors | warning | openalex | association; golden; weisbrod; association | golden; weisbrod |
| 10 | worldwideferrysafetyassociation2016 | authors | warning | semantic_scholar | association; golden; weisbrod; association | golden; weisbrod |
| 11 | worldwideferrysafetyassociation2016 | pages | info | semantic_scholar | 17 | 2 |
| 12 | hsu2022 | authors | info | semantic_scholar | hsu; chen; huynh; lin | hsu; chen; nguyen; lin |
| 13 | sunardi2026 | authors | info | semantic_scholar | sunardi; nurwahyudy; sulkhany; supomo; asmara | sunardi; nurwahyudi; sulkhany; supomo; asmara |
| 14 | wang2020 | authors | info | openalex | wang; boulougouris; theotokatos; priftis; shi; dahle; tolo | wang; boulougouris; priftis; shi; dahle; tolo |
| 15 | wang2021 | year | info | openalex | 2021 | 2020 |
| 16 | zhang2022 | authors | info | semantic_scholar | zhang; xiong; lin | zhang; zou; lin |
| 17 | cao2026 | year | info | openalex | 2026 | 2025 |
| 18 | cao2026 | year | info | semantic_scholar | 2026 | 2025 |

## Per-entry status

| # | Citation key | DOI | OpenAlex | Semantic Scholar | Zotero | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | baig2024 | 10.33175/mtr.2024.268911 | yes | yes | yes | verified |
| 2 | baig2024a | 10.1080/18366503.2024.2354558 | yes | yes | yes | verified |
| 3 | brandt2024 | 10.1016/j.trd.2024.104388 | yes | yes | yes | verified |
| 4 | feng2024 | 10.1016/j.tre.2024.103647 | yes | yes | yes | verified |
| 5 | hassel2011 | 10.1016/j.aap.2011.05.027 | yes | yes | yes | verified |
| 6 | hebbar2022 | 10.21677/rep0123 | yes | yes | yes | verified |
| 7 | kikuruzo2024 | 10.56201/rjpst.v7.no3.2024.pg14.32 | yes | yes | yes | disputed |
| 8 | kretschmann2020 | 10.1186/s41072-020-00071-1 | yes | yes | yes | verified |
| 9 | li2023 | 10.1016/j.ress.2022.108938 | yes | yes | yes | verified_with_notes |
| 10 | lin2025 | 10.1016/j.engappai.2025.110959 | yes | yes | yes | verified |
| 11 | paltrinieri2019 | 10.1016/j.ssci.2019.06.001 | yes | yes | yes | verified |
| 12 | rawson2023 | 10.1080/01441647.2022.2036864 | yes | yes | yes | verified_with_notes |
| 13 | said2026 | 10.3390/app162110740 | yes | yes | yes | verified |
| 14 | sajib2025 | 10.1016/j.jsasus.2025.05.002 | yes | yes | yes | verified |
| 15 | worldwideferrysafetyassociation2016 | 10.5038/2375-0901.19.1.2 | yes | yes | yes | disputed |
| 16 | eliopoulou2023 | 10.3390/jmse11020410 | yes | yes | no | verified |
| 17 | ugurlu2018 | 10.1016/j.oceaneng.2018.04.086 | yes | yes | no | verified |
| 18 | hsu2022 | 10.3390/jmse10050700 | yes | yes | no | verified_with_notes |
| 19 | sunardi2026 | 10.18280/ijsse.160211 | yes | yes | no | verified_with_notes |
| 20 | baig2025 | 10.3390/su17219426 | yes | yes | no | verified |
| 21 | nurwahyudy2024 | 10.12716/1001.18.04.04 | yes | yes | no | verified |
| 22 | pham2024 | 10.1371/journal.pone.0309667 | yes | yes | no | verified |
| 23 | ahmadrafii2026 | 10.12962/j25481479.v11i3.10055 | yes | yes | no | verified |
| 24 | wang2020 | 10.3390/safety6030039 | yes | yes | no | verified_with_notes |
| 25 | prieto2025 | 10.3390/jmse13091688 | yes | yes | no | verified |
| 26 | tsou2025 | 10.3390/jmse13081485 | yes | yes | no | verified |
| 27 | he2021 | 10.3390/jmse9020156 | yes | yes | no | verified |
| 28 | wang2021 | 10.1016/j.ress.2020.107277 | yes | yes | no | verified_with_notes |
| 29 | fu2020 | 10.1371/journal.pone.0229211 | yes | yes | no | verified |
| 30 | shen2021 | 10.3390/jmse9101120 | yes | yes | no | verified |
| 31 | heij2018 | 10.1080/03088839.2018.1440441 | yes | yes | no | verified |
| 32 | tian2022 | 10.3390/math11010119 | yes | yes | no | verified |
| 33 | boko2025 | 10.3390/jmse13050974 | yes | yes | no | verified |
| 34 | yang2018 | 10.1016/j.tra.2018.01.033 | yes | yes | no | verified |
| 35 | boko2025a | 10.3390/jmse13030472 | yes | yes | no | verified |
| 36 | hou2022 | 10.3390/jmse10111608 | yes | yes | no | verified |
| 37 | yuan2020 | 10.3390/jmse8100746 | yes | yes | no | verified |
| 38 | zhang2022 | 10.3390/jmse10081154 | yes | yes | no | verified_with_notes |
| 39 | kim2022 | 10.1109/access.2022.3168302 | yes | yes | no | verified |
| 40 | cao2026 | 10.1016/j.ress.2025.111648 | yes | yes | no | verified_with_notes |
| 41 | tajes2024 | 10.3390/app14167239 | yes | yes | no | verified |
| 42 | vojkovic2021 | 10.3390/app112210866 | yes | yes | no | verified |

## Re-running this check

```powershell
python -m scripts.verify_references --config configs/references.yaml
python -m scripts.sync_zotero --config configs/references.yaml --plan
```

The machine-readable record of the same run is written to `outputs/reports/reference_verification_v1.json` (git-ignored). `python -m scripts.sync_zotero --apply` adds any missing entry to a running Zotero client, which needs a local API key.

# zanzibar-passenger-ferry-risk-assessment

**Data-Constrained Risk Assessment for Passenger Ferry Operations in Tanzania: An Interpretable
Machine-Learning Framework and a Zanzibar Case Study.**

MMEM research project, Dar es Salaam Maritime Institute (DMI), Tanzania.

## Status

**Infrastructure establishment — pre-M2.** The repository layout, governance rules and Python
project configuration are in place. No analysis code implements a model yet.

> No ZMA data has been received. **Data availability must not be assumed**: the study is
> explicitly *data-constrained*, and the feasibility of the modelling phase depends on the
> written data inventory produced under the data-sharing agreement (milestone M2).
> See `AGENTS.md` §1.3 for the timeline.

## Purpose

The study estimates **risk propensity and relative priority** for passenger ferry operations from
Zanzibar Port (Malindi/Mtoni), principally the Dar es Salaam (Kivukoni)–Unguja corridor and the
Unguja–Pemba routes. It follows the IMO Formal Safety Assessment sequence — hazard
identification, risk analysis, risk control options — in four phases:

1. factor identification (FSA-consistent risk-factor taxonomy);
2. ZMA data request, audit and extraction;
3. model development, validation and benchmarking (interpretable ML on inspection outcomes);
4. sensitivity analysis, interpretation and risk-control recommendations.

It is **not** an accident investigation, a stability study, a real-time prediction system, an
evaluation of individual blame, or a voyage-level accident-frequency model.

## Where things live

| Location | Purpose |
| --- | --- |
| `docs/` | **Academic writing.** Numbered 00-admin → 01-proposal → 02-ethics → 03-data-sharing → 04-thesis → 05-manuscript → 06-policy-brief → 07-defence. |
| `references/` | Literature: `library.bib` and per-source notes in `notes/`. |
| `src/ferry_risk/` | **Technical project.** The importable analysis package (`data`, `features`, `models`, `scoring`, `reporting`). |
| `configs/`, `notebooks/`, `scripts/`, `tests/` | Model specifications, exploration, pipeline entrypoints, pytest suite. |
| `data/`, `outputs/` | **Git-ignored.** Confidential inputs and generated outputs. |

`AGENTS.md` is the governing document for this repository and wins over this README.

## Method (high level)

Interpretable supervised learning on vessel–inspection events, benchmarked against the published
literature. Guarantees that are enforced in review: predictors limited to what was recorded at
inspection time; preprocessing inside a scikit-learn `Pipeline` so it refits in every fold;
cross-validation **grouped by vessel**; **nested** CV for any headline score; an events-per-variable
check (≥ 10 EPV) and multicollinearity screen before modelling; calibration curve and Brier score
reported alongside AUC-ROC, PR-AUC, sensitivity, specificity, balanced accuracy and F1 with
bootstrap confidence intervals; SHAP and permutation importance for interpretation; robustness
via leave-one-vessel-out and alternative specifications. Deep learning is deliberately excluded.

## Data confidentiality

The ZMA records are confidential and covered by a data-sharing agreement. `data/` and `outputs/`
are git-ignored; only `data/README.md` is tracked. Raw records must never be committed, printed or
pasted anywhere, vessels and operators are pseudonymised (`V001`, `OP001`, …), the mapping key
lives outside the repository, and no external AI service, API or cloud notebook may access the
data. Read `AGENTS.md` §2.1 and `data/README.md` before working with it.

## Environment

```powershell
python -m venv .venv                  # Python 3.12 or 3.14
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python -m pytest -q                   # tests (run without real data)
python -m ruff check .                # lint
python -m ruff format --check .       # format check
```

If a dependency cannot resolve on Python 3.14, build the venv on 3.12:
`py -3.12 -m venv .venv`. Do not substitute another library.

## Licence

MIT for the code (see `LICENSE`). The thesis text and manuscripts are a separate question and are
not yet licensed — see `AGENTS.md` §9.


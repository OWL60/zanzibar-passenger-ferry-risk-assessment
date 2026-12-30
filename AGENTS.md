# AGENTS.md

Guidance for AI coding agents (Cline, Copilot, Claude Code, etc.) working in this repository.

This repository is **both a research project and a software project**. Read the governance rules in
[Non-negotiable rules](#2-non-negotiable-rules) before creating, moving, or editing any file.

---

## 1. Research context

| Item | Value |
| --- | --- |
| Institution | Dar es Salaam Maritime Institute (DMI), Tanzania |
| Programme | Master of Marine Engineering Management (MMEM) |
| Candidate | Abdulrahim Muhammad Hassan |
| Registration No. | DSM/MMEM/25/004815 |
| Research supervisor | Dr. Michael M. Matonya |
| Repository owner | OWL60 |
| Licence | MIT for the **software** only (see `LICENSE`). Copyright in the thesis text, figures and manuscripts is a separate question and is not yet decided — see §9. |

**Working title (from the concept note):**
*Data-Constrained Risk Assessment for Passenger Ferry Operations in Tanzania: An Interpretable
Machine-Learning Framework and a Zanzibar Case Study.*

**Authoritative source of truth:** `docs/01-proposal/Concept_Note_MMEM_Matonya.docx` and its
rendered `.pdf`. The concept note is the authoritative source for the research scope and
methodology; this file only restates it for working purposes. When the two disagree on scope or
method, **the concept note wins** — flag the conflict rather than silently "fixing" either one.
Do not edit or regenerate either concept-note file. They were relocated to
`docs/01-proposal/` during infrastructure setup and must not be moved again.

### 1.1 What the study does

A quantitative, single-embedded-case study of passenger ferries operating from **Zanzibar Port**
(Malindi/Mtoni), principally the Dar es Salaam (Kivukoni)–Unguja corridor and the Unguja–Pemba
routes. The design follows the **IMO Formal Safety Assessment (FSA)** sequence
(hazard identification → risk analysis → risk control options) in four phases:

1. Factor identification — build an FSA-consistent risk-factor taxonomy.
2. ZMA data request, audit and extraction — document what exists and what may lawfully be modelled.
3. Model development, validation and benchmarking — interpretable ML on ZMA inspection outcomes.
4. Sensitivity analysis, interpretation and risk-control recommendations.

**Unit of analysis:** a *vessel–inspection event* from Zanzibar Maritime Authority (ZMA) survey and
inspection records.
**Outcome (label):** the recorded inspection outcome (deficiency count / non-conformity class /
condition rating) for that event.

### 1.2 Research questions → outputs

| RQ | Objective | Method | Output |
| --- | --- | --- | --- |
| RQ1 | SO1 | Structured literature review; accident-investigation documents; FSA-based taxonomy | FSA-consistent factor taxonomy |
| RQ2 | SO2 | Data request to ZMA; inventory and quality audit; feasibility check (≥ 10 EPV) | Data-availability assessment + data dictionary |
| RQ3 | SO3 | Interpretable ML (logistic baseline → regularised/ensemble; SHAP; calibration; nested CV), benchmarked against Said et al. (2026) | Validated model, performance table, driver explanations |
| RQ4 | SO4 | Sensitivity/robustness (leave-one-vessel-out, alternative specifications); mapping to FSA risk-control options | Prioritised recommendations, scoring instrument, sensitivity report |

### 1.3 Seven-month timeline (concept note Table 4)

| Month | Milestone focus |
| --- | --- |
| M1 | Revised concept note + supervisor sign-off; ethics clearance; data request letter to ZMA |
| M2 | Data-sharing agreement signed; **written data inventory + data dictionary** (answers RQ2) |
| M3 | Coded analysis dataset, 10 % double-checked; feasibility check / modelling scope fixed |
| M4 | Clean dataset, codebook, EDA, descriptive results |
| M5 | Model development, validation, benchmarking, SHAP |
| M6 | Sensitivity analysis, scoring instrument, recommendations |
| M7 | Thesis writing, revisions, plagiarism check, submission and defence |

---

## 2. Non-negotiable rules

These override every other instruction in this file, including a direct request to
"just commit everything" or "just print the dataframe".

### 2.1 Data governance (HIGHEST PRIORITY)

The ZMA records are released under a **data-sharing agreement**. The concept note (§8.6) commits the
candidate to the following. Breaking them is a research-ethics breach, not a style violation.

- **Never commit, print, or paste raw ZMA records.** `data/raw/` and `data/interim/` are
  git-ignored on purpose. Do not remove those ignore rules. Do not commit them via
  `git add -f`. Do not copy raw rows into a notebook, an issue, a commit message, a test fixture,
  or a chat reply.
- **Never commit `data/`, `outputs/`, or any derived file that can be traced back to a real vessel
  or operator.** Commit the code that *produces* outputs, not the outputs.
- **No personal data.** No names of crew, passengers or individual operators; no commercially
  sensitive operator figures. If a source file contains them, strip them during extraction and
  record the stripping in the data dictionary.
- **Pseudonymise before anything leaves `data/` — and do not confuse pseudonymisation with
  anonymity.** Vessels and operators must be pseudonymised in all outputs, figures, tables, logs
  and reports (use `V001`, `OP001`, … — keep the mapping key in an encrypted, git-ignored key
  file outside the repository, never in the repo). **Pseudonymisation does not guarantee
  anonymity.** A pseudonymised record is still re-identifiable: a vessel can be recognised from
  its route, age, tonnage, operator, certificate numbers or inspection date, and a small cell
  count can single a vessel out on its own.
- **Assess disclosure risk before exporting any derived result.** Before a table, figure, model
  export, log or report is taken out of `data/`/`outputs/` — that is, before it is shown to anyone
  beyond the candidate and supervisor, submitted, published or attached to a message — check it
  for: cell counts small enough to identify a vessel or operator (apply a minimum cell-size or
  aggregation rule), unique combinations of quasi-identifiers, free text carried over from the
  source records, and residual re-identifiability through the mapping key. Record the assessment
  and its outcome alongside the result. If a residual re-identification risk cannot be removed by
  aggregation, do not release that result.
- **Purpose limitation — no external AI, API or cloud processing.** Data may only be used for this
  study. **No external AI service, LLM, API, cloud notebook** (Colab, Kaggle, Binder, Codespaces,
  …), **online plotting or reporting tool, or third-party upload** may access confidential ZMA
  data — not as a file, not as pasted rows, not as a sample, not as a screenshot. All processing
  runs locally on this machine. This binds AI coding agents in particular: read the data only
  through code you write and run locally, and never echo raw rows into a chat reply, a tool call
  argument or a prompt.
- **Agent configuration — enforce at OS level, not with agent-side filters alone.** A
  `.clineignore` reduces accidental file loading and context indexing, but it is *not* a security
  boundary: an explicit file reference, a shell command or a tool-call argument can bypass it. The
  control that actually prevents cloud-model access to confidential data is one of: (a) running the
  agent under a separate OS user account that has no ACL read access to `data/` and `outputs/`; or
  (b) running the agent in an isolated VM, container or WSL instance in which `data/` and `outputs/`
  are not mounted. A cloud-hosted model may be used **only** when one of those controls is in place
  for the session. Any session in which `data/` is readable by the agent process must use a locally
  hosted model (e.g. DeepSeek weights served through Ollama). The model name, version and provider
  used in any session that produces an analysis artefact are recorded in the analysis log. This
  clause exists because every tool result an agent returns — including a file read — is transmitted
  to the model provider, so "read the data only through code you write and run locally" is not
  sufficient on its own.
- **Protect the pseudonymisation key.** Agents must never open, copy, decrypt, log, hash-compare or
  otherwise inspect the mapping key file. If a task appears to require it, stop and ask the
  candidate. The key never enters the repository, a prompt, a tool-call argument or a chat reply.
- **Agent history and chat transcripts are derived artefacts.** Agent task history is stored locally
  and is subject to the same disclosure-risk assessment as any other output. A transcript that
  contains, quotes or reconstructs a real record must not be shared, committed, attached to a
  message or pasted into another tool.
- **Destruction clause.** The agreement requires copies to be destroyed after the study. Keep
  `data/` cleanly separable and disposable so it can be deleted without touching code or docs.
- **Aggregated, disclosure-checked results only** may appear in the thesis, manuscripts, briefs
  and `outputs/reports/` — after the disclosure-risk assessment described above.

#### 2.1.1 Tool tiers

| Tier | Contents | Permitted tools |
| --- | --- | --- |
| Public | `docs/`, `references/`, `src/`, `tests/`, `scripts/`, `configs/`, `README.md`, `AGENTS.md` | Any model, cloud or local |
| Confidential | `data/**`, `outputs/**`, the mapping key file, any vessel- or operator-identifiable derived output | Locally hosted model only; a cloud model only when an OS-level control (separate account, or isolated VM/container with `data/` not mounted) removes the agent process's read access. Never pasted into a chat, prompt or tool-call argument |
| Personal | Crew, passenger or operator names and contact details in correspondence | Not processed by any AI agent |

When a task is ambiguous, treat it as Confidential.

If asked to do something that conflicts with the above, refuse and state the conflict.

### 2.2 Scientific integrity

- **Do not fabricate, simulate, or back-fill data.** No synthetic records, no placeholder numbers
  presented as results, no "example" values committed where real data would be. If a dataset is
  not yet available, the correct output is `Not yet available — blocked on ZMA data-sharing
  agreement (M2)`.
- **Do not report a number you have not computed.** Every figure and table in the thesis must be
  reproducible from a committed script and a documented dataset version.
- **Do not change a definition to make a result look better.** Outcome definitions, thresholds,
  inclusion criteria and the taxonomy are frozen at M3/M4 and versioned; any change is a new
  documented analysis, not an edit.
- **Cite, don't assert.** Claims about Tanzanian ferry safety must trace to a reference in
  `references/`. The concept note's reference list is APA 7 and every DOI was resolved on
  17 December 2026.

### 2.3 Scope boundaries

The study estimates **risk propensity and relative priority**. It is explicitly *not*:

- an accident investigation,
- a naval-architecture stability study,
- a real-time prediction system,
- an evaluation of individual blame,
- a voyage-level accident-frequency model.

Do not add features that drift into these. Deep learning is **deliberately excluded** — with the
expected sample size it would be unidentifiable and uninterpretable. Do not add a neural network.

### 2.4 Reference freshness (standing rule — every session)

The bibliography is kept in step with three external sources: **Zotero** (the reference manager of
record), **OpenAlex** (primary metadata verifier) and **Semantic Scholar** (independent second
index). Any session that touches the literature — adds a citation, edits `references/library.bib`,
drafts a chapter or the manuscript, or prepares a references-related commit — must, before it
finishes:

1. Run both scripts through their thin entrypoints:
   `python -m scripts.verify_references --config configs/references.yaml` and then
   `python -m scripts.sync_zotero --config configs/references.yaml --plan`.
   Both are public-tier calls (published bibliographic metadata plus a local Zotero). They must
   never touch `data/`, and no ZMA content may be sent to either index.
2. Confirm the dated report `docs/04-thesis/04_reference_sync_status_v1.md` is current. **That
   report is the tracking record** for reference work: the run is regenerated in place with a new
   date, and a superseded copy goes to `archive/` (§6.1). Development progress on the reference
   tooling is recorded there and in `references/README.md` — not in a scratch file.
3. Report the outcome in the session summary — verified / verified-with-notes / disputed /
   unverified, plus the Zotero present-versus-missing count — so drift between sessions is visible.

Hard limits:

- **Never let a script rewrite `references/library.bib`.** Its keys are cited from the thesis text,
  so a verified discrepancy is a decision for the candidate, recorded in the status report, not an
  automatic edit.
- **Never store an API key or a token.** `SEMANTIC_SCHOLAR_API_KEY`, `ZOTERO_LOCAL_API_KEY` and
  `REFERENCE_MAILTO` come from the environment only; `configs/references.yaml` references them as
  `${VAR}` and contains no absolute path.
- **Never treat one index as authoritative.** An entry is verified when OpenAlex **and** Semantic
  Scholar both agree with it; a warning from one index that the other contradicts is recorded as a
  note, not hidden.
- **Never present a cached or partial run as a fresh verification.** If an endpoint is unreachable
  or rate-limited, say so and record the run as partial. The response cache lives in
  `outputs/reports/` (git-ignored) and must be deleted after any parser change.
- A disputed entry that cannot be resolved from the indexes stays disputed: do not "fix" it to make
  the report read clean (§2.2).

---

## 3. Repository layout

The repository holds both **research artefacts** (`docs/`) and **the analysis project**
(`src/`, `notebooks/`, `tests/`). They are kept strictly apart: documents are prose, code is code,
and neither leaks into the other.

```text
zanzibar-passenger-ferry-risk-assessment/
├── AGENTS.md                      # this file
├── README.md                      # short orientation + status
├── LICENSE                        # MIT (code)
├── CITATION.cff                   # how to cite the thesis / dataset
├── requirements.txt               # pinned analysis stack
├── pyproject.toml                 # package + tool config (ruff, pytest)
├── .gitignore
├── .clineignore                   # agent precaution, not a boundary (AGENTS.md §2.1)
├── .editorconfig
│
├── docs/                          # RESEARCH — written deliverables (tracked)
│   ├── 00-admin/                  # registration, forms, meeting notes, sign-offs
│   ├── 01-proposal/               # Concept_Note_MMEM_Matonya.docx / .pdf
│   ├── 02-ethics/                 # ethics clearance application + approval
│   ├── 03-data-sharing/           # ZMA request letter, DSA, correspondence
│   ├── 04-thesis/                 # chapter drafts, appendix, final PDF
│   ├── 05-manuscript/             # conference/journal manuscript
│   ├── 06-policy-brief/           # brief for ZMA / TASAC
│   └── 07-defence/                # slides, examiner replies
│
├── references/                    # literature (tracked, no data)
│   ├── library.bib                # BibTeX exported from the reference manager
│   ├── README.md                  # reference-management workflow, rules, last-run status
│   └── notes/                     # one note per source: <author><year>-<slug>.md
│
├── data/                          # GIT-IGNORED — ZMA records live here
│   ├── README.md                  # what belongs here; NEVER commit contents
│   ├── raw/                       # exactly as received from ZMA (read-only)
│   ├── interim/                   # partially extracted / coded
│   ├── processed/                 # analysis dataset v1, v2, …
│   └── external/                  # published comparators (open access only)
│
├── src/ferry_risk/                # importable Python package (tracked)
│   ├── __init__.py
│   ├── config.py                  # paths, seed, thresholds, label definition
│   ├── data/                      # inventory, audit, extraction, validation
│   ├── features/                  # FSA taxonomy + feature engineering
│   ├── models/                    # train, evaluate, interpret, sensitivity
│   ├── references/                # bibliography verification: OpenAlex, Semantic Scholar, Zotero
│   ├── scoring/                   # vessel risk-scoring instrument
│   └── reporting/                 # figures + tables writer
│
├── configs/                       # YAML: model specs, sensitivity scenarios
├── notebooks/                     # numbered, phase-aligned exploratory only
├── scripts/                       # thin CLI entrypoints, one per pipeline step
├── outputs/                       # GIT-IGNORED — generated figures/tables/models
│   ├── figures/
│   ├── tables/
│   ├── models/
│   └── reports/                   # derived, anonymised only
│
├── tests/                         # pytest — runs with no real data
└── archive/                       # superseded versions, kept but out of the way
```

### 3.1 Why this shape

- `docs/` + `references/` = the **research**. `src/` + `notebooks/` + `tests/` = the **project**.
  The split answers "where do I put a document?" and "where do I put code?" unambiguously.
- `docs/` is numbered so it sorts in the order a thesis is actually produced
  (admin → proposal → ethics → data-sharing → thesis → manuscript → brief → defence).
- `data/` and `outputs/` are separated because one is **confidential input** and the other is
  **derived output**. Both are git-ignored; only `src/` and `scripts/` can rebuild the second
  from the first.
- `data/README.md` is the only tracked file in `data/` — it documents the rules for humans who
  do not read this AGENTS.md.

### 3.2 Directory rules

- One purpose per directory. If a file does not fit an existing directory, propose a new one in an
  issue/PR description instead of dumping it at the root.
- **Never** add files to the repository root except the ones listed above.
- Superseded documents go to `archive/`, not to a `v2/` folder beside the original.
- `data/raw/` is treated as **read-only source material** — never edit in place; write to
  `data/interim/` or `data/processed/`.

---

## 4. Environment and commands

Target interpreter: **Python 3.14** on Windows (PowerShell). The stack the concept note commits to
(§8.1) is `pandas`, `scikit-learn` and `SHAP`; the current machine also has `numpy`, `matplotlib`
and `python-docx`.

### 4.1 Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If a dependency has no wheel for Python 3.14, create the venv on 3.12 instead and say so in the
commit message — do not silently swap a library for another one. The fallback interpreter is
`py -3.12` (see §9, open issue 2). The current pins resolve to wheels on 3.14, so the fallback is
not expected to be needed — re-check with
`pip install --dry-run --only-binary=:all: -r requirements.txt` before switching.

### 4.2 Common tasks

```powershell
python -m pytest -q                                          # run tests
python -m ruff check .                                       # lint
python -m ruff format .                                      # format
python -m scripts.build_dataset --config configs/base.yaml   # one pipeline step
python -m scripts.verify_references --config configs/references.yaml   # verify library.bib (OpenAlex + Semantic Scholar)
python -m scripts.sync_zotero --config configs/references.yaml --plan  # what Zotero is missing
jupyter lab notebooks/                                       # exploration
Select-String -Path .clineignore -Pattern '^data/|^outputs/'           # check the precaution file still lists the confidential paths
```

Pipeline steps always run through a thin script in `scripts/`, never by executing a notebook
top-to-bottom. Notebooks are for reading, not for producing committed results.

### 4.3 Reproducibility

- **Seed every stochastic component** and record the seed in `configs/`.
- **Pin versions** in `requirements.txt`. A result table is only valid for the pinned versions.
- **Path handling** goes through `ferry_risk.config` (`pathlib.Path`). No hard-coded absolute
  paths, no `D:\...` anywhere in a tracked file.
- Every committed figure/table must regenerate with one command from `requirements.txt` plus the
  documented dataset version.

---

## 5. Coding conventions

### 5.1 General

- Python only — do not introduce R, MATLAB or Julia files into this repository.
- Type hints on public functions; docstrings in NumPy style stating **units** and **permitted
  range** (the data dictionary requires a permitted range for every variable).
- `pandas` for tabular work; use explicit dtypes and `category` for categorical factors.
- Keep functions small and single-purpose. `src/ferry_risk/**` must not print to stdout — return
  values and let `scripts/` log.
- No global mutable state. No dataframe at module scope.
- Formatting and linting are handled by `ruff`; do not reformat unrelated code in the same change.

### 5.2 Leakage and validation rules (enforced in review)

These come straight from the concept note (§8.3–8.5) and are the most common way an analysis like
this goes wrong:

- **Predictors are restricted to what was recorded at inspection time.** Any field captured after,
  or during, the inspection outcome is a leak — reject it.
- **Never fit preprocessing on the full dataset.** Imputation, encoding and scaling live inside a
  scikit-learn `Pipeline` so they refit inside every CV fold.
- **Grouped cross-validation by vessel** whenever the same vessel appears in several inspection
  events. Splitting one vessel across train and test is not allowed.
- **Nested cross-validation** — inner loop for hyper-parameter tuning, outer loop for performance
  estimation. A single flat CV score is not an acceptable headline result.
- **Report the events-per-variable check (≥ 10 EPV)** and multicollinearity (VIF) before modelling.
  If either fails, the documented fallback is the parsimonious specification, not a bigger model.
- **Calibration is part of the result, not an afterthought** — report the calibration curve and
  Brier score alongside AUC-ROC, PR-AUC, sensitivity, specificity, balanced accuracy and F1, with
  bootstrap confidence intervals.
- **Class imbalance** is handled by a documented strategy (e.g. `class_weight`) and reported; never
  by silently oversampling before the split.

### 5.3 Interpretation

- Logistic models → odds ratios. Ensembles → SHAP values and permutation importance.
- Report **direction and magnitude**, and compare qualitatively against the literature and against
  Said et al. (2026) (baseline serious-accident probability 72.40 %; improper loading as the
  dominant contributor; 54.83 % with all five root risks removed).
- Benchmarks are compared **on interpretation, not on identical metrics** — the expert-Bayesian
  benchmark and the FSA-style additive weighted score do not estimate the same quantity as a
  supervised classifier. Do not put their numbers in one column as if they were comparable.
- Robustness means agreement across specifications. Only factors and priorities that survive
  leave-one-vessel-out, alternative outcome definitions, alternative model specifications and
  (where records permit) temporal validation may be reported as robust.

### 5.4 Testing

- Tests must run **without access to real ZMA data**. Build synthetic fixtures in
  `tests/fixtures/` that mirror the *schema* (column names, dtypes, allowed categories) but contain
  no real records.
- Any bug fixed in the pipeline gets a regression test.
- `tests/` is the one place synthetic data is legitimate — label it clearly as synthetic in the
  fixture docstring.

---

## 6. Naming and documentation conventions

### 6.1 Files

| Kind | Convention | Example |
| --- | --- | --- |
| Python module | `snake_case.py` | `build_dataset.py` |
| Notebook | `NN-phase-topic.ipynb` | `03-data-audit.ipynb` |
| Config | `snake_case.yaml` | `logistic_elasticnet.yaml` |
| Table output | `tNN_slug.csv` | `t04_model_performance.csv` |
| Figure output | `fNN_slug.png` | `f03_calibration_curve.png` |
| Literature note | `<author><year>-<slug>.md` | `said2026-fuzzy-bayesian.md` |
| Document draft | `NN_topic_vN` in `docs/<section>/` | `docs/04-thesis/03_methodology_v2.docx` |

**Versioning documents.** A draft keeps its `_vN` suffix only while it is current. When a new
version supersedes it, the superseded file moves to `archive/`, mirroring the `docs/` sub-folder it
came from. Do not leave `_v1` and `_v2` side by side in `docs/`.

Number figures and tables **by the order they appear in the thesis**; keep that numbering stable
across rebuilds.

### 6.2 Identifiers

- Vessel IDs: `V001`, `V002`, … Operator IDs: `OP001`, … Inspection events: `IE-<vessel>-<seq>`.
- These are pseudonyms. The mapping to real vessel names is confidential and lives only in the
  encrypted key file outside the repository.

### 6.3 Prose

- British spelling (`organisation`, `modelling`, `labelled`) — matches the concept note.
- Cite in APA 7. Every new citation gets an entry in `references/library.bib` in the same change.
- Do not paraphrase a source into a claim it does not make. Mark uncertain statements as uncertain.

---

## 7. Git conventions

- Branch from `main`; keep `main` always runnable.
- Commit messages: imperative mood, one logical change each. Reference the research phase, e.g.
  `data: add inspection-outcome schema validator (M3)`.
- **Before every commit, run `git status --short` and confirm no file under `data/` or `outputs/`
  is staged.** If one is, unstage it with `git restore --staged <path>`.
- Never `git add -f` a git-ignored path. Never rewrite history on `main`.
- **Never run a command that deletes ignored paths.** `git clean -xdf`, `git clean -fdX`,
  `git clean -fX` and `rm -rf` on a directory containing ignored files destroy `data/` and
  `outputs/`. `data/raw/` is irreplaceable source material. If a clean seems genuinely required,
  stop and ask the candidate.
- Large binaries: the concept note PDF (~730 KB) is acceptable to track. Anything larger — model
  pickles, exported datasets, scanned records — does not belong in git; keep it in `outputs/`
  (ignored) and record its hash in the report instead.

---

## 8. Definition of done

A change is complete when:

- [ ] No confidential, vessel-identifiable or personal data appears anywhere in the diff
- [ ] Any result leaving `data/`/`outputs/` has a recorded disclosure-risk assessment
      (AGENTS.md §2.1), and the assessment outcome is noted alongside the result
- [ ] `python -m ruff check .` and `python -m ruff format --check .` pass
- [ ] `python -m pytest -q` passes
- [ ] New columns/variables are reflected in the data dictionary
- [ ] New citations are in `references/library.bib`
- [ ] Reference freshness re-checked per §2.4: `verify_references` and `sync_zotero --plan` run,
      `docs/04-thesis/04_reference_sync_status_v1.md` current, outcome reported
- [ ] New figures/tables regenerate from a script, and filenames follow §6.1
- [ ] No leakage introduced: predictors still recorded at inspection time, preprocessing still
      inside the CV pipeline, CV still grouped by vessel
- [ ] Any assumption or limitation introduced by the change is written down, not left implicit

---

## 9. Known open issues

Tracked here so an agent does not "rediscover" them and so nobody assumes they are resolved:

### Open

1. **No licence statement for the thesis text.** `LICENSE` grants MIT over the **software** only
   (© 2026 OWL60). Copyright in the written thesis, its figures and any manuscript is a **separate
   question** and is undecided (typically © the candidate, or a CC-BY licence). The two are
   independent decisions: MIT over the code grants nothing over the thesis prose, and vice versa.
   Decide before the thesis is deposited, then record it in `CITATION.cff` and the relevant
   `docs/` folder.
2. **Analysis stack not installed.** The pins in `requirements.txt` (`pandas`, `scikit-learn`,
   `shap`, `scipy`, `statsmodels`, `pytest`, `jupyter`, `ruff`) are not installed on the working
   machine; only `numpy`, `matplotlib`, `python-docx`, `PyYAML` and `pymupdf` are present. Build
   `.venv` per §4.1. Python 3.12 is the fallback interpreter if 3.14 cannot resolve the pins.
3. **Git ownership mismatch.** The repository is owned by `BUILTIN/Administrators` while the
   working user is `computer house`, so git refuses with "dubious ownership" until
   `git config --global --add safe.directory <path>` is set. That entry is currently present on
   this machine. It is a local workaround, not a fix — normalising the directory ownership is the
   real remedy and has not been done.
4. **ZMA data not received.** No data has arrived, and availability must not be assumed. `data/`
   holds only its `README.md`. Milestone M2 (written data inventory + data dictionary) is the gate
   for the modelling phase.
5. **`CITATION.cff` carries unresolved metadata.** No DOI, release date, ORCID iD or thesis-deposit
   identifier exists yet; each is marked `TODO` in the file rather than guessed. The ZMA dataset is
   confidential and must never be listed there as an available dataset.
6. **Zotero library is behind `library.bib`, and two entries are disputed.** The last verification
   run (30 December 2026, `docs/04-thesis/04_reference_sync_status_v1.md`) resolved all 42 DOIs in
   both OpenAlex and Semantic Scholar but found:
   `kikuruzo2024` — both indexes report 2026 and one author, the entry says 2024 and two authors;
   `worldwideferrysafetyassociation2016` — the corporate author is listed twice in `library.bib`.
   Zotero holds 15 of the 42 entries; the other 27 are added by
   `python -m scripts.sync_zotero --apply`, which needs a local API key (`ZOTERO_LOCAL_API_KEY`) and
   Zotero running. Until then `--check` exits non-zero by design.

### Resolved during infrastructure establishment

- The concept note now lives in `docs/01-proposal/` and is tracked (it was untracked in the root).
  The relocation is final; do not move the files again.
- `.gitignore` gained research-data rules: `data/*` with an exception only for `data/README.md`,
  `outputs/*`, key/credential patterns, binary export formats and local caches. The stock Python
  template entries were preserved.
- `requirements.txt`, `pyproject.toml`, `.editorconfig`, `CITATION.cff` and a root `README.md`
  exist, and the `src/ferry_risk/` package skeleton plus `tests/` are in place.

### Note
- Worktree and git should always remains clean
# references/

Literature for the thesis. **Public tier** (AGENTS.md §2.1): published bibliographic metadata
only, no ZMA data.

| Path | What it is |
| --- | --- |
| `library.bib` | Bibliography that carries the citation keys used in the thesis (`said2026`, `baig2024`, …). 42 entries. |
| `notes/` | One note per source: `<author><year>-<slug>.md`. |

## Reference management workflow

Three sources are kept in step by two scripts. None of them edits `library.bib`.

| Source | Role |
| --- | --- |
| **Zotero** (desktop, 11.0) | Reference manager of record. Compared by DOI. |
| **OpenAlex** | Search database of record for the literature matrix; primary metadata verifier (no key needed). |
| **Semantic Scholar** | Independent second index confirming every DOI resolves to the same paper (`SEMANTIC_SCHOLAR_API_KEY` optional). |

```powershell
python -m scripts.verify_references --config configs/references.yaml   # verify every DOI
python -m scripts.sync_zotero --config configs/references.yaml --plan  # what Zotero is missing
python -m scripts.sync_zotero --config configs/references.yaml --apply # add it (needs a key)
```

`verify_references` writes the dated report `docs/04-thesis/04_reference_sync_status_v1.md` and a
machine-readable record in `outputs/reports/` (git-ignored). `sync_zotero` writes
`outputs/reports/zotero_sync_plan_v1.json`.

**Standing rule (AGENTS.md §2.4).** Every session that touches the literature runs both commands
and leaves the dated status report current — it is the tracking record for reference work. A run
that changes nothing is still reported, so drift between sessions stays visible.

### Rules

- **`library.bib` is the citation-key source of record.** Keys are cited from the thesis text, so
  no script rewrites the file. A verified discrepancy is a decision for the candidate, recorded in
  the status report, not an automatic edit.
- **Zotero is read, not guessed.** Reads use the Zotero local API
  (`http://localhost:23119/api`, Zotero running, *Settings → Advanced → "Allow other applications
  on this computer to communicate with Zotero"*). When Zotero is closed the tool falls back to a
  read-only copy of `zotero.sqlite`.
- **Writes need a local API key.** Zotero 10+ requires a key granted through its confirmation
  dialog; set the variable named by `zotero.api_key_env` in `configs/references.yaml`
  (`ZOTERO_LOCAL_API_KEY`). The key is never stored in the repository.
- **Secrets stay in the environment.** `configs/references.yaml` supports `${VAR}` and
  `${VAR:-default}` and contains no absolute path.
- **What counts as a disagreement** is defined in `ferry_risk.references.reconcile`: title ≥ 0.90
  similarity, author family names in count and order, venue ≥ 0.85, exact volume/issue/first page,
  and a one-year shift as `info` (online-first versus issue date). A warning raised by one index
  while the other confirms the entry is downgraded to `info`.

### Status at last run (30 December 2026)

- 42 of 42 DOIs resolved in both OpenAlex and Semantic Scholar; 0 unverified.
- Verdicts: 32 verified, 8 verified with notes, **2 disputed** — see the status report for
  `kikuruzo2024` (year 2024 versus 2026, two authors versus one) and
  `worldwideferrysafetyassociation2016` (the corporate author is listed twice in `library.bib`).
- Zotero holds 15 of the 42 entries; 27 are missing. `--apply` adds them once a local API key is
  configured.

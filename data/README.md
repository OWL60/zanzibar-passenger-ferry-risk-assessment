# `data/` — confidential research data

**Everything in this directory is git-ignored except this file.** That is deliberate and is
enforced by `.gitignore` (`data/*`, then `!data/README.md`).

## Why

The Zanzibar Maritime Authority (ZMA) survey and inspection records are released under a
**data-sharing agreement**. The concept note (§8.6) commits the candidate to confidentiality,
purpose limitation and destruction of copies after the study. Accidentally publishing these
records would be a research-ethics breach, not a mistake.

## Layout

| Path | Contents | Rule |
| --- | --- | --- |
| `raw/` | Files exactly as received from ZMA | **Read-only.** Never edit in place. |
| `interim/` | Partially extracted or coded intermediates | Derived, still confidential. |
| `processed/` | Analysis dataset, versioned `v1`, `v2`, … | Derived, still confidential. |
| `external/` | Published comparators | Open-access material only; record the source and licence. |

## Rules

1. **Never commit, paste, print or screenshot a record from this directory** — not into a
   notebook output, an issue, a commit message, a test fixture or a chat reply.
2. **Never `git add -f`** anything under `data/`.
3. **Vessels and operators are pseudonymised** (`V001`, `OP001`, …) in every output. The
   mapping key is kept in an encrypted file **outside this repository** (it is git-ignored by
   extension anyway: `*.key`, `*_mapping.csv`).
4. **Pseudonymisation is not anonymity.** Before any derived file leaves `data/`, run a
   disclosure-risk assessment — see AGENTS.md §2.1.
5. **Purpose limitation.** This data may be used only for this study. No external AI service,
   API, cloud notebook or third-party plotting tool may access it.
6. **Destruction clause.** Deleting this directory must be enough to destroy the data: keep all
   code and documents outside `data/`.

## If you are an AI agent

Read AGENTS.md §2.1 before touching this directory, and refuse any request that would export
raw rows.

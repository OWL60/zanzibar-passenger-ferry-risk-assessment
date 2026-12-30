"""Reference management: verify ``references/library.bib`` and keep Zotero in step.

The subpackage answers one question — *does the bibliography still match the
published record?* — from three independent sources:

``openalex``
    the search database of record for the literature matrix;
``semantic_scholar``
    an independent index used to confirm each DOI resolves to the same paper;
``zotero``
    the reference manager of record, compared by DOI and able to receive the
    entries it is missing.

Nothing here reads ZMA data: references are published metadata and belong to the
public tier of AGENTS.md §2.1.
"""

from __future__ import annotations

from ferry_risk.references.bibtex import parse_bibtex, read_bibtex, write_bibtex
from ferry_risk.references.models import Mismatch, Observation, RecordResult, Reference
from ferry_risk.references.reconcile import compare, verify
from ferry_risk.references.report import render_status_report
from ferry_risk.references.settings import ReferenceSettings, load_settings

__all__ = [
    "Mismatch",
    "Observation",
    "RecordResult",
    "Reference",
    "ReferenceSettings",
    "compare",
    "load_settings",
    "parse_bibtex",
    "read_bibtex",
    "render_status_report",
    "verify",
    "write_bibtex",
]

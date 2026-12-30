"""Tests for metadata normalisation and reconciliation.

All values are synthetic: invented titles, names and DOIs used to exercise the
comparison rules. No real record appears here, and nothing touches the network.
"""

from __future__ import annotations

from ferry_risk.references.models import Observation, Reference
from ferry_risk.references.normalise import (
    families_match,
    family_name,
    normalise_doi,
    normalise_pages,
    normalise_text,
    title_similarity,
)
from ferry_risk.references.reconcile import compare, verify
from ferry_risk.references.report import render_status_report

BIB = Reference(
    key="synthetic2024",
    entry_type="article",
    fields={
        "title": "Synthetic {{Case}} Study of Ferry Risk",
        "author": "Example, Ada and Sample, Ben",
        "date": "2024-02-21",
        "journaltitle": "Journal of Synthetic Examples \\& Tests",
        "volume": "6",
        "number": "3",
        "pages": "496--525",
        "doi": "10.9999/synthetic.2024.001",
    },
)

AGREEING = Observation(
    source="openalex",
    status="matched",
    title="Synthetic case study of ferry risk",
    year=2024,
    container="Journal of Synthetic Examples & Tests",
    volume="6",
    issue="3",
    first_page="496",
    last_page="525",
    authors=("example", "sample"),
)


def test_normalise_doi_strips_resolver_prefixes() -> None:
    assert normalise_doi("https://doi.org/10.9999/SYN.001") == "10.9999/syn.001"
    assert normalise_doi("doi:10.9999/syn.001") == "10.9999/syn.001"
    assert normalise_doi(None) == ""


def test_title_similarity_ignores_case_and_punctuation() -> None:
    assert title_similarity("Ferry risk: a case study", "Ferry Risk — A Case Study") > 0.95
    assert title_similarity("Ferry risk", "Inland water transport") < 0.5


def test_normalise_text_strips_latex_and_accents() -> None:
    assert normalise_text("Reliability Engineering \\& System Safety") == (
        "reliability engineering system safety"
    )
    assert normalise_text("Asbjørnslett") == "asbjornslett"


def test_normalise_pages_handles_ranges_and_article_numbers() -> None:
    assert normalise_pages("496--525") == ("496", "525")
    assert normalise_pages("268911") == ("268911", "")


def test_family_name_tolerates_different_name_forms() -> None:
    assert family_name("Example, Ada") == "example"
    assert family_name("Ada Example") == "example"
    assert family_name("E. Example") == "example"
    assert family_name("Ada Example Jr.") == "example"


def test_families_match_covers_particles_but_not_typos() -> None:
    assert families_match("van de velden", "velden")
    assert families_match("maceiras tajes", "maceiras")
    assert not families_match("nurwahyudy", "nurwahyudi")
    assert not families_match("li", "ali")


def test_agreeing_observation_produces_no_mismatch() -> None:
    assert compare(BIB, AGREEING) == []


def test_title_difference_is_a_warning() -> None:
    other = Observation(
        source="openalex",
        status="matched",
        title="An entirely different paper about inland shipping",
        year=2024,
    )
    fields = [mismatch.field for mismatch in compare(BIB, other)]
    assert "title" in fields
    assert all(mismatch.severity == "warning" for mismatch in compare(BIB, other))


def test_one_year_shift_is_info_and_two_years_is_warning() -> None:
    near = Observation(source="openalex", status="matched", year=2023)
    far = Observation(source="openalex", status="matched", year=2022)
    assert compare(BIB, near)[0].severity == "info"
    assert compare(BIB, far)[0].severity == "warning"


def test_empty_source_fields_are_never_disagreements() -> None:
    sparse = Observation(source="openalex", status="matched", title="Synthetic case study of ferry risk")
    assert compare(BIB, sparse) == []


def test_single_source_warning_is_downgraded_when_another_confirms() -> None:
    disagreeing = Observation(
        source="semantic_scholar",
        status="matched",
        title="Synthetic case study of ferry risk",
        year=2024,
        container="Journal of Synthetic Examples & Tests",
        volume="6",
        issue="3",
        first_page="497",
        authors=("example", "sample"),
    )
    result = verify(BIB, {"openalex": AGREEING, "semantic_scholar": disagreeing})
    pages = [mismatch for mismatch in result.mismatches if mismatch.field == "pages"]
    assert pages and pages[0].severity == "info"
    assert result.verdict == "verified_with_notes"


def test_two_sources_disagreeing_keeps_the_warning() -> None:
    first = Observation(source="openalex", status="matched", year=2026)
    second = Observation(source="semantic_scholar", status="matched", year=2026)
    result = verify(BIB, {"openalex": first, "semantic_scholar": second})
    assert result.verdict == "disputed"


def test_unresolved_doi_is_unverified() -> None:
    missing = Observation(source="openalex", status="not_found", detail="HTTP 404")
    result = verify(BIB, {"openalex": missing, "semantic_scholar": missing})
    assert result.verdict == "unverified"
    assert result.mismatches == ()


def test_report_lists_the_measured_counts() -> None:
    result = verify(BIB, {"openalex": AGREEING})
    report = render_status_report(
        [result],
        run_date="30 December 2026",
        bib_name="references/library.bib",
        zotero_origin="test library",
        zotero_dois={BIB.doi},
    )
    assert "# Reference sync status (v1)" in report
    assert "| Entries checked | 1 |" in report
    assert "| Verdict: verified | 1 |" in report
    assert "synthetic2024" in report
    assert report.endswith("\n")

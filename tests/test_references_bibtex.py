"""Tests for the BibTeX reader and writer used by the reference tools.

Every fixture here is **synthetic**: invented keys, authors and DOIs, shaped to
mirror what ``references/library.bib`` actually contains (brace-protected title
words, LaTeX escapes, en-dash page ranges, a ``@report`` beside the articles).
No real record appears in this file.
"""

from __future__ import annotations

import tempfile
from pathlib import Path

from ferry_risk.references.bibtex import (
    format_bibtex,
    parse_bibtex,
    read_bibtex,
    write_bibtex,
)
from ferry_risk.references.models import Reference

SYNTHETIC_BIB = """@article{synthetic2024,
  title = {Synthetic {{Case}} Study of Ferry Risk},
  author = {Example, Ada and Sample, Ben},
  date = {2024-02-21},
  journaltitle = {Journal of Synthetic Examples \\& Tests},
  volume = {6},
  number = {3},
  pages = {496--525},
  doi = {https://doi.org/10.9999/synthetic.2024.001},
  abstract = {A synthetic abstract, with a balanced { group } inside it.}
}

@report{synthetic2022,
  title = {Synthetic Report on Ferry Safety},
  author = {Example, Ada},
  date = {2022-01-01},
  doi = {10.9999/synthetic.rep.002}
}

@comment{synthetic_comment, note = {ignored block}}
"""


def test_parse_reads_every_entry_and_skips_comment_blocks() -> None:
    entries = parse_bibtex(SYNTHETIC_BIB)
    assert [entry.key for entry in entries] == ["synthetic2024", "synthetic2022"]
    assert [entry.entry_type for entry in entries] == ["article", "report"]


def test_parse_handles_braces_escapes_and_ranges() -> None:
    entry = parse_bibtex(SYNTHETIC_BIB)[0]
    assert entry.title == "Synthetic {{Case}} Study of Ferry Risk"
    assert entry.container == "Journal of Synthetic Examples \\& Tests"
    assert entry.pages == ("496", "525")
    assert entry.year == 2024


def test_reference_exposes_derived_fields() -> None:
    entry = parse_bibtex(SYNTHETIC_BIB)[0]
    assert entry.doi == "10.9999/synthetic.2024.001"
    assert entry.volume == "6"
    assert entry.issue == "3"
    assert entry.author_families == ("example", "sample")


def test_report_entry_has_no_container() -> None:
    entry = parse_bibtex(SYNTHETIC_BIB)[1]
    assert entry.container == ""
    assert entry.pages == ("", "")


def test_format_round_trips_fields() -> None:
    original = parse_bibtex(SYNTHETIC_BIB)[0]
    rendered = format_bibtex(original)
    again = parse_bibtex(rendered)[0]
    assert again.key == original.key
    assert again.entry_type == original.entry_type
    assert again.fields == original.fields


def test_unbalanced_braces_raise() -> None:
    broken = "@article{synthetic2024,\n  title = {Never closed,\n  doi = {10.9999/x}\n"
    try:
        parse_bibtex(broken)
    except ValueError as error:  # noqa: PERF203 - the raise is the assertion
        assert "synthetic2024" in str(error)
    else:
        raise AssertionError("parse_bibtex accepted an unbalanced entry")


def test_write_then_read_round_trips() -> None:
    entries = parse_bibtex(SYNTHETIC_BIB)
    with tempfile.TemporaryDirectory() as temporary:
        destination = Path(temporary) / "synthetic.bib"
        write_bibtex(entries, destination)
        assert read_bibtex(destination) == entries
        assert destination.read_text(encoding="utf-8").endswith("\n")


def test_reference_to_dict_reports_summary_fields() -> None:
    entry = Reference(
        key="synthetic2024",
        entry_type="article",
        fields={"title": "Synthetic Title", "doi": "10.9999/synthetic.001", "date": "2024"},
    )
    summary = entry.to_dict()
    assert summary["doi"] == "10.9999/synthetic.001"
    assert summary["year"] == 2024
    assert summary["author_count"] == 0

"""Reconcile ``references/library.bib`` against external metadata sources.

The comparison is deliberately tolerant: bibliographic sources differ in
surface form, and a verification tool that cries wolf is a tool nobody runs.
The rules are therefore explicit and few:

* titles must agree to a similarity of at least 0.90 after normalisation;
* author family names must agree in number and in order, allowing a particle
  one source keeps and another drops;
* a one-year difference is reported as ``info`` because it is the normal
  online-first versus issue-date shift, and anything larger as a ``warning``;
* venue names must agree to 0.85; volume, issue and first page must agree
  exactly after normalisation.

A field the source leaves empty is never treated as a disagreement. A ``warning``
raised by one index while another index confirms the entry on the same field is
downgraded to ``info``: the disagreement then reflects a single source's data,
not the bibliography.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import replace

from ferry_risk.references.models import Mismatch, Observation, RecordResult, Reference
from ferry_risk.references.normalise import (
    families_match,
    normalise_text,
    strip_latex,
    title_similarity,
)

__all__ = ["SOURCE_ORDER", "TITLE_THRESHOLD", "VENUE_THRESHOLD", "compare", "verify"]

#: Minimum title similarity for agreement, in ``[0, 1]``.
TITLE_THRESHOLD = 0.90
#: Minimum venue similarity for agreement, in ``[0, 1]``.
VENUE_THRESHOLD = 0.85
#: Source order used when several sources report on the same entry.
SOURCE_ORDER = ("openalex", "semantic_scholar", "zotero")

_Detector = Callable[[Reference, Observation], "Mismatch | None"]


def compare(reference: Reference, observation: Observation) -> list[Mismatch]:
    """Compare one bibliography entry with one observation.

    Parameters
    ----------
    reference : Reference
        Entry from ``references/library.bib``.
    observation : Observation
        Metadata returned by one source.

    Returns
    -------
    list of Mismatch
        Disagreements in report order (title, authors, year, venue, volume,
        issue, pages). Empty when the observation did not match the DOI, or when
        every compared field agrees.
    """
    if not observation.matched:
        return []
    detectors: tuple[_Detector, ...] = (
        _compare_title,
        _compare_authors,
        _compare_year,
        _compare_container,
        _compare_volume,
        _compare_issue,
        _compare_pages,
    )
    found: list[Mismatch] = []
    for detector in detectors:
        mismatch = detector(reference, observation)
        if mismatch is not None:
            found.append(mismatch)
    return found


def verify(reference: Reference, observations: Mapping[str, Observation]) -> RecordResult:
    """Verify one bibliography entry against every available source.

    Parameters
    ----------
    reference : Reference
        Entry from ``references/library.bib``.
    observations : mapping of str to Observation
        Observations keyed by source name; absent sources are simply absent.

    Returns
    -------
    RecordResult
        The entry, its observations ordered by :data:`SOURCE_ORDER`, and every
        disagreement found.
    """
    ordered = {name: observations[name] for name in SOURCE_ORDER if name in observations}
    ordered |= {
        name: observation for name, observation in observations.items() if name not in ordered
    }
    per_source = {name: compare(reference, observation) for name, observation in ordered.items()}
    mismatches: list[Mismatch] = []
    for found in per_source.values():
        for mismatch in found:
            if mismatch.severity == "warning" and _corroborated(ordered, per_source, mismatch):
                mismatch = replace(mismatch, severity="info")
            mismatches.append(mismatch)
    return RecordResult(reference=reference, observations=ordered, mismatches=tuple(mismatches))


#: Whether an observation carries a value for a field, i.e. can corroborate it.
_HAS_VALUE: dict[str, Callable[[Observation], bool]] = {
    "title": lambda observation: bool(observation.title),
    "authors": lambda observation: bool(observation.authors),
    "year": lambda observation: observation.year is not None,
    "container": lambda observation: bool(observation.container),
    "volume": lambda observation: bool(observation.volume),
    "issue": lambda observation: bool(observation.issue),
    "pages": lambda observation: bool(observation.first_page),
}


def _corroborated(
    observations: Mapping[str, Observation],
    per_source: Mapping[str, list[Mismatch]],
    mismatch: Mismatch,
) -> bool:
    """Whether another source confirms the bibliography on the mismatched field.

    Parameters
    ----------
    observations : mapping of str to Observation
        Every observation for the entry.
    per_source : mapping of str to list of Mismatch
        The mismatches each source produced, from :func:`compare`.
    mismatch : Mismatch
        The disagreement being judged.

    Returns
    -------
    bool
        ``True`` when at least one other matched source carries a value for the
        field and did not disagree on it.
    """
    for name, observation in observations.items():
        if name == mismatch.source or not observation.matched:
            continue
        if not _HAS_VALUE[mismatch.field](observation):
            continue
        if not any(found.field == mismatch.field for found in per_source.get(name, [])):
            return True
    return False


def _compare_title(reference: Reference, observation: Observation) -> Mismatch | None:
    """Flag a title that differs beyond the similarity threshold."""
    if not observation.title:
        return None
    if title_similarity(reference.title, observation.title) >= TITLE_THRESHOLD:
        return None
    return _mismatch(
        "title", "warning", strip_latex(reference.title), observation.title, observation
    )


def _compare_authors(reference: Reference, observation: Observation) -> Mismatch | None:
    """Flag an author list that differs in length or in people."""
    if not observation.authors:
        return None
    ours, theirs = reference.author_families, observation.authors
    same_length = len(ours) == len(theirs)
    same_people = same_length and all(
        families_match(mine, other) for mine, other in zip(ours, theirs, strict=True)
    )
    if same_people:
        return None
    return _mismatch("authors", "warning", "; ".join(ours), "; ".join(theirs), observation)


def _compare_year(reference: Reference, observation: Observation) -> Mismatch | None:
    """Flag a year difference; a one-year shift is informative, not a fault."""
    if observation.year is None or reference.year is None:
        return None
    difference = abs(observation.year - reference.year)
    if difference == 0:
        return None
    severity = "info" if difference == 1 else "warning"
    return _mismatch("year", severity, str(reference.year), str(observation.year), observation)


def _compare_container(reference: Reference, observation: Observation) -> Mismatch | None:
    """Flag a journal or venue name that differs beyond the threshold."""
    if not observation.container or not reference.container:
        return None
    if title_similarity(reference.container, observation.container) >= VENUE_THRESHOLD:
        return None
    return _mismatch(
        "container",
        "warning",
        strip_latex(reference.container),
        observation.container,
        observation,
    )


def _compare_volume(reference: Reference, observation: Observation) -> Mismatch | None:
    """Flag a volume number that disagrees."""
    if not observation.volume or not reference.volume:
        return None
    if normalise_text(reference.volume) == normalise_text(observation.volume):
        return None
    return _mismatch("volume", "warning", reference.volume, observation.volume, observation)


def _compare_issue(reference: Reference, observation: Observation) -> Mismatch | None:
    """Flag an issue number that disagrees."""
    if not observation.issue or not reference.issue:
        return None
    if normalise_text(reference.issue) == normalise_text(observation.issue):
        return None
    return _mismatch("issue", "warning", reference.issue, observation.issue, observation)


def _compare_pages(reference: Reference, observation: Observation) -> Mismatch | None:
    """Flag a first page that disagrees and is not covered by an agreed range."""
    ours_first, ours_last = reference.pages
    theirs = observation.first_page
    if not ours_first or not theirs:
        return None
    if normalise_text(ours_first) == normalise_text(theirs):
        return None
    if ours_last and observation.last_page and ours_last == observation.last_page:
        return None
    return _mismatch("pages", "warning", ours_first, theirs, observation)


def _mismatch(
    field_name: str,
    severity: str,
    bib_value: str,
    other_value: str,
    observation: Observation,
) -> Mismatch:
    """Build a :class:`Mismatch` attributed to the observation's source."""
    return Mismatch(
        field=field_name,
        severity=severity,
        bib_value=bib_value,
        other_value=other_value,
        source=observation.source,
    )

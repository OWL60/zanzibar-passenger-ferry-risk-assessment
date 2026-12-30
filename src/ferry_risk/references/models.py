"""Data types shared by the reference clients and the reconciliation step.

The types are plain dataclasses: they serialise to JSON with ``to_dict`` so that
a verification run leaves a machine-readable record beside the human-readable
report.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ferry_risk.references.normalise import (
    family_names,
    normalise_doi,
    normalise_pages,
    parse_year,
)

__all__ = [
    "COMPARED_FIELDS",
    "Mismatch",
    "Observation",
    "RecordResult",
    "Reference",
]

#: Field names a comparison may report on, in report order.
COMPARED_FIELDS = (
    "title",
    "authors",
    "year",
    "container",
    "volume",
    "issue",
    "pages",
)


@dataclass(frozen=True, slots=True)
class Reference:
    """One entry of ``references/library.bib``.

    Parameters
    ----------
    key : str
        BibTeX citation key, for example ``said2026``. Non-empty, unique in the
        library, 1-64 characters in the current file.
    entry_type : str
        Lower-cased BibTeX entry type, for example ``article`` or ``report``.
    fields : dict of str to str
        Raw BibTeX field values keyed by lower-cased field name.
    """

    key: str
    entry_type: str
    fields: dict[str, str] = field(default_factory=dict)

    def get(self, name: str, default: str = "") -> str:
        """Return a raw field value.

        Parameters
        ----------
        name : str
            BibTeX field name, case-insensitive.
        default : str
            Value returned when the field is absent.

        Returns
        -------
        str
            The field value exactly as it appears in the file.
        """
        return self.fields.get(name.lower(), default)

    @property
    def doi(self) -> str:
        """Normalised DOI, or an empty string when the entry has none."""
        return normalise_doi(self.fields.get("doi"))

    @property
    def title(self) -> str:
        """Raw ``title`` field value."""
        return self.get("title")

    @property
    def author_field(self) -> str:
        """Raw ``author`` field value."""
        return self.get("author")

    @property
    def author_families(self) -> tuple[str, ...]:
        """Normalised family names of the authors, in citation order."""
        return family_names(self.author_field)

    @property
    def year(self) -> int | None:
        """Year parsed from ``date`` when present, otherwise from ``year``."""
        return parse_year(self.get("date")) or parse_year(self.get("year"))

    @property
    def container(self) -> str:
        """Venue: ``journaltitle``, else ``booktitle``, else ``institution``."""
        return self.get("journaltitle") or self.get("booktitle") or self.get("institution")

    @property
    def volume(self) -> str:
        """Raw ``volume`` field value."""
        return self.get("volume")

    @property
    def issue(self) -> str:
        """Raw ``number`` field value, which carries the journal issue."""
        return self.get("number")

    @property
    def pages(self) -> tuple[str, str]:
        """``(first, last)`` page numbers parsed from the ``pages`` field."""
        return normalise_pages(self.get("pages"))

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serialisable summary of the entry.

        Returns
        -------
        dict
            Key, entry type, DOI, title, year, container, volume, issue, first
            and last page and the author count.
        """
        first, last = self.pages
        return {
            "key": self.key,
            "entry_type": self.entry_type,
            "doi": self.doi,
            "title": self.title,
            "year": self.year,
            "container": self.container,
            "volume": self.volume,
            "issue": self.issue,
            "first_page": first,
            "last_page": last,
            "author_count": len(self.author_families),
        }


@dataclass(frozen=True, slots=True)
class Observation:
    """What one external source says about a DOI.

    Parameters
    ----------
    source : str
        ``openalex``, ``semantic_scholar`` or ``zotero``.
    status : str
        ``matched`` when the source returned the record, ``not_found`` when it
        answered HTTP 404, or ``error`` for a transport failure or an unexpected
        payload.
    title : str
        Record title as the source reports it.
    year : int or None
        Publication year as the source reports it.
    container : str
        Journal or venue name.
    volume, issue : str
        Volume and issue numbers as text.
    first_page, last_page : str
        First and last page, or the article number in ``first_page``.
    authors : tuple of str
        Normalised family names, in source order.
    detail : str
        Transport note; empty for a clean response.
    """

    source: str
    status: str
    title: str = ""
    year: int | None = None
    container: str = ""
    volume: str = ""
    issue: str = ""
    first_page: str = ""
    last_page: str = ""
    authors: tuple[str, ...] = ()
    detail: str = ""

    @property
    def matched(self) -> bool:
        """Whether the source resolved the DOI."""
        return self.status == "matched"

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serialisable summary of the observation.

        Returns
        -------
        dict
            Every field, with ``authors`` as a list and ``matched`` alongside.
        """
        return {
            "source": self.source,
            "status": self.status,
            "matched": self.matched,
            "title": self.title,
            "year": self.year,
            "container": self.container,
            "volume": self.volume,
            "issue": self.issue,
            "first_page": self.first_page,
            "last_page": self.last_page,
            "authors": list(self.authors),
            "detail": self.detail,
        }

    @staticmethod
    def from_dict(payload: dict[str, Any]) -> Observation:
        """Rebuild an observation from :meth:`to_dict` output.

        Parameters
        ----------
        payload : dict
            Mapping with at least ``source`` and ``status``.

        Returns
        -------
        Observation
            The reconstructed record; absent keys fall back to the defaults.
        """
        return Observation(
            source=str(payload.get("source", "")),
            status=str(payload.get("status", "error")),
            title=str(payload.get("title", "")),
            year=payload.get("year"),
            container=str(payload.get("container", "")),
            volume=str(payload.get("volume", "")),
            issue=str(payload.get("issue", "")),
            first_page=str(payload.get("first_page", "")),
            last_page=str(payload.get("last_page", "")),
            authors=tuple(payload.get("authors") or ()),
            detail=str(payload.get("detail", "")),
        )


@dataclass(frozen=True, slots=True)
class Mismatch:
    """One disagreement between ``library.bib`` and an external source.

    Parameters
    ----------
    field : str
        One of :data:`COMPARED_FIELDS`.
    severity : str
        ``info`` for a benign, expected difference such as a one-year
        online-first versus issue-date shift; ``warning`` when the difference
        needs an editor's eye.
    bib_value : str
        Value carried by ``library.bib``.
    other_value : str
        Value reported by the external source.
    source : str
        Source that disagrees.
    """

    field: str
    severity: str
    bib_value: str
    other_value: str
    source: str

    def to_dict(self) -> dict[str, str]:
        """Return a JSON-serialisable mapping of the mismatch."""
        return {
            "field": self.field,
            "severity": self.severity,
            "bib_value": self.bib_value,
            "other_value": self.other_value,
            "source": self.source,
        }


@dataclass(frozen=True, slots=True)
class RecordResult:
    """The verification outcome for one bibliography entry.

    Parameters
    ----------
    reference : Reference
        The entry that was verified.
    observations : dict of str to Observation
        One observation per source, keyed by source name.
    mismatches : tuple of Mismatch
        Disagreements found against any matched source, in field order.
    """

    reference: Reference
    observations: dict[str, Observation] = field(default_factory=dict)
    mismatches: tuple[Mismatch, ...] = ()

    @property
    def verdict(self) -> str:
        """Verification verdict.

        Returns
        -------
        str
            ``unverified`` when no source resolved the DOI, ``disputed`` when a
            source disagrees on a field, ``verified_with_notes`` when the only
            differences are benign, otherwise ``verified``.
        """
        if not any(observation.matched for observation in self.observations.values()):
            return "unverified"
        severities = {mismatch.severity for mismatch in self.mismatches}
        if "warning" in severities:
            return "disputed"
        if "info" in severities:
            return "verified_with_notes"
        return "verified"

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serialisable record of the verification.

        Returns
        -------
        dict
            The reference summary, the verdict, the per-source observations and
            the mismatches.
        """
        return {
            "reference": self.reference.to_dict(),
            "verdict": self.verdict,
            "observations": {
                name: observation.to_dict() for name, observation in self.observations.items()
            },
            "mismatches": [mismatch.to_dict() for mismatch in self.mismatches],
        }

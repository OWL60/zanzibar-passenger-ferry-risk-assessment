"""Semantic Scholar Graph API client used to verify ``references/library.bib``.

Semantic Scholar is the independent second verifier: it indexes the same DOIs
through a different corpus, so a record that resolves in both OpenAlex and
Semantic Scholar with the same title is very unlikely to be a wrong DOI. An API
key is optional; without one the public endpoint is rate-limited to a handful of
requests per second, which the caller spaces out.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ferry_risk.references.http import JsonHttpTransport, TransportError
from ferry_risk.references.models import Observation
from ferry_risk.references.normalise import family_name, normalise_doi, normalise_pages

__all__ = ["SemanticScholarClient"]

#: Fields requested from the Graph API; ``externalIds`` carries the DOI back.
_DEFAULT_FIELDS = "title,year,venue,journal,externalIds,authors,publicationDate,citationCount"


def _split_volume_issue(value: str) -> tuple[str, str]:
    """Split Semantic Scholar's ``journal.volume`` into volume and issue.

    The field sometimes carries both, as ``"43 6"`` for volume 43 issue 6. The
    bibliography stores them separately, so the pair is split here rather than
    reported as a spurious volume disagreement.

    Parameters
    ----------
    value : str
        Raw ``journal.volume``, for example ``"43 6"`` or ``"11"``.

    Returns
    -------
    tuple of (str, str)
        ``(volume, issue)``; ``issue`` is empty when only a volume was given.
    """
    parts = value.replace(",", " ").split()
    if len(parts) == 2 and all(part.isdigit() for part in parts):
        return (parts[0], parts[1])
    return (value.strip(), "")


@dataclass(frozen=True, slots=True)
class SemanticScholarClient:
    """Look up DOIs in Semantic Scholar.

    Parameters
    ----------
    transport : JsonHttpTransport
        Shared HTTP client; inject a stub in tests.
    base_url : str
        API root, normally ``https://api.semanticscholar.org/graph/v1``.
    fields : str
        Comma-separated field list sent with every request.
    api_key : str
        Optional API key, sent as the ``x-api-key`` header. Empty means the
        public, unauthenticated endpoint.
    """

    transport: JsonHttpTransport
    base_url: str = "https://api.semanticscholar.org/graph/v1"
    fields: str = _DEFAULT_FIELDS
    api_key: str = ""

    def _headers(self) -> dict[str, str]:
        return {"x-api-key": self.api_key} if self.api_key else {}

    def fetch(self, doi: str) -> Observation:
        """Fetch the Semantic Scholar record for one DOI.

        Parameters
        ----------
        doi : str
            DOI to resolve.

        Returns
        -------
        Observation
            ``matched`` with parsed metadata, ``not_found`` on HTTP 404, or
            ``error`` when the request or payload failed.
        """
        url = f"{self.base_url.rstrip('/')}/paper/DOI:{normalise_doi(doi)}?fields={self.fields}"
        try:
            result = self.transport.get_json(url, headers=self._headers())
        except TransportError as exc:
            return Observation(source="semantic_scholar", status="error", detail=str(exc))
        if result.status == 404:
            return Observation(source="semantic_scholar", status="not_found", detail="HTTP 404")
        if not result.ok:
            return Observation(
                source="semantic_scholar",
                status="error",
                detail=result.detail or f"HTTP {result.status}",
            )
        return self._parse(result.body)

    def _parse(self, payload: Any) -> Observation:
        """Convert a Semantic Scholar paper payload into an observation."""
        if not isinstance(payload, dict):
            return Observation(source="semantic_scholar", status="error", detail="unexpected payload")
        journal = payload.get("journal") or {}
        pages = str(journal.get("pages") or "")
        first, last = normalise_pages(pages) if pages else ("", "")
        volume, issue = _split_volume_issue(str(journal.get("volume") or ""))
        year = payload.get("year")
        return Observation(
            source="semantic_scholar",
            status="matched",
            title=str(payload.get("title") or ""),
            year=int(year) if year else None,
            container=str(payload.get("venue") or journal.get("name") or ""),
            volume=volume,
            issue=issue,
            first_page=first,
            last_page=last,
            authors=tuple(
                name
                for name in (
                    family_name(str(author.get("name") or ""))
                    for author in payload.get("authors") or []
                )
                if name
            ),
        )

"""OpenAlex client used to verify ``references/library.bib``.

OpenAlex is the search database of record for the literature matrix (see
``docs/04-thesis/03_literature_search_log_v1.md``), so it is also the primary
metadata verifier. Its API needs no key; a contact address (``mailto``) places
the request in the polite pool.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ferry_risk.references.http import JsonHttpTransport, TransportError
from ferry_risk.references.models import Observation
from ferry_risk.references.normalise import family_name, normalise_doi, normalise_pages

__all__ = ["OpenAlexClient"]

#: Fields requested from ``/works``; keeps the response small and stable.
_SELECT = (
    "id,doi,title,display_name,publication_year,authorships,biblio,primary_location,cited_by_count"
)


@dataclass(frozen=True, slots=True)
class OpenAlexClient:
    """Look up a DOI in OpenAlex.

    Parameters
    ----------
    transport : JsonHttpTransport
        Shared HTTP client; inject a stub in tests.
    base_url : str
        API root, normally ``https://api.openalex.org``.
    mailto : str
        Contact address for the polite pool. An empty string is allowed; the
        request is then made without it.
    """

    transport: JsonHttpTransport
    base_url: str = "https://api.openalex.org"
    mailto: str = ""

    def url_for(self, doi: str) -> str:
        """Return the ``/works`` URL for a DOI.

        Parameters
        ----------
        doi : str
            DOI in any form accepted by :func:`normalise_doi`.

        Returns
        -------
        str
            Absolute URL, with ``mailto`` appended when configured.
        """
        url = f"{self.base_url.rstrip('/')}/works/doi:{normalise_doi(doi)}?select={_SELECT}"
        if self.mailto:
            url = f"{url}&mailto={self.mailto}"
        return url

    def fetch(self, doi: str) -> Observation:
        """Fetch the OpenAlex record for one DOI.

        Parameters
        ----------
        doi : str
            DOI to resolve.

        Returns
        -------
        Observation
            ``status='matched'`` with the parsed metadata, ``'not_found'`` on
            HTTP 404, or ``'error'`` when the request or payload failed.
        """
        try:
            result = self.transport.get_json(self.url_for(doi))
        except TransportError as exc:
            return Observation(source="openalex", status="error", detail=str(exc))
        if result.status == 404:
            return Observation(source="openalex", status="not_found", detail="HTTP 404")
        if not result.ok:
            return Observation(
                source="openalex",
                status="error",
                detail=result.detail or f"HTTP {result.status}",
            )
        return self._parse(result.body)

    def _parse(self, payload: Any) -> Observation:
        """Convert an OpenAlex work payload into an observation."""
        if not isinstance(payload, dict):
            return Observation(source="openalex", status="error", detail="unexpected payload")
        authors = tuple(
            name
            for name in (
                family_name(str((entry.get("author") or {}).get("display_name") or ""))
                for entry in payload.get("authorships") or []
            )
            if name
        )
        biblio = payload.get("biblio") or {}
        first = str(biblio.get("first_page") or "")
        last = str(biblio.get("last_page") or "")
        if first:
            parsed_first, parsed_last = normalise_pages(f"{first}-{last}" if last else first)
            first, last = parsed_first, parsed_last
        venue = ((payload.get("primary_location") or {}).get("source") or {}).get("display_name")
        year = payload.get("publication_year")
        return Observation(
            source="openalex",
            status="matched",
            title=str(payload.get("title") or payload.get("display_name") or ""),
            year=int(year) if year else None,
            container=str(venue or ""),
            volume=str(biblio.get("volume") or ""),
            issue=str(biblio.get("issue") or ""),
            first_page=first,
            last_page=last,
            authors=authors,
        )

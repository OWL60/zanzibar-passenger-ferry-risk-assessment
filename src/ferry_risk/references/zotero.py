"""Zotero access for the reference-sync step.

Zotero is the reference manager of record; ``references/library.bib`` carries the
citation keys the thesis uses. Three capabilities are needed to keep the two in
step:

1. **Read the library.** Preferred path is the Zotero local API
   (``http://localhost:23119/api``, Zotero 7+ with "Allow other applications on
   this computer to communicate with Zotero" enabled). When Zotero is closed the
   library database is read directly, read-only, from a temporary copy.
2. **Write missing items.** ``POST`` to the local API creates them in the running
   Zotero (Zotero 10+ requires a local API key granted through Zotero's
   confirmation dialog).
3. **Export.** ``?format=bib`` returns Zotero's own BibTeX export, which is the
   maintenance path once Zotero is the master list.

Nothing here writes to the repository.
"""

from __future__ import annotations

import shutil
import sqlite3
import tempfile
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from ferry_risk.references.http import JsonHttpTransport, TransportError
from ferry_risk.references.models import Observation, Reference
from ferry_risk.references.normalise import (
    family_name,
    normalise_doi,
    normalise_pages,
    parse_year,
    strip_latex,
)

__all__ = [
    "ZoteroError",
    "ZoteroItem",
    "ZoteroLocalClient",
    "ZoteroSqliteReader",
    "collect_items",
    "payload_from_reference",
    "split_author",
]

#: BibTeX entry type to Zotero item type. Unknown types fall back to ``document``.
_ZOTERO_TYPE_BY_BIBTEX = {
    "article": "journalArticle",
    "book": "book",
    "incollection": "bookSection",
    "inproceedings": "conferencePaper",
    "phdthesis": "thesis",
    "report": "report",
    "techreport": "report",
    "misc": "document",
}


class ZoteroError(RuntimeError):
    """The Zotero library could not be read or written."""


@dataclass(frozen=True, slots=True)
class ZoteroItem:
    """One top-level item of the Zotero library.

    Parameters
    ----------
    key : str
        Zotero item key, an eight-character identifier.
    item_type : str
        Zotero item type, for example ``journalArticle`` or ``report``.
    title : str
        Item title.
    doi : str
        Normalised DOI; empty when the item has none.
    date : str
        Date field as Zotero stores it, for example ``2024-02-21``.
    container : str
        ``publicationTitle`` for articles, ``institution`` for reports.
    volume, issue, pages : str
        Volume, issue and page fields as stored.
    authors : tuple of str
        Normalised family names of the item's authors, in order.
    """

    key: str
    item_type: str
    title: str
    doi: str
    date: str
    container: str
    volume: str
    issue: str
    pages: str
    authors: tuple[str, ...]

    def to_observation(self) -> Observation:
        """Return the item as an :class:`Observation` for reconciliation.

        Returns
        -------
        Observation
            A ``zotero``-sourced observation with parsed pages and year.
        """
        first, last = normalise_pages(self.pages)
        return Observation(
            source="zotero",
            status="matched",
            title=self.title,
            year=parse_year(self.date),
            container=self.container,
            volume=self.volume,
            issue=self.issue,
            first_page=first,
            last_page=last,
            authors=self.authors,
        )


def split_author(person: str) -> tuple[str, str]:
    """Split a BibTeX personal name into Zotero's family and given names.

    Parameters
    ----------
    person : str
        One name from a BibTeX ``author`` field: ``Baig, Mirza Zeeshan`` or
        ``Mirza Zeeshan Baig``.

    Returns
    -------
    tuple of (str, str)
        ``(last_name, first_name)``; either component may be an empty string.
    """
    text = strip_latex(person).strip()
    if not text:
        return ("", "")
    if "," in text:
        last, first = (part.strip() for part in text.split(",", 1))
        return (last, first)
    tokens = text.split()
    if len(tokens) == 1:
        return (tokens[0], "")
    return (" ".join(tokens[-1:]), " ".join(tokens[:-1]))


def _language(langid: str) -> str:
    """Map a BibTeX ``langid`` to the short code Zotero stores."""
    return {"english": "en", "eng": "en"}.get(langid.strip().casefold(), "")


def payload_from_reference(reference: Reference) -> dict[str, Any]:
    """Build the Zotero item payload for one bibliography entry.

    Parameters
    ----------
    reference : Reference
        Entry from ``references/library.bib``.

    Returns
    -------
    dict
        A Zotero item as accepted by ``POST /api/users/<id>/items``. Empty fields
        are omitted, and the citation key is copied to ``extra`` in the
        ``Citation Key:`` form so the link back to the thesis citation survives.
        Fields not recognised by the item type are not sent.
    """
    item_type = _ZOTERO_TYPE_BY_BIBTEX.get(reference.entry_type, "document")
    payload: dict[str, Any] = {
        "itemType": item_type,
        "title": strip_latex(reference.title),
    }

    creators = []
    for person in reference.author_field.split(" and "):
        last, first = split_author(person)
        if not last:
            continue
        if first:
            creators.append({"creatorType": "author", "firstName": first, "lastName": last})
        else:
            creators.append({"creatorType": "author", "name": last})
    if creators:
        payload["creators"] = creators

    date = reference.get("date") or (str(reference.year) if reference.year else "")
    optional = {
        "date": date,
        "DOI": reference.doi,
        "url": reference.get("url"),
        "abstractNote": strip_latex(reference.get("abstract")),
        "language": _language(reference.get("langid")),
        "libraryCatalog": "references/library.bib",
        "extra": f"Citation Key: {reference.key}",
    }
    if item_type == "journalArticle":
        optional |= {
            "publicationTitle": strip_latex(reference.container),
            "volume": reference.volume,
            "issue": reference.issue,
            "pages": strip_latex(reference.get("pages")),
            "ISSN": reference.get("issn"),
        }
    elif item_type == "report":
        optional |= {"institution": strip_latex(reference.container)}
    payload.update({key: value for key, value in optional.items() if value})
    return payload


def _item_from_data(data: dict[str, Any], key: str) -> ZoteroItem:
    """Build a :class:`ZoteroItem` from a Zotero ``data`` object."""
    authors = tuple(
        name
        for name in (
            family_name(str(creator.get("lastName") or creator.get("name") or ""))
            for creator in data.get("creators") or []
        )
        if name
    )
    return ZoteroItem(
        key=key,
        item_type=str(data.get("itemType") or ""),
        title=str(data.get("title") or ""),
        doi=normalise_doi(str(data.get("DOI") or "")),
        date=str(data.get("date") or ""),
        container=str(data.get("publicationTitle") or data.get("institution") or ""),
        volume=str(data.get("volume") or ""),
        issue=str(data.get("issue") or ""),
        pages=str(data.get("pages") or ""),
        authors=authors,
    )


@dataclass(frozen=True, slots=True)
class ZoteroLocalClient:
    """Talk to a running Zotero desktop client over its local API.

    Parameters
    ----------
    transport : JsonHttpTransport
        HTTP client. Use a short timeout: the local API answers at once or not
        at all, because Zotero is not running.
    base_url : str
        Local API root, ``http://localhost:23119/api`` by default.
    library : str
        Library path segment: ``users/0`` for the local user.
    api_key : str
        Local API key for writes. Reads need no key; empty means read-only.
    """

    transport: JsonHttpTransport
    base_url: str = "http://localhost:23119/api"
    library: str = "users/0"
    api_key: str = ""

    @property
    def library_url(self) -> str:
        """Return the URL of the configured library."""
        return f"{self.base_url.rstrip('/')}/{self.library.strip('/')}"

    def available(self) -> bool:
        """Whether a Zotero client is answering on the local API.

        Returns
        -------
        bool
            ``True`` when one top-level item can be listed.
        """
        try:
            result = self.transport.get_json(f"{self.library_url}/items/top?limit=1&format=json")
        except TransportError:
            return False
        return result.status == 200

    def fetch_items(self) -> list[ZoteroItem]:
        """Read every top-level item of the library.

        Returns
        -------
        list of ZoteroItem
            Items in the order the API returns them.

        Raises
        ------
        ZoteroError
            If the local API is unreachable or returns something unexpected.
        """
        try:
            result = self.transport.get_json(f"{self.library_url}/items/top?format=json")
        except TransportError as exc:
            raise ZoteroError(str(exc)) from exc
        if not result.ok or not isinstance(result.body, list):
            raise ZoteroError(f"local API returned HTTP {result.status}: {result.detail}")
        return [
            _item_from_data(entry.get("data") or {}, str(entry.get("key") or ""))
            for entry in result.body
            if isinstance(entry, dict)
        ]

    def export_bibtex(self) -> str:
        """Return Zotero's own BibTeX export of the library.

        Returns
        -------
        str
            BibTeX text as produced by Zotero's BibTeX translator.

        Raises
        ------
        ZoteroError
            If the export request failed.
        """
        try:
            result = self.transport.get_text(f"{self.library_url}/items/top?format=bib")
        except TransportError as exc:
            raise ZoteroError(str(exc)) from exc
        if not result.ok:
            raise ZoteroError(f"local API returned HTTP {result.status}: {result.detail}")
        return str(result.body)

    def create_items(self, payloads: list[dict[str, Any]]) -> dict[str, Any]:
        """Create items in the running Zotero library.

        Parameters
        ----------
        payloads : list of dict
            Item objects as produced by :func:`payload_from_reference`.

        Returns
        -------
        dict
            The per-item result object (``successful`` and ``unchanged`` keyed by
            index).

        Raises
        ------
        ZoteroError
            If no API key is configured, or the write was refused. Zotero 10+
            requires a key granted through its confirmation dialog; without one
            the API answers HTTP 401.
        """
        if not self.api_key:
            raise ZoteroError(
                "writing to Zotero requires a local API key: set the environment variable "
                "named by zotero.api_key_env in configs/references.yaml and grant it once "
                "in Zotero's confirmation dialog"
            )
        headers = {"Zotero-API-Key": self.api_key, "Zotero-Write-Token": uuid.uuid4().hex}
        try:
            result = self.transport.post_json(
                f"{self.library_url}/items", payloads, headers=headers
            )
        except TransportError as exc:
            raise ZoteroError(str(exc)) from exc
        if not result.ok:
            raise ZoteroError(f"local API returned HTTP {result.status}: {result.detail}")
        return result.body if isinstance(result.body, dict) else {"raw": result.body}


_ITEM_QUERY = """
select i.itemID as item_id,
       i.key as key,
       it.typeName as type_name,
       max(case when f.fieldName = 'title' then v.value end) as title,
       max(case when f.fieldName = 'DOI' then v.value end) as doi,
       max(case when f.fieldName = 'date' then v.value end) as date,
       max(case when f.fieldName = 'publicationTitle' then v.value end) as publication_title,
       max(case when f.fieldName = 'institution' then v.value end) as institution,
       max(case when f.fieldName = 'volume' then v.value end) as volume,
       max(case when f.fieldName = 'issue' then v.value end) as issue,
       max(case when f.fieldName = 'pages' then v.value end) as pages
from items i
join itemTypes it on it.itemTypeID = i.itemTypeID
left join itemData d on d.itemID = i.itemID
left join fields f on f.fieldID = d.fieldID
left join itemDataValues v on v.valueID = d.valueID
where i.itemID not in (select itemID from itemAttachments)
  and i.itemID not in (select itemID from deletedItems)
group by i.itemID
"""

_CREATOR_QUERY = """
select ic.itemID as item_id,
       c.lastName as last_name,
       c.firstName as first_name,
       c.fieldMode as field_mode
from itemCreators ic
join creators c on c.creatorID = ic.creatorID
join creatorTypes ct on ct.creatorTypeID = ic.creatorTypeID
where ct.creatorType = 'author'
order by ic.itemID, ic.orderIndex
"""


@dataclass(frozen=True, slots=True)
class ZoteroSqliteReader:
    """Read the Zotero library directly from its database file.

    Used only when Zotero is closed. The file is copied to a temporary directory
    first, so the live database and its write-ahead log are never opened for
    writing by this tool.

    Parameters
    ----------
    path : pathlib.Path
        Location of ``zotero.sqlite``, normally ``%USERPROFILE%/Zotero``.
    """

    path: Path

    def fetch_items(self) -> list[ZoteroItem]:
        """Return every top-level item in the Zotero database.

        Returns
        -------
        list of ZoteroItem
            Items with creators resolved to author family names.

        Raises
        ------
        ZoteroError
            If the database is missing or cannot be queried.
        """
        if not self.path.is_file():
            raise ZoteroError(f"Zotero database not found at {self.path}")
        with tempfile.TemporaryDirectory(prefix="zotero-read-") as temporary:
            copy = Path(temporary) / "zotero.sqlite"
            shutil.copy2(self.path, copy)
            for suffix in ("-wal", "-shm"):
                sidecar = Path(f"{self.path}{suffix}")
                if sidecar.is_file():
                    shutil.copy2(sidecar, Path(f"{copy}{suffix}"))
            try:
                connection = sqlite3.connect(f"file:{copy.as_posix()}?mode=ro", uri=True)
            except sqlite3.Error as exc:
                raise ZoteroError(f"cannot open {self.path}: {exc}") from exc
            try:
                rows = connection.execute(_ITEM_QUERY).fetchall()
                creators = connection.execute(_CREATOR_QUERY).fetchall()
            except sqlite3.Error as exc:
                raise ZoteroError(f"cannot read {self.path}: {exc}") from exc
            finally:
                connection.close()

        by_item: dict[int, list[str]] = {}
        for item_id, last_name, first_name, field_mode in creators:
            name = str(last_name or "")
            if not field_mode and not name:
                name = str(first_name or "")
            normalised = family_name(name)
            if normalised:
                by_item.setdefault(int(item_id), []).append(normalised)

        return [
            ZoteroItem(
                key=str(row[1] or ""),
                item_type=str(row[2] or ""),
                title=str(row[3] or ""),
                doi=normalise_doi(str(row[4] or "")),
                date=str(row[5] or ""),
                container=str(row[6] or row[7] or ""),
                volume=str(row[8] or ""),
                issue=str(row[9] or ""),
                pages=str(row[10] or ""),
                authors=tuple(by_item.get(int(row[0]), ())),
            )
            for row in rows
        ]


def collect_items(
    transport: JsonHttpTransport,
    *,
    api_url: str = "http://localhost:23119/api",
    library: str = "users/0",
    api_key: str = "",
    sqlite_path: Path | None = None,
    prefer: str = "auto",
) -> tuple[list[ZoteroItem], str]:
    """Return the Zotero items and a description of where they came from.

    Parameters
    ----------
    transport : JsonHttpTransport
        HTTP client used for the local API probe.
    api_url : str
        Local API root.
    library : str
        Library path segment, ``users/0`` for the local user.
    api_key : str
        Local API key; reads do not need it, but it is forwarded to the client.
    sqlite_path : pathlib.Path or None
        Database to fall back to when the local API does not answer.
    prefer : str
        ``auto`` tries the local API and then the database; ``api`` or ``sqlite``
        force one path.

    Returns
    -------
    tuple of (list of ZoteroItem, str)
        The items and a human-readable origin string for the report.

    Raises
    ------
    ZoteroError
        If the requested source is unavailable.
    """
    client = ZoteroLocalClient(
        transport=transport, base_url=api_url, library=library, api_key=api_key
    )
    if prefer in {"auto", "api"} and client.available():
        return (client.fetch_items(), f"local API at {api_url.rstrip('/')}/{library}")
    if prefer == "api":
        raise ZoteroError(
            "the Zotero local API did not answer; start Zotero and enable Settings > Advanced > "
            "'Allow other applications on this computer to communicate with Zotero'"
        )
    if sqlite_path is None:
        raise ZoteroError("no Zotero database path configured for the sqlite fallback")
    # The label reaches a tracked report, so it names the file only and never its directory.
    return (ZoteroSqliteReader(sqlite_path).fetch_items(), f"read-only copy of {sqlite_path.name}")



"""Tests for the OpenAlex, Semantic Scholar and Zotero clients.

Everything is synthetic and offline: a stub transport answers the HTTP calls, and
the Zotero database used by the SQLite reader is built in a temporary directory.
No real record appears in this file.
"""

from __future__ import annotations

import sqlite3
import tempfile
from pathlib import Path
from typing import Any

from ferry_risk.references.http import HttpResult
from ferry_risk.references.models import Reference
from ferry_risk.references.openalex import OpenAlexClient
from ferry_risk.references.semantic_scholar import SemanticScholarClient
from ferry_risk.references.zotero import (
    ZoteroError,
    ZoteroLocalClient,
    ZoteroSqliteReader,
    collect_items,
    payload_from_reference,
    split_author,
)

SYNTHETIC_DOI = "10.9999/synthetic.2024.001"

OPENALEX_WORK: dict[str, Any] = {
    "title": "Synthetic Case Study of Ferry Risk",
    "publication_year": 2024,
    "biblio": {"volume": "6", "issue": "3", "first_page": "496", "last_page": "525"},
    "primary_location": {"source": {"display_name": "Journal of Synthetic Examples & Tests"}},
    "authorships": [
        {"author": {"display_name": "Ada Example"}},
        {"author": {"display_name": "Ben Sample"}},
    ],
}

S2_PAPER: dict[str, Any] = {
    "title": "Synthetic Case Study of Ferry Risk",
    "year": 2024,
    "venue": "Journal of Synthetic Examples & Tests",
    "journal": {
        "name": "Journal of Synthetic Examples & Tests",
        "volume": "43 6",
        "pages": "496-525",
    },
    "authors": [{"name": "A. Example"}, {"name": "B. Sample"}],
}


class _StubTransport:
    """Queue of canned responses that records every request it is given."""

    def __init__(self, results: list[HttpResult]) -> None:
        self._results = list(results)
        self.calls: list[dict[str, Any]] = []

    def get_json(self, url: str, headers: dict[str, str] | None = None) -> HttpResult:
        self.calls.append({"method": "GET", "url": url, "headers": dict(headers or {})})
        return self._results.pop(0)

    def get_text(self, url: str, headers: dict[str, str] | None = None) -> HttpResult:
        return self.get_json(url, headers)

    def post_json(
        self, url: str, payload: Any, headers: dict[str, str] | None = None
    ) -> HttpResult:
        self.calls.append(
            {"method": "POST", "url": url, "headers": dict(headers or {}), "payload": payload}
        )
        return self._results.pop(0)


def test_openalex_parses_a_work() -> None:
    client = OpenAlexClient(_StubTransport([HttpResult(status=200, body=OPENALEX_WORK)]))
    observation = client.fetch(SYNTHETIC_DOI)
    assert observation.matched
    assert observation.year == 2024
    assert observation.authors == ("example", "sample")
    assert observation.first_page == "496"
    assert observation.container == "Journal of Synthetic Examples & Tests"


def test_openalex_maps_a_404_to_not_found() -> None:
    client = OpenAlexClient(_StubTransport([HttpResult(status=404, detail="HTTP 404")]))
    assert client.fetch(SYNTHETIC_DOI).status == "not_found"


def test_openalex_url_carries_the_doi_and_mailto() -> None:
    transport = _StubTransport([HttpResult(status=200, body=OPENALEX_WORK)])
    OpenAlexClient(transport, mailto="someone@example.org").fetch(SYNTHETIC_DOI)
    url = transport.calls[0]["url"]
    assert "works/doi:10.9999/synthetic.2024.001" in url
    assert "mailto=someone@example.org" in url


def test_semantic_scholar_splits_volume_and_issue() -> None:
    client = SemanticScholarClient(_StubTransport([HttpResult(status=200, body=S2_PAPER)]))
    observation = client.fetch(SYNTHETIC_DOI)
    assert (observation.volume, observation.issue) == ("43", "6")
    assert observation.authors == ("example", "sample")


def test_semantic_scholar_sends_the_api_key_when_configured() -> None:
    transport = _StubTransport([HttpResult(status=200, body=S2_PAPER)])
    SemanticScholarClient(transport, api_key="not-a-real-key").fetch(SYNTHETIC_DOI)
    assert transport.calls[0]["headers"]["x-api-key"] == "not-a-real-key"


def test_semantic_scholar_404_is_not_found() -> None:
    client = SemanticScholarClient(_StubTransport([HttpResult(status=404, detail="HTTP 404")]))
    assert client.fetch(SYNTHETIC_DOI).status == "not_found"


def test_split_author_separates_family_and_given_names() -> None:
    assert split_author("Example, Ada") == ("Example", "Ada")
    assert split_author("Ada Example") == ("Example", "Ada")
    assert split_author("Example") == ("Example", "")


def test_payload_from_reference_builds_a_zotero_item() -> None:
    reference = Reference(
        key="synthetic2024",
        entry_type="article",
        fields={
            "title": "Synthetic {{Case}} Study",
            "author": "Example, Ada and Sample, Ben",
            "date": "2024-02-21",
            "journaltitle": "Journal of Synthetic Examples \\& Tests",
            "volume": "6",
            "number": "3",
            "pages": "496--525",
            "doi": "10.9999/synthetic.2024.001",
        },
    )
    payload = payload_from_reference(reference)
    assert payload["itemType"] == "journalArticle"
    assert payload["title"] == "Synthetic Case Study"
    assert payload["creators"][0] == {
        "creatorType": "author",
        "firstName": "Ada",
        "lastName": "Example",
    }
    assert payload["extra"] == "Citation Key: synthetic2024"
    assert "institution" not in payload


def test_zotero_write_requires_an_api_key() -> None:
    client = ZoteroLocalClient(_StubTransport([]), api_key="")
    try:
        client.create_items([{"itemType": "journalArticle"}])
    except ZoteroError as error:
        assert "local API key" in str(error)
    else:
        raise AssertionError("create_items wrote without an API key")


def test_zotero_create_items_posts_with_key_and_token() -> None:
    transport = _StubTransport([HttpResult(status=200, body={"successful": {"0": {}}})])
    client = ZoteroLocalClient(transport, api_key="not-a-real-key")
    result = client.create_items([{"itemType": "journalArticle"}])
    headers = transport.calls[0]["headers"]
    assert headers["Zotero-API-Key"] == "not-a-real-key"
    assert headers["Zotero-Write-Token"]
    assert "successful" in result


def _synthetic_zotero_database(path: Path) -> None:
    """Create the subset of the Zotero schema the SQLite reader queries."""
    connection = sqlite3.connect(path)
    connection.executescript(
        """
        create table items (itemID integer primary key, itemTypeID integer, key text);
        create table itemTypes (itemTypeID integer primary key, typeName text);
        create table itemData (itemID integer, fieldID integer, valueID integer);
        create table fields (fieldID integer primary key, fieldName text);
        create table itemDataValues (valueID integer primary key, value text);
        create table itemAttachments (itemID integer);
        create table deletedItems (itemID integer);
        create table creators (creatorID integer primary key, firstName text,
                                lastName text, fieldMode integer);
        create table itemCreators (itemID integer, creatorID integer,
                                   creatorTypeID integer, orderIndex integer);
        create table creatorTypes (creatorTypeID integer primary key, creatorType text);
        """
    )
    connection.execute("insert into itemTypes values (1, 'journalArticle')")
    connection.execute("insert into items values (1, 1, 'SYNTH0001')")
    connection.execute("insert into creatorTypes values (1, 'author')")
    connection.execute("insert into creators values (1, 'Ada', 'Example', 0)")
    connection.execute("insert into itemCreators values (1, 1, 1, 0)")
    fields = {
        1: ("title", "Synthetic Case Study"),
        2: ("DOI", "10.9999/SYNTHETIC.2024.001"),
        3: ("date", "2024-02-21"),
        4: ("publicationTitle", "Journal of Synthetic Examples & Tests"),
        5: ("volume", "6"),
        6: ("issue", "3"),
        7: ("pages", "496-525"),
    }
    for field_id, (name, value) in fields.items():
        connection.execute("insert into fields values (?, ?)", (field_id, name))
        connection.execute("insert into itemDataValues values (?, ?)", (field_id, value))
        connection.execute("insert into itemData values (1, ?, ?)", (field_id, field_id))
    connection.commit()
    connection.close()


def test_sqlite_reader_returns_items_with_creators() -> None:
    with tempfile.TemporaryDirectory() as temporary:
        path = Path(temporary) / "zotero.sqlite"
        _synthetic_zotero_database(path)
        items = ZoteroSqliteReader(path).fetch_items()
    assert len(items) == 1
    item = items[0]
    assert item.key == "SYNTH0001"
    assert item.doi == "10.9999/synthetic.2024.001"
    assert item.authors == ("example",)
    assert (item.volume, item.issue, item.pages) == ("6", "3", "496-525")
    observation = item.to_observation()
    assert observation.year == 2024
    assert observation.first_page == "496"


def test_sqlite_reader_reports_a_missing_database() -> None:
    try:
        ZoteroSqliteReader(Path("does-not-exist") / "zotero.sqlite").fetch_items()
    except ZoteroError as error:
        assert "not found" in str(error)
    else:
        raise AssertionError("the reader accepted a missing database")


def test_collect_items_labels_the_local_api_origin() -> None:
    transport = _StubTransport([HttpResult(200, [], ""), HttpResult(200, [], "")])
    items, origin = collect_items(transport)
    assert items == []
    assert origin == "local API at http://localhost:23119/api/users/0"


def test_collect_items_reports_the_database_without_its_directory() -> None:
    with tempfile.TemporaryDirectory() as temporary:
        path = Path(temporary) / "zotero.sqlite"
        _synthetic_zotero_database(path)
        transport = _StubTransport([HttpResult(0, None, "connection refused")])
        items, origin = collect_items(transport, sqlite_path=path, prefer="auto")
    assert len(items) == 1
    assert origin == "read-only copy of zotero.sqlite"

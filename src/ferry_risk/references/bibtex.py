"""A dependency-free reader and writer for ``references/library.bib``.

``library.bib`` is the citation-key source of record: the keys in it
(``said2026``, ``baig2024``, ...) are the keys the thesis cites, so the file is
never rewritten by the verification tools. It is read here so that the entries
can be compared with OpenAlex, Semantic Scholar and the Zotero library.

Only the BibTeX subset the library actually uses is supported: ``@type{key,``
entries with brace-delimited field values, plus quoted and bare values. Macro
``@string`` definitions, ``@preamble`` and ``@comment`` blocks are skipped, and
``#`` concatenation is not resolved.
"""

from __future__ import annotations

import re
from pathlib import Path

from ferry_risk.references.models import Reference

__all__ = [
    "FIELD_ORDER",
    "format_bibtex",
    "parse_bibtex",
    "read_bibtex",
    "write_bibtex",
]

_ENTRY_START = re.compile(r"@(?P<type>[A-Za-z]+)\s*\{\s*(?P<key>[^,\s]+)\s*,")
_SKIPPED_TYPES = frozenset({"comment", "preamble", "string"})

#: Preferred field order when an entry is written back out.
FIELD_ORDER = (
    "title",
    "author",
    "editor",
    "date",
    "year",
    "journaltitle",
    "booktitle",
    "volume",
    "number",
    "pages",
    "publisher",
    "institution",
    "type",
    "address",
    "edition",
    "issn",
    "isbn",
    "doi",
    "url",
    "abstract",
    "keywords",
    "note",
    "langid",
)


def _matching_brace_end(text: str, open_index: int) -> int | None:
    """Return the index of the brace closing the one at ``open_index``.

    Parameters
    ----------
    text : str
        Haystack.
    open_index : int
        Index of an opening brace, in ``[0, len(text) - 1]``.

    Returns
    -------
    int or None
        Index of the matching closing brace, or ``None`` when the braces in
        ``text`` are unbalanced.
    """
    depth = 0
    for position in range(open_index, len(text)):
        char = text[position]
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return position
    return None


def _parse_fields(body: str) -> dict[str, str]:
    """Parse the ``name = value`` pairs of one entry body.

    Parameters
    ----------
    body : str
        Text between the entry's outer braces, after the citation key.

    Returns
    -------
    dict of str to str
        Field values keyed by lower-cased field name, with the values left
        exactly as written (brace protection and LaTeX included).
    """
    fields: dict[str, str] = {}
    index, length = 0, len(body)
    while index < length:
        while index < length and body[index] in " ,\t\r\n":
            index += 1
        if index >= length:
            break
        equals = body.find("=", index)
        if equals == -1:
            break
        name = body[index:equals].strip().lower()
        index = equals + 1
        while index < length and body[index].isspace():
            index += 1
        if index >= length:
            break
        if body[index] == "{":
            end = _matching_brace_end(body, index)
            if end is None:
                break
            value = body[index + 1 : end].strip()
            index = end + 1
        elif body[index] == '"':
            end, depth = index + 1, 0
            while end < length:
                char = body[end]
                if char == "{":
                    depth += 1
                elif char == "}":
                    depth -= 1
                elif char == '"' and depth == 0:
                    break
                end += 1
            value = body[index + 1 : end].strip()
            index = end + 1
        else:
            end = index
            while end < length and body[end] not in ",\n":
                end += 1
            value = body[index:end].strip()
            index = end
        if name:
            fields[name] = re.sub(r"\s+", " ", value)
    return fields


def parse_bibtex(text: str) -> list[Reference]:
    """Parse a BibTeX file into references.

    Parameters
    ----------
    text : str
        Full contents of a ``.bib`` file.

    Returns
    -------
    list of Reference
        Entries in file order. ``@comment``, ``@preamble`` and ``@string``
        blocks are ignored.

    Raises
    ------
    ValueError
        If an entry's braces are unbalanced, because a silently truncated entry
        would corrupt every comparison downstream.
    """
    entries: list[Reference] = []
    position = 0
    while True:
        match = _ENTRY_START.search(text, position)
        if match is None:
            break
        brace = text.index("{", match.start())
        end = _matching_brace_end(text, brace)
        if end is None:
            raise ValueError(f"unbalanced braces in BibTeX entry {match['key']!r}")
        position = end + 1
        entry_type = match["type"].lower()
        if entry_type in _SKIPPED_TYPES:
            continue
        body = text[match.end() : end]
        entries.append(
            Reference(key=match["key"], entry_type=entry_type, fields=_parse_fields(body))
        )
    return entries


def read_bibtex(path: Path) -> list[Reference]:
    """Read and parse a BibTeX file from disk.

    Parameters
    ----------
    path : pathlib.Path
        Location of the ``.bib`` file, normally ``references/library.bib``.

    Returns
    -------
    list of Reference
        Entries in file order.
    """
    return parse_bibtex(path.read_text(encoding="utf-8"))


def format_bibtex(reference: Reference) -> str:
    """Render one reference as a BibTeX entry.

    Parameters
    ----------
    reference : Reference
        The entry to render. Field values are written verbatim, so brace
        protection such as ``{{A}}`` survives a round trip.

    Returns
    -------
    str
        The entry without a trailing newline, fields in :data:`FIELD_ORDER`
        order followed by any remaining fields in alphabetical order.
    """
    ordered = [name for name in FIELD_ORDER if name in reference.fields]
    extras = sorted(name for name in reference.fields if name not in FIELD_ORDER)
    pairs = [f"  {name} = {{{reference.fields[name]}}}" for name in (*ordered, *extras)]
    body = ",\n".join(pairs)
    return f"@{reference.entry_type}{{{reference.key},\n{body}\n}}"


def write_bibtex(references: list[Reference], path: Path) -> None:
    """Write references to a BibTeX file.

    Parameters
    ----------
    references : list of Reference
        Entries in the order they should appear.
    path : pathlib.Path
        Destination file; parent directories are created if needed.

    Notes
    -----
    Entries are separated by one blank line and the file ends with a single
    newline, matching the layout of ``references/library.bib``.
    """
    rendered = "\n\n".join(format_bibtex(reference) for reference in references)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(rendered + "\n", encoding="utf-8")

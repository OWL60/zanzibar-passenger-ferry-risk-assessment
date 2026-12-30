"""Text normalisation helpers used to compare bibliographic metadata.

Bibliographic sources never agree on surface form: ``library.bib`` carries LaTeX
escapes (``Reliability Engineering \\& System Safety``, ``496--525``), OpenAlex
returns plain text with the assigned issue date, Semantic Scholar abbreviates
given names (``E. Eliopoulou``).  Every comparison in this package therefore runs
on normalised text produced here, never on the raw strings.

All functions are pure and return values with a documented range; none of them
touches the network.
"""

from __future__ import annotations

import re
import unicodedata
from difflib import SequenceMatcher

__all__ = [
    "families_match",
    "family_name",
    "family_names",
    "normalise_doi",
    "normalise_pages",
    "normalise_text",
    "parse_year",
    "strip_latex",
    "title_similarity",
]

_DOI_PREFIXES = (
    "https://doi.org/",
    "http://doi.org/",
    "https://dx.doi.org/",
    "http://dx.doi.org/",
    "doi.org/",
    "doi:",
)

#: Characters that do not decompose under NFKD but should fold to ASCII.
_TRANSLITERATIONS = {
    "ø": "o",
    "Ø": "O",
    "æ": "ae",
    "Æ": "AE",
    "œ": "oe",
    "ß": "ss",
    "ł": "l",
    "Ł": "L",
    "đ": "d",
    "Đ": "D",
    "ı": "i",
}

#: LaTeX accent commands mapped to the plain letter.
_ACCENTS = {
    "\\'a": "a",
    "\\'c": "c",
    "\\'e": "e",
    "\\'i": "i",
    "\\'n": "n",
    "\\'o": "o",
    "\\'s": "s",
    "\\'u": "u",
    "\\'y": "y",
    "\\'z": "z",
    '\\"a': "a",
    '\\"e': "e",
    '\\"i': "i",
    '\\"o': "o",
    '\\"u': "u",
    '\\"y': "y",
    '\\"A': "A",
    '\\"O': "O",
    '\\"U': "U",
    "\\~n": "n",
    "\\~a": "a",
    "\\~o": "o",
    "\\^a": "a",
    "\\^e": "e",
    "\\^i": "i",
    "\\^o": "o",
    "\\^u": "u",
    "\\c{c}": "c",
    "\\c{s}": "s",
    "\\v{s}": "s",
    "\\v{z}": "z",
    "\\ss": "ss",
    "\\o": "o",
    "\\O": "O",
    "\\ae": "ae",
    "\\l": "l",
    "\\L": "L",
}

#: Generational suffixes dropped when a family name is extracted.
_NAME_SUFFIXES = frozenset({"jr", "sr", "ii", "iii", "iv"})

_LATEX_ESCAPES = {
    "\\&": "&",
    "\\%": "%",
    "\\$": "$",
    "\\#": "#",
    "\\_": "_",
    "\\{": "{",
    "\\}": "}",
    "~": " ",
}

_YEAR_PATTERN = re.compile(r"(?<!\d)(\d{4})(?!\d)")

def normalise_doi(value: str | None) -> str:
    """Return a bare, lower-case DOI.

    Parameters
    ----------
    value : str or None
        A DOI with or without a resolver prefix, for example
        ``https://doi.org/10.3390/jmse11020410``.

    Returns
    -------
    str
        The DOI without any resolver prefix, lower-cased and stripped. An empty
        string is returned for ``None`` or a blank value. Permitted form is
        ``10.<registrant>/<suffix>``.
    """
    if not value:
        return ""
    text = value.strip()
    stripping = True
    while stripping:
        stripping = False
        lowered = text.casefold()
        for prefix in _DOI_PREFIXES:
            if lowered.startswith(prefix):
                text = text[len(prefix) :].strip()
                stripping = True
                break
    return text.strip().rstrip(".").casefold()


def strip_latex(value: str) -> str:
    """Remove LaTeX markup from a BibTeX field value.

    Parameters
    ----------
    value : str
        Raw field value, for example ``Reliability Engineering \\& System Safety``.

    Returns
    -------
    str
        The text with brace protection removed, ``\\&``-style escapes unescaped,
        accent commands folded to plain letters, en-dash ranges replaced by a
        hyphen and runs of whitespace collapsed.
    """
    if not value:
        return ""
    text = value.replace("---", "-").replace("--", "-")
    for escaped, plain in _LATEX_ESCAPES.items():
        text = text.replace(escaped, plain)
    for accented, plain in _ACCENTS.items():
        text = text.replace(accented, plain)
    text = text.replace("{", "").replace("}", "")
    text = re.sub(r"\\[A-Za-z]+\s*", "", text)
    return re.sub(r"\s+", " ", text).strip()


def normalise_text(value: str) -> str:
    """Fold text to a lower-case comparison form.

    Parameters
    ----------
    value : str
        Any bibliographic text.

    Returns
    -------
    str
        LaTeX stripped, diacritics removed, characters that NFKD cannot
        decompose transliterated, lower-cased, and every run of non-alphanumeric
        characters collapsed to a single space. Two titles that differ only in
        case or punctuation map to the same string.
    """
    text = strip_latex(value)
    for source, target in _TRANSLITERATIONS.items():
        text = text.replace(source, target)
    text = unicodedata.normalize("NFKD", text)
    text = "".join(char for char in text if not unicodedata.combining(char))
    text = text.casefold()
    text = re.sub(r"[^0-9a-z]+", " ", text)
    return text.strip()


def title_similarity(left: str, right: str) -> float:
    """Measure how alike two titles are, after normalisation.

    Parameters
    ----------
    left, right : str
        Titles from any two sources.

    Returns
    -------
    float
        Ratio of the longest common subsequence to the combined length, in
        ``[0.0, 1.0]``. ``1.0`` means identical after normalisation. The
        verification threshold is 0.90, so a changed subtitle is reported while
        a punctuation change is not.
    """
    first, second = normalise_text(left), normalise_text(right)
    if not first or not second:
        return 0.0
    return SequenceMatcher(None, first, second).ratio()


def parse_year(value: str | None) -> int | None:
    """Extract a four-digit year from a BibTeX or API date string.

    Parameters
    ----------
    value : str or None
        A date such as ``2024-02-21``, ``2024-11`` or ``2024``.

    Returns
    -------
    int or None
        The first four-digit year in ``[1000, 9999]``, or ``None`` when the value
        carries no year.
    """
    if not value:
        return None
    match = _YEAR_PATTERN.search(str(value))
    return int(match.group(1)) if match else None


def normalise_pages(value: str | None) -> tuple[str, str]:
    """Split a page range into its first and last page.

    Parameters
    ----------
    value : str or None
        ``496--525``, ``496-525``, ``268911`` (an article number) or an empty
        string.

    Returns
    -------
    tuple of (str, str)
        ``(first, last)`` with LaTeX and spacing removed. ``last`` is empty when
        the value is a single page or an article number.
    """
    if not value:
        return ("", "")
    text = strip_latex(value).replace(" ", "")
    parts = [part for part in re.split(r"[-/]", text) if part]
    if not parts:
        return ("", "")
    return (parts[0], parts[-1] if len(parts) > 1 else "")


def family_name(person: str) -> str:
    """Reduce a personal name to a normalised family name.

    Parameters
    ----------
    person : str
        A name in any of the forms the sources use: ``Baig, Mirza Zeeshan``,
        ``Mirza Zeeshan Baig``, ``E. Eliopoulou``, ``Maximo Q. Mejia Jr.``.

    Returns
    -------
    str
        The normalised family name. Generational suffixes (``Jr``, ``III``) are
        dropped so that ``Mejia Jr.`` and ``Mejia`` compare equal.
    """
    text = person.strip()
    if not text:
        return ""
    if "," in text:
        family = text.split(",", 1)[0]
    else:
        tokens = text.split()
        while len(tokens) > 1 and tokens[-1].strip(".").casefold() in _NAME_SUFFIXES:
            tokens.pop()
        family = tokens[-1] if tokens else ""
    cleaned = [
        token
        for token in family.replace(".", " ").split()
        if token.casefold() not in _NAME_SUFFIXES
    ]
    return normalise_text(" ".join(cleaned))


def family_names(author_field: str) -> tuple[str, ...]:
    """Split a BibTeX ``author`` field into normalised family names.

    Parameters
    ----------
    author_field : str
        The raw field, with authors separated by ``and``.

    Returns
    -------
    tuple of str
        Normalised family names in citation order; empty entries are dropped.
    """
    if not author_field:
        return ()
    people = re.split(r"\s+and\s+", author_field.strip())
    return tuple(name for name in (family_name(person) for person in people) if name)


def families_match(left: str, right: str) -> bool:
    """Whether two normalised family names denote the same person.

    Parameters
    ----------
    left, right : str
        Normalised family names, for example ``van de velden`` and ``velden``,
        or ``maceiras tajes`` and ``maceiras``.

    Returns
    -------
    bool
        ``True`` when the names are equal, or when every token of the shorter
        name occurs in the longer one. The second case covers compound surnames
        and particles that one source keeps and another drops; comparison is on
        whole tokens, so ``li`` never matches ``ali``. A spelling difference such
        as ``nurwahyudy`` versus ``nurwahyudi`` is still a disagreement.
    """
    if not left or not right:
        return False
    if left == right:
        return True
    left_tokens, right_tokens = set(left.split()), set(right.split())
    return left_tokens <= right_tokens or right_tokens <= left_tokens

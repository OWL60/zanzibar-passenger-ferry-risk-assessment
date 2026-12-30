"""Keep ``references/library.bib`` and the Zotero library in step.

Zotero is the reference manager of record and ``library.bib`` carries the citation
keys the thesis uses, so the two are compared by DOI and reconciled in one
direction at a time:

``--plan`` (default)
    read both, report which entries Zotero is missing and which entries disagree
    with the entry, and write ``outputs/reports/zotero_sync_plan_v1.json``.
``--apply``
    create the missing entries in the running Zotero client (needs Zotero 10+ and a
    local API key granted through its confirmation dialog).
``--export-bib PATH``
    write Zotero's own BibTeX export, for a before/after diff of the two files.

Reading uses the Zotero local API when Zotero is running and falls back to a
read-only copy of ``zotero.sqlite`` when it is closed.

Usage
-----
    python -m scripts.sync_zotero --config configs/references.yaml --plan
    python -m scripts.sync_zotero --config configs/references.yaml --apply
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from ferry_risk.references.bibtex import read_bibtex  # noqa: E402
from ferry_risk.references.http import JsonHttpTransport  # noqa: E402
from ferry_risk.references.models import Reference  # noqa: E402
from ferry_risk.references.reconcile import compare  # noqa: E402
from ferry_risk.references.settings import ReferenceSettings, load_settings  # noqa: E402
from ferry_risk.references.zotero import (  # noqa: E402
    ZoteroError,
    ZoteroItem,
    ZoteroLocalClient,
    collect_items,
    payload_from_reference,
)

DEFAULT_CONFIG = "configs/references.yaml"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse the command line.

    Parameters
    ----------
    argv : list of str or None
        Arguments; ``None`` uses ``sys.argv``.

    Returns
    -------
    argparse.Namespace
        Parsed options.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--config", default=DEFAULT_CONFIG, help="path to references.yaml")
    parser.add_argument("--plan", action="store_true", help="report only (default)")
    parser.add_argument("--apply", action="store_true", help="create the missing entries in Zotero")
    parser.add_argument(
        "--source",
        choices=("auto", "api", "sqlite"),
        default="auto",
        help="where to read the Zotero library from",
    )
    parser.add_argument("--export-bib", metavar="PATH", help="write Zotero's BibTeX export here")
    parser.add_argument(
        "--check", action="store_true", help="exit non-zero when Zotero is missing an entry"
    )
    return parser.parse_args(argv)


def _index_by_doi(items: list[ZoteroItem]) -> dict[str, ZoteroItem]:
    """Index Zotero items by DOI, ignoring items without one."""
    return {item.doi: item for item in items if item.doi}


def _plan(
    references: list[Reference],
    items: list[ZoteroItem],
) -> tuple[list[Reference], list[dict[str, Any]]]:
    """Return the entries Zotero lacks and the entries that disagree with it.

    Parameters
    ----------
    references : list of Reference
        Entries of ``references/library.bib``.
    items : list of ZoteroItem
        Top-level items of the Zotero library.

    Returns
    -------
    tuple of (list of Reference, list of dict)
        The missing entries, and one dictionary per entry that is present but
        disagrees with the bibliography.
    """
    index = _index_by_doi(items)
    missing: list[Reference] = []
    disagreements: list[dict[str, Any]] = []
    for reference in references:
        item = index.get(reference.doi)
        if item is None:
            missing.append(reference)
            continue
        mismatches = compare(reference, item.to_observation())
        if mismatches:
            disagreements.append(
                {
                    "key": reference.key,
                    "doi": reference.doi,
                    "zotero_key": item.key,
                    "mismatches": [mismatch.to_dict() for mismatch in mismatches],
                }
            )
    return (missing, disagreements)


def main(argv: list[str] | None = None) -> int:
    """Report, and optionally apply, the difference between the two libraries.

    Parameters
    ----------
    argv : list of str or None
        Command-line arguments; ``None`` uses ``sys.argv``.

    Returns
    -------
    int
        ``0`` on success; ``1`` when ``--check`` is set and an entry is missing or
        when ``--apply`` could not run.
    """
    args = parse_args(argv)
    settings = load_settings(Path(args.config))
    references = read_bibtex(settings.paths.bib)
    transport = JsonHttpTransport(
        timeout=settings.http.timeout_seconds,
        max_attempts=settings.http.max_attempts,
        backoff=settings.http.backoff_seconds,
        user_agent=settings.http.user_agent,
    )
    api_key = settings.secret(settings.zotero.api_key_env)
    probe = JsonHttpTransport(timeout=3.0, max_attempts=1, user_agent=settings.http.user_agent)
    client = ZoteroLocalClient(
        transport=probe,
        base_url=settings.zotero.local_api_base_url,
        library=settings.zotero.library,
        api_key=api_key,
    )

    if args.export_bib:
        try:
            text = client.export_bibtex()
        except ZoteroError as exc:
            print(f"Zotero export failed: {exc}")
            return 1
        destination = Path(args.export_bib)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(text, encoding="utf-8")
        print(f"Zotero BibTeX export written to {destination}")

    try:
        items, origin = collect_items(
            transport,
            api_url=settings.zotero.local_api_base_url,
            library=settings.zotero.library,
            api_key=api_key,
            sqlite_path=settings.zotero.sqlite_path,
            prefer=args.source,
        )
    except ZoteroError as exc:
        print(f"Cannot read the Zotero library: {exc}")
        return 1

    missing, disagreements = _plan(references, items)
    _write_plan(settings, references, items, missing, disagreements, origin)

    print(f"Zotero library: {len(items)} top-level items ({origin})")
    print(f"Bibliography:   {len(references)} entries ({settings.paths.bib.name})")
    print(f"Matched by DOI: {len(references) - len(missing)}")
    print(f"Missing in Zotero: {len(missing)}")
    print(f"Entries disagreeing with Zotero: {len(disagreements)}")
    for reference in missing:
        print(f"  missing  {reference.key:<28} {reference.doi}")
    for entry in disagreements:
        fields = ", ".join(mismatch["field"] for mismatch in entry["mismatches"])
        print(f"  differs  {entry['key']:<28} {fields}")

    if args.apply:
        if not missing:
            print("Nothing to apply: Zotero already has every entry.")
        else:
            payloads = [payload_from_reference(reference) for reference in missing]
            if not client.available():
                print("Zotero is not running; start it and retry --apply.")
                return 1
            try:
                result = client.create_items(payloads)
            except ZoteroError as exc:
                print(f"Zotero write failed: {exc}")
                return 1
            print(f"Created {len(result.get('successful') or {})} of {len(payloads)} items.")
            return 0 if not result.get("failed") else 1

    return 1 if args.check and missing else 0


def _write_plan(
    settings: ReferenceSettings,
    references: list[Reference],
    items: list[ZoteroItem],
    missing: list[Reference],
    disagreements: list[dict[str, Any]],
    origin: str,
) -> None:
    """Write the machine-readable sync plan under ``outputs/reports``."""
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "origin": origin,
        "bib": str(settings.paths.bib.name),
        "bibliography_entries": len(references),
        "zotero_items": len(items),
        "matched": len(references) - len(missing),
        "missing": [reference.to_dict() for reference in missing],
        "disagreements": disagreements,
    }
    settings.paths.zotero_plan.parent.mkdir(parents=True, exist_ok=True)
    settings.paths.zotero_plan.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    raise SystemExit(main())

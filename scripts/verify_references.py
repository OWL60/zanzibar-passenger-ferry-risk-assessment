"""Verify ``references/library.bib`` against OpenAlex and Semantic Scholar.

Every DOI in the bibliography is resolved in both external indexes and the
returned metadata is compared, field by field, with the entry (see
``ferry_risk.references.reconcile``). The run writes

* ``outputs/reports/reference_verification_v1.json`` — machine-readable record (git-ignored);
* ``docs/04-thesis/04_reference_sync_status_v1.md`` — the dated status report;
* ``outputs/reports/reference_api_cache.json`` — response cache so a re-run is cheap.

Usage
-----
    python -m scripts.verify_references --config configs/references.yaml
    python -m scripts.verify_references --offline          # reuse the cache only
    python -m scripts.verify_references --strict           # fail on a disputed entry

During development an editable install is not needed: the script adds ``src/`` to
``sys.path`` itself.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from ferry_risk.references.bibtex import read_bibtex  # noqa: E402
from ferry_risk.references.http import JsonHttpTransport  # noqa: E402
from ferry_risk.references.models import Observation, RecordResult  # noqa: E402
from ferry_risk.references.openalex import OpenAlexClient  # noqa: E402
from ferry_risk.references.reconcile import verify  # noqa: E402
from ferry_risk.references.report import render_status_report  # noqa: E402
from ferry_risk.references.semantic_scholar import SemanticScholarClient  # noqa: E402
from ferry_risk.references.settings import ReferenceSettings, load_settings  # noqa: E402
from ferry_risk.references.zotero import ZoteroError, collect_items  # noqa: E402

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
    parser.add_argument("--limit", type=int, default=0, help="verify only the first N entries")
    parser.add_argument(
        "--cache-hours",
        type=float,
        default=0.0,
        help=(
            "reuse cached responses younger than this many hours (0 = always refetch); "
            "ignored with --offline"
        ),
    )
    parser.add_argument(
        "--offline", action="store_true", help="use the cache only, whatever its age; no network"
    )
    parser.add_argument("--no-zotero", action="store_true", help="skip the Zotero comparison")
    parser.add_argument("--sleep", type=float, default=-1.0, help="override the inter-request pause")
    parser.add_argument("--strict", action="store_true", help="exit non-zero on a disputed entry")
    parser.add_argument("--quiet", action="store_true", help="only print the final summary")
    return parser.parse_args(argv)


def _load_cache(path: Path) -> dict[str, Any]:
    """Return the cached observations, or an empty mapping."""
    if not path.is_file():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return payload if isinstance(payload, dict) else {}


def cache_max_age(args: argparse.Namespace) -> float:
    """Return the maximum cache age in hours that applies to this run.

    Parameters
    ----------
    args : argparse.Namespace
        Parsed options from :func:`parse_args`.

    Returns
    -------
    float
        ``inf`` under ``--offline``, which reuses whatever the cache holds, or
        ``--cache-hours`` otherwise (``0`` meaning always refetch).
    """
    return float("inf") if args.offline else args.cache_hours


def _cached(cache: dict[str, Any], key: str, max_age_hours: float) -> Observation | None:
    """Return a cached observation when it is younger than ``max_age_hours``."""
    entry = cache.get(key)
    if not isinstance(entry, dict):
        return None
    stamp = entry.get("fetched_at")
    if max_age_hours == 0:
        return None
    try:
        moment = datetime.fromisoformat(str(stamp))
    except ValueError:
        return None
    age = datetime.now(timezone.utc) - moment
    if age.total_seconds() > max_age_hours * 3600:
        return None
    return Observation.from_dict(entry.get("observation") or {})


def _remember(cache: dict[str, Any], key: str, observation: Observation) -> None:
    """Store an observation in the cache under its source-and-DOI key."""
    cache[key] = {
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "observation": observation.to_dict(),
    }


def _relative(path: Path, root: Path) -> str:
    """Return ``path`` relative to ``root`` when possible, else the full path."""
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return str(path)


def main(argv: list[str] | None = None) -> int:
    """Run the verification and write the JSON record and Markdown report.

    Parameters
    ----------
    argv : list of str or None
        Command-line arguments; ``None`` uses ``sys.argv``.

    Returns
    -------
    int
        Process exit code: ``0`` when every entry resolved, ``1`` when an entry
        is unverified, and ``2`` when ``--strict`` is set and an entry is
        disputed.
    """
    args = parse_args(argv)
    settings = load_settings(Path(args.config))
    references = read_bibtex(settings.paths.bib)
    if args.limit > 0:
        references = references[: args.limit]

    cache = _load_cache(settings.paths.api_cache)
    max_age = cache_max_age(args)
    pause = settings.http.inter_request_seconds if args.sleep < 0 else args.sleep

    transport = JsonHttpTransport(
        timeout=settings.http.timeout_seconds,
        max_attempts=settings.http.max_attempts,
        backoff=settings.http.backoff_seconds,
        user_agent=settings.http.user_agent,
    )
    clients: dict[str, Any] = {}
    if settings.openalex.enabled:
        clients["openalex"] = OpenAlexClient(
            transport=transport,
            base_url=settings.openalex.base_url,
            mailto=settings.openalex.mailto,
        )
    if settings.semantic_scholar.enabled:
        clients["semantic_scholar"] = SemanticScholarClient(
            transport=transport,
            base_url=settings.semantic_scholar.base_url,
            fields=settings.semantic_scholar.fields,
            api_key=settings.secret(settings.semantic_scholar.api_key_env),
        )

    results = []
    for index, reference in enumerate(references, start=1):
        observations: dict[str, Observation] = {}
        contacted_network = False
        for name, client in clients.items():
            key = f"{name}:{reference.doi}"
            observation = _cached(cache, key, max_age)
            if observation is None:
                if args.offline:
                    observation = Observation(
                        source=name, status="error", detail="offline mode, not cached"
                    )
                else:
                    observation = client.fetch(reference.doi)
                    _remember(cache, key, observation)
                    contacted_network = True
            observations[name] = observation
        results.append(verify(reference, observations))
        if not args.quiet:
            print(
                f"[{index:>3}/{len(references)}] {reference.key:<30} "
                f"{reference.doi:<40} {results[-1].verdict}"
            )
        if contacted_network and index < len(references) and pause > 0:
            time.sleep(pause)

    zotero_origin = ""
    zotero_dois: set[str] | None = None
    if not args.no_zotero:
        try:
            items, zotero_origin = collect_items(
                JsonHttpTransport(timeout=3.0, max_attempts=1, user_agent=settings.http.user_agent),
                api_url=settings.zotero.local_api_base_url,
                library=settings.zotero.library,
                api_key=settings.secret(settings.zotero.api_key_env),
                sqlite_path=settings.zotero.sqlite_path,
                prefer=settings.zotero.prefer,
            )
            zotero_dois = {item.doi for item in items if item.doi}
            print(f"Zotero: {len(items)} top-level items read from {zotero_origin}")
        except ZoteroError as exc:
            print(f"Zotero not compared: {exc}")

    _write_records(settings, results, zotero_origin, cache)
    _write_report(settings, results, zotero_origin, zotero_dois)
    return _exit_code(results, strict=args.strict)


def _write_records(
    settings: ReferenceSettings,
    results: list[RecordResult],
    zotero_origin: str,
    cache: dict[str, Any],
) -> None:
    """Write the machine-readable verification record and the response cache."""
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "bib": _relative(settings.paths.bib, settings.repo_root),
        "zotero_origin": zotero_origin,
        "records": [result.to_dict() for result in results],
    }
    settings.paths.verification_json.parent.mkdir(parents=True, exist_ok=True)
    settings.paths.verification_json.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    settings.paths.api_cache.parent.mkdir(parents=True, exist_ok=True)
    settings.paths.api_cache.write_text(
        json.dumps(cache, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def _write_report(
    settings: ReferenceSettings,
    results: list[RecordResult],
    zotero_origin: str,
    zotero_dois: set[str] | None,
) -> None:
    """Write the dated Markdown report beside the thesis drafts."""
    today = date.today()
    report = render_status_report(
        results,
        run_date=f"{today.day} {today.strftime('%B %Y')}",
        bib_name=_relative(settings.paths.bib, settings.repo_root),
        zotero_origin=zotero_origin,
        zotero_dois=zotero_dois,
    )
    settings.paths.verification_report.parent.mkdir(parents=True, exist_ok=True)
    settings.paths.verification_report.write_text(report, encoding="utf-8")


def _exit_code(results: list[RecordResult], *, strict: bool) -> int:
    """Return the exit code for a set of verification results."""
    verdicts = [result.verdict for result in results]
    print("\nVerification complete:")
    for label in ("verified", "verified_with_notes", "disputed", "unverified"):
        print(f"  {label:<22} {verdicts.count(label):>3}")
    if verdicts.count("unverified"):
        return 1
    if strict and verdicts.count("disputed"):
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

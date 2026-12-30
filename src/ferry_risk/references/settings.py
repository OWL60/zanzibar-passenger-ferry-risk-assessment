"""Load ``configs/references.yaml`` into typed, path-resolved settings.

Paths in the configuration are written relative to the repository root so that
no absolute path is committed (AGENTS.md §4.3). ``${VAR}`` and
``${VAR:-default}`` are expanded from the environment, which is how secrets such
as a Zotero local API key are supplied without ever reaching the repository.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from ferry_risk.references.http import DEFAULT_USER_AGENT

__all__ = ["ReferenceSettings", "load_settings"]


@dataclass(frozen=True, slots=True)
class HttpSettings:
    """Transport settings for every outbound request."""

    timeout_seconds: float = 30.0
    max_attempts: int = 3
    backoff_seconds: float = 1.5
    user_agent: str = DEFAULT_USER_AGENT
    inter_request_seconds: float = 1.1


@dataclass(frozen=True, slots=True)
class OpenAlexSettings:
    """OpenAlex endpoint settings."""

    enabled: bool = True
    base_url: str = "https://api.openalex.org"
    mailto: str = ""


@dataclass(frozen=True, slots=True)
class SemanticScholarSettings:
    """Semantic Scholar endpoint settings."""

    enabled: bool = True
    base_url: str = "https://api.semanticscholar.org/graph/v1"
    api_key_env: str = "SEMANTIC_SCHOLAR_API_KEY"
    fields: str = "title,year,venue,journal,externalIds,authors,publicationDate,citationCount"


@dataclass(frozen=True, slots=True)
class ZoteroSettings:
    """Zotero local API and database settings."""

    local_api_base_url: str = "http://localhost:23119/api"
    library: str = "users/0"
    api_key_env: str = "ZOTERO_LOCAL_API_KEY"
    sqlite_path: Path | None = None
    prefer: str = "auto"


@dataclass(frozen=True, slots=True)
class PathSettings:
    """Repository paths used by the reference tools."""

    bib: Path
    verification_json: Path
    verification_report: Path
    api_cache: Path
    zotero_plan: Path


@dataclass(frozen=True, slots=True)
class ReferenceSettings:
    """The whole configuration, with paths resolved against the repository root."""

    repo_root: Path
    http: HttpSettings
    openalex: OpenAlexSettings
    semantic_scholar: SemanticScholarSettings
    zotero: ZoteroSettings
    paths: PathSettings

    def secret(self, env_name: str) -> str:
        """Return the value of an environment variable, or an empty string.

        Parameters
        ----------
        env_name : str
            Name of the variable holding a secret, as named in the configuration.

        Returns
        -------
        str
            The secret, or an empty string when the variable is unset. Secrets
            are never written to a file or into a report.
        """
        return os.environ.get(env_name, "").strip()


def _expand_string(text: str) -> str:
    """Expand ``${VAR}`` and ``${VAR:-default}`` in one string.

    Parameters
    ----------
    text : str
        A configuration value, for example ``${USERPROFILE:-${HOME:-}}/Zotero``.

    Returns
    -------
    str
        The value with every reference substituted. Defaults may themselves
        contain references, so the scanner matches braces rather than relying on
        a regular expression. An unset variable without a default expands to an
        empty string.
    """
    pieces: list[str] = []
    index = 0
    while index < len(text):
        if text.startswith("${", index):
            depth, cursor = 1, index + 2
            while cursor < len(text) and depth > 0:
                if text.startswith("${", cursor):
                    depth += 1
                    cursor += 2
                elif text[cursor] == "}":
                    depth -= 1
                    cursor += 1
                else:
                    cursor += 1
            if depth == 0:
                inner = text[index + 2 : cursor - 1]
                name, _, default = inner.partition(":-")
                fallback = _expand_string(default) if default else ""
                pieces.append(os.environ.get(name) or fallback)
                index = cursor
                continue
        pieces.append(text[index])
        index += 1
    return "".join(pieces)


def _expand(value: Any) -> Any:
    """Expand environment references recursively in a config tree.

    Parameters
    ----------
    value : Any
        Loaded YAML fragment: string, mapping, list or scalar.

    Returns
    -------
    Any
        The fragment with every ``${VAR}`` or ``${VAR:-default}`` reference in
        its strings substituted.
    """
    if isinstance(value, str):
        return _expand_string(value)
    if isinstance(value, dict):
        return {key: _expand(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_expand(item) for item in value]
    return value


def _path(repo_root: Path, value: Any) -> Path:
    """Resolve a configured path against the repository root."""
    candidate = Path(str(value)).expanduser()
    return candidate if candidate.is_absolute() else repo_root / candidate


def load_settings(config_path: Path) -> ReferenceSettings:
    """Read a reference configuration file.

    Parameters
    ----------
    config_path : pathlib.Path
        Location of ``configs/references.yaml``. The repository root is taken to
        be the parent of the directory holding the file.

    Returns
    -------
    ReferenceSettings
        Typed settings with every path resolved.

    Raises
    ------
    FileNotFoundError
        If ``config_path`` does not exist.
    ValueError
        If the file does not contain a mapping.
    """
    if not config_path.is_file():
        raise FileNotFoundError(f"configuration not found: {config_path}")
    raw = _expand(yaml.safe_load(config_path.read_text(encoding="utf-8")) or {})
    if not isinstance(raw, dict):
        raise ValueError(f"{config_path} does not contain a mapping")

    repo_root = config_path.resolve().parent.parent
    http = raw.get("http") or {}
    sources = raw.get("sources") or {}
    openalex = sources.get("openalex") or {}
    semantic = sources.get("semantic_scholar") or {}
    zotero = raw.get("zotero") or {}
    paths = raw.get("paths") or {}

    sqlite_value = str(zotero.get("sqlite_path") or "").strip()
    sqlite_path = _path(repo_root, sqlite_value) if sqlite_value else None

    return ReferenceSettings(
        repo_root=repo_root,
        http=HttpSettings(
            timeout_seconds=float(http.get("timeout_seconds", 30.0)),
            max_attempts=int(http.get("max_attempts", 3)),
            backoff_seconds=float(http.get("backoff_seconds", 1.5)),
            user_agent=str(http.get("user_agent") or DEFAULT_USER_AGENT),
            inter_request_seconds=float(http.get("inter_request_seconds", 1.1)),
        ),
        openalex=OpenAlexSettings(
            enabled=bool(openalex.get("enabled", True)),
            base_url=str(openalex.get("base_url", "https://api.openalex.org")),
            mailto=str(openalex.get("mailto") or ""),
        ),
        semantic_scholar=SemanticScholarSettings(
            enabled=bool(semantic.get("enabled", True)),
            base_url=str(semantic.get("base_url", "https://api.semanticscholar.org/graph/v1")),
            api_key_env=str(semantic.get("api_key_env", "SEMANTIC_SCHOLAR_API_KEY")),
            fields=str(semantic.get("fields") or SemanticScholarSettings.fields),
        ),
        zotero=ZoteroSettings(
            local_api_base_url=str(zotero.get("local_api_base_url", "http://localhost:23119/api")),
            library=str(zotero.get("library", "users/0")),
            api_key_env=str(zotero.get("api_key_env", "ZOTERO_LOCAL_API_KEY")),
            sqlite_path=sqlite_path,
            prefer=str(zotero.get("prefer", "auto")),
        ),
        paths=PathSettings(
            bib=_path(repo_root, paths.get("bib", "references/library.bib")),
            verification_json=_path(
                repo_root,
                paths.get("verification_json", "outputs/reports/reference_verification_v1.json"),
            ),
            verification_report=_path(
                repo_root,
                paths.get("verification_report", "docs/04-thesis/04_reference_sync_status_v1.md"),
            ),
            api_cache=_path(
                repo_root, paths.get("api_cache", "outputs/reports/reference_api_cache.json")
            ),
            zotero_plan=_path(
                repo_root, paths.get("zotero_plan", "outputs/reports/zotero_sync_plan_v1.json")
            ),
        ),
    )

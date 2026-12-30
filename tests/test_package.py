"""Smoke tests for the package skeleton and the agreed repository layout.

These tests never read ZMA data: they assert only that the package imports and
that the directories declared in ``AGENTS.md`` §3 exist.
"""

from pathlib import Path

import ferry_risk

REPO_ROOT = Path(__file__).resolve().parents[1]

EXPECTED_DIRECTORIES = (
    "docs/01-proposal",
    "references/notes",
    "src/ferry_risk/data",
    "src/ferry_risk/features",
    "src/ferry_risk/models",
    "src/ferry_risk/scoring",
    "src/ferry_risk/reporting",
    "configs",
    "notebooks",
    "scripts",
    "tests/fixtures",
    "archive",
)


def test_package_exposes_version() -> None:
    """The package exposes a dotted version string."""
    assert isinstance(ferry_risk.__version__, str)
    assert ferry_risk.__version__.count(".") >= 1


def test_repository_layout_exists() -> None:
    """The research and analysis directories declared in AGENTS.md are present."""
    missing = [rel for rel in EXPECTED_DIRECTORIES if not (REPO_ROOT / rel).is_dir()]
    assert not missing, f"missing directories: {missing}"


def test_data_directory_has_governance_readme() -> None:
    """``data/README.md`` exists so the confidentiality rules travel with the repo."""
    assert (REPO_ROOT / "data" / "README.md").is_file()

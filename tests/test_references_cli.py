"""Regression tests for the reference CLI cache policy.

Synthetic fixtures only: the records below are fabricated, no real ZMA record and
no network call is involved.
"""

from __future__ import annotations

from typing import Any

from scripts.verify_references import _cached, cache_max_age, parse_args

SYNTHETIC_KEY = "openalex:10.9999/synthetic.2024.001"


def _stale_cache() -> dict[str, Any]:
    """Return a one-entry cache written long ago."""
    return {
        SYNTHETIC_KEY: {
            "fetched_at": "2020-01-01T00:00:00+00:00",
            "observation": {
                "source": "openalex",
                "status": "matched",
                "title": "Synthetic Case Study of Ferry Risk",
            },
        }
    }


def test_offline_reuses_the_cache_whatever_its_age() -> None:
    assert cache_max_age(parse_args(["--offline"])) == float("inf")


def test_a_live_run_refetches_unless_cache_hours_is_given() -> None:
    assert cache_max_age(parse_args([])) == 0.0
    assert cache_max_age(parse_args(["--cache-hours", "24"])) == 24.0


def test_offline_serves_a_stale_entry_and_a_live_run_does_not() -> None:
    cache = _stale_cache()
    offline_age = cache_max_age(parse_args(["--offline"]))
    assert _cached(cache, SYNTHETIC_KEY, offline_age) is not None
    young_age = cache_max_age(parse_args(["--cache-hours", "24"]))
    assert _cached(cache, SYNTHETIC_KEY, young_age) is None

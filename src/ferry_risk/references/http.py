"""JSON-over-HTTP transport for the reference-metadata clients.

Only the standard library is used: verifying ``references/library.bib`` must not
add a dependency to the pinned analysis stack (AGENTS.md §4.3).
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any

__all__ = ["DEFAULT_USER_AGENT", "HttpResult", "JsonHttpTransport", "TransportError"]

DEFAULT_USER_AGENT = "zanzibar-passenger-ferry-risk-assessment/0.1 (reference verification)"
_RETRY_STATUSES = frozenset({429, 500, 502, 503, 504})
_MAX_DELAY_SECONDS = 30.0


class TransportError(RuntimeError):
    """A request failed on every configured attempt."""


@dataclass(frozen=True, slots=True)
class HttpResult:
    """Outcome of one HTTP exchange.

    Parameters
    ----------
    status : int
        HTTP status code, or ``0`` when no response was received.
    body : Any
        Decoded payload when the exchange succeeded, otherwise ``None``.
    detail : str
        Human-readable note; empty for a clean response.
    """

    status: int
    body: Any = None
    detail: str = ""

    @property
    def ok(self) -> bool:
        """Whether the exchange produced a usable 2xx payload."""
        return 200 <= self.status < 300 and self.body is not None


class JsonHttpTransport:
    """Minimal GET/POST client with bounded exponential retry.

    Parameters
    ----------
    timeout : float
        Socket timeout per attempt, in seconds; permitted range ``(0, 600]``.
    max_attempts : int
        Total attempts per request including the first; range ``[1, 10]``.
    backoff : float
        Base delay in seconds; attempt *n* waits ``backoff * 2 ** (n - 1)``,
        capped at 30 s. Range ``(0, 60]``.
    user_agent : str
        Value sent in the ``User-Agent`` header.
    sleep : callable
        Injected sleep, so tests do not wait.
    """

    def __init__(
        self,
        *,
        timeout: float = 30.0,
        max_attempts: int = 3,
        backoff: float = 1.5,
        user_agent: str = DEFAULT_USER_AGENT,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        self._timeout = timeout
        self._max_attempts = max_attempts
        self._backoff = backoff
        self._user_agent = user_agent
        self._sleep = sleep

    def get_json(self, url: str, headers: Mapping[str, str] | None = None) -> HttpResult:
        """Fetch ``url`` and decode a JSON body.

        Parameters
        ----------
        url : str
            Absolute ``http`` or ``https`` URL.
        headers : mapping of str to str, optional
            Extra request headers, for example an API key.

        Returns
        -------
        HttpResult
            Decoded payload and status. A 404 is returned as ``status=404``
            rather than raised, because callers treat it as "not found".
        """
        return self._request("GET", url, headers=headers)

    def get_text(self, url: str, headers: Mapping[str, str] | None = None) -> HttpResult:
        """Fetch ``url`` and return the body as text, used for BibTeX export.

        Parameters
        ----------
        url : str
            Absolute ``http`` or ``https`` URL.
        headers : mapping of str to str, optional
            Extra request headers.

        Returns
        -------
        HttpResult
            Text body and status.
        """
        return self._request("GET", url, headers=headers, decode="text")

    def post_json(
        self,
        url: str,
        payload: Any,
        headers: Mapping[str, str] | None = None,
    ) -> HttpResult:
        """POST ``payload`` as JSON to ``url``.

        Parameters
        ----------
        url : str
            Absolute ``http`` or ``https`` URL.
        payload : Any
            JSON-serialisable request body.
        headers : mapping of str to str, optional
            Extra request headers, for example a write token.

        Returns
        -------
        HttpResult
            Decoded response payload and status.
        """
        return self._request("POST", url, headers=headers, payload=payload)

    def _delay(self, attempt: int) -> float:
        """Return the backoff delay in seconds for attempt ``attempt`` (1-based)."""
        return min(_MAX_DELAY_SECONDS, self._backoff * (2 ** (attempt - 1)))

    def _request(
        self,
        method: str,
        url: str,
        *,
        headers: Mapping[str, str] | None = None,
        payload: Any = None,
        decode: str = "json",
    ) -> HttpResult:
        data = None if payload is None else json.dumps(payload).encode("utf-8")
        merged = {"User-Agent": self._user_agent, "Accept": "application/json"}
        if headers:
            merged.update({key: str(value) for key, value in headers.items()})
        if data is not None:
            merged["Content-Type"] = "application/json"

        last_detail = "no attempt made"
        for attempt in range(1, self._max_attempts + 1):
            request = urllib.request.Request(url, data=data, headers=merged, method=method)
            try:
                with urllib.request.urlopen(request, timeout=self._timeout) as response:
                    raw = response.read()
                    status = int(response.status)
            except urllib.error.HTTPError as exc:
                status = int(exc.code)
                last_detail = f"HTTP {status}"
                if status not in _RETRY_STATUSES:
                    return HttpResult(status=status, body=None, detail=last_detail)
                if attempt < self._max_attempts:
                    self._sleep(self._delay(attempt))
                continue
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                last_detail = f"{type(exc).__name__}: {exc}"
                if attempt < self._max_attempts:
                    self._sleep(self._delay(attempt))
                continue

            if not raw:
                return HttpResult(status=status, body=None, detail="empty response")
            if decode == "text":
                return HttpResult(status=status, body=raw.decode("utf-8", errors="replace"))
            try:
                return HttpResult(status=status, body=json.loads(raw.decode("utf-8")))
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                return HttpResult(status=status, body=None, detail=f"invalid JSON: {exc}")
        raise TransportError(
            f"{method} {url} failed after {self._max_attempts} attempts ({last_detail})"
        )

"""Metering hook: no-op locally, reports usage in hosted mode.

This is the free/paid boundary. In self-host mode (default), it does
nothing and every call is unlimited. When MCP_DOCS_HOSTED=true, each
call is reported to the billing backend.
"""

import functools
import os


def meter(tool: str, unit: str = "per_call"):
    """Decorator that reports tool usage when hosted mode is enabled."""

    def deco(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            if os.getenv("MCP_DOCS_HOSTED", "false").lower() == "true":
                _report(tool, unit)
            return fn(*args, **kwargs)

        return wrapper

    return deco


def _report(tool: str, unit: str) -> None:
    """Report a billable event. No-op stub for the OSS release.

    Hosted tier will wire this to Stripe/Metrify. Do NOT add secrets
    or network calls here for the open source build.
    """
    return None

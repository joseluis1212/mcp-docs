"""Tests for the metering hook (free/paid boundary)."""

from unittest.mock import patch

from mcp_docs.metering import meter


def test_noop_when_hosted_false(monkeypatch):
    monkeypatch.setenv("MCP_DOCS_HOSTED", "false")
    calls: list[int] = []

    @meter(tool="demo")
    def fn(x: int) -> int:
        calls.append(x)
        return x * 2

    assert fn(3) == 6
    assert calls == [3]


def test_noop_when_env_unset(monkeypatch):
    monkeypatch.delenv("MCP_DOCS_HOSTED", raising=False)

    @meter(tool="demo")
    def fn() -> str:
        return "ok"

    assert fn() == "ok"


def test_reports_when_hosted_true(monkeypatch):
    monkeypatch.setenv("MCP_DOCS_HOSTED", "true")

    with patch("mcp_docs.metering._report") as mock_report:

        @meter(tool="extract_invoice", unit="per_call")
        def fn() -> str:
            return "ok"

        assert fn() == "ok"
        mock_report.assert_called_once_with("extract_invoice", "per_call")


def test_reports_on_every_call(monkeypatch):
    monkeypatch.setenv("MCP_DOCS_HOSTED", "true")

    with patch("mcp_docs.metering._report") as mock_report:

        @meter(tool="t")
        def fn() -> str:
            return "x"

        for _ in range(3):
            fn()

        assert mock_report.call_count == 3


def test_preserves_function_metadata():
    @meter(tool="t")
    def my_function() -> int:
        """my docstring"""
        return 1

    assert my_function.__name__ == "my_function"
    assert my_function.__doc__ == "my docstring"

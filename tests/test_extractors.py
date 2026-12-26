"""Tests for document extractors. No real network calls."""

from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from mcp_docs import extractors


# ---------- _read_pdf ----------


@patch("mcp_docs.extractors.PdfReader")
def test_read_pdf_extracts_text(mock_reader, tmp_path):
    page = MagicMock()
    page.extract_text.return_value = "Invoice #123"
    mock_reader.return_value.pages = [page]

    f = tmp_path / "doc.pdf"
    f.write_bytes(b"%PDF-1.4")

    assert extractors._read_pdf(f) == "Invoice #123"


def test_read_pdf_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError, match="PDF not found"):
        extractors._read_pdf(tmp_path / "missing.pdf")


@patch("mcp_docs.extractors.PdfReader")
def test_read_pdf_empty_text_raises(mock_reader, tmp_path):
    page = MagicMock()
    page.extract_text.return_value = ""
    mock_reader.return_value.pages = [page]

    f = tmp_path / "empty.pdf"
    f.write_bytes(b"%PDF-1.4")

    with pytest.raises(ValueError, match="No extractable text"):
        extractors._read_pdf(f)


# ---------- _llm_extract ----------


def test_llm_extract_unsupported_provider(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "made-up")
    with pytest.raises(ValueError, match="Unsupported LLM provider"):
        extractors._llm_extract("text", "{}")


@patch("openai.OpenAI")
def test_llm_extract_openai(mock_openai, monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "openai")
    monkeypatch.setenv("OPENAI_API_KEY", "unit-test-key")

    fake_resp = MagicMock()
    fake_resp.choices = [MagicMock(message=MagicMock(content='{"ok": true}'))]
    mock_openai.return_value.chat.completions.create.return_value = fake_resp

    result = extractors._llm_extract("hello", '{"ok": "bool"}')
    assert result == {"ok": True}


@patch("anthropic.Anthropic")
def test_llm_extract_anthropic(mock_anthropic, monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "anthropic")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "unit-test-ant-key")

    fake_msg = MagicMock()
    fake_msg.content = [MagicMock(text='{"ok": false}')]
    mock_anthropic.return_value.messages.create.return_value = fake_msg

    result = extractors._llm_extract("hello", '{"ok": "bool"}')
    assert result == {"ok": False}


def test_llm_extract_invalid_json(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "openai")
    monkeypatch.setenv("OPENAI_API_KEY", "unit-test-key")

    with patch("openai.OpenAI") as mock_openai:
        fake_resp = MagicMock()
        fake_resp.choices = [MagicMock(message=MagicMock(content="not json"))]
        mock_openai.return_value.chat.completions.create.return_value = fake_resp

        with pytest.raises(ValueError, match="invalid JSON"):
            extractors._llm_extract("hello", "{}")


# ---------- high-level extractors ----------


@patch("mcp_docs.extractors._llm_extract", return_value={"vendor": "Acme", "total": 100.0})
@patch("mcp_docs.extractors._read_pdf", return_value="invoice content")
def test_extract_invoice(mock_read, mock_llm):
    result = extractors.extract_invoice(Path("/fake/invoice.pdf"))
    assert result == {"vendor": "Acme", "total": 100.0}
    mock_llm.assert_called_once()
    schema = mock_llm.call_args[0][1]
    assert "vendor" in schema
    assert "total" in schema


@patch("mcp_docs.extractors._llm_extract", return_value={"parties": ["A", "B"]})
@patch("mcp_docs.extractors._read_pdf", return_value="contract content")
def test_extract_contract(mock_read, mock_llm):
    result = extractors.extract_contract(Path("/fake/contract.pdf"))
    assert result["parties"] == ["A", "B"]


@patch("mcp_docs.extractors._llm_extract", return_value={"name": "John", "age": "30"})
@patch("mcp_docs.extractors._read_pdf", return_value="generic content")
def test_extract_generic(mock_read, mock_llm):
    result = extractors.extract_generic(Path("/fake/doc.pdf"), ["name", "age"])
    assert result == {"name": "John", "age": "30"}
    schema = mock_llm.call_args[0][1]
    assert '"name"' in schema
    assert '"age"' in schema

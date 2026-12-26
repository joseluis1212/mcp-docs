"""Tests for the MCP server tool wrappers."""

from unittest.mock import patch

from mcp_docs import server


def test_server_module_exports():
    assert server.mcp is not None
    assert callable(server.extract_invoice_tool)
    assert callable(server.extract_contract_tool)
    assert callable(server.extract_generic_tool)


@patch("mcp_docs.server.extract_invoice", return_value={"vendor": "Acme"})
def test_invoice_tool_delegates(mock_extract):
    result = server.extract_invoice_tool("/documents/invoice.pdf")
    assert result == {"vendor": "Acme"}
    mock_extract.assert_called_once()


@patch("mcp_docs.server.extract_contract", return_value={"parties": ["A"]})
def test_contract_tool_delegates(mock_extract):
    result = server.extract_contract_tool("/documents/contract.pdf")
    assert result == {"parties": ["A"]}


@patch("mcp_docs.server.extract_generic", return_value={"name": "John"})
def test_generic_tool_delegates(mock_extract):
    result = server.extract_generic_tool("/documents/doc.pdf", ["name"])
    assert result == {"name": "John"}
    args = mock_extract.call_args[0]
    assert args[1] == ["name"]

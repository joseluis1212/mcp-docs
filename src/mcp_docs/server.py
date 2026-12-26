"""mcp-docs — MCP server for structured document extraction."""

from pathlib import Path

from mcp.server.fastmcp import FastMCP

from .extractors import extract_contract, extract_generic, extract_invoice
from .metering import meter

mcp = FastMCP("mcp-docs")


@mcp.tool()
@meter(tool="extract_invoice")
def extract_invoice_tool(pdf_path: str) -> dict:
    """Extract vendor, line items, totals, and dates from an invoice PDF.

    Pass a path relative to /documents, e.g. "documents/invoice.pdf".
    """
    return extract_invoice(Path(pdf_path))


@mcp.tool()
@meter(tool="extract_contract")
def extract_contract_tool(pdf_path: str) -> dict:
    """Extract parties, term, clauses, and signature dates from a contract PDF.

    Pass a path relative to /documents, e.g. "documents/contract.pdf".
    """
    return extract_contract(Path(pdf_path))


@mcp.tool()
@meter(tool="extract_generic")
def extract_generic_tool(pdf_path: str, fields: list[str]) -> dict:
    """Extract arbitrary fields you describe from any PDF.

    `fields` is a list of field names, e.g. ["name", "date", "amount"].
    """
    return extract_generic(Path(pdf_path), fields)


def main() -> None:
    mcp.run()  # stdio transport


if __name__ == "__main__":
    main()

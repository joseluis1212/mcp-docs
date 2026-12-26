"""Integration tests: hit a real LLM provider.

These tests are SKIPPED by default. To run them:

    RUN_INTEGRATION_TESTS=1 pytest -m integration

They also require the relevant API key to be set in the environment:

    OPENAI_API_KEY      (if LLM_PROVIDER=openai)
    ANTHROPIC_API_KEY   (if LLM_PROVIDER=anthropic)

These run in CI only on schedule / manual trigger — never on PRs.
"""

import os
from pathlib import Path

import pytest

from mcp_docs.extractors import extract_contract, extract_invoice

pytestmark = pytest.mark.integration

RUN = os.getenv("RUN_INTEGRATION_TESTS", "").lower() in ("1", "true", "yes")

if not RUN:
    pytest.skip(
        "integration tests disabled — set RUN_INTEGRATION_TESTS=1 to enable",
        allow_module_level=True,
    )

FIXTURES = Path(__file__).resolve().parent / "fixtures"
INVOICE_PDF = FIXTURES / "sample-invoice.pdf"
CONTRACT_PDF = FIXTURES / "sample-contract.pdf"


@pytest.fixture(scope="module", autouse=True)
def _require_fixtures():
    if not INVOICE_PDF.exists() or not CONTRACT_PDF.exists():
        pytest.skip(
            "fixtures missing — run `python tests/fixtures/generate_fixtures.py`"
        )


@pytest.fixture(scope="module", autouse=True)
def _require_api_key():
    provider = os.getenv("LLM_PROVIDER", "openai")
    if provider == "openai" and not os.getenv("OPENAI_API_KEY"):
        pytest.skip("OPENAI_API_KEY not set")
    if provider == "anthropic" and not os.getenv("ANTHROPIC_API_KEY"):
        pytest.skip("ANTHROPIC_API_KEY not set")


def test_extract_invoice_live():
    result = extract_invoice(INVOICE_PDF)

    assert isinstance(result, dict)
    assert "vendor" in result and result["vendor"]
    assert "Acme" in result["vendor"] or "ACME" in result["vendor"].upper()

    assert "invoice_number" in result
    assert "0042" in str(result["invoice_number"])

    assert "total" in result
    total = float(str(result["total"]).replace(",", "").replace("$", ""))
    assert total == pytest.approx(2000.0, abs=0.01)

    assert "currency" in result
    assert result["currency"].upper() == "USD"


def test_extract_contract_live():
    result = extract_contract(CONTRACT_PDF)

    assert isinstance(result, dict)
    assert "parties" in result
    parties = result["parties"]
    assert isinstance(parties, list) and len(parties) >= 2

    joined = " ".join(str(p) for p in parties).lower()
    assert "acme" in joined
    assert "globex" in joined

    assert "term_months" in result
    assert int(result["term_months"]) == 12

    assert "key_clauses" in result
    assert isinstance(result["key_clauses"], list)
    assert len(result["key_clauses"]) >= 1

"""Generate synthetic PDF fixtures for integration tests.

Run once and commit the resulting files:
    python tests/fixtures/generate_fixtures.py
"""

from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

HERE = Path(__file__).resolve().parent


def make_invoice(path: Path) -> None:
    c = canvas.Canvas(str(path), pagesize=letter, invariant=1)
    c.setTitle("Sample Invoice")
    c.setAuthor("mcp-docs fixture generator")

    c.setFont("Helvetica-Bold", 20)
    c.drawString(72, 720, "INVOICE")

    c.setFont("Helvetica", 12)
    lines = [
        "Vendor: Acme Corporation",
        "Invoice Number: INV-2026-0042",
        "Date: 2026-01-15",
        "Due Date: 2026-02-14",
        "Currency: USD",
    ]
    y = 680
    for line in lines:
        c.drawString(72, y, line)
        y -= 20

    c.drawString(72, 560, "Line Items:")
    c.drawString(92, 540, "- Consulting services (10 hours @ $150/hr): $1,500.00")
    c.drawString(92, 520, "- Software license: $500.00")

    c.setFont("Helvetica-Bold", 14)
    c.drawString(72, 480, "Total: $2,000.00")

    c.showPage()
    c.save()


def make_contract(path: Path) -> None:
    c = canvas.Canvas(str(path), pagesize=letter, invariant=1)
    c.setTitle("Sample Service Agreement")
    c.setAuthor("mcp-docs fixture generator")

    c.setFont("Helvetica-Bold", 20)
    c.drawString(72, 720, "SERVICE AGREEMENT")

    c.setFont("Helvetica", 12)
    body = [
        "This Agreement is entered into on January 15, 2026,",
        'between Acme Corporation (the "Provider") and',
        'Globex Industries (the "Client").',
    ]
    y = 680
    for line in body:
        c.drawString(72, y, line)
        y -= 20

    c.drawString(72, 600, "Term: 12 months")
    c.drawString(72, 580, "Key Clauses:")
    clauses = [
        "1. Payment terms: Net 30 days.",
        "2. Confidentiality: Both parties agree to protect",
        "   proprietary information.",
        "3. Termination: Either party may terminate with",
        "   30 days written notice.",
    ]
    y = 560
    for line in clauses:
        c.drawString(92, y, line)
        y -= 20

    c.drawString(72, 440, "Signed: Acme Corporation")
    c.drawString(72, 420, "Date: January 15, 2026")

    c.showPage()
    c.save()


def main() -> None:
    invoice = HERE / "sample-invoice.pdf"
    contract = HERE / "sample-contract.pdf"
    make_invoice(invoice)
    make_contract(contract)
    print(f"wrote {invoice.relative_to(HERE.parent.parent)}")
    print(f"wrote {contract.relative_to(HERE.parent.parent)}")


if __name__ == "__main__":
    main()

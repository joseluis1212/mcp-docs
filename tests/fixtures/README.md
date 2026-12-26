# Test fixtures

This directory contains small synthetic PDFs used by the integration tests.

| File | Purpose | Content |
| --- | --- | --- |
| `sample-invoice.pdf` | Invoice extraction test | Acme → Globex, $2,000 total |
| `sample-contract.pdf` | Contract extraction test | 12-month service agreement |

## Regenerating fixtures

The PDFs are committed to the repo so tests work out of the box. If you need to regenerate them (e.g. after changing the generator):

```bash
pip install -e ".[dev]"
python tests/fixtures/generate_fixtures.py
```

Both files should be **byte-identical** to the committed versions if the generator hasn't changed. If a diff appears, decide whether the fixture change is intentional and commit it.

## Why commit synthetic fixtures?

- **Privacy:** never commit real invoices or contracts — they contain PII.
- **Determinism:** integration tests assert on known field values.
- **Offline:** contributors without an LLM key still have valid fixtures to explore the parsing layer with.

## What not to commit

- ❌ Real customer documents
- ❌ Scanned PDFs (image-only; text extraction won't work without OCR)
- ❌ Large files (keep fixtures under ~10KB each)

"""Document extractors: PDF parsing + LLM-backed field extraction."""

import json
import os
from pathlib import Path

from pypdf import PdfReader


def _read_pdf(path: Path) -> str:
    """Extract plain text from a PDF, raising on missing or empty files."""
    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {path}")
    reader = PdfReader(str(path))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    if not text.strip():
        raise ValueError(f"No extractable text in: {path}")
    return text


def _llm_extract(text: str, schema: str) -> dict:
    """Send text + JSON schema to the configured LLM, return parsed dict."""
    provider = os.getenv("LLM_PROVIDER", "openai")

    if provider == "openai":
        from openai import OpenAI

        # The SDK reads the OpenAI key from the environment automatically.
        client = OpenAI()
        resp = client.chat.completions.create(
            model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
            messages=[
                {
                    "role": "system",
                    "content": f"Return ONLY valid JSON matching this schema: {schema}",
                },
                {"role": "user", "content": text},
            ],
            response_format={"type": "json_object"},
        )
        raw = resp.choices[0].message.content

    elif provider == "anthropic":
        import anthropic

        # The SDK reads the Anthropic key from the environment automatically.
        client = anthropic.Anthropic()
        msg = client.messages.create(
            model=os.getenv("LLM_MODEL", "claude-3-5-haiku-latest"),
            max_tokens=2048,
            system=f"Return ONLY valid JSON matching this schema: {schema}",
            messages=[{"role": "user", "content": text}],
        )
        raw = msg.content[0].text

    elif provider == "ollama":
        import httpx

        base = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        r = httpx.post(
            f"{base}/api/generate",
            json={
                "model": os.getenv("LLM_MODEL", "llama3.1"),
                "prompt": f"Return ONLY valid JSON matching: {schema}\n\n{text}",
                "stream": False,
            },
            timeout=120,
        )
        r.raise_for_status()
        raw = r.json()["response"]

    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")

    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"LLM returned invalid JSON: {e}") from e


def extract_invoice(path: Path) -> dict:
    """Extract structured fields from an invoice PDF."""
    text = _read_pdf(path)
    schema = (
        '{"vendor": "string", "invoice_number": "string", "total": 0.0, '
        '"currency": "string", "date": "YYYY-MM-DD", "due_date": "YYYY-MM-DD"}'
    )
    return _llm_extract(text, schema)


def extract_contract(path: Path) -> dict:
    """Extract structured fields from a contract PDF."""
    text = _read_pdf(path)
    schema = (
        '{"parties": ["string"], "term_months": 0, '
        '"signature_date": "YYYY-MM-DD", "key_clauses": ["string"]}'
    )
    return _llm_extract(text, schema)


def extract_generic(path: Path, fields: list[str]) -> dict:
    """Extract arbitrary named fields from any PDF."""
    text = _read_pdf(path)
    schema = "{" + ", ".join(f'"{f}": "string"' for f in fields) + "}"
    return _llm_extract(text, schema)

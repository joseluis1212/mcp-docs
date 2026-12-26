# Security Policy

## Supported versions

mcp-docs is in early development. Security fixes are applied to the latest minor release only.

| Version | Supported |
| ------- | --------- |
| 0.1.x   | ✅        |
| < 0.1   | ❌        |

## Reporting a vulnerability

**Do not open a public issue for security problems.**

Please report vulnerabilities privately via [GitHub Security Advisories](https://github.com/joseluis1212/mcp-docs/security/advisories/new) (Security tab → "Report a vulnerability"). If you can't use advisories, email the maintainers at **security@your-domain.example**.

Include in your report:

- **Description** of the issue and its impact
- **Reproduction steps** (PoC or minimal example)
- **Affected versions** and configurations
- **Suggested fix** if you have one

We aim to:

- Acknowledge your report within **3 business days**
- Provide an initial assessment within **7 business days**
- Ship a fix or mitigation within **30 days** for high-severity issues

We'll credit you in the release notes unless you prefer to remain anonymous.

## Scope

### In scope

- The `mcp-docs` server code (`src/mcp_docs/`)
- The published Docker image
- The official MCP tool interfaces

### Out of scope

- Vulnerabilities in third-party dependencies (report those upstream; we'll bump versions)
- Issues requiring physical access to the user's machine
- Prompt injection / LLM jailbreaks against the *underlying model* (but please report if our prompts can be trivially manipulated to bypass schema validation)
- Social engineering

## Security model — how mcp-docs handles your data

Understanding the trust model helps you report accurately.

1. **Documents stay local.** `mcp-docs` reads PDFs from a mounted directory (`/documents`, read-only). It never uploads the raw PDF; it sends extracted *text* to your configured LLM provider for field extraction.
2. **Your API keys stay in your environment.** Self-host mode reads `OPENAI_API_KEY` / `ANTHROPIC_API_KEY` from `.env` or the process environment. Keys are never logged.
3. **No telemetry in self-host mode.** When `MCP_DOCS_HOSTED=false` (the default), the metering hook is a no-op. No network calls leave your machine except to the LLM provider you configured.
4. **Output is validated.** The LLM response is parsed as JSON. Malformed output raises an error rather than propagating to your agent.

## Hardening checklist for self-hosters

If you run mcp-docs in a shared or corporate environment:

- Mount `/documents` from a dedicated folder — never your home directory
- Run the container as a non-root user (add `--user $(id -u):$(id -g)` to `docker compose run`)
- Restrict outbound network access to your LLM provider's domain only
- Rotate LLM API keys on a regular schedule
- Audit the extracted text before acting on it if you process untrusted PDFs
- Treat PDFs from untrusted sources as potentially malicious (malformed PDFs can trigger parser bugs in `pypdf` — pin the dependency and update regularly)

## Dependencies

We run `pip-audit` in CI on every PR. If you find a vulnerable transitive dependency, open an issue with the `security` label or report privately — we'll fast-track the bump.

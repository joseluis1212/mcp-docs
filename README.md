<div align="center">

# 📄 mcp-docs

**Give any AI agent the ability to read your documents — invoices, contracts, PDFs — and return clean, structured data.**

[![CI](https://github.com/joseluis1212/mcp-docs/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/joseluis1212/mcp-docs/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/joseluis1212/mcp-docs/branch/main/graph/badge.svg)](https://codecov.io/gh/joseluis1212/mcp-docs)
[![GitHub release](https://img.shields.io/github/v/release/joseluis1212/mcp-docs?include_prereleases&sort=semver)](https://github.com/joseluis1212/mcp-docs/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![MCP compatible](https://img.shields.io/badge/MCP-compatible-8A2BE2.svg)](https://modelcontextprotocol.io)
[![Docker ready](https://img.shields.io/badge/docker-ready-2496ED.svg)](https://www.docker.com/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![GitHub stars](https://img.shields.io/github/stars/joseluis1212/mcp-docs?style=social)](https://github.com/joseluis1212/mcp-docs/stargazers)

[Quickstart](#-quickstart) · [Features](#-features) · [Clients](#-works-with) · [Self-hosting](#-self-hosting) · [Roadmap](#-roadmap) · [Contributing](#-contributing)

</div>

---

> **Demo:** drop a PDF invoice into Claude Desktop and ask *"extract the vendor, total, and due date."*
> *(GIF coming in v0.2 — add yours via PR!)*

## 🎯 The problem

Every company has a folder full of PDFs — invoices, contracts, receipts — and every AI agent is blind to them. Building a document-extraction integration from scratch means: parsing PDFs, prompting an LLM, validating output, handling errors, and wiring it into your agent. **You do this once per client and once per project. It's the same code every time.**

**mcp-docs** is a Model Context Protocol server that does it once, properly. Point your agent at it, and it can extract structured data from any document.

## ✨ Features

- **📄 PDF → structured JSON** — extract invoices, contracts, receipts with a schema you define.
- **🔌 Works with any MCP client** — Claude Desktop, Cursor, Cline, and anything that speaks MCP.
- **🔒 Runs locally, your keys** — self-host with `docker compose up`. Your documents never leave your machine.
- **🧩 Bring your own LLM** — OpenAI, Anthropic, or a local Ollama model via env vars.
- **✅ Validated output** — every extraction is parsed and validated before it reaches your agent.
- **⚡ Zero-config start** — one command, one API key, done.

## 🚀 Quickstart

**1. Clone and configure**

```bash
git clone https://github.com/joseluis1212/mcp-docs.git
cd mcp-docs
cp .env.example .env
# add your LLM API key to .env
mkdir -p documents && cp your-invoice.pdf documents/
```

**2. Build once**

```bash
docker compose build
```

**3. Connect your client** — add this to your Claude Desktop config (`~/Library/Application Support/Claude/claude_desktop_config.json` on macOS, `%APPDATA%\Claude\claude_desktop_config.json` on Windows):

```json
{
  "mcpServers": {
    "docs": {
      "command": "docker",
      "args": [
        "compose",
        "-f", "/absolute/path/to/mcp-docs/docker-compose.yml",
        "run", "--rm", "-T", "mcp-docs"
      ]
    }
  }
}
```

Restart Claude Desktop. Ask it to extract an invoice. 🎉

> **Why `-T`?** MCP speaks over stdin/stdout. A pseudo-TTY corrupts that stream. `-T` disables TTY allocation — without it, the client sees garbled output. This is the #1 reason MCP-over-Docker setups appear "broken".

## 🧰 Tools exposed

| Tool | Description | Input | Output |
|---|---|---|---|
| `extract_invoice_tool` | Extract vendor, line items, totals, dates | `pdf_path` | Structured JSON |
| `extract_contract_tool` | Extract parties, term, clauses, signature dates | `pdf_path` | Structured JSON |
| `extract_generic_tool` | Extract any fields you describe | `pdf_path`, `fields[]` | Structured JSON |

Paths are resolved inside the container under `/documents/`. Example: `"documents/invoice.pdf"`.

## 🖥️ Works with

- ✅ **Claude Desktop** (Anthropic)
- ✅ **Cursor**
- ✅ **Cline / Roo Code**
- ✅ **Any MCP-compatible client** (stdio transport)

## 🏠 Self-hosting

mcp-docs is **free and open source (MIT)**. Self-host it, modify it, ship it. No feature gates, no telemetry, no metering in self-host mode.

For teams that want zero ops, we offer a **hosted version** with an API key, usage-based billing, and a managed endpoint — plus **Enterprise** with SSO, audit logs, and configurable retention.

→ *Hosted waitlist: [your-link-here]*

See [SECURITY.md](SECURITY.md) for the trust model and hardening checklist.

## 🗺️ Roadmap

- [x] Invoice extraction (PDF)
- [x] Contract extraction
- [x] Generic schema extraction
- [x] OpenAI, Anthropic, Ollama providers
- [ ] DOCX and image support (OCR)
- [ ] Batch processing
- [ ] Spanish/English multi-language schemas
- [ ] Hosted endpoint (paid tier)
- [ ] Team workspace + audit logs (Enterprise)

## 🤝 Contributing

PRs are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and guidelines. Good first issues are labeled [`good first issue`](https://github.com/joseluis1212/mcp-docs/labels/good%20first%20issue).

Contributors are credited in [AUTHORS.md](AUTHORS.md).

## 🔒 Security

See [SECURITY.md](SECURITY.md) for our security policy and how to report vulnerabilities privately. **Do not open public issues for security problems.**

## 📄 License

MIT — see [LICENSE](LICENSE). Use it, fork it, build on it.

## 📚 Citation

If you use mcp-docs in academic work, see [CITATION.cff](CITATION.cff) or use the "Cite this repository" button on GitHub.

## 💬 Community

- Discussions: [GitHub Discussions](https://github.com/joseluis1212/mcp-docs/discussions)
- Issues: [GitHub Issues](https://github.com/joseluis1212/mcp-docs/issues)

---

<div align="center">

**If mcp-docs saves you time, give it a ⭐ — it helps others find it.**

[![Star History Chart](https://api.star-history.com/svg?repos=joseluis1212/mcp-docs&type=Date)](https://star-history.com/#joseluis1212/mcp-docs&Date)

</div>

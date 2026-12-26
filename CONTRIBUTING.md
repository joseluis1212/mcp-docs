# Contributing to mcp-docs

Thanks for wanting to contribute! 🎉 This document covers everything you need to go from zero to a merged PR.

## 🧭 Code of Conduct

Be respectful, assume good faith, and keep discussions technical. Harassment or discrimination will not be tolerated.

## 🐛 Reporting bugs

Open an issue with:
- **What you did** (exact commands / client config)
- **What you expected**
- **What happened** (paste the full error)
- Your OS, Python version, Docker version, and LLM provider

## 💡 Suggesting features

Open a discussion first, not an issue. Describe the *problem* you're solving, not just the solution you imagine.

## 🛠️ Development setup

**Prerequisites:** Python 3.10+, Docker, and one of: an OpenAI key, an Anthropic key, or a local Ollama.

```bash
git clone https://github.com/joseluis1212/mcp-docs.git
cd mcp-docs

# Create a virtualenv
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# Install with dev dependencies
pip install -e ".[dev]"

# Copy env and add your keys
cp .env.example .env

# Run the test suite
pytest -v

# Lint
ruff check .
```

Running the server locally (without Docker)

```bash
PYTHONPATH=src python -m mcp_docs.server
```

This runs over stdio. You won't see output — that's expected. Point an MCP client at it to interact.

Running with Docker

```bash
docker compose build
docker compose run --rm -T mcp-docs
```

🧪 Tests

· Every PR must include tests for new behavior. No exceptions.
· Tests must not make real network calls. Mock LLM providers with unittest.mock.patch.
· Keep tests fast (<5s total). If a test needs a fixture file, commit it under tests/fixtures/.

```bash
pytest -v                         # run all
pytest tests/test_extractors.py   # one file
pytest -k invoice                 # match by name
```

📏 Code style

· Formatter/linter: ruff (configured in pyproject.toml). Run ruff check . --fix before committing.
· Type hints: required on all public functions.
· Docstrings: required on all MCP tools (they become the description the LLM sees — this matters for agent behavior).
· No print() in server code. Use logging if you must log.

🌿 Branching & commits

· Branch from main: git checkout -b feat/ocr-support
· Commit style: conventional commits (feat:, fix:, docs:, test:, chore:)
· Keep PRs focused. One concern per PR.

🔁 Pull request process

1. Fork, branch, commit, push.
2. Open a PR against main. Fill in the template.
3. CI runs lint + tests on Python 3.10, 3.11, 3.12 plus a Docker build. All checks must pass.
4. A maintainer reviews. Address feedback in new commits (don't force-push mid-review).
5. Squash-merge when approved.

🏷️ Good first issues

Look for issues labeled good first issue. These are scoped to be self-contained and don't require deep knowledge of the codebase. Common ones:

· Adding a new extractor (e.g. extract_receipt)
· Adding support for a new LLM provider
· Improving error messages
· Documentation improvements

📂 Project layout

```
src/mcp_docs/
├── server.py        # MCP tools — thin wrappers, keep logic out
├── extractors.py    # PDF parsing + LLM calls — where the work happens
└── metering.py      # Free/paid boundary — no-op in self-host mode
tests/               # Mirror of src/ — one test file per module
examples/            # Client configs (Claude, Cursor, etc.)
```

Where to add code:

· New MCP tool → server.py (decorator + delegate) + extractors.py (logic) + tests/test_extractors.py
· New LLM provider → extractors.py::_llm_extract + test in test_extractors.py
· Bug fix → test that reproduces it first, then fix

🔐 Security

Do not commit real API keys, customer PDFs, or any PII. .env and documents/ are gitignored — don't override that.

Report security issues privately to the maintainers, not via public issues.

📄 License

By contributing, you agree your contributions are licensed under the MIT License (see LICENSE).

---

Questions? Open a discussion. We're friendly.

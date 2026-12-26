## Summary

<!-- One or two sentences on what this PR does and why. -->

## Type of change

- [ ] 🐛 Bug fix
- [ ] ✨ New feature (new MCP tool / new extractor / new provider)
- [ ] 📝 Documentation only
- [ ] 🧪 Test-only change
- [ ] 🏗️ Build / CI / chore

## Related issue

Closes #

## How I tested

<!-- Commands you ran and what you saw. Paste relevant output. -->

```bash
ruff check .
pytest -v
```

Checklist

☐ I added tests for new behavior (required for features and bug fixes)
☐ ruff check . passes locally
☐ pytest -v passes locally
☐ I updated the docs (README.md / README.es.md) if the user-facing API changed
☐ I did not commit any .env, API keys, or real user documents
☐ If this adds an MCP tool: its docstring clearly describes what it does and what it returns

Breaking change?

☐ Yes — this changes the behavior of an existing tool or config
☐ No

<!-- If yes, describe migration steps for existing users. -->

# Contributing to `mcp-server-webex-cc-docs`

Thank you for your interest in contributing to **Webex Contact Center API Docs MCP Server**!

## 🛠️ Development Setup

1. **Fork & clone the repository:**
   ```bash
   git clone https://github.com/tomas0622/mcp-server-webex-cc-docs.git
   cd mcp-server-webex-cc-docs
   ```

2. **Create a virtual environment and install dependencies:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   source .venv/bin/activate

   pip install -r requirements.txt
   ```

3. **Configure environment variables (optional for live API testing):**
   ```bash
   cp .env.example .env
   ```
   Never commit `.env` or any real OAuth tokens.

---

## 🔄 Updating Documentation & SQLite Index

If Cisco publishes new Webex Contact Center endpoints on the official portal, run the ETL pipeline to regenerate `docs/*.md` and `data/webex_cc_docs.db`:

```bash
python -m src.pipeline.build_all
```

---

## ✅ Running Verification Checks

Before submitting a Pull Request, verify that the MCP server and local database queries work cleanly:

```python
python -c "
from src.server import (
    list_webex_cc_domains,
    list_webex_cc_categories,
    search_webex_cc_api_docs,
    get_webex_cc_endpoint_schema,
    get_webex_cc_env_status,
)
assert len(list_webex_cc_domains()) == 8
assert len(list_webex_cc_categories('configuration')) > 0
res = search_webex_cc_api_docs('agent profile', domain='configuration')
assert len(res) > 0
schema = get_webex_cc_endpoint_schema(res[0]['section_number'], domain='configuration')
assert 'error' not in schema
assert isinstance(get_webex_cc_env_status(), dict)
print('All checks passed!')
"
```

---

## 📬 Submitting Pull Requests

1. Create a feature or fix branch from `main` (e.g., `feat/add-filter`, `fix/fts5-query`).
2. Keep changes focused and well-documented.
3. Ensure no secrets, `.env` files, or personal tokens are included.
4. Open a Pull Request describing the motivation and testing performed.

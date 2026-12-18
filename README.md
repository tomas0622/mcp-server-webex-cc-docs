# Webex Contact Center API Docs MCP Server (`webex-cc-api-docs-mcp`)

[![MCP Protocol](https://img.shields.io/badge/Model%20Context%20Protocol-Enabled-blue.svg)](https://modelcontextprotocol.io)
[![API Endpoints](https://img.shields.io/badge/Webex%20CC%20APIs-442%20Endpoints-00bceb.svg)](https://developer.webex.com/webex-contact-center/docs/webex-contact-center)

**An MCP (Model Context Protocol) server providing fast, local full-text search, complete OpenAPI JSON schemas, and authenticated live API execution for all official Webex Contact Center Developer APIs.**

---

## 💡 What Problem Does This Solve? (Why Use This MCP Server?)

### 🔴 The Problem: Hallucinations, Regional Confusion & Token Cost
When AI Agents or developers build integrations for Webex Contact Center, they face three major bottlenecks:
- **LLM Hallucinations:** Models frequently guess legacy `developer.webex-cx.com` paths, invent `{orgId}`/`{orgid}` route structures, or misidentify required `cjp:*` OAuth scopes (`cjp:config_read`, `cjp:config_write`, `cjp:user`), leading to `401 Unauthorized`, `403 Forbidden`, or `404 Not Found`.
- **Context Window Exhaustion:** The official Webex Contact Center OpenAPI specification spans **442 endpoints** across 8 domains (Configuration, Desktop, Data, Flow Orchestration, Journey, AI, Media & Routing, and Native Campaign Manager). Loading megabytes of raw specs into context is slow and expensive.
- **Manual Testing Friction:** Switching between docs and Postman/curl scripts slows down API discovery and troubleshooting.

### 🟢 The Solution: Zero-Token Local Search, Exact Schemas & `.env`-Powered Execution
This MCP server acts as an **authoritative, local technical reference and live API client** for your AI Assistant:
- Queries the local **SQLite FTS5 database in <5 milliseconds** to locate exact endpoints and retrieve complete OpenAPI schemas on demand.
- Executes live authenticated requests safely via `call_webex_cc_api` using credentials loaded from `.env` (`WEBEX_CC_ACCESS_TOKEN`, `WEBEX_CC_BASE_URL`, `WEBEX_CC_ORG_ID`).

### 🎯 Real-World Examples & Use Cases

1. **⚙️ Contact Center Provisioning & Configuration**
   - **User Prompt:** *"How do I list or create Agent Profiles and Entry Points in Webex Contact Center?"*
   - **MCP Action:** Uses `search_webex_cc_api_docs("agent profile", domain="configuration")` -> Calls `get_webex_cc_endpoint_schema` to inspect `{orgid}` path parameters, pagination flags, and `cjp:config_read` / `cjp:config_write` scopes.

2. **📊 Reporting, Search & GraphQL Data Extraction**
   - **User Prompt:** *"Which endpoint lets me query historical task/interaction data or captures?"*
   - **MCP Action:** Searches the `data` domain -> Returns exact endpoints, request payloads, and response schemas.

3. **🎧 Agent Desktop & Call Control Automation**
   - **User Prompt:** *"How do I retrieve buddy agents or manage agent state via Desktop APIs?"*
   - **MCP Action:** Searches `desktop` domain -> Finds `POST /v1/agents/buddyList` and inspects required headers/body schemas.

4. **🔀 Flow Orchestration & Customer Journey (CJDS)**
   - **User Prompt:** *"How do I create a Custom Function in Flow Orchestration or add identities in Journey?"*
   - **MCP Action:** Searches `flow-orchestration` or `journey` domains -> Retrieves complete JSON schemas and executes live tests via `call_webex_cc_api`.

---

## 🌟 Why This Architecture? (Dual-Layer Documentation)

This repository implements a **scalable, reproducible, and Git-versioned documentation pipeline** designed specifically for AI Agents and developers:

1. **Layer 1: Markdown Artifacts in Git (`docs/<domain>.md`)**
   - Clean, structured Markdown documentation for all **8 Webex Contact Center API domains** is generated automatically from the official Webex Developer Portal (`developer.webex.com/webex-contact-center/docs/webex-contact-center`).
   - Re-running the ETL pipeline produces clean Git diffs whenever Cisco updates Webex Contact Center APIs.
2. **Layer 2: SQLAlchemy + SQLite FTS5 Index (`data/webex_cc_docs.db`)**
   - Relational SQLite database managed via **SQLAlchemy 2.0 ORM** paired with **SQLite FTS5 (Full-Text Search)** for sub-millisecond keyword search across all **442 endpoints**.

---

## 📦 What's Included?

The server indexes **442 official Webex Contact Center endpoints** across **8 service domains**:

| Domain | Categories | Endpoints | Generated Document | Description |
| :--- | :---: | :---: | :--- | :--- |
| **`ai`** | 3 | 4 | `docs/ai.md` | Agent Summaries, Topic Analytics, AI Assistant APIs. |
| **`configuration`** | 29 | 282 | `docs/configuration.md` | Address Books, Agent Profiles, Entry Points, Queues, Teams, Skills, Sites, Audio Files. |
| **`data`** | 10 | 26 | `docs/data.md` | Data Sources, Search, GraphQL, Captures & Reporting APIs. |
| **`desktop`** | 4 | 46 | `docs/desktop.md` | Agent State, Buddy Agents, Tasks, Call Control, Consult/Conference/Transfer. |
| **`flow-orchestration`** | 6 | 31 | `docs/flow-orchestration.md` | Flows, Custom Functions, Global Variables, Connectors. |
| **`journey`** | 6 | 38 | `docs/journey.md` | Customer Journey Data Service (CJDS), Customer Identification, Profiles & Events. |
| **`media-and-routing`** | 2 | 5 | `docs/media-and-routing.md` | Campaign Manager, Media & Routing APIs. |
| **`native-campaign-manager`** | 3 | 10 | `docs/native-campaign-manager.md` | Native Campaign Groups, Campaigns, Dialing Lists. |
| **TOTAL** | **63** | **442** | — | — |

---

## 🛠️ Installation & Setup

1. **Install dependencies:**
   ```bash
   cd mcp-server-webex-cc-docs
   pip install -r requirements.txt
   ```

2. **Configure environment variables (`.env`):**
   ```bash
   cp .env.example .env
   ```
   Set your Webex Contact Center credentials in `.env`:
   - `WEBEX_CC_ACCESS_TOKEN`: Your OAuth2 Access Token (falls back to `WEBEX_ACCESS_TOKEN` or `WEBEX_TOKEN`).
   - `WEBEX_CC_BASE_URL`: Regional API host (default: `https://api.wxcc-us1.cisco.com`).
   - `WEBEX_CC_ORG_ID`: Optional Organization ID for automatic `{orgId}` / `{orgid}` path substitution.

3. **Run the automated ETL pipeline (Optional - Refresh docs and DB index from the official portal):**
   ```bash
   python -m src.pipeline.build_all
   ```

4. **Start the MCP Server:**
   ```bash
   python -m src.server
   ```
   *(On Windows with Conda `mcp-env`, you can also execute `run.bat` directly.)*

---

## 🔌 How to Connect This MCP Server (Configuration)

### 1. Gemini CLI / Google Antigravity / Gemini Code Assist
Add this to your MCP settings file (e.g., `~/.gemini/settings.json` or `mcp_config.json`):

```json
{
  "mcpServers": {
    "webex-cc-api-docs": {
      "command": "python",
      "args": [
        "/path/to/mcp-server-webex-cc-docs/src/server.py"
      ]
    }
  }
}
```

### 2. Claude Desktop / Cursor (`claude_desktop_config.json`)
```json
{
  "mcpServers": {
    "webex-cc-api-docs": {
      "command": "python",
      "args": [
        "/path/to/mcp-server-webex-cc-docs/src/server.py"
      ]
    }
  }
}
```

---

## 🤖 MCP Tools Exposed for AI Agents

- `list_webex_cc_domains()` — Lists all 8 Webex Contact Center domains and their endpoint counts.
- `list_webex_cc_categories(domain)` — Lists all categories available within a specific domain.
- `search_webex_cc_api_docs(query, domain=None, category=None, limit=15)` — Sub-millisecond SQLite FTS5 search across all 442 endpoints.
- `get_webex_cc_endpoint_schema(endpoint, domain=None)` — Reads the exact line range from `docs/<domain>.md` and returns the complete OpenAPI JSON schema, parameter table, required scopes, and HTTP response codes.
- `get_webex_cc_env_status()` — Safely checks `.env` / environment variable configuration without exposing secret tokens.
- `call_webex_cc_api(method, path, params=None, json_body=None, base_url=None, timeout=20)` — Executes live HTTP requests against Webex Contact Center APIs using the configured token, with automatic `{orgId}` substitution and `429 Retry-After` handling.

---

## 📁 Repository Structure

```text
mcp-server-webex-cc-docs/
├── agent-skills/                  # AI Agent Skills (instructions & templates)
│   └── webex-cc-api-assistant/
│       └── SKILL.md
├── docs/                          # Git-versioned Markdown documentation
│   ├── ai.md
│   ├── configuration.md
│   ├── data.md
│   ├── desktop.md
│   ├── flow-orchestration.md
│   ├── journey.md
│   ├── media-and-routing.md
│   └── native-campaign-manager.md
├── data/
│   └── webex_cc_docs.db           # SQLite FTS5 database indexed via SQLAlchemy
├── src/
│   ├── models/                    # SQLAlchemy ORM models (Domain, Category, Endpoint)
│   │   ├── __init__.py
│   │   └── db.py
│   ├── pipeline/                  # ETL pipeline for automated updates
│   │   ├── __init__.py
│   │   ├── build_all.py           # Main orchestrator CLI
│   │   ├── db_indexer.py          # SQLite FTS5 indexer
│   │   ├── fetcher.py             # Official Webex CC portal extractor
│   │   └── markdown_builder.py    # Markdown generator
│   ├── __init__.py
│   └── server.py                  # MCP FastMCP server + live API client
├── .env.example
├── .gitignore
├── Dockerfile
├── LICENSE
├── README.md
├── requirements.txt
└── run.bat
```

---

## 🧠 AI Agent Skill (`agent-skills/webex-cc-api-assistant`)

This repository includes an official **Agent Skill** in `agent-skills/webex-cc-api-assistant/SKILL.md` that guides any AI Assistant to act as a **Senior Webex Contact Center Developer Companion**:
1. **The 2-Step MCP Workflow:** Always discovering endpoints via `search_webex_cc_api_docs` and inspecting full OpenAPI schemas/scopes via `get_webex_cc_endpoint_schema`.
2. **Live Exploration & Sandbox Scripting:** Executing queries via `call_webex_cc_api` or generating clean Python scripts with regional base URLs (`api.wxcc-us1.cisco.com`, `eu1`, `eu2`, etc.) and `TrackingID` diagnostics.
3. **Security Best Practices:** Reading `WEBEX_CC_ACCESS_TOKEN` from `.env` / environment variables without ever hardcoding tokens.

---

## 👨‍💻 Author & Credits

Created by **Tomas Alejandro Gomez Restrepo**.

---

## 🤝 Contributing & Security

- Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a Pull Request.
- To report security vulnerabilities privately, please follow [SECURITY.md](SECURITY.md).

---

## 📄 License

This project is licensed under the **[MIT License](LICENSE)**.

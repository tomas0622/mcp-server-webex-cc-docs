import os
import re
import sys
import time
import sqlite3
import logging
from typing import Optional, List, Dict, Any

import httpx
from dotenv import load_dotenv

# Ensure project root is in sys.path so 'python /path/to/src/server.py' works anywhere without PYTHONPATH
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# Load environment variables from .env if present (never overrides already-exported env vars)
load_dotenv(os.path.join(ROOT_DIR, ".env"))

logging.basicConfig(
    stream=sys.stderr,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] [%(name)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("webex-cc-api-docs-mcp")

from fastmcp import FastMCP
from src.models.db import Domain, Category, Endpoint, get_session, get_default_db_path

DEFAULT_WXCC_BASE_URL = "https://api.wxcc-us1.cisco.com"
ALLOWED_HTTP_METHODS = {"GET", "POST", "PUT", "PATCH", "DELETE"}

mcp = FastMCP("webex-cc-api-docs-mcp")


def _sanitize_fts_query(raw_query: str) -> str:
    """Convert raw user search text into safe FTS5 prefix-OR tokens."""
    tokens = re.findall(r"[A-Za-z0-9_]+", raw_query)
    if not tokens:
        return ""
    return " OR ".join(f'"{tok}"*' for tok in tokens)


def _get_cc_token() -> Optional[str]:
    return (
        os.getenv("WEBEX_CC_ACCESS_TOKEN")
        or os.getenv("WEBEX_ACCESS_TOKEN")
        or os.getenv("WEBEX_TOKEN")
    )


def _get_cc_base_url(override: Optional[str] = None) -> str:
    url = override or os.getenv("WEBEX_CC_BASE_URL") or DEFAULT_WXCC_BASE_URL
    return url.rstrip("/")


@mcp.tool()
def list_webex_cc_domains() -> List[Dict[str, Any]]:
    """List all available Webex Contact Center API documentation domains and their endpoint counts."""
    logger.info("Executing tool: list_webex_cc_domains")
    session = get_session()
    try:
        domains = session.query(Domain).all()
        return [
            {
                "name": d.name,
                "title": d.title,
                "total_endpoints": d.total_endpoints,
            }
            for d in domains
        ]
    finally:
        session.close()


@mcp.tool()
def list_webex_cc_categories(domain: str) -> List[Dict[str, Any]]:
    """List all API categories available within a specific Webex Contact Center domain.

    Args:
        domain: The domain slug (e.g., 'ai', 'configuration', 'data', 'desktop',
                'flow-orchestration', 'journey', 'media-and-routing', 'native-campaign-manager').
    """
    logger.info("Executing tool: list_webex_cc_categories for domain='%s'", domain)
    session = get_session()
    try:
        d = session.query(Domain).filter_by(name=domain.lower()).first()
        if not d:
            return [{"error": f"Domain '{domain}' not found."}]

        cats = session.query(Category).filter_by(domain_id=d.id).all()
        return [
            {
                "category_name": c.name,
                "slug": c.slug,
            }
            for c in cats
        ]
    finally:
        session.close()


@mcp.tool()
def search_webex_cc_api_docs(
    query: str,
    domain: Optional[str] = None,
    category: Optional[str] = None,
    limit: int = 15,
) -> List[Dict[str, Any]]:
    """Search Webex Contact Center API documentation across all 440+ endpoints using local SQLite FTS5 full-text search.

    Args:
        query: Keyword or phrase to search for (e.g., 'agents', 'address book', 'entry point', 'journey', 'flow').
        domain: Optional domain filter ('ai', 'configuration', 'data', 'desktop',
                'flow-orchestration', 'journey', 'media-and-routing', 'native-campaign-manager').
        category: Optional category filter (e.g., 'Agent', 'Entry Point', 'Address Book').
        limit: Max number of results to return (default 15).
    """
    logger.info(
        "Executing tool: search_webex_cc_api_docs with query='%s', domain='%s', category='%s'",
        query,
        domain,
        category,
    )
    db_path = get_default_db_path()
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    try:
        sql = (
            "SELECT e.*, d.name as domain_name, c.name as category_name "
            "FROM endpoints e "
            "JOIN domains d ON e.domain_id = d.id "
            "JOIN categories c ON e.category_id = c.id"
        )
        conditions: List[str] = []
        params: List[Any] = []

        fts_query = _sanitize_fts_query(query) if query else ""
        if fts_query:
            sql = (
                "SELECT e.*, d.name as domain_name, c.name as category_name "
                "FROM endpoints e "
                "JOIN domains d ON e.domain_id = d.id "
                "JOIN categories c ON e.category_id = c.id "
                "JOIN endpoints_fts fts ON e.id = fts.rowid"
            )
            conditions.append("endpoints_fts MATCH ?")
            params.append(fts_query)

        if domain:
            conditions.append("d.name = ?")
            params.append(domain.lower())

        if category:
            conditions.append("c.name LIKE ?")
            params.append(f"%{category}%")

        if conditions:
            sql += " WHERE " + " AND ".join(conditions)

        sql += " LIMIT ?"
        params.append(max(1, min(limit, 100)))

        rows = cur.execute(sql, params).fetchall()
        return [
            {
                "domain": r["domain_name"],
                "section_number": r["section_number"],
                "title": r["title"],
                "category": r["category_name"],
                "method": r["method"],
                "path": r["path"],
                "summary": r["summary"][:200] if r["summary"] else "",
                "start_line": r["start_line"],
                "end_line": r["end_line"],
                "doc_filepath": r["doc_filepath"],
            }
            for r in rows
        ]
    finally:
        conn.close()


@mcp.tool()
def get_webex_cc_endpoint_schema(endpoint: str, domain: Optional[str] = None) -> Dict[str, Any]:
    """Retrieve the complete OpenAPI documentation block, parameters table, required OAuth scopes, request body, and JSON schemas for a specific Webex Contact Center API endpoint.

    Always call this tool after finding an endpoint with search_webex_cc_api_docs to inspect its full parameters table, required OAuth scopes, and OpenAPI JSON request/response schemas.

    Args:
        endpoint: Can be the section number (e.g., '1.1', '2.1.3'), the HTTP path (e.g., '/v1/agents/buddyList'), or the endpoint title.
        domain: Optional domain filter ('ai', 'configuration', 'data', 'desktop', 'flow-orchestration', 'journey', 'media-and-routing', 'native-campaign-manager').
    """
    logger.info("Executing tool: get_webex_cc_endpoint_schema for endpoint='%s', domain='%s'", endpoint, domain)
    session = get_session()
    try:
        query = session.query(Endpoint).join(Domain)
        if domain:
            query = query.filter(Domain.name == domain.lower())

        ep = query.filter(Endpoint.section_number == endpoint).first()
        if not ep:
            ep = query.filter(Endpoint.path.like(f"%{endpoint}%")).first()
        if not ep:
            ep = query.filter(Endpoint.title.like(f"%{endpoint}%")).first()

        if not ep:
            return {"error": f"Endpoint matching '{endpoint}' not found."}

        result: Dict[str, Any] = {
            "domain": ep.domain.name,
            "section_number": ep.section_number,
            "title": ep.title,
            "method": ep.method,
            "path": ep.path,
            "required_scopes": ep.required_scopes,
            "start_line": ep.start_line,
            "end_line": ep.end_line,
            "full_markdown_content": "",
        }

        try:
            rel_path = ep.doc_filepath.replace("\\", "/")
            if "docs/" in rel_path:
                file_path = os.path.join(ROOT_DIR, "docs", rel_path.split("docs/")[-1])
            else:
                file_path = os.path.join(ROOT_DIR, rel_path)

            with open(file_path, "r", encoding="utf-8") as f:
                all_lines = f.readlines()
                snippet = "".join(all_lines[ep.start_line - 1 : ep.end_line])
                result["full_markdown_content"] = snippet.rstrip()
        except Exception as e:
            result["error"] = f"Error reading markdown file: {str(e)}"

        return result
    finally:
        session.close()


@mcp.tool()
def get_webex_cc_env_status() -> Dict[str, Any]:
    """Check whether Webex Contact Center environment variables (access token, base URL, org ID) are configured without exposing secret values."""
    logger.info("Executing tool: get_webex_cc_env_status")
    token = _get_cc_token()
    token_source = None
    if os.getenv("WEBEX_CC_ACCESS_TOKEN"):
        token_source = "WEBEX_CC_ACCESS_TOKEN"
    elif os.getenv("WEBEX_ACCESS_TOKEN"):
        token_source = "WEBEX_ACCESS_TOKEN"
    elif os.getenv("WEBEX_TOKEN"):
        token_source = "WEBEX_TOKEN"

    return {
        "token_configured": bool(token and token != "your_webex_cc_access_token_here"),
        "token_env_var": token_source,
        "base_url": _get_cc_base_url(),
        "org_id_configured": bool(os.getenv("WEBEX_CC_ORG_ID")),
        "org_id": os.getenv("WEBEX_CC_ORG_ID") or None,
    }


@mcp.tool()
def call_webex_cc_api(
    method: str,
    path: str,
    params: Optional[Dict[str, Any]] = None,
    json_body: Optional[Dict[str, Any]] = None,
    base_url: Optional[str] = None,
    timeout: int = 20,
) -> Dict[str, Any]:
    """Execute a live HTTP request against a Webex Contact Center REST API endpoint using the token from environment variables (.env).

    Always inspect the endpoint schema with get_webex_cc_endpoint_schema first to verify path parameters, query parameters, request body, and required OAuth scopes.

    Args:
        method: HTTP method ('GET', 'POST', 'PUT', 'PATCH', 'DELETE').
        path: Endpoint path (e.g., '/organization/{orgid}/agent-profile') or full URL. If WEBEX_CC_ORG_ID is set, '{orgId}' and '{orgid}' placeholders are automatically substituted.
        params: Optional query string parameters.
        json_body: Optional JSON request body.
        base_url: Optional regional base URL override (defaults to WEBEX_CC_BASE_URL or 'https://api.wxcc-us1.cisco.com').
        timeout: Request timeout in seconds (default 20).
    """
    logger.info("Executing tool: call_webex_cc_api %s %s", method.upper(), path)

    http_method = method.upper().strip()
    if http_method not in ALLOWED_HTTP_METHODS:
        return {"error": f"Unsupported HTTP method '{method}'. Allowed: {sorted(ALLOWED_HTTP_METHODS)}"}

    token = _get_cc_token()
    if not token or token == "your_webex_cc_access_token_here":
        return {
            "error": "Missing Webex Contact Center access token.",
            "hint": "Set WEBEX_CC_ACCESS_TOKEN (or WEBEX_ACCESS_TOKEN) in your .env file or shell environment.",
        }

    org_id = os.getenv("WEBEX_CC_ORG_ID", "").strip()
    resolved_path = path
    if org_id:
        resolved_path = resolved_path.replace("{orgId}", org_id).replace("{orgid}", org_id)

    if re.search(r"\{org[Ii]d\}", resolved_path):
        return {
            "error": f"Path '{resolved_path}' still contains an unresolved orgId placeholder.",
            "hint": "Provide the orgId directly in 'path' or set WEBEX_CC_ORG_ID in your .env file.",
        }

    if resolved_path.startswith("http://") or resolved_path.startswith("https://"):
        url = resolved_path
    else:
        url = f"{_get_cc_base_url(base_url)}/{resolved_path.lstrip('/')}"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    try:
        with httpx.Client(timeout=timeout, follow_redirects=True) as client:
            response = client.request(
                method=http_method,
                url=url,
                headers=headers,
                params=params,
                json=json_body,
            )

            # Single retry on 429 rate limit
            if response.status_code == 429:
                retry_after = min(int(response.headers.get("Retry-After", 5)), 30)
                logger.warning("Rate limited (429). Sleeping %ss before retry.", retry_after)
                time.sleep(retry_after)
                response = client.request(
                    method=http_method,
                    url=url,
                    headers=headers,
                    params=params,
                    json=json_body,
                )

        body: Any
        try:
            body = response.json() if response.content else None
        except Exception:
            body = response.text

        result: Dict[str, Any] = {
            "status_code": response.status_code,
            "ok": response.is_success,
            "url": str(response.url),
            "tracking_id": response.headers.get("trackingid") or response.headers.get("TrackingID"),
            "data": body,
        }

        if response.status_code == 401:
            result["hint"] = "Token expired or invalid. Refresh your Webex Contact Center OAuth2 token."
        elif response.status_code == 403:
            result["hint"] = "Token lacks required OAuth scopes (e.g., cjp:config_read, cjp:config_write) or org role."
        elif response.status_code == 404:
            result["hint"] = "Resource not found or wrong regional base URL (check WEBEX_CC_BASE_URL: us1/eu1/eu2/anz1/ca1/jp1/sg1)."

        return result

    except httpx.TimeoutException:
        return {"error": f"Request timed out after {timeout}s for {http_method} {url}"}
    except Exception as e:
        return {"error": f"Request failed: {str(e)}"}


if __name__ == "__main__":
    logger.info("========================================================================")
    logger.info("Starting webex-cc-api-docs-mcp server")
    logger.info("Database loaded from: %s", get_default_db_path())
    logger.info("========================================================================")
    mcp.run(transport="stdio")

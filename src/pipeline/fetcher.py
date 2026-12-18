import json
import re
from typing import Any, Dict, List, Optional
import httpx

PORTAL_URL = "https://developer.webex.com/webex-contact-center/docs/webex-contact-center"

DOMAIN_CONFIGS: Dict[str, Dict[str, str]] = {
    "ai": {
        "title": "Webex Contact Center: AI",
        "url": PORTAL_URL,
    },
    "configuration": {
        "title": "Webex Contact Center: Configuration",
        "url": PORTAL_URL,
    },
    "data": {
        "title": "Webex Contact Center: Data",
        "url": PORTAL_URL,
    },
    "desktop": {
        "title": "Webex Contact Center: Desktop",
        "url": PORTAL_URL,
    },
    "flow-orchestration": {
        "title": "Webex Contact Center: Flow Orchestration",
        "url": PORTAL_URL,
    },
    "journey": {
        "title": "Webex Contact Center: Journey",
        "url": PORTAL_URL,
    },
    "media-and-routing": {
        "title": "Webex Contact Center: Media And Routing",
        "url": PORTAL_URL,
    },
    "native-campaign-manager": {
        "title": "Webex Contact Center: Native Campaign Manager",
        "url": PORTAL_URL,
    },
}

_STATE_CACHE: Optional[Dict[str, Any]] = None


def extract_initial_state_json(text: str) -> Optional[Dict[str, Any]]:
    for line in text.splitlines():
        if "window.__INITIAL_STATE__ =" in line:
            idx = line.find("window.__INITIAL_STATE__ =")
            json_str = line[idx + len("window.__INITIAL_STATE__ ="):].strip()
            # Replace JavaScript undefined with null for valid JSON parsing
            json_str = re.sub(r"(:\s*)undefined\b", r"\g<1>null", json_str)
            data, _ = json.JSONDecoder().raw_decode(json_str)
            return data
    return None


def find_root_api_node(node: Dict[str, Any], target_titles: List[str]) -> Optional[Dict[str, Any]]:
    title = node.get("title", "")
    if any(target == title or target in title for target in target_titles):
        return node
    for child in node.get("subMenu", []):
        result = find_root_api_node(child, target_titles)
        if result:
            return result
    return None


def fetch_portal_state(force_refresh: bool = False) -> Dict[str, Any]:
    global _STATE_CACHE
    if _STATE_CACHE is not None and not force_refresh:
        return _STATE_CACHE

    response = httpx.get(PORTAL_URL, follow_redirects=True, timeout=30.0)
    response.raise_for_status()

    state = extract_initial_state_json(response.text)
    if not state:
        raise ValueError(f"Could not extract window.__INITIAL_STATE__ from {PORTAL_URL}")

    _STATE_CACHE = state
    return state


def fetch_domain_data(domain_name: str, force_refresh: bool = False) -> Dict[str, Any]:
    if domain_name not in DOMAIN_CONFIGS:
        raise ValueError(f"Unknown domain: '{domain_name}'. Valid domains: {list(DOMAIN_CONFIGS.keys())}")

    config = DOMAIN_CONFIGS[domain_name]
    state = fetch_portal_state(force_refresh=force_refresh)

    nav = state.get("sideNavigation", {}).get("sideNavigationData", {})
    api_ref_node = find_root_api_node(nav, ["API Reference (Contact Center)"])
    search_root = api_ref_node if api_ref_node else nav

    root_node = find_root_api_node(search_root, [config["title"]])
    if not root_node:
        raise ValueError(f"Could not find root API node '{config['title']}' in portal navigation")

    return root_node

import json
import os
import re
from typing import Any, Dict, List, Tuple


def build_markdown_for_domain(domain_name: str, root_node: Dict[str, Any], output_dir: str) -> Tuple[str, int, int]:
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"{domain_name}.md")

    md_lines: List[str] = []
    title = root_node.get("title", f"Webex Contact Center: {domain_name.capitalize()}")
    md_lines.append(f"# {title} Documentation & Schema Reference")
    md_lines.append("")
    md_lines.append(
        f"This document is an automated structured reference of all API endpoints under **{title}**, "
        "including OpenAPI specifications, HTTP methods, paths, parameters, request body schemas, and response schemas."
    )
    md_lines.append("")
    md_lines.append("## Table of Contents")
    md_lines.append("")

    categories = root_node.get("subMenu", [])
    for i, cat in enumerate(categories, 1):
        cat_title = cat.get("title", "").replace("All APIs: ", "").strip()
        slug = re.sub(r"[^a-z0-9-]+", "", cat_title.lower().replace(" ", "-").replace("/", "-").replace(":", "-"))
        md_lines.append(f"- [{i}. {cat_title}](#{i}-{slug})")
    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")

    total_eps = 0

    def format_endpoint(ep: Dict[str, Any], sec_num: str) -> List[str]:
        lines: List[str] = []
        ep_title = ep.get("title", "").strip()
        url = ep.get("url", "")
        versions = ep.get("versions") or [{}]
        spec_wrap = versions[0].get("spec", "{}") if versions else "{}"
        try:
            spec_obj = json.loads(spec_wrap) if isinstance(spec_wrap, str) else spec_wrap
            inner = spec_obj.get("spec", {})
            if isinstance(inner, str):
                inner = json.loads(inner)
        except Exception:
            inner = {}

        method = str(inner.get("method", ep.get("type", ""))).upper()
        path = str(inner.get("path", url))
        desc = inner.get("description", "") or inner.get("summary", "")

        lines.append(f"### {sec_num} {ep_title}")
        lines.append("")
        lines.append(f"**Endpoint:** `{method} {path}`")
        lines.append("")
        if inner.get("deprecated"):
            lines.append("**Status:** `DEPRECATED`")
            lines.append("")
        if desc:
            lines.append(str(desc).strip())
            lines.append("")

        # Security / Scopes
        sec = inner.get("security", [])
        if sec:
            scopes: List[str] = []
            for s in sec:
                if isinstance(s, dict):
                    for _, v in s.items():
                        if isinstance(v, list):
                            scopes.extend(str(item) for item in v)
                        elif v:
                            scopes.append(str(v))
            if scopes:
                lines.append("**Required Scopes:** `" + "`, `".join(sorted(set(scopes))) + "`")
                lines.append("")

        # Parameters
        params = inner.get("parameters", [])
        if params:
            lines.append("#### Parameters")
            lines.append("")
            lines.append("| Name | In | Type | Required | Description |")
            lines.append("| :--- | :--- | :--- | :--- | :--- |")
            for p in params:
                name = str(p.get("name", ""))
                in_loc = str(p.get("in", ""))
                schema = p.get("schema", {})
                p_type = str(schema.get("type", p.get("type", "string")))
                req = "Yes" if p.get("required") else "No"
                p_desc = str(p.get("description", "")).replace("\n", " ").replace("|", "&#124;")
                lines.append(f"| `{name}` | `{in_loc}` | `{p_type}` | {req} | {p_desc} |")
            lines.append("")

        # Request Body
        rb = inner.get("requestBody", {})
        if rb:
            lines.append("#### Request Body Schema")
            lines.append("")
            desc_rb = rb.get("description", "")
            if desc_rb:
                lines.append(str(desc_rb))
                lines.append("")
            content = rb.get("content", {})
            json_content = (
                content.get("application/json")
                or content.get("application/json-patch+json")
                or content.get("multipart/form-data")
                or (next(iter(content.values()), {}) if isinstance(content, dict) else {})
            )
            schema = json_content.get("schema", {}) if isinstance(json_content, dict) else {}
            if schema:
                lines.append("```json")
                lines.append(json.dumps(schema, indent=2))
                lines.append("```")
                lines.append("")

        # Responses
        responses = inner.get("responses", {})
        if responses:
            lines.append("#### Responses")
            lines.append("")
            for code, resp in responses.items():
                r_desc = resp.get("description", "")
                lines.append(f"- **`{code}`** — {r_desc}")
                content = resp.get("content", {}).get("application/json", {})
                schema = content.get("schema", {})
                if schema:
                    lines.append("  ```json")
                    schema_str = json.dumps(schema, indent=2)
                    for schema_line in schema_str.splitlines():
                        lines.append("  " + schema_line)
                    lines.append("  ```")
            lines.append("")

        lines.append("---")
        lines.append("")
        return lines

    for i, cat in enumerate(categories, 1):
        cat_title = cat.get("title", "").replace("All APIs: ", "").strip()
        md_lines.append(f"## {i}. {cat_title}")
        md_lines.append("")

        def process_node(node: Dict[str, Any], prefix: str) -> None:
            nonlocal total_eps
            if not node.get("subMenu"):
                total_eps += 1
                md_lines.extend(format_endpoint(node, prefix))
            else:
                for j, child in enumerate(node.get("subMenu", []), 1):
                    process_node(child, f"{prefix}.{j}")

        for j, child in enumerate(cat.get("subMenu", []), 1):
            process_node(child, f"{i}.{j}")

    out_text = "\n".join(md_lines)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(out_text)

    return output_path, total_eps, len(categories)

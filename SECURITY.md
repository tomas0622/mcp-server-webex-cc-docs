# Security Policy

## 🔒 Reporting a Vulnerability

If you discover a security vulnerability in `mcp-server-webex-cc-docs`, please **do not** open a public GitHub Issue.

Instead, report it privately via **GitHub Security Advisories** (*Security* → *Advisories* → *Report a vulnerability* on this repository) so it can be reviewed and patched before public disclosure.

---

## 🛡️ Credential & Token Handling Best Practices

- Never commit `.env` files, OAuth2 access tokens, refresh tokens, or Organization IDs.
- Always use `.env.example` as a template and keep real credentials in `.env` (already excluded by `.gitignore`) or your shell/MCP client environment variables.
- When sharing logs or screenshots in Issues, redact any `Authorization` headers, tokens, or tenant-specific `TrackingID` / `orgId` values.

# Connector status and policy

## Included
- F-Droid public search/display metadata adapter (read-only).
- Local MCP stdio server.

## Not included in this release
- GitHub API account adapter.
- Notion API account adapter.
- Hugging Face hosted inference adapter.
- Cloudflare deployment adapter.
- Remote MCP server hosting.

ChatGPT connected GitHub or Notion permissions are not transferred to a local Termux/Linux process. QBS requires its own credentials or OAuth authorization if/when those adapters are implemented.

## Security requirements for future adapters
- Read-only by default.
- Store secrets outside the repository with restrictive permissions or OS credential storage.
- Never log tokens, authorization headers, private page content, or secret values.
- Require explicit human approval for writes, publishing, deployment, and deletion.
- Validate remote data as untrusted input.
- Provide timeouts, bounded responses, and clear error states.
- Keep the core usable when a connector is absent or offline.

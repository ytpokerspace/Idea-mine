# QBS Mobile Architecture v0.1.1

## Purpose
A low-resource, rootless local foundation for controlled research-tool orchestration.

## Components
- `qbs.py`: local workspace, manifest, audit, stop/resume and persona-file utilities.
- `bridge_contract.py`: versioned request/response validation and operation/permission allowlists.
- `bridge_runtime.py`: NDJSON dispatch, replay rejection, host approval callback, stop-flag check and audit events.
- `qbs_cli.py`: command-line interface and diagnostics.
- `mcp_server.py`: local MCP stdio server exposing bounded tools.
- `fdroid_api.py`: read-only F-Droid search/display metadata adapter.
- `install.sh`: Linux/macOS/Termux-aware rootless installer.

## Trust boundaries
1. Local QBS core operates on the user's workspace.
2. MCP is a local stdio boundary, not a remote network service.
3. The bridge runtime accepts only operations declared in its allowlist.
4. Approval-gated operations require a host-provided approval callback; the runtime does not manufacture human consent.
5. F-Droid search results are untrusted display metadata, not proof of package authenticity.
6. GitHub, Notion, hosted-model and cloud adapters are not included in this release.

## Resource model
The code uses Python's standard library. Performance and memory limits have not yet been benchmarked on target Android hardware.

## Independent projects
Slush VM and ARC remain independent. Future adapters must use explicit versioned interfaces; this package does not merge their source trees.
# QBS Mobile Roadmap

## Delivered in 0.1.1 candidate
- Rootless local Python foundation.
- Versioned bridge contract and local NDJSON runtime.
- CLI and local workspace persistence.
- SHA-256 data manifest build/verify.
- Local MCP stdio server with bounded tools.
- Read-only F-Droid search metadata adapter.
- Linux/Termux-aware installer.
- Unit tests and trust-boundary documentation.

## Next engineering gates
1. Verify clean installs and tests on Debian/Ubuntu, Fedora, Arch and Android/Termux.
2. Measure memory, CPU, install size and runtime on low-resource Android hardware.
3. Add signed F-Droid repository-index parsing and signer verification before install-related workflows.
4. Add opt-in GitHub and Notion adapters with separate authorization, read-only defaults and explicit write approvals.
5. Add provider-neutral model adapters; keep model access optional and cost-controlled.
6. Implement bounded specialist workforce loading and task execution.
7. Implement Slush VM adapter separately using the existing versioned bridge contract.
8. Add CI matrix, reproducible release archives, checksums and signed release provenance.

## Not included / not claimed
Full autonomous research orchestration, production security certification, cloud hosting, hosted inference, direct GitHub/Notion account integration, Android package installation, complete Slush VM integration, and ARC functionality are not delivered by this starter.
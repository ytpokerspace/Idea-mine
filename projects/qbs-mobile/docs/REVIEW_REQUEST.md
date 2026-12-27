# Independent Review Request

QBS Mobile is an early, MIT-licensed rootless Linux/Android research-tooling foundation by William Gunnell Cox.

We are seeking technical feedback from engineers and maintainers working in:
- MCP protocol and tool-server implementation.
- Python CLI and cross-platform Linux packaging.
- Android/Termux and low-resource environments.
- Software supply-chain verification and F-Droid repository metadata.
- Human-in-the-loop authorization and audit design.

Please review the implementation rather than the project description alone. In particular, inspect the bridge contract/runtime, MCP stdio tool boundary, installer portability and the stated evidence limits.

Current evidence: 37/37 host unit tests passed on CPython 3.13.5/Linux x86_64; isolated installer smoke test passed. Android/Termux hardware verification is pending.

Feedback requested: reproducible install failures, security concerns, interface design issues, missing tests, and recommendations for the next smallest useful milestone.

No funding, endorsement, employment or partnership is implied or requested by this review note.
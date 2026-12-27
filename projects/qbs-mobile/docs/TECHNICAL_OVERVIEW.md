# QBS Mobile — Technical Overview for Independent Review

## Problem
Small devices and low-cost environments are often excluded from experimentation with research orchestration and tool integration because common stacks assume a full Linux workstation, privileged installation, external services or paid APIs.

## Approach
QBS Mobile provides a small rootless local foundation using Python's standard library. It separates a local CLI/workspace, a versioned bridge contract, an approval-aware NDJSON dispatcher, and a local MCP stdio adapter. F-Droid search is an optional read-only metadata source.

## Engineering properties demonstrated in this candidate
- Explicit request/response schema validation.
- Operation and permission allowlists.
- Replay request rejection within a runtime session.
- Host-side approval callback for selected operations.
- Stop-flag check for supported operations.
- Audit event recording with secret-value avoidance tests.
- Bounded local MCP tool surface without arbitrary shell execution.
- Local SHA-256 manifest verification.
- Rootless installer intended for conventional Linux and Termux.

## Evidence
The current suite contains 37 tests and passed on CPython 3.13.5/Linux x86_64. The installer passed an isolated Linux smoke test. The actual Android/Termux device has not yet been validated.

## Review questions
1. Are the bridge contract and permission semantics appropriately scoped?
2. Are the stop/audit/replay controls sufficient for this local prototype, and what threat model should be documented?
3. Is the MCP stdio surface appropriately bounded?
4. What should be required before adding signed F-Droid index verification?
5. What is the smallest useful next integration for low-resource Linux/Android deployments?

## Limits
This is a starter foundation, not a full agent platform, security certification, or completed research workforce. Independent review and reproducible target-device testing are invited; no endorsement is implied.
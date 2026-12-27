# QBS Mobile — Rootless Research & Tooling Foundation

**Author:** William Gunnell Cox  
**Version:** 0.1.1 release candidate  
**License:** MIT for original package code; third-party projects retain their own licenses.

QBS Mobile is a lightweight, local-first Python foundation for controlled research-tool orchestration on Linux and Android/Termux. It includes a versioned bridge contract, approval-aware local runtime, CLI, local MCP stdio server, SHA-256 workspace manifests, and a read-only F-Droid search metadata adapter.

## Install on Linux or Android/Termux

Requirements: Bash and Python 3.10+. No root, Docker, PRoot, paid API or third-party Python package is required.

1. Download this repository branch or clone the repository:
   ```bash
   git clone --branch qbs-mobile-one-shot-v0.1.1 https://github.com/ytpokerspace/Idea-mine.git
   cd Idea-mine/projects/qbs-mobile
   ```
2. Reconstruct the source bundle:
   ```bash
   base64 -d QBS_Mobile_Core_v0.1.1.tar.xz.b64 | tar -xJf -
   ```
3. Install:
   ```bash
   bash install.sh
   ```
4. Add the command directory to PATH:
   ```bash
   # Linux
   export PATH="$HOME/.local/bin:$PATH"
   # Termux
   export PATH="$HOME/bin:$PATH"
   ```
5. Verify:
   ```bash
   qbs doctor
   qbs test
   qbs status
   ```

For Termux, install Python first with `pkg install python git`.

## Commands

`qbs doctor`, `qbs test`, `qbs init`, `qbs status`, `qbs manifest build`, `qbs manifest verify`, `qbs persona search systems engineering`, `qbs bridge-demo`, `qbs fdroid-search termux`, `qbs audit`, `qbs stop`, `qbs resume`, `qbs mcp`.

## What is implemented

- Rootless Linux/macOS/Termux-aware installer.
- Local QBS workspace, audit log, stop/resume and SHA-256 manifest.
- Versioned QBS Bridge request/response validation and local NDJSON runtime.
- Local MCP stdio server with bounded, read-only tools.
- Read-only F-Droid public search metadata client.
- Unit tests and documented trust boundaries.

## What is not claimed

This is a working foundation, not the completed QBS research platform. It does not yet implement the complete specialist workforce, direct GitHub/Notion account adapters, hosted model inference, cloud deployment, signed APK verification, production Slush VM integration, or ARC functionality. Slush VM and ARC remain separate systems. MCP is local stdio, not an internet-facing endpoint. F-Droid search metadata is not proof of APK authenticity.

## Verification status

The included suite contains 37 tests. The v0.1.1 candidate passed 37/37 on CPython 3.13.5/Linux x86_64; an isolated installer smoke test and CLI doctor/status checks also passed. Physical Android/Termux validation remains outstanding.

See [ARCHITECTURE.md](docs/ARCHITECTURE.md), [ROADMAP.md](docs/ROADMAP.md), [TECHNICAL_OVERVIEW.md](docs/TECHNICAL_OVERVIEW.md), and [REVIEW_REQUEST.md](docs/REVIEW_REQUEST.md).
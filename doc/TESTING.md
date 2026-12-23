# Host tests

[English](TESTING.md) | [简体中文](TESTING.zh-CN.md)

> [!IMPORTANT]
> This project’s documentation was written with AI assistance. Human editing and proofreading are still pending. The documentation may contain errors or omissions. Read it critically and verify key details before taking action. Human editors will revise and proofread the documents in stages.

Run `./scripts/test.sh` from the root of **each checkout you changed** on Linux or WSL2. The command checks only that repository. Use a current `main` checkout: older commits pinned by products can predate the tests. You do not need a kit key, Docker, a browser, a private service or a keyboard.

| Repository | Requirements | What a passing run checks |
|---|---|---|
| ErgoAstra | Python 3.10+ | Paired guides, local document links and dependency inventory fields |
| EA3 | Bash, Python 3.10+ | Build script syntax, model, commit pins, role fragments and screen preset |
| EAair | Bash, Python 3.10+ | Build script syntax, model, commit pins including shared Studio, roles and ESB settings |
| Modules | `cc` with C11, `mktemp` | Mode selection with 100 and 500 ms guards; EAP4 input history, duplicates and snapshot recovery |
| Studio-Core | Node.js 22.12+ and npm | `npm test`: stale drafts, unchanged bindings and rollback after save failure |
| UF2 | Current stable Rust and Cargo | `cargo test --locked`: in-memory application identity, invalid blocks and duplicate identities |

The last two commands also run directly without a shell wrapper. Cargo may download dependencies on first use. Studio tests use Node built-ins; use `npm ci` separately for a Web build.

## Interpreting results

Exit status zero means the local checks passed. For a failure, record the checkout SHA, tool version, command and first failing assertion. Reproduce with synthetic data, then add a regression case next to the affected test. If a tool or dependency is missing, report the check as blocked.

Product checks inspect source fragments before Kconfig resolution. Modules uses simulated time and a placeholder CCM type for the input-only test. These checks do not validate cryptography, RF timing, browser compatibility, USB enumeration or flashing. For a firmware change, also follow [the build guide](DEVELOPMENT.md) and record the actual dependency pins used.

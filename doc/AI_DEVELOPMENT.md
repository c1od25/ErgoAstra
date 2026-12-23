# AI-assisted development

[English](AI_DEVELOPMENT.md) | [简体中文](AI_DEVELOPMENT.zh-CN.md)

> [!IMPORTANT]
> This project’s documentation was written with AI assistance. Human editing and proofreading are still pending. The documentation may contain errors or omissions. Read it critically and verify key details before taking action. Human editors will revise and proofread the documents in stages.

You are responsible for every submitted line. Review [contribution rules](../CONTRIBUTING.md), the target repository's `AGENTS.md` and the [dependency map](ARCHITECTURE.md) before sharing context.

1. Describe one observable behavior, expected result and files the assistant may change. Provide a synthetic example. Keep device IDs, keys, logs, local paths, firmware images and private tooling out of prompts and patches.
2. For ZMK work, follow the [clean-room rules](https://zmk.dev/docs/development/contributing/clean-room). Restrict inputs to permitted sources. Do not feed GPL implementations to the assistant or ask it to translate them. If provenance is unclear, stop and consult a maintainer.
3. Ask for a small diff and a regression case. Inspect every change, especially generated files, dependencies, licenses and device operations. Do not authorize automatic flashing or publishing as part of a test.
4. Run [host tests](TESTING.md) yourself. In the contribution, describe AI assistance, sources and licenses, manual review, exact commands, results and remaining gaps. Keep hardware claims separate.

Example request: “In Studio-Core, use a fake session to show that a changed baseline prevents all writes. Touch only the save test. Run `npm test` and report the result.”

# ErgoAstra contributor instructions

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Start a focused branch from `main`, inspect existing changes and preserve unrelated work.

Keep `doc/` translations aligned. Check claims against product manifests and preserve attribution in `doc/DEPENDENCIES.csv`. Use Python 3.10+.

Run `./scripts/test.sh` from the repository root. Check bilingual document links and inventory fields. Use synthetic data only. Do not include credentials, device identifiers, logs, firmware images or internal tools. Do not flash or publish as part of testing.

Review the diff for attribution and license changes. Update English and Chinese instructions together. Report AI assistance, human review, commands, results and unverified behavior.

[Host tests](doc/TESTING.md) · [Architecture and dependencies](doc/ARCHITECTURE.md) · [AI-assisted development](doc/AI_DEVELOPMENT.md)

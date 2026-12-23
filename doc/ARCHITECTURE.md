# Architecture and dependencies

[English](ARCHITECTURE.md) | [简体中文](ARCHITECTURE.zh-CN.md)

> [!IMPORTANT]
> This project’s documentation was written with AI assistance. Human editing and proofreading are still pending. The documentation may contain errors or omissions. Read it critically and verify key details before taking action. Human editors will revise and proofread the documents in stages.

Start with the component that owns the behavior. Each entry below is a separate repository under [c1od25](https://github.com/c1od25).

| Repository | Entry points and responsibilities |
|---|---|
| ErgoAstra | Product notes, development guides and license inventory in `doc/` |
| ErgoAstra-EA3 | `boards/shields/`, `config/`, `ports/esp32s3/` and `modules/dongle-screen/`: nRF24L01+ radios on both halves and the ESP32-S3 dongle with display |
| ErgoAstra-EAair | `boards/shields/` and `config/`: Nordic ESB halves and screenless dongle |
| ErgoAstra-Modules | `modules/trimode` selects USB, BLE or dongle mode. `air-protocol` handles EAP4 messages; `wireless` connects them to `rf24` or `esb`. |
| ErgoAstra-Studio-Core | Web editor. For imported keymaps, `js/device-save.js` compares the live keymap with the draft baseline before writing via client callbacks. |
| ErgoAstra-UF2 | `src/firmware.rs` checks images. `src/transport.rs` handles device operations separately. |

## Following a change

1. For a missing key in dongle mode, check the product keymap and role, then EAP4 input recovery and the selected backend. Compare both products before changing shared behavior.
2. For a save conflict, start with Studio's baseline and device readback. Follow the RPC schema into firmware if the wire fields change. EAair pins shared EA3 Studio sources in `scripts/ea3.rev`.
3. For an image mismatch, compare the product identity with the UF2 parser before investigating transport. Never bypass target checks.

Both products pin ZMK and Modules in `config/west.yml`. Their `scripts/build.sh` loads the pinned Modules `scripts/build.py`, which uses `scripts/deps.json`. Editing an adjacent Modules checkout does not affect that build. Test the module directly, then review any pin update separately and build the affected products. See [development](DEVELOPMENT.md) and [tests](TESTING.md).

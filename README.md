# ErgoAstra · Wireless ergonomic split keyboards

**English** | [简体中文](README.zh-CN.md) · [Third-party licenses](doc/THIRD_PARTY_LICENSES.md)

> [!IMPORTANT]
> This project’s documentation was written with AI assistance. Human editing and proofreading are still pending. The documentation may contain errors or omissions. Read it critically and verify key details before taking action. Human editors will revise and proofread the documents in stages.

> **RF performance:** It has not been verified that radio performance meets the intended requirements. No claims are made about range, latency, throughput or reliability.

## Overview

ErgoAstra is a family of wireless ergonomic split keyboards built on a fork of [ZMK](https://github.com/zmkfirmware/zmk) and Zephyr. Custom PCBs and firmware modules support independent mode selection on each half and keymap configuration through a 2.4 GHz USB dongle.

EAair and EA3 share the EAP4 wireless protocol. They differ in their 2.4 GHz radios and dongle hardware.

[Documentation](doc/) · [Contributor setup](doc/DEVELOPMENT.md) · [Credits & licenses](doc/CREDITS.md)

### System architecture

Choose one model per build. The updater writes a matching image to each selected device. Studio+ uses a separate connection to edit the keymap.

```mermaid
flowchart TB
    Z["ZMK + Zephyr"] --> Build["Model-specific build"]
    M["Shared modules · EAP4"] --> Build
    A["EA3 · RF24"] --> Build
    B["EAair · Nordic ESB"] --> Build
    Build -->|Full build| Images["left.uf2 · right.uf2 · dongle.uf2"]
    Images -->|Match by target| U["UF2 updater · Rust"]
    U -->|Flash left image| L["Left half"]
    U -->|Flash right image| R["Right half"]
    U -->|Flash dongle image| D["Dongle"]
    S["Studio+ · Web"] <-->|Web Serial| D
```

## Features

- **Split design:** Position and angle each half independently.
- **Connectivity:** A hardware switch on each half selects USB, Bluetooth Low Energy (BLE) or a dedicated 2.4 GHz dongle.
- **Keymap configuration:** Edit key bindings and behavior parameters in Studio+.

## Connection topology

The following configurations assume both halves use the same mode.

```mermaid
flowchart TB
    subgraph usb["USB"]
        direction TB
        UL["Left"] -->|HID| UH["Host"]
        UR["Right"] -->|HID| UH
    end
    subgraph ble["BLE"]
        direction TB
        BR["Right"] --> BL["Left"] -->|BLE HID| BH["Host"]
    end
    subgraph rf["2.4 GHz"]
        direction TB
        FL["Left"] -->|EAP4| RX["Dongle"]
        FR["Right"] -->|EAP4| RX
        RX -->|USB HID| FH["Host"]
    end
```

| Mode | Input path | Host interface |
|---|---|---|
| USB | Each half connects directly to the host | Two independent USB HID keyboards |
| BLE | Right half → left half → host | The left half acts as a Bluetooth HID keyboard |
| 2.4 GHz | Both halves → dongle via EAP4 → host via USB HID | The dongle acts as a single USB HID keyboard |

**Keymap sync:** Studio+ → Web Serial → dongle stores the keymap → wireless sync to both halves.

## Hardware

| Model | Keyboard halves | 2.4 GHz radio | Dongle |
|---|---|---|---|
| [EAair](https://github.com/c1od25/ErgoAstra-EAair) | nice!nano v2 (nRF52840) | On-chip nRF52840 radio with Nordic ESB | nice!nano v2 without a display |
| [EA3](https://github.com/c1od25/ErgoAstra-EA3) | nice!nano v2 (nRF52840) | External nRF24L01+ with a custom C driver | ESP32-S3 with an LVGL display interface |

## Product files

| Model | Electronics | Documentation | 3D models | 2D drawings | Firmware |
|---|---|---|---|---|---|
| EAair | [PCB](EAair/PCB/) | [Docs](EAair/docs/) | [STEP](EAair/CAD/STEP/) | [DXF](EAair/CAD/DXF/) | [Build instructions](EAair/firmware/) |
| EA3 | [PCB](EA3/PCB/) | [Docs](EA3/docs/) | [STEP](EA3/CAD/STEP/) | [DXF](EA3/CAD/DXF/) | [Build instructions](EA3/firmware/) |

The hardware directories currently contain descriptions only. PCB design files, enclosure models and drawings will be published as each design is finalized.

## Repositories

| Repository | Contents |
|---|---|
| [ZMK core](https://github.com/c1od25/zmk/blob/ergoastra/product/ERGOASTRA.md) · C | Split roles, matrix scanning, USB HID and Studio RPC |
| [EA3](https://github.com/c1od25/ErgoAstra-EA3) · [EAair](https://github.com/c1od25/ErgoAstra-EAair) | Board configurations, keymaps and dongles |
| [Firmware modules](https://github.com/c1od25/ErgoAstra-Modules) · C | Connection modes, EAP4 communication and keymap synchronization |
| [Studio+ Web](https://github.com/c1od25/ErgoAstra-Studio-Core) · JavaScript | Edit keymaps in the browser over Web Serial |
| [UF2 updater](https://github.com/c1od25/ErgoAstra-UF2) · Rust | Match images to devices and verify identity on reconnect |

## Firmware builds and release status

Follow the [development guide](doc/DEVELOPMENT.md) and run the build in the repository for your model. A full build produces separate UF2 application images for the left half, right half and dongle. Hardware compatibility and RF performance require separate testing.

Run `./scripts/test.sh` at the root of this repository to check bilingual documentation links and dependency inventory fields. This check needs no hardware and does not build firmware.

ErgoAstra is under development and has no production release. The public repositories exclude internal test infrastructure, device keys and precompiled firmware. The project is independently maintained and has no official affiliation with ZMK.

Original material in this repository: [MIT](LICENSE). See [credits](doc/CREDITS.md) for upstream boundaries and separate license terms.

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

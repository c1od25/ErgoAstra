# ErgoAstra

**English** | [简体中文](README.zh-CN.md)

> [!IMPORTANT]
> AI models wrote all current project documentation. Human editing and proofreading are still pending. The documentation may contain errors or omissions. Read it critically and verify key details before taking action. Human editors will revise and proofread the documents in stages.

> **RF performance:** It has not been verified that radio performance meets the intended requirements. No claims are made about range, latency, throughput or reliability.

**Two split keyboards, three connection modes, one question: did the host receive the key you pressed?**

[Contributor setup](DEVELOPMENT.md) · [Credits & licenses](CREDITS.md)

ErgoAstra is an independent keyboard project built on ZMK and Zephyr. It connects two programmable halves over USB, Bluetooth LE or a dedicated 2.4 GHz link. The public repositories let you inspect the firmware state machines, explore keymap editing and follow the update planner on a laptop.

| Explore | Product behavior |
|---|---|
| [ZMK core](https://github.com/c1od25/zmk/blob/ergoastra/product/ERGOASTRA.md) · C | Split roles, matrix scanning, USB HID and Studio RPC |
| [EA3](https://github.com/c1od25/ErgoAstra-EA3) · [EAair](https://github.com/c1od25/ErgoAstra-EAair) | Board configurations, keymaps and receivers |
| [Firmware modules](https://github.com/c1od25/ErgoAstra-Modules) · C | Switch transports and synchronize layer state across halves |
| [Studio+ core](https://github.com/c1od25/ErgoAstra-Studio-Core) · JavaScript | Check for conflicting edits before writing a keymap |
| [UF2 updater](https://github.com/c1od25/ErgoAstra-UF2) · Rust | Match images to devices and verify identity on reconnect |

## Follow a keypress

```mermaid
flowchart LR
  L[Left half] -->|Position changes| R[2.4 GHz receiver]
  H[Right half] -->|Position changes| R
  R --> K[Layer and binding lookup]
  K -->|USB HID| P[Host]
  L -. Direct USB .-> P
  H -. Direct USB .-> P
  S[Studio+] <-->|Serial RPC| R
  U[Updater] -->|Device identity and UF2| R
```

In receiver mode, the host sees a single keyboard. In dual USB mode each half produces its own reports. A held key on one side and a layer change on the other make route changes particularly interesting: the original press and its release must agree. The diagram shows the receiver and direct USB paths; BLE is a separate transport.

| Hardware | Halves | Receiver |
|---|---|---|
| EA3 | nRF52840 with external nRF24L01 | ESP32-S3 with LVGL display |
| EAair | nice!nano v2 with onboard radio | nice!nano v2, headless |

**PCB designs and 3D enclosure models:** The editable source files for EA3 and EAair are not yet public. We will publish the files for each design once it is complete.

## Scope

[Build the firmware locally](DEVELOPMENT.md) from either product repository. Each produces three UF2 application images: left, right and receiver. EA3 targets the ESP32-S3 display receiver; EAair targets a headless nice!nano v2. Build success does not establish hardware compatibility or RF performance. The graphical editor, lab infrastructure, device keys and firmware binaries are not distributed. There is no production release or official ZMK affiliation.

Original material in this repository: [MIT](LICENSE). See [credits](CREDITS.md) for upstream boundaries and separate license terms.

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

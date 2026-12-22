# Credits, references and distribution boundaries

**English** | [简体中文](CREDITS.zh-CN.md)

> [!IMPORTANT]
> AI models wrote all current project documentation. Human editing and proofreading are still pending. The documentation may contain errors or omissions. Read it critically and verify key details before taking action. Human editors will revise and proofread the documents in stages.

Thank you to the maintainers, hardware designers and documentation writers behind these projects. The links distinguish shipped material from dependencies, design references and tools used elsewhere in the wider project. No endorsement is implied.

## Foundations

- [The ZMK Contributors](https://github.com/zmkfirmware/zmk) — keyboard events, behaviors, split architecture, HID and Studio RPC. MIT notices are retained with relevant modules. [Clean-room contribution rules](https://zmk.dev/docs/development/contributing/clean-room).
- [Zephyr Project](https://github.com/zephyrproject-rtos/zephyr) — RTOS, devicetree, drivers and build system; [Espressif HAL](https://github.com/zephyrproject-rtos/hal_espressif) for ESP targets. External dependencies.
- [ZMK Studio](https://github.com/zmkfirmware/zmk-studio) and [Studio messages](https://github.com/zmkfirmware/zmk-studio-messages) — editor and protocol references. Studio Core preserves the upstream Apache-2.0 license and NOTICE. The MIT message repository is separate.
- [Nordic Semiconductor](https://docs.nordicsemi.com/bundle/nRF24L01P_PS_v1.0) — nRF24L01+ register and packet specifications. [Nordic ESB](https://github.com/nrfconnect/sdk-nrf/tree/ba167d9f3db4abbdc9b67887ca3ea66c64f2d956/subsys/esb), [nrfxlib](https://github.com/nrfconnect/sdk-nrfxlib), [badjeff's SDK compatibility work](https://github.com/badjeff/sdk-nrf) and [NCSDK-41357](https://github.com/nrfconnect/sdk-nrf/commit/b5a54f9cba3603a3b677e0d0e05f71362a61341b) inform the external build. EAair downloads the SDKs and applies the ESB compatibility changes locally under Nordic terms for Nordic ICs.
- [Mbed TLS](https://github.com/Mbed-TLS/mbedtls) — external crypto dependency. [TinyUF2](https://github.com/adafruit/tinyuf2) and [UF2](https://github.com/microsoft/uf2) — bootloader and file format ecosystem.

## Display, industrial design and tooling

- [janpfischer / zmk-dongle-screen](https://github.com/janpfischer/zmk-dongle-screen) — upstream display project; [LVGL](https://github.com/lvgl/lvgl) — embedded UI toolkit. [carrefinho / Prospector](https://github.com/carrefinho/prospector) — enclosure and mounting reference. EA3 includes an adapted YADS display and glyph subsets from [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) and [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts). See the [font notices](https://github.com/c1od25/ErgoAstra-EA3/tree/main/modules/dongle-screen/ui/src/fonts).
- [FigCraft](https://github.com/storytold/figcraft), [Material Design](https://m3.material.io/), [Beer CSS](https://github.com/beercss/beercss), [Cascadia Code](https://github.com/microsoft/cascadia-code), [Simple Icons](https://github.com/simple-icons/simple-icons) and [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) — design, assets and review references for the wider UI and lab. No fonts or brand icon bundles are shipped here.

## Separate licensing

The EA3 [RF24 adapter](https://github.com/c1od25/ErgoAstra-Modules/tree/main/modules/wireless/rf24) is GPL-2.0-only. The build downloads [nRF24/RF24](https://github.com/nRF24/RF24/tree/v1.6.2) separately. The adapter stays outside the ZMK fork. Downloading it separately does not resolve licensing constraints on linked binaries, including GPL-2.0-only and Apache-2.0 compatibility. Build for local use only. No linked images are distributed. Historical work has not been certified for upstream contribution.
If a credit is missing, please share the source URL, author, affected path and license. A reference does not grant permission to redistribute third-party code, fonts, trademarks or hardware designs.

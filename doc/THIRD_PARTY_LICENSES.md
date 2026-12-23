# Third-party licenses

**English** · [简体中文](THIRD_PARTY_LICENSES.zh-CN.md) · [Dependency inventory](DEPENDENCIES.csv) · [Credits](CREDITS.md)

This inventory covers ErgoAstra, EA3, EAair, Modules, Studio-Core and UF2. Use the license attached to each file. The root MIT license does not cover every dependency. The [CSV](DEPENDENCIES.csv) records locked versions, source URLs and declared terms, including optional platforms, tools and transitive packages. For a particular binary, check its actual inputs and retain their notices. This list does not certify a firmware image for redistribution.

## Source and assets in the repositories

| Component and author | Use and modifications | Terms and notices |
|---|---|---|
| [ZMK contributors](https://github.com/zmkfirmware/zmk) | Product fork `ba0a1160`, shields, split modules and HID usage names | MIT. Keep [ZMK-LICENSE](https://github.com/c1od25/ErgoAstra-Modules/blob/main/ZMK-LICENSE), module notices and [HID attribution](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/public/licenses/HID-MIT.txt). Files marked Apache-2.0 retain that license. |
| [ZMK Studio](https://github.com/zmkfirmware/zmk-studio) and [Studio messages](https://github.com/zmkfirmware/zmk-studio-messages) | Studio+ Web adaptation; receiver and browser schemas with ErgoAstra extensions | Editor: [Apache-2.0 and NOTICE](https://github.com/c1od25/ErgoAstra-Studio-Core/tree/main/public/licenses). Schemas: [MIT](https://github.com/c1od25/ErgoAstra-EA3/blob/main/STUDIO-MESSAGES-LICENSE). Retain modification notices. |
| [janpfischer, YADS](https://github.com/janpfischer/zmk-dongle-screen) | EA3 display adaptation | [MIT notice](https://github.com/c1od25/ErgoAstra-EA3/blob/main/modules/dongle-screen/LICENSE). |
| [JetBrains Mono authors](https://github.com/JetBrains/JetBrainsMono) and [Nerd Fonts contributors](https://github.com/ryanoasis/nerd-fonts) | EA3 converted glyph subsets | [Font notices](https://github.com/c1od25/ErgoAstra-EA3/tree/main/modules/dongle-screen/ui/src/fonts): OFL-1.1 for JetBrains Mono; mixed terms for Nerd Fonts. **Open review:** trace individual icon sources and any additional attribution before distribution. |
| [Microsoft Cascadia Code](https://github.com/microsoft/cascadia-code) | Studio+ regular and italic WOFF2 | [OFL-1.1](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/public/licenses/CascadiaCode-OFL.txt); retain copyright, license and respect reserved font names. |
| [Google Material Symbols](https://github.com/google/material-design-icons) via [Iconify](https://icon-sets.iconify.design/material-symbols/) and Google Fonts | Subset font, code points and SVG paths | [Apache-2.0](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/LICENSE-APACHE); keep [asset notices](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/public/licenses/ASSETS.md). Noto Sans SC and Roboto Mono font URLs reference external resources. |
| Nordic Semiconductor, [ESB](https://github.com/nrfconnect/sdk-nrf/tree/ba167d9f3db4abbdc9b67887ca3ea66c64f2d956/subsys/esb) | EAair compatibility changes and patch applied during build | [LicenseRef-Nordic-5-Clause](https://github.com/c1od25/ErgoAstra-Modules/blob/main/modules/esb/patches/NORDIC-LICENSE). Nordic ICs only. Observe source, binary, endorsement and reverse-engineering restrictions. |

## Downloaded inputs and distribution

- **Firmware:** [Modules lock](https://github.com/c1od25/ErgoAstra-Modules/blob/main/scripts/deps.json) pins Zephyr, HALs, CMSIS, LVGL, nanopb, Studio messages, cryptography libraries, SEGGER, picolibc and SDK sources. EA3 applies ESP32-S3 patches. EAair combines the Nordic SDK, ESB and nrfxlib. Review file exceptions, especially vendor binaries, before shipping. See [historical RF24 terms](CREDITS.md#separate-licensing).
- **Tools:** [build script](https://github.com/c1od25/ErgoAstra-Modules/blob/main/scripts/build.py) pins the ZMK Docker image by digest and the Xtensa toolchain from Zephyr SDK 0.16.9. [ESP tools](https://github.com/c1od25/ErgoAstra-EA3/blob/main/ports/esp32s3/docs/esptool-requirements.txt) include GPL-2.0-or-later esptool. Review tools separately if redistributing a build environment.
- **Web:** [npm lock](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/package-lock.json) includes Daniel Wirtz's protobuf.js (BSD-3-Clause) and Vite (MIT, build tool). Preserve `dist/licenses/` including Vite's generated `npm.md` with the build.
- **Updater:** [Cargo lock](https://github.com/c1od25/ErgoAstra-UF2/blob/main/Cargo.lock) includes hidapi-rs (MIT), windows-rs, RustCrypto, Serde and CLI dependencies. For binary releases, collect applicable full texts and copyright notices for the selected target.

When changing a lock, asset or patch, update both language editions and the CSV. Check package manifests and upstream licenses, preserve full texts, mark modified files and document unresolved terms. Report corrections with a path, upstream revision and license link.

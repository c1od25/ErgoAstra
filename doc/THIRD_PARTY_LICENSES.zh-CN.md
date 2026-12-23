# 第三方许可清单

[English](THIRD_PARTY_LICENSES.md) · **简体中文** · [依赖明细](DEPENDENCIES.csv) · [致谢](CREDITS.zh-CN.md)

覆盖 ErgoAstra、EA3、EAair、Modules、Studio-Core 和 UF2 六个公开仓。各文件按自身许可使用，根目录 MIT 许可不覆盖全部依赖。[CSV](DEPENDENCIES.csv) 列出锁定版本、来源和声明的许可，包括工具、可选平台和间接依赖。分发具体产物前，须按实际编入的文件核对许可并保留声明。此清单不能代替固件发行审查。

## 仓内源码与素材

| 组件与作者 | 用途与改动 | 许可与声明 |
|---|---|---|
| [ZMK 贡献者](https://github.com/zmkfirmware/zmk) | 产品分支 `ba0a1160`、键盘配置、分体模块、HID 用法名称 | MIT。保留 [ZMK-LICENSE](https://github.com/c1od25/ErgoAstra-Modules/blob/main/ZMK-LICENSE)、各模块声明和 [HID 署名](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/public/licenses/HID-MIT.txt)。标明 Apache-2.0 的文件沿用该许可。 |
| [ZMK Studio](https://github.com/zmkfirmware/zmk-studio) 与 [Studio 消息定义](https://github.com/zmkfirmware/zmk-studio-messages) | Studio+ Web 改编、接收器（Dongle）和浏览器端协议扩展 | 编辑器采用 [Apache-2.0 并保留 NOTICE](https://github.com/c1od25/ErgoAstra-Studio-Core/tree/main/public/licenses)。协议采用 [MIT](https://github.com/c1od25/ErgoAstra-EA3/blob/main/STUDIO-MESSAGES-LICENSE)。保留修改说明。 |
| [janpfischer，YADS](https://github.com/janpfischer/zmk-dongle-screen) | EA3 显示模块移植 | 保留 [MIT 声明](https://github.com/c1od25/ErgoAstra-EA3/blob/main/modules/dongle-screen/LICENSE)。 |
| [JetBrains Mono 作者](https://github.com/JetBrains/JetBrainsMono) 与 [Nerd Fonts 贡献者](https://github.com/ryanoasis/nerd-fonts) | EA3 字形子集转换 | [字体声明](https://github.com/c1od25/ErgoAstra-EA3/tree/main/modules/dongle-screen/ui/src/fonts)：JetBrains Mono 为 OFL-1.1，Nerd Fonts 包含多种许可。**待核实：**分发前逐项追溯图标来源和额外署名要求。 |
| [Microsoft Cascadia Code](https://github.com/microsoft/cascadia-code) | Studio+ 常规和斜体 WOFF2 | [OFL-1.1](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/public/licenses/CascadiaCode-OFL.txt)，保留版权和许可，遵守保留字体名称限制。 |
| [Google Material Symbols](https://github.com/google/material-design-icons)，来自 [Iconify](https://icon-sets.iconify.design/material-symbols/) 和 Google Fonts | 字体子集、码点与 SVG 路径 | [Apache-2.0](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/LICENSE-APACHE)，保留[素材声明](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/public/licenses/ASSETS.md)。Noto Sans SC 和 Roboto Mono 的字体地址指向外部资源。 |
| Nordic Semiconductor，[ESB](https://github.com/nrfconnect/sdk-nrf/tree/ba167d9f3db4abbdc9b67887ca3ea66c64f2d956/subsys/esb) | EAair 构建时应用兼容改动及补丁 | [LicenseRef-Nordic-5-Clause](https://github.com/c1od25/ErgoAstra-Modules/blob/main/modules/esb/patches/NORDIC-LICENSE)。仅限 Nordic 芯片。遵守源码、二进制分发、背书和逆向工程条款。 |

## 外部依赖与交付

- **固件：**[Modules 锁文件](https://github.com/c1od25/ErgoAstra-Modules/blob/main/scripts/deps.json) 固定 Zephyr、HAL、CMSIS、LVGL、nanopb、Studio 消息定义、密码库、SEGGER、picolibc 和 SDK。EA3 应用 ESP32-S3 补丁。EAair 组合 Nordic SDK、ESB 和 nrfxlib。交付前核对具体文件的例外条款，尤其是厂商二进制。旧版 RF24 义务见[致谢](CREDITS.zh-CN.md)。
- **工具：**[构建脚本](https://github.com/c1od25/ErgoAstra-Modules/blob/main/scripts/build.py) 按摘要锁定 ZMK Docker 镜像，并使用 Zephyr SDK 0.16.9 的 Xtensa 工具链。[ESP 工具](https://github.com/c1od25/ErgoAstra-EA3/blob/main/ports/esp32s3/docs/esptool-requirements.txt) 包含 GPL-2.0-or-later 的 esptool。分发构建环境时须另外核查工具许可。
- **Web：**[npm 锁文件](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/package-lock.json) 包括 Daniel Wirtz 的 protobuf.js（BSD-3-Clause）和构建工具 Vite（MIT）。发布时保留 `dist/licenses/`，包括 Vite 生成的 `npm.md`。
- **更新器：**[Cargo 锁文件](https://github.com/c1od25/ErgoAstra-UF2/blob/main/Cargo.lock) 包括 hidapi-rs（MIT）、windows-rs、RustCrypto、Serde 及命令行依赖。发布二进制前，按目标平台汇总适用的许可全文和版权声明。

依赖锁、素材或补丁变化时，同步更新中英文清单与 CSV。核对包元数据和上游许可，保留许可全文，标明修改并记录待核实项。反馈遗漏时请附文件路径、上游版本及许可链接。

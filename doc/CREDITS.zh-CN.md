# 来源、致谢与分发范围

[English](CREDITS.md) | **简体中文**

> [!IMPORTANT]
> 本项目当前所有文档均由 AI 模型编写，尚未完成人工修改与校对。内容可能存在错误或遗漏，请仔细甄别，并在操作前核实关键信息。后续将逐步完成人工修改与校对。

感谢这些项目的维护者、硬件设计者和文档作者。下文分别说明公开源码包含的内容、外部依赖，以及其他开发环节使用的设计参考和工具。列出这些项目不代表它们为 ErgoAstra 背书。

## 基础项目

- [ZMK 贡献者](https://github.com/zmkfirmware/zmk)：键盘事件、行为、分体架构、HID 与 Studio RPC。相关模块保留了 MIT 许可声明。参见[洁净室贡献规则](https://zmk.dev/docs/development/contributing/clean-room)。
- [Zephyr 项目](https://github.com/zephyrproject-rtos/zephyr)：实时操作系统、设备树、驱动与构建系统。ESP 平台使用 [Espressif 硬件抽象层](https://github.com/zephyrproject-rtos/hal_espressif)。两者均为外部依赖。
- [ZMK Studio](https://github.com/zmkfirmware/zmk-studio) 与 [Studio 消息定义](https://github.com/zmkfirmware/zmk-studio-messages)：编辑器及协议参考。Studio 核心仓保留了上游 Apache-2.0 许可证和 NOTICE 声明。消息定义由独立仓库维护，采用 MIT 许可。
- [Nordic Semiconductor](https://docs.nordicsemi.com/bundle/nRF24L01P_PS_v1.0)：nRF24L01+ 寄存器与数据包规范。外部构建参考了 [Nordic ESB](https://github.com/nrfconnect/sdk-nrf/tree/ba167d9f3db4abbdc9b67887ca3ea66c64f2d956/subsys/esb)、[nrfxlib](https://github.com/nrfconnect/sdk-nrfxlib)、[badjeff 的 SDK 兼容性工作](https://github.com/badjeff/sdk-nrf)及 [NCSDK-41357](https://github.com/nrfconnect/sdk-nrf/commit/b5a54f9cba3603a3b677e0d0e05f71362a61341b)。EAair 构建时下载 SDK，在本地应用 ESB 兼容性修改，按 Nordic 许可仅用于 Nordic 芯片。
- [Mbed TLS](https://github.com/Mbed-TLS/mbedtls)：外部密码库。[TinyUF2](https://github.com/adafruit/tinyuf2) 与 [UF2](https://github.com/microsoft/uf2)：引导程序与文件格式。

## 显示、工业设计与工具

- [janpfischer / zmk-dongle-screen](https://github.com/janpfischer/zmk-dongle-screen) 是上游屏幕项目；[LVGL](https://github.com/lvgl/lvgl) 提供嵌入式界面工具；[carrefinho / Prospector](https://github.com/carrefinho/prospector) 提供外壳与安装设计参考。EA3 包含改编的 YADS 显示模块以及 [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) 和 [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) 字形子集，详见[字体声明](https://github.com/c1od25/ErgoAstra-EA3/tree/main/modules/dongle-screen/ui/src/fonts)。
- [FigCraft](https://github.com/storytold/figcraft)、[Material Design](https://m3.material.io/)、[Beer CSS](https://github.com/beercss/beercss)、[Cascadia Code](https://github.com/microsoft/cascadia-code)、[Simple Icons](https://github.com/simple-icons/simple-icons) 和 [Web 界面指南](https://github.com/vercel-labs/web-interface-guidelines)：界面及内部工具的设计、素材与审查参考。Studio+ 随包分发的字体、图标和协议声明见[第三方许可清单](THIRD_PARTY_LICENSES.zh-CN.md)。

## 独立许可

EA3 使用 [MIT 纯 C 驱动](https://github.com/c1od25/ErgoAstra-Modules/blob/4499e19dccc2a24213a2e7dc5435e9111ff8cd95/modules/rf24/src/nrf24l01_driver.c)，复用现有 SPI/GPIO 接口及项目 ESB 管道配置。使用 nRF24/RF24 v1.6.2 和 GPL-2.0-only 适配层的历史构建仍受原许可约束。仅供本地构建。历史代码能否贡献给上游尚未经认证。

如发现遗漏，请提交来源链接、作者、受影响路径和许可信息，便于核对署名。引用外部项目不代表取得其代码、字体、商标或硬件设计的再授权。

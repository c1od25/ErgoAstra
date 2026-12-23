# ErgoAstra · 人体工学无线分体键盘

[English](README.md) | **简体中文**

> [!IMPORTANT]
> 本项目当前所有文档均由 AI 模型编写，尚未完成人工修改与校对。内容可能存在错误或遗漏，请仔细甄别，并在操作前核实关键信息。后续将逐步完成人工修改与校对。

> **射频性能：尚未验证射频性能是否符合预期。** 暂不对通信距离、时延、吞吐量或可靠性作出承诺。

## 项目概述

ErgoAstra 是基于 [ZMK](https://github.com/zmkfirmware/zmk) 和 Zephyr 开发的人体工学无线分体键盘。项目在 ZMK 派生版本的基础上，结合自研 PCB 和固件模块，实现了左右半区独立切换连接模式、跨半区图层同步和接收器端键位配置。

目前提供 EAair 和 EA3 两套硬件方案。两者共用 EAP4 无线协议，主要区别在于 2.4 GHz 无线芯片和接收器配置。

[贡献者环境搭建](DEVELOPMENT.zh-CN.md) · [致谢与许可](CREDITS.zh-CN.md)

## 功能特性

- **分体结构**：左右半区可独立摆放，间距和角度可按使用习惯调整。
- **三模连接**：两侧各设拨档开关，可分别选择 USB、低功耗蓝牙（BLE）或 2.4 GHz 接收器模式。
- **键位配置**：通过 Studio+ 修改键位绑定和行为参数。接收器保存配置，并通过无线链路同步至左右半区。

## 连接拓扑

下表列出左右半区处于同一模式时的连接方式。

| 模式 | 数据传输路径 | 主机端接口 |
|---|---|---|
| USB | 左右半区分别直连主机 | 两个独立的 USB HID 键盘 |
| BLE | 右半区 → 左半区 → 主机 | 左半区作为蓝牙 HID 键盘 |
| 2.4 GHz | 左右半区 → 接收器 → 主机 | 接收器作为单个 USB HID 键盘 |

## 硬件方案

| 型号 | 左右半区 | 2.4 GHz 无线接口 | 接收器 |
|---|---|---|---|
| [EAair](https://github.com/c1od25/ErgoAstra-EAair/blob/main/README.zh-CN.md) | nice!nano v2（nRF52840） | nRF52840 片上 RADIO，采用 Nordic ESB | nice!nano v2，无屏 |
| [EA3](https://github.com/c1od25/ErgoAstra-EA3/blob/main/README.zh-CN.md) | nice!nano v2（nRF52840） | 外置 nRF24L01+，采用自研 C 驱动 | ESP32-S3，配备显示屏，界面基于 LVGL |

两款键盘的 PCB 设计文件和外壳三维模型将在各自设计定稿后公开。

## 代码仓库

| 仓库 | 主要内容 |
|---|---|
| [ZMK 核心](https://github.com/c1od25/zmk/blob/ergoastra/product/ERGOASTRA.zh-CN.md) · C | 分体角色、矩阵扫描、USB HID 与 Studio RPC |
| [EA3](https://github.com/c1od25/ErgoAstra-EA3/blob/main/README.zh-CN.md) · [EAair](https://github.com/c1od25/ErgoAstra-EAair/blob/main/README.zh-CN.md) | 板级配置、左右半区键图与接收器 |
| [固件模块](https://github.com/c1od25/ErgoAstra-Modules/blob/main/README.zh-CN.md) · C | 切换传输方式，在两个半区间同步图层状态 |
| [Studio+ 核心](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/README.zh-CN.md) · JavaScript | 写入键图前检测编辑冲突 |
| [UF2 更新器](https://github.com/c1od25/ErgoAstra-UF2/blob/main/README.zh-CN.md) · Rust | 匹配镜像与设备，重连后核对身份 |

## 固件构建与发布状态

按[开发指南](DEVELOPMENT.zh-CN.md)在对应型号的仓库中构建固件。每次完整构建生成左半区、右半区和接收器各一份 UF2 应用镜像。硬件兼容性与射频性能需另行实测。

项目目前处于开发阶段，尚未发布正式版。公开仓库不含 Studio+ 图形界面、内部测试台架、设备密钥或预编译固件。ErgoAstra 由项目维护者独立开发，与 ZMK 官方无隶属关系。

本仓原创内容采用 [MIT 许可](LICENSE)。上游来源与各项许可条款见[致谢](CREDITS.zh-CN.md)。

[贡献指南](CONTRIBUTING.zh-CN.md) · [安全政策](SECURITY.zh-CN.md)

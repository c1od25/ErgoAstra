# ErgoAstra · 人体工学无线分体键盘

[English](README.md) | **简体中文** · [第三方许可清单](doc/THIRD_PARTY_LICENSES.zh-CN.md)

> [!IMPORTANT]
> 本项目文档在 AI 模型的辅助下编写，尚未完成人工修改与校对。内容可能存在错误或遗漏，请仔细甄别，并在操作前核实关键信息。后续将逐步完成人工修改与校对。

> **射频性能：尚未验证射频性能是否符合预期。** 暂不对通信距离、时延、吞吐量或可靠性作出承诺。

## 项目概述

ErgoAstra 是基于 [ZMK](https://github.com/zmkfirmware/zmk) 和 Zephyr 开发的人体工学无线分体键盘。项目在 ZMK 派生版本的基础上，结合自研 PCB 和固件模块，支持左右半区独立切换连接模式，并可通过 2.4 GHz USB 接收器（Dongle）配置键位。

目前提供 EAair 和 EA3 两套硬件方案。两者共用 EAP4 无线协议，主要区别在于 2.4 GHz 无线芯片和接收器配置。

[项目文档](doc/) · [贡献者环境搭建](doc/DEVELOPMENT.zh-CN.md) · [致谢与许可](doc/CREDITS.zh-CN.md)

### 系统架构

每次构建选择一个型号。更新器将对应镜像写入选定的设备；Studio+ 通过独立的配置通道编辑键图。

```mermaid
flowchart TB
    Z["ZMK + Zephyr"] --> Build["按型号构建"]
    M["共享模块 · EAP4"] --> Build
    A["EA3 · RF24"] --> Build
    B["EAair · Nordic ESB"] --> Build
    Build -->|每次完整构建| Images["left.uf2 · right.uf2 · dongle.uf2"]
    Images -->|按目标匹配| U["UF2 更新器 · Rust"]
    U -->|写入左侧镜像| L["左半区"]
    U -->|写入右侧镜像| R["右半区"]
    U -->|写入接收器镜像| D["接收器"]
    S["Studio+ · Web"] <-->|Web Serial| D
```

## 功能特性

- **分体结构**：左右半区可独立摆放，间距和角度可按使用习惯调整。
- **三模连接**：两侧各有独立的模式开关，可分别选择 USB 直连、低功耗蓝牙（BLE）或 2.4 GHz 接收器模式。
- **键位配置**：在 Studio+ 中修改键位绑定和行为参数。

## 连接拓扑

下图和表格展示左右半区选择同一模式时的输入路径。

```mermaid
flowchart TB
    subgraph usb["USB"]
        direction TB
        UL["左半区"] -->|HID| UH["主机"]
        UR["右半区"] -->|HID| UH
    end
    subgraph ble["BLE"]
        direction TB
        BR["右半区"] --> BL["左半区"] -->|BLE HID| BH["主机"]
    end
    subgraph rf["2.4 GHz"]
        direction TB
        FL["左半区"] -->|EAP4| RX["接收器"]
        FR["右半区"] -->|EAP4| RX
        RX -->|USB HID| FH["主机"]
    end
```

| 模式 | 数据传输路径 | 主机端接口 |
|---|---|---|
| USB | 左右半区分别直连主机 | 两个独立的 USB HID 键盘 |
| BLE | 右半区 → 左半区 → 主机 | 左半区作为蓝牙 HID 键盘 |
| 2.4 GHz | 左右半区经 EAP4 → 接收器经 USB HID → 主机 | 接收器作为单个 USB HID 键盘 |

**键图同步路径：** Studio+ → Web Serial → 接收器保存键图 → 无线同步至左右半区。

## 硬件方案

| 型号 | 左右半区 | 2.4 GHz 无线接口 | 接收器 |
|---|---|---|---|
| [EAair](https://github.com/c1od25/ErgoAstra-EAair/blob/main/README.zh-CN.md) | nice!nano v2（nRF52840） | nRF52840 片上 RADIO，采用 Nordic ESB | nice!nano v2，无屏 |
| [EA3](https://github.com/c1od25/ErgoAstra-EA3/blob/main/README.zh-CN.md) | nice!nano v2（nRF52840） | 外置 nRF24L01+，采用自研 C 驱动 | ESP32-S3，配备显示屏，界面基于 LVGL |

## 产品资料

| 型号 | 电路设计 | 产品文档 | 三维模型 | 二维图纸 | 固件 |
|---|---|---|---|---|---|
| EAair | [PCB](EAair/PCB/) | [文档](EAair/docs/) | [STEP](EAair/CAD/STEP/) | [DXF](EAair/CAD/DXF/) | [构建说明](EAair/firmware/) |
| EA3 | [PCB](EA3/PCB/) | [文档](EA3/docs/) | [STEP](EA3/CAD/STEP/) | [DXF](EA3/CAD/DXF/) | [构建说明](EA3/firmware/) |

硬件资料目录目前仅列出文件用途。PCB 设计文件、外壳模型和二维图纸将在各自设计定稿后公开。

## 代码仓库

| 仓库 | 主要内容 |
|---|---|
| [ZMK 核心](https://github.com/c1od25/zmk/blob/ergoastra/product/ERGOASTRA.zh-CN.md) · C | 分体角色、矩阵扫描、USB HID 与 Studio RPC |
| [EA3](https://github.com/c1od25/ErgoAstra-EA3/blob/main/README.zh-CN.md) · [EAair](https://github.com/c1od25/ErgoAstra-EAair/blob/main/README.zh-CN.md) | 板级配置、左右半区键图与接收器 |
| [固件模块](https://github.com/c1od25/ErgoAstra-Modules/blob/main/README.zh-CN.md) · C | 连接模式管理、EAP4 通信、键位配置同步 |
| [Studio+ Web](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/README.zh-CN.md) · JavaScript | 通过 Web Serial 在浏览器中编辑键图 |
| [UF2 更新器](https://github.com/c1od25/ErgoAstra-UF2/blob/main/README.zh-CN.md) · Rust | 匹配镜像与设备，重连后核对身份 |

## 固件构建与发布状态

按[开发指南](doc/DEVELOPMENT.zh-CN.md)在对应型号的仓库中构建固件。每次完整构建生成左半区、右半区和接收器各一份 UF2 应用镜像。硬件兼容性与射频性能需另行实测。

在本仓根目录运行 `./scripts/test.sh` 可检查双语文档链接和依赖清单字段。该命令无需硬件，也不会编译固件。

项目目前处于开发阶段，尚未发布正式版。公开仓库不含内部测试台架、设备密钥或预编译固件。ErgoAstra 由项目维护者独立开发，与 ZMK 官方无隶属关系。

本仓原创内容采用 [MIT 许可](LICENSE)。上游来源与各项许可条款见[致谢](doc/CREDITS.zh-CN.md)。

[贡献指南](CONTRIBUTING.zh-CN.md) · [安全政策](SECURITY.zh-CN.md)

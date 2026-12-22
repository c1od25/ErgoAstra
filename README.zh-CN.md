# ErgoAstra · 分体键盘系统

[English](README.md) | **简体中文**

> [!IMPORTANT]
> 本项目当前所有文档均由 AI 模型编写，尚未完成人工修改与校对。内容可能存在错误或遗漏，请仔细甄别，并在操作前核实关键信息。后续将逐步完成人工修改与校对。

> **射频性能：尚未验证射频性能是否符合预期。** 暂不对通信距离、时延、吞吐量或可靠性作出承诺。

**两款分体键盘，三种连接模式。按下一个键后，主机会收到什么？**

[贡献者环境搭建](DEVELOPMENT.zh-CN.md) · [致谢与许可](CREDITS.zh-CN.md)

ErgoAstra 是基于 ZMK 与 Zephyr 独立开发的键盘项目。两个可编程半区支持 USB、低功耗蓝牙和专用 2.4 GHz 链路。通过公开源码，你可以在电脑上了解固件状态机、键位编辑和更新计划的实现。

| 源码入口 | 功能 |
|---|---|
| [ZMK 核心](https://github.com/c1od25/zmk/blob/ergoastra/product/ERGOASTRA.zh-CN.md) · C | 分体角色、矩阵扫描、USB HID 与 Studio RPC |
| [EA3](https://github.com/c1od25/ErgoAstra-EA3/blob/main/README.zh-CN.md) · [EAair](https://github.com/c1od25/ErgoAstra-EAair/blob/main/README.zh-CN.md) | 板级配置、左右半区键图与接收器 |
| [固件模块](https://github.com/c1od25/ErgoAstra-Modules/blob/main/README.zh-CN.md) · C | 切换传输方式，在两个半区间同步图层状态 |
| [Studio+ 核心](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/README.zh-CN.md) · JavaScript | 写入键图前检测编辑冲突 |
| [UF2 更新器](https://github.com/c1od25/ErgoAstra-UF2/blob/main/README.zh-CN.md) · Rust | 匹配镜像与设备，重连后核对身份 |

## 一次按键的传输路径

```mermaid
flowchart LR
  L[左半区] -->|按键位置变化| R[2.4 GHz 接收器]
  H[右半区] -->|按键位置变化| R
  R --> K[查询图层与键位绑定]
  K -->|USB HID| P[主机]
  L -. USB 直连 .-> P
  H -. USB 直连 .-> P
  S[Studio+] <-->|串口 RPC| R
  U[更新器] -->|设备身份与 UF2| R
```

在接收器模式下，主机识别到一把键盘。双 USB 模式下，两个半区分别发送报告。如果一侧按住按键时另一侧切换图层，切换输出路径后仍须保证按下和释放事件相互对应。图中展示接收器和 USB 直连路径，低功耗蓝牙是独立的传输方式。

| 设备 | 半区 | 接收器 |
|---|---|---|
| EA3 | nRF52840 外接 nRF24L01 | ESP32-S3，配备 LVGL 屏幕 |
| EAair | nice!nano v2，使用片上无线电 | nice!nano v2，无屏幕 |

**PCB 设计与外壳三维模型：** EA3 和 EAair 的可编辑源文件目前尚未公开。我们将在各项设计完善后分别公开相应的源文件。

## 公开范围

任选一个产品仓，按[开发指南](DEVELOPMENT.zh-CN.md)在本地构建左半区、右半区和接收器三个 UF2 应用镜像。EA3 对应带屏 ESP32-S3 接收器，EAair 对应无屏 nice!nano v2 接收器。构建成功不能证明实机兼容性或射频性能。图形编辑器、内部台架、设备密钥和固件二进制文件不随仓分发。项目尚未发布生产版本，与 ZMK 官方无隶属关系。

本仓原创内容采用 [MIT 许可](LICENSE)。上游来源与各项许可条款见[致谢](CREDITS.zh-CN.md)。

[贡献指南](CONTRIBUTING.zh-CN.md) · [安全政策](SECURITY.zh-CN.md)

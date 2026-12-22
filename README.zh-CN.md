# ErgoAstra · 分体键盘系统

> **RF performance:** It has not been verified that radio performance meets the intended requirements. No claims are made about range, latency, throughput or reliability.
>
> **射频性能：尚未验证射频性能是否符合预期。** 暂不对通信距离、时延、吞吐量或可靠性作出承诺。

[English](README.md) · [上游与致谢](CREDITS.md)

左手按住切层键，右手敲下一个键，再切换输出模式。主机收到的是什么？如果一侧在松手前断线，另一侧怎样恢复？ErgoAstra 用两款分体键盘研究这些问题，覆盖从按键事件到主机 HID 报告、改键和固件更新的完整流程。

| 设备 | 半区 | 接收器 |
|---|---|---|
| EA3 | nRF52840 + 外置 nRF24L01 | ESP32-S3 + LVGL 屏幕 |
| EAair | nice!nano v2 片上无线电 | nice!nano v2 无屏 |

系统支持 USB、BLE 和专用 2.4 GHz 链路。接收器模式下，左右半区上报按键位置，由接收器结合图层生成 HID 报告。双 USB 模式下两半独立输出，跨侧组合键的语义也随之变化。

## 产品源码

- [固件模块 · C](https://github.com/c1od25/ErgoAstra-Modules)：三模切换、图层同步、按键传输与恢复。
- [Studio+ 核心 · JavaScript](https://github.com/c1od25/ErgoAstra-Studio-Core)：串口分帧、键位编辑与保存冲突处理。
- [更新器 · Rust](https://github.com/c1od25/ErgoAstra-UF2)：UF2 身份解析、设备匹配与更新恢复。

## 项目边界

ZMK 和 Zephyr 提供键盘固件与实时系统基础。本项目的公开代码集中在外部模块、配置工具核心与更新器。完整板级构建、核心分支、图形界面、内部台架和可刷写固件未随此次源码快照发布。项目独立维护，未获 ZMK 官方背书。

欢迎提交可复现的最小用例，提交前请阅读[贡献规则](CONTRIBUTING.md)与[安全说明](SECURITY.md)。

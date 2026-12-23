# 架构与依赖

[English](ARCHITECTURE.md) | [简体中文](ARCHITECTURE.zh-CN.md)

> [!IMPORTANT]
> 本项目文档在 AI 模型的辅助下编写，尚未完成人工修改与校对。内容可能存在错误或遗漏，请仔细甄别，并在操作前核实关键信息。后续将逐步完成人工修改与校对。

按行为归属选择仓库。下表每一项都是 [c1od25](https://github.com/c1od25) 下的独立仓库。

| 仓库 | 入口和职责 |
|---|---|
| ErgoAstra | 产品资料、`doc/` 中的开发指南和许可清单 |
| ErgoAstra-EA3 | `boards/shields/`、`config/`、`ports/esp32s3/` 和 `modules/dongle-screen/`：左右半区和 ESP32-S3 带屏接收器（Dongle）均外接 nRF24L01+ |
| ErgoAstra-EAair | `boards/shields/` 和 `config/`：Nordic ESB 左右半区与无屏接收器 |
| ErgoAstra-Modules | `modules/trimode` 选择 USB、BLE 或接收器模式。`air-protocol` 处理 EAP4 消息，`wireless` 对接 `rf24` 或 `esb`。 |
| ErgoAstra-Studio-Core | Web 编辑器。保存导入的键图时，`js/device-save.js` 先比较设备当前键图与草稿基线，再通过客户端回调写入。 |
| ErgoAstra-UF2 | `src/firmware.rs` 校验镜像，`src/transport.rs` 单独处理设备操作。 |

## 如何追踪变更

1. 接收器模式下缺键：先核对产品键图与角色，再查 EAP4 输入恢复和对应无线后端。修改共享行为前比较两款产品。
2. 保存冲突：从 Studio 草稿基线和设备回读入手。若协议字段变化，沿 RPC 定义追到固件。EAair 在 `scripts/ea3.rev` 锁定共用的 EA3 Studio 源码。
3. 镜像不匹配：先对照产品标识和 UF2 解析器，再排查传输。不要绕过目标校验。

两款产品在 `config/west.yml` 中锁定 ZMK 与 Modules。产品的 `scripts/build.sh` 加载指定版本的 Modules `scripts/build.py`，后者使用 `scripts/deps.json`。修改相邻的 Modules 工作副本不会影响该构建。先直接测试模块，再单独审查版本更新并编译受影响的产品。参阅[开发指南](DEVELOPMENT.zh-CN.md)和[测试指南](TESTING.zh-CN.md)。

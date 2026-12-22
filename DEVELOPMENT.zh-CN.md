# 贡献者开发环境搭建

[English](DEVELOPMENT.md) | **简体中文**

> [!IMPORTANT]
> 本项目当前所有文档均由 AI 模型编写，尚未完成人工修改与校对。内容可能存在错误或遗漏，请仔细甄别，并在操作前核实关键信息。后续将逐步完成人工修改与校对。

> **射频性能：尚未验证射频性能是否符合预期。** 暂不对通信距离、时延、吞吐量或可靠性作出承诺。

[项目主页](README.zh-CN.md) · [ZMK 核心改动](https://github.com/c1od25/zmk/blob/ergoastra/product/ERGOASTRA.zh-CN.md) · [贡献规则](CONTRIBUTING.zh-CN.md)

## 1. 获取两款键盘的键图

请在现有 west 工作区以外的新目录操作。在 Ubuntu 或 WSL2 上安装 Git 和 Clang（`sudo apt install git clang`），使用兼容 POSIX 的命令行。展开两款键图需要 Zephyr 头文件，无需硬件、无线密钥、Zephyr SDK 或私有账号。

```sh
mkdir ergoastra-dev
cd ergoastra-dev
git clone https://github.com/c1od25/ErgoAstra-EA3.git
git clone https://github.com/c1od25/ErgoAstra-EAair.git
git clone --single-branch --branch ergoastra/product https://github.com/c1od25/zmk.git
git -C zmk switch --detach ba0a116021418f2bb33be05d67c8152706ea2fea
git clone https://github.com/c1od25/ErgoAstra-Modules.git
git -C ErgoAstra-Modules switch --detach 6a18ade1721ab96900691b3de3b9d73c7f9ea33c
git clone --depth 1 --branch v4.1.0+zmk-fixes https://github.com/zmkfirmware/zephyr.git
git -C zephyr rev-parse HEAD
```

Zephyr 分支可能更新。本文参考版本为 `10ba6d0cb38bc3d258775d27982f707599320085`。如果输出不同，需要对照本文结果时，依次执行 `git -C zephyr fetch --depth 1 origin 10ba6d0cb38bc3d258775d27982f707599320085` 和 `git -C zephyr switch --detach FETCH_HEAD`。产品清单固定了 ZMK 和共享模块版本，Zephyr 分支来自 `zmk/app/west.yml`。

## 2. 展开设备树宏

继续在 `ergoastra-dev` 目录操作，输出文件与各仓库目录并列。这一步展开引用与宏，不能验证全部设备树绑定，也不会生成固件。

```sh
studio=ErgoAstra-Modules/modules/studio-behaviors
expand_keymap() {
  clang -E -P -x assembler-with-cpp -nostdinc \
    -Izmk/app/dts -Izmk/app/include -Izephyr/include \
    -I"$studio/dts" -I"$studio/include" "$1" -o "$2"
}
expand_keymap ErgoAstra-EA3/boards/shields/ea3_rf24_v1/ea3_rf24_v1.keymap ea3.dts
expand_keymap ErgoAstra-EAair/boards/shields/ergoastra_v1_ble/ergoastra_v1_ble.keymap eaair.dts
grep -H 'bindings =' ea3.dts eaair.dts | cut -c1-72 | head
```

两条展开命令都应成功，并分别生成包含图层绑定的非空文件。如果找不到 `studio-behaviors.dtsi`，请检查模块版本和 `$studio/dts`。如果找不到 `input-event-codes.h`，请检查 `zephyr/include`。修改键位时编辑 `.keymap` 源文件，再次执行展开命令。修改处于分离头指针状态的仓库前，请先创建工作分支。

## 3. 可选：初始化 west 工作区

需要处理依赖时，请从**另一个空的父目录**开始。安装 Git 和带 `venv` 的 Python 3。主机构建工具安装见 [ZMK 原生环境指南](https://zmk.dev/docs/development/local-toolchain/setup/native)。完整依赖下载量较大，每个工作区只选择一份清单。如需使用 EAair，请把命令中仓库地址与目录里的两处 `ErgoAstra-EA3` 都换成 `ErgoAstra-EAair`。

```sh
mkdir ergoastra-west
cd ergoastra-west
python3 -m venv .venv
. .venv/bin/activate
python -m pip install west==1.5.0
git clone https://github.com/c1od25/ErgoAstra-EA3.git
west init -l --mf config/west.yml ErgoAstra-EA3
west update
west manifest --validate
west list zmk ErgoAstra-Modules zephyr
```

`west manifest --validate` 成功时没有输出。`west list` 应列出指定的三个项目。更新操作解析上游依赖，不会自动启用全部产品模块。上游规范见[扩展板开发指南](https://zmk.dev/docs/development/new-shield)。

## 4. 集成边界

- [EA3](https://github.com/c1od25/ErgoAstra-EA3/blob/main/README.zh-CN.md)：从 `boards/shields/ea3_rf24_v1` 和 `ports/esp32s3` 开始。完整无线后端、显示栈、USB 与启动补丁未随仓分发。
- [EAair](https://github.com/c1od25/ErgoAstra-EAair/blob/main/README.zh-CN.md)：从 `boards/shields/ergoastra_v1_ble` 和 `config/ergoastra-led` 开始。完整 ESB 集成及 Nordic SDK 适配未随仓分发。
- 公开源码尚不能构建完整三端固件。本指南无需密钥。请勿将本地套件头文件、凭据和生成的镜像提交到版本库，不要混用无线配置或刷入不完整的产物。
- [Studio+](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/README.zh-CN.md) 可直接阅读 JavaScript 模块，浏览器状态管理依赖 `window`。[Rust 更新器](https://github.com/c1od25/ErgoAstra-UF2/blob/main/README.zh-CN.md)可在仓库内执行 `cargo check --locked`。访问设备需要 Windows x64。

请遵守 [ZMK 洁净室开发要求](https://zmk.dev/docs/development/contributing/clean-room)，硬件相关代码放在外部模块。向文件所在仓库提交改动，核心分支选择本项目派生仓的 `ergoastra/product`，产品仓选择 `main`。

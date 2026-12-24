# 贡献者开发环境搭建

[English](DEVELOPMENT.md) | **简体中文**

> [!IMPORTANT]
> 本项目文档在 AI 模型的辅助下编写，尚未完成人工修改与校对。内容可能存在错误或遗漏，请仔细甄别，并在操作前核实关键信息。后续将逐步完成人工修改与校对。

> **射频性能：尚未验证射频性能是否符合预期。** 暂不对通信距离、时延、吞吐量或可靠性作出承诺。

[项目主页](../README.zh-CN.md) · [ZMK 核心改动](https://github.com/c1od25/zmk/blob/ergoastra/product/ERGOASTRA.zh-CN.md) · [贡献规则](../CONTRIBUTING.zh-CN.md)

在当前仓库运行 `./scripts/test.sh` 可先检查文档或产品配置，无需初始化密钥。编译前请切换到目标产品仓。

[主机测试](TESTING.zh-CN.md) · [架构与依赖](ARCHITECTURE.zh-CN.md) · [AI 辅助开发](AI_DEVELOPMENT.zh-CN.md)

## 构建三端应用镜像

从空目录开始。使用 x86-64 Linux 或 WSL2 的 Linux 文件系统，安装 Bash、Git、Python 3.10 及以上版本、`flock`（util-linux），确保当前用户能访问运行中的 Docker Engine。EA3 还需 curl、tar、xz 和 [uv](https://docs.astral.sh/uv/getting-started/installation/)。预留数 GB 磁盘空间，确保可访问 GitHub、Docker Hub 和 PyPI。无需私有仓库、现成的 west 工作区或实物设备。

任选**一款**产品。构建 EAair 时，将下方两处 `ErgoAstra-EA3` 替换成 `ErgoAstra-EAair`。仅在初始化新套件时运行 `--init-key`。已有密钥请跳过这一行，脚本会拒绝覆盖。

```sh
git clone https://github.com/c1od25/ErgoAstra-EA3.git
cd ErgoAstra-EA3
./scripts/build.sh --init-key
./scripts/build.sh
```

最后一行会打印输出目录。成功后，同一个 `build/images-*/` 目录下应有 `left.uf2`、`right.uf2` 和 `dongle.uf2`。失败时目录可能残留部分镜像，请仅使用同一次成功构建的完整套件。单独重建时，可向同一脚本传入 `left`、`right` 或 `dongle`。默认目标见下表。

`dongle` 目标对应 2.4 GHz USB 接收器（Dongle）。本地构建仅输出应用镜像。[更新器](https://github.com/c1od25/ErgoAstra-UF2/blob/main/README.zh-CN.md)的整包模式还需要 `firmware.json` 和 `SHA256SUMS`。

| 产品 | 左右半区 | 接收器 |
|---|---|---|
| EA3 | nice!nano v2，外置 nRF24L01+ | 带屏 ESP32-S3 N16R8，适用于 `0x10000` OTA 分区的 TinyUF2 应用 |
| EAair | nice!nano v2，Nordic ESB | 无屏 nice!nano v2 |

**保管好套件密钥。** 两款产品分别生成随机密钥，保存在 `~/.local/share/ergoastra/<product>/<kit>/eap4_root.h`。默认套件名为 `ea3_mk1` 和 `eaair_mk1`。第二套 EA3 可在初始化和构建两条命令中都加上 `--kit ea3_mk2`。请安全备份，三端与后续构建均复用同一密钥。不要分享头文件、构建目录或固件镜像。新密钥无法匹配原有设备。

脚本按 `config/west.yml` 拉取指定版本的共享模块。[依赖清单](https://github.com/c1od25/ErgoAstra-Modules/blob/main/scripts/deps.json)独立于下方可选的 west 工作区，固定构建依赖版本。EAair 另用 `scripts/ea3.rev` 固定共用的 Studio 源码。下载完成后在 Docker 内离线编译。缓存不一致时，移走 `build/` 后重新构建，无需再次运行 `--init-key`。每次生成的构建 ID 会变化。

**仅供本地构建。** 脚本只生成应用镜像，不安装引导程序、不配置分区、不重置设置、不刷机。请单独确认板型与引导程序。复用前请查阅[许可限制](CREDITS.zh-CN.md)，尤其注意 EAair 的 Nordic 组件。下文是无需密钥的可选源码检查步骤。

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
git -C ErgoAstra-Modules switch --detach eddff421908c9194064087094c6c8a1deec0966d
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
expand_keymap ErgoAstra-EA3/boards/shields/ergoastra_ea3/ergoastra_ea3.keymap ea3.dts
expand_keymap ErgoAstra-EAair/boards/shields/ergoastra_eaair/ergoastra_eaair.keymap eaair.dts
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

- [Studio+](https://github.com/c1od25/ErgoAstra-Studio-Core/blob/main/README.zh-CN.md) 在该仓库使用 Node.js 22.12+，依次运行 `npm ci`、`npm run dev`。连接设备需支持 Web Serial。[Rust 更新器](https://github.com/c1od25/ErgoAstra-UF2/blob/main/README.zh-CN.md)可在仓库内执行 `cargo check --locked`。访问设备需要 Windows x64。

请遵守 [ZMK 洁净室开发要求](https://zmk.dev/docs/development/contributing/clean-room)，硬件相关代码放在外部模块。向文件所在仓库提交改动，核心分支选择本项目派生仓的 `ergoastra/product`，产品仓选择 `main`。

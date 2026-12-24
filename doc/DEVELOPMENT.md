# Contributor setup

**English** | [简体中文](DEVELOPMENT.zh-CN.md)

> [!IMPORTANT]
> This project’s documentation was written with AI assistance. Human editing and proofreading are still pending. The documentation may contain errors or omissions. Read it critically and verify key details before taking action. Human editors will revise and proofread the documents in stages.

> **RF performance:** It has not been verified that radio performance meets the intended requirements. No claims are made about range, latency, throughput or reliability.

[Overview](../README.md) · [ZMK changes](https://github.com/c1od25/zmk/blob/ergoastra/product/ERGOASTRA.md) · [Contribution rules](../CONTRIBUTING.md)

Run `./scripts/test.sh` in the current checkout to check documentation or product configuration before initializing keys. Switch to the product repository for compilation.

[Host tests](TESTING.md) · [Architecture and dependencies](ARCHITECTURE.md) · [AI-assisted development](AI_DEVELOPMENT.md)

## Build all three application images

Start in an empty directory. Use x86-64 Linux or WSL2 with a Linux filesystem, Bash, Git, Python 3.10+, `flock` (util-linux) and a running Docker Engine accessible to your user. EA3 also needs curl, tar, xz and [uv](https://docs.astral.sh/uv/getting-started/installation/). Allow several GB of free space and network access to GitHub, Docker Hub and PyPI. No private repository, pre-existing west workspace or device is required.

Choose **one** product. For EAair replace both occurrences of `ErgoAstra-EA3` with `ErgoAstra-EAair`. Run `--init-key` only for a new kit. If the key exists, skip that line. The script refuses to overwrite it.

```sh
git clone https://github.com/c1od25/ErgoAstra-EA3.git
cd ErgoAstra-EA3
./scripts/build.sh --init-key
./scripts/build.sh
```

The final line prints the output directory. Expect `left.uf2`, `right.uf2` and `dongle.uf2` together under `build/images-*/`. A failed build can leave partial output. Only use a complete set from a successful run. To rebuild one role, pass `left`, `right` or `dongle` to the same script. The default targets are listed below.

The `dongle` target is the 2.4 GHz USB dongle. A local build emits application images only. The [updater](https://github.com/c1od25/ErgoAstra-UF2) requires `firmware.json` and `SHA256SUMS` for package mode.

| Product | Left and right | Dongle |
|---|---|---|
| EA3 | nice!nano v2, external nRF24L01+ | ESP32-S3 N16R8 with display, TinyUF2 application for the OTA slot at `0x10000` |
| EAair | nice!nano v2, Nordic ESB | nice!nano v2 without display |

**Protect your kit.** Each product has a separate random key under `~/.local/share/ergoastra/<product>/<kit>/eap4_root.h`. The default kits are `ea3_mk1` and `eaair_mk1`. For a second EA3, add `--kit ea3_mk2` to both initialization and build commands. Keep a secure backup. Reuse the same key for all three devices and subsequent builds. Never share headers, build directories or firmware images. A new key will not match existing devices.

The script fetches the module revision from `config/west.yml`. Its [dependency lock](https://github.com/c1od25/ErgoAstra-Modules/blob/main/scripts/deps.json) pins the build dependencies separately from the optional west workspace below. EAair also pins shared Studio sources in `scripts/ea3.rev`. Compilation runs offline in Docker after downloads. To clear an inconsistent cache, move `build/` aside and rebuild without `--init-key`. Generated build IDs vary.

**Local builds only.** These are application images. They do not install a bootloader, provision partitions, reset settings or flash devices. Confirm the board and bootloader independently. Review [license restrictions](CREDITS.md) before reuse, especially Nordic components on EAair. The next sections describe optional source inspection without keys.

## 1. Open both keymaps

Start in a new directory outside any west workspace. On Ubuntu or WSL2, install Git and Clang (`sudo apt install git clang`). The following commands use a POSIX shell. You can expand both keymaps without hardware, a radio key, a Zephyr SDK or a private account. Zephyr headers are required.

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

The Zephyr branch can move. The reference revision for these examples is `10ba6d0cb38bc3d258775d27982f707599320085`. If it differs, use `git -C zephyr fetch --depth 1 origin 10ba6d0cb38bc3d258775d27982f707599320085` and `git -C zephyr switch --detach FETCH_HEAD` before comparing output. The product manifests pin the ZMK and module revisions; the Zephyr branch comes from `zmk/app/west.yml`.

## 2. Expand the device tree macros

Stay in `ergoastra-dev`. Output files go beside the checkouts. This expands includes and macros; it does not validate all device tree bindings or build firmware.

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

Both commands should exit successfully and produce nonempty files with layer bindings. If `studio-behaviors.dtsi` is missing, check the module revision and `$studio/dts`. For `input-event-codes.h`, check `zephyr/include`. To change a binding, edit the source `.keymap` and repeat the expansion. Create a topic branch before editing a detached checkout.

## 3. Optional west workspace

For dependency work, start in a **different empty parent directory**. Install Python 3 with `venv` and Git. Follow the [ZMK native setup](https://zmk.dev/docs/development/local-toolchain/setup/native) for host build tools. The full dependency download can be large. Choose one manifest per workspace. For EAair replace both occurrences of `ErgoAstra-EA3` in the commands with `ErgoAstra-EAair`, including the URL and directory.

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

`west manifest --validate` is silent on success. `west list` should include all three named projects. The update resolves upstream dependencies; it does not enable every product module. Follow the [shield guide](https://zmk.dev/docs/development/new-shield) for upstream conventions.

## 4. Integration boundaries

- For [Studio+](https://github.com/c1od25/ErgoAstra-Studio-Core), run `npm ci` and `npm run dev` in the Studio repository with Node.js 22.12+; device access requires Web Serial. For the [Rust updater](https://github.com/c1od25/ErgoAstra-UF2), run `cargo check --locked` in its repository. Device access requires Windows x64.

Respect [ZMK clean-room requirements](https://zmk.dev/docs/development/contributing/clean-room). Keep hardware-specific code in external modules. Submit changes to the repository that owns the files, targeting `ergoastra/product` for this fork and `main` for the product repositories.

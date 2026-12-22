# Contributor setup

**English** | [简体中文](DEVELOPMENT.zh-CN.md)

> [!IMPORTANT]
> AI models wrote all current project documentation. Human editing and proofreading are still pending. The documentation may contain errors or omissions. Read it critically and verify key details before taking action. Human editors will revise and proofread the documents in stages.

> **RF performance:** It has not been verified that radio performance meets the intended requirements. No claims are made about range, latency, throughput or reliability.

[Overview](README.md) · [ZMK changes](https://github.com/c1od25/zmk/blob/ergoastra/product/ERGOASTRA.md) · [Contribution rules](CONTRIBUTING.md)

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
git -C ErgoAstra-Modules switch --detach 6a18ade1721ab96900691b3de3b9d73c7f9ea33c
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
expand_keymap ErgoAstra-EA3/boards/shields/ea3_rf24_v1/ea3_rf24_v1.keymap ea3.dts
expand_keymap ErgoAstra-EAair/boards/shields/ergoastra_v1_ble/ergoastra_v1_ble.keymap eaair.dts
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

- [EA3](https://github.com/c1od25/ErgoAstra-EA3): inspect `boards/shields/ea3_rf24_v1` and `ports/esp32s3`. The complete radio backend, display stack and USB/startup patches are not included.
- [EAair](https://github.com/c1od25/ErgoAstra-EAair): inspect `boards/shields/ergoastra_v1_ble` and `config/ergoastra-led`. The full ESB integration and Nordic SDK overlay are not included.
- The public sources do not provide a complete three-device firmware build. No key is needed for this guide. Keep local kit headers, credentials and generated images outside version control. Do not mix radio profiles or flash partial outputs.
- For [Studio+](https://github.com/c1od25/ErgoAstra-Studio-Core), read the JavaScript modules directly; the browser store requires `window`. For the [Rust updater](https://github.com/c1od25/ErgoAstra-UF2), run `cargo check --locked` in its repository. Device access requires Windows x64.

Respect [ZMK clean-room requirements](https://zmk.dev/docs/development/contributing/clean-room). Keep hardware-specific code in external modules. Submit changes to the repository that owns the files, targeting `ergoastra/product` for this fork and `main` for the product repositories.

---
title: "NixOS on ARM"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_on_ARM"
license: "MIT"
updated: "2026-07-18"
revision: 33751
categories: ["NixOS on ARM"]
aliases: ["ARM"]
---

# NixOS on ARM

**NixOS supports 64-bit ARM.**

The support level for ARM overall varies depending on the architecture and the specific ecosystems and boards.

The way the ARM integration is built into NixOS is by making **generic builds the first-class citizens**. This means that as soon as there is upstream support for the board in the kernel and platform firmware, NixOS should work once those are updated.

It is still possible, when needed, to build and use a customized platform firmware and kernel for specific boards[\[reference needed\]](https://wiki.nixos.org/wiki/Talk:NixOS_on_ARM#NixOS_.22support.22_for_board-specific_kernels_or_bootloaders).

AArch64 has an official binary cache on stable and unstable NixOS channels. ARMv6 and ARMv7 remain available in Nixpkgs, but NixOS does not currently publish binary caches for them.

**For images links, including UEFI install**, skip to the [Installation page](NixOS_on_ARM/Installation.md).

## Supported devices

Table legend:

- SoC - <https://en.wikipedia.org/wiki/System_on_a_chip>
- ISA - <https://en.wikipedia.org/wiki/Instruction_set_architecture>

### Upstream (NixOS) supported devices

NixOS supports Raspberry Pi 3 and Raspberry Pi 4 on stable and unstable AArch64 channels. Raspberry Pi 5 requires `nixos-unstable`.

On each board, NixOS supports only the hardware covered by the configured Linux kernel, platform firmware, and bootloader.

| Manufacturer | Board | SoC | ISA | CPU | RAM | Storage |
|---|---|---|---|---|---|---|
| Raspberry Pi Ltd | [Raspberry Pi 3](NixOS_on_ARM/Raspberry_Pi_3.md) | Broadcom BCM2837 | AArch64 | 4× Cortex-A53 @ 1.2 to 1.4 GHz | 512 MB to 1 GB | microSD, eMMC |
| Raspberry Pi Ltd | [Raspberry Pi 4](NixOS_on_ARM/Raspberry_Pi_4.md) | Broadcom BCM2711 | AArch64 | 4× Cortex-A72 @ 1.5 to 1.8 GHz | 1 to 8 GB | microSD, eMMC |
| Raspberry Pi Ltd | [Raspberry Pi 5](NixOS_on_ARM/Raspberry_Pi_5.md) (`nixos-unstable` only) | Broadcom BCM2712 | AArch64 | 4× Cortex-A76 @ 2.4 GHz | 1 to 16 GB | microSD; eMMC on CM5; NVMe for the root filesystem after Linux starts |

### Community supported devices

These boards are not routinely verified as working.

The baseline support level expected is “Just as much as mainline Linux and U-Boot supports them”, except if specified otherwise.

| Manufacturer | Board | SoC | ISA | CPU | RAM | Storage |
|---|---|---|---|---|---|---|
| Apple | [Apple Silicon Macs](NixOS_on_ARM/Apple_Silicon_Macs.md) | M1/M1 Pro/M1 Max | AArch64 | — | — | NVMe |
| ASUS | [Tinker Board](NixOS_on_ARM/ASUS_Tinker_Board.md) | Rockchip RK3288 | ARMv7 | 4× Cortex-A17 | 2 GB | microSD |
| Banana Pi | [Banana Pi](NixOS_on_ARM/Banana_Pi.md) | Allwinner A20 | ARMv7 | 2× Cortex-A7 | 1 GB | SD, SATA |
| Banana Pi M64 | [Banana Pi M64](NixOS_on_ARM/Banana_Pi_M64.md) | Allwinner A64 | AArch64 | 4× Cortex-A53 | 2 GB | microSD, 8GB eMMc |
| Banana Pi BPI-M5 | [Banana Pi BPI-M5](NixOS_on_ARM/Banana_Pi_BPI-M5.md) | Amlogic S905X3 | AArch64 | 4× Cortex-A55 | 4 GB LPDDR4 | microSD, 16G eMMC |
| BeagleBoard.org | [BeagleBone Black](NixOS_on_ARM/BeagleBone_Black.md) | TI AM335x [(src)](https://git.beagleboard.org/beagleboard/beaglebone-black) | ARMv7 | 1× Cortex-A8 @ 1 GHz | 512 MB | 4 GB eMMC, microSD |
| Firefly | [AIO-3399C](NixOS_on_ARM/Firefly_AIO-3399C.md) | Rockchip RK3399 | AArch64 | 2× Cortex-A72 @ 2.0 GHz, 4× Cortex-A53 @ 1.5 Ghz | 2/4 GB | 8/16 GB eMMC, microSD |
| FriendlyElec | [NanoPC-T4](NixOS_on_ARM/NanoPC-T4.md) | Rockchip RK3399 | AArch64 | 2× Cortex-A72 @ 2.0 GHz, 4× Cortex-A53 @ 1.5 Ghz | 4 GB | 16 GB eMMC, microSD, NVMe |
| FriendlyElec | NanoPi-M4 | Rockchip RK3399 | AArch64 | 2× Cortex-A72 @ 2.0 GHz, 4× Cortex-A53 @ 1.5 Ghz | 4 GB | optional eMMC, microSD |
| FriendlyElec | [NanoPi-R6C](NixOS_on_ARM/NanoPi-R6C.md) | Rockchip RK3588S | AArch64 | 4× ARM Cortex-A76 @ 2.4 GHz, 4× Cortex-A55 @ 1.8 Ghz | 4 GB / 8 GB | optional eMMC, microSD, NVMe |
| Hardkernel | [ODROID-HC1 & ODROID-HC2](NixOS_on_ARM/ODROID-HC1.md) | Samsung Exynos 5422 | ARMv7 | 4× Cortex-A15 @ 2GHz, 4× Cortex-A7 @ 1.4GHz | 2 GB | microSD |
| Hardkernel | [ODROID-C2](NixOS_on_ARM/ODROID-C2.md) | Amlogic S905 | AArch64 | 4× Cortex-A53 @ 1.5GHz | 2 GB | eMMC, microSD |
| Hardkernel | [ODROID-HC4](NixOS_on_ARM/ODROID-HC4.md) | Amlogic S905X3 | AArch64 | 4× Cortex-A55 @ 1.8GHz | 4 GB | microSD, SATA |
| Kosagi | [Kosagi Novena](NixOS_on_ARM/Kosagi_Novena.md) | i.MX6 | ARMv7 | 4× Cortex-A9 @ 1.2 GHz | 4 GB | microSD, SATA |
| Libre Computer | [ROC-RK3399-PC](NixOS_on_ARM/Libre_Computer_ROC-RK3399-PC.md) | Rockchip RK3399 | AArch64 | 2× Cortex-A72 @ 2.0 GHz, 4× Cortex-A53 @ 1.5 Ghz | 4 GB | eMMC, microSD, NVMe |
| Libre Computer | [ROC-RK3328-CC](NixOS_on_ARM/Libre_Computer_ROC-RK3328-CC.md) | Rockchip RK3328 | AArch64 | 4× Cortex-A53 @ 1.4GHz | 4 GB | eMMC, microSD |
| Libre Computer | [AML-S905X-CC-V2](NixOS_on_ARM/Libre_Computer_AML-S905X-CC-V2.md) | Amlogic S905X | AArch64 | 4× Cortex-A53 @ 1.512 GHz | 1/2GB | eMMC, microSD |
| Linksprite | [pcDuino3 Nano](NixOS_on_ARM/PcDuino3_Nano.md) | Allwinner A20 | ARMv7 | 2× Cortex-A7 @ 1 GHz | 1 GB | 4 GB NAND, microSD, SATA |
| NVIDIA | [Jetson TK1](NixOS_on_ARM/Jetson_TK1.md) | Tegra K1/T124 | ARMv7 | 4× Cortex-A15 @ 2.3 GHz | 2 GB | 16 GB eMMC, SD, SATA |
| NXP | [i.MX 8M Plus EVK](https://github.com/NiklasGollenstede/nixos-imx/) | i.MX 8M Plus | AArch64 | 4× Cortex-A53 @ 1.8 Ghz | 6 GB | 32 GB eMMC, microSD |
| NXP | [i.MX 8M Quad EVK](https://github.com/gangaram-tii/nixos-imx8mq/) | i.MX 8M Quad | AArch64 | 4× Cortex-A53 @ 1.5 Ghz + 1× Cortex-M4 | 3 GB | 16 GB eMMC, microSD |
| OLIMEX | [Teres-A64](NixOS_on_ARM/OLIMEX_Teres-A64.md) | AllWinner A64 | AArch64 | 4× Cortex-A53 @ 1.1 GHz | 2GB | 16 GB eMMC, microSD |
| Orange Pi | [Orange Pi One](NixOS_on_ARM/Orange_Pi_One.md) | Allwinner H3 | ARMv7 | 4× Cortex-A7 @ 1.2 GHz | 512 MB | microSD |
| Orange Pi | [Orange Pi PC](NixOS_on_ARM/Orange_Pi_PC.md) | Allwinner H3 | ARMv7 | 4× Cortex-A7 @ 1.6 GHz | 1 GB | SD/microSD |
| Orange Pi | [Orange Pi Zero Plus2 (H5)](NixOS_on_ARM/Orange_Pi_Zero_Plus2_H5.md) | Allwinner H5 | AArch64 | 4× Cortex-A53 @ 1.2 GHz | 1 GB | SD/microSD + 8GB eMMC |
| Orange Pi | [Orange Pi Zero2 (H616)](NixOS_on_ARM/Orange_Pi_Zero2_H616.md) | Allwinner H616 | AArch64 | 4× Cortex-A53 @ 1.2 GHz | 1 GB | SD/microSD + 2MB SPI Flash |
| Orange Pi | Orange Pi R1 Plus LTS | Rockchip RK3328 | AArch64 | 4× Cortex-A53 @ 1.5 GHz | 1 GB | microSD |
| Orange Pi | [Orange Pi 5](NixOS_on_ARM/Orange_Pi_5.md) | Rockchip RK3588s | AArch64 | 4× Cortex-A76 @ 2.4GHz, 4×Cortex-A55 @ 1.8 GHz | 4/8/16 GB | microSD, NVMe |
| Orange Pi | [Orange Pi 5 Plus](NixOS_on_ARM/Orange_Pi_5_Plus.md) | Rockchip RK3588 | AArch64 | 4× Cortex-A76 @ 2.4GHz, 4×Cortex-A55 @ 1.8 GHz | 4/8/16 GB | eMMC, microSD, NVMe |
| Orange Pi | [Orange Pi 6 Plus](Orange_Pi_6_Plus.md) | CIX CD8180/CD8160 (Sky1) | AArch64 | 12-core 64-bit processor | 16/32/64 GB | microSD, 2× NVMe, 8MB SPI Flash |
| PINE64 | [PINE A64-LTS](NixOS_on_ARM/PINE_A64-LTS.md) | Allwinner R18 | AArch64 | 4× Cortex-A53 @ ? GHz | 2 GB | microSD & eMMC |
| PINE64 | [Pinebook](NixOS_on_ARM/PINE64_Pinebook.md) | Allwinner A64 | AArch64 | 4× Cortex-A53 @ ? Ghz | 2 GB | microSD & eMMC |
| PINE64 | [Pinebook Pro](NixOS_on_ARM/PINE64_Pinebook_Pro.md) | Rockchip RK3399 | AArch64 | 2× Cortex-A72 @ 2.0 GHz, 4× Cortex-A53 @ 1.5 Ghz | 4 GB | microSD & eMMC |
| PINE64 | [ROCK64](NixOS_on_ARM/PINE64_ROCK64.md) | Rockchip RK3328 | AArch64 | 4× Cortex-A53 @ 1.5 GHz | 1/2/4 GB | microSD/eMMC |
| PINE64 | [ROCKPro64](NixOS_on_ARM/PINE64_ROCKPro64.md) | Rockchip RK3399 | AArch64 | 2× Cortex-A72 @ 2.0 GHz, 4× Cortex-A53 @ 1.5 Ghz | 2/4 GB | microSD/eMMC |
| Clockworkpi | [uConsole A06](NixOS_on_ARM/Clockworkpi_A06_uConsole.md) | Rockchip RK3399 | AArch64 | 2× Cortex-A72 @ 2.0 GHz, 4× Cortex-A53 @ 1.5 Ghz | 4 GB | microSD |
| Radxa | [ROCK 4](NixOS_on_ARM/Radxa_ROCK_4.md) | Rockchip RK3399 | AArch64 | 2× Cortex-A72, 4×Cortex-A53 | 2/4 GB | eMMC, microSD, NVMe via expansion board |
| Radxa | [ROCK 5 ITX](NixOS_on_ARM/Radxa_ROCK_5_ITX.md) | Rockchip RK3588 | AArch64 | 4× Cortex-A76 @ 2.4GHz, 4×Cortex-A55 @ 1.8 GHz | 4/8/16/32 GB | eMMC, microSD, NVMe, SATA |
| Radxa | [ROCK5 Model B](NixOS_on_ARM/Radxa_ROCK5_Model_B.md) | Rockchip RK3588 | AArch64 | 4× Cortex-A76 @ 2.4GHz, 4×Cortex-A55 @ 1.8 GHz | 4/8/16 GB | eMMC, microSD, NVMe |
| Radxa | [ROCK5 Model A](NixOS_on_ARM/Radxa_ROCK5_Model_A.md) | Rockchip RK3588s | AArch64 | 4× Cortex-A76 @ 2.4GHz, 4×Cortex-A55 @ 1.8 GHz | 4/8/16 GB | eMMC, microSD, NVMe |
| Raspberry Pi Ltd | [Raspberry Pi](NixOS_on_ARM/Raspberry_Pi.md) | Broadcom BCM2835 | ARMv6 | 1 × ARM1176 @ 700 MHz | 256 MB / 512 MB | SD/microSD |
| Raspberry Pi Ltd | [Raspberry Pi 2](NixOS_on_ARM/Raspberry_Pi.md) | Broadcom BCM2836 | ARMv7 | 4× Cortex-A7 @ 900 MHz | 1 GB | SD/microSD |
| Toshiba | [AC100 (mini laptop)](NixOS_on_ARM/Toshiba_AC100.md) | Tegra 2 250 (T20) | ARMv7 | 2× Cortex-A9 @ 1 GHz | 512 MB | 8­­–32 GB eMMC, SD |
| Wandboard | [Wandboard Solo/Dual/Quad](NixOS_on_ARM/Wandboard.md) | Freescale i.MX6 | ARMv7 | 1×/2×/4× Cortex-A9 @ 1000 MHz | 512 MB / 1 GB / 2 GB | microSD, SATA |

#### Special Devices

It is possible to emulate an ARM platform with QEMU.

| Manufacturer | Board | SoC | ISA | CPU | RAM | Storage |
|---|---|---|---|---|---|---|
| QEMU | [QEMU](NixOS_on_ARM/QEMU.md) | — | ARMv7 | up to 8 | up to 2 GB | Anything QEMU supports |

## Installation

*Main article: [NixOS_on_ARM/Installation](NixOS_on_ARM/Installation.md)*

## Initial configuration

*Main article: [NixOS_on_ARM/Initial_Configuration](NixOS_on_ARM/Initial_Configuration.md)*

## Troubleshooting

### Hanging at `Starting kernel ...`

When booting a NixOS system, it may look like it is hung at `Starting kernel ...`.

It is unlikely to be hung at this part. This is the last message printed by U-Boot. U-Boot prints to both the display and the console at once.

To view the kernel messages and boot output, the “`stdout`” of the kernel needs to be configured appropriately.

The kernel's `stdout` will differ depending on semantics.

- When there are no valid `console=` kernel command-line arguments, it will default to the `/chosen/stdout-path` device tree property. (Generally a serial console.)
- When valid `console=` parameters are present, the kernel picks the leftmost valid one as `stdout`.

In other words, the solution may be to enable the appropriate `console=` parameters according to your hardware configuration and system.

- For the display, add `console=tty0`.
- For a serial console, refer to the target device configuration.

### Details about the boot process

NixOS can also be booted through [UEFI](NixOS_on_ARM/UEFI.md) on ARM. The semantics are generally the same as on other architectures. Do note that the common use of Device Tree instead of ACPI in consumer-class hardware [*may* make this a bit more awkward](NixOS_on_ARM/UEFI.md#device-trees).

Otherwise, in SBC-class hardware, it is common that boards are generally expected to use U-Boot as the platform firmware and bootloader. See the section about [using NixOS with U-Boot](U-Boot.md#using-nixos-with-u-boot).

## Binary caches

### AArch64

The [official NixOS Hydra](https://hydra.nixos.org/) instance builds a full set of binaries (available on <https://cache.nixos.org>) for the AArch64 architecture on the nixpkgs-unstable and stable channels.

### armv6l and armv7l

Some ***users*** have provided best effort caches in the past for 32 bit ARM, but none are currently available.

## Getting Support

There is a dedicated room for the upstream NixOS effort on Matrix, [#nixos-on-arm:nixos.org](https://matrix.to/#/#nixos-on-arm:nixos.org).

Don't hesitate to ask questions. Note that reply times may vary greatly, depending on the provided information.

## Resources

### See also

- [U-Boot](U-Boot.md), as it is often paired with SBC-class hardware.
- [Mobile NixOS](https://mobile.nixos.org/), which provides enhanced semantic around some non-standard boot semantics.

### Subpages

The following is a list of all sub-pages of the *NixOS on ARM* topic.

- [ASUS Tinker Board](NixOS_on_ARM/ASUS_Tinker_Board.md)
- [Adding support for new boards](NixOS_on_ARM/Adding_support_for_new_boards.md)
- [Allwinner/GPT Installation](NixOS_on_ARM/Allwinner/GPT_Installation.md)
- [Apple Silicon Macs](NixOS_on_ARM/Apple_Silicon_Macs.md)
- [Banana Pi](NixOS_on_ARM/Banana_Pi.md)
- [Banana Pi BPI-M5](NixOS_on_ARM/Banana_Pi_BPI-M5.md)
- [Banana Pi M64](NixOS_on_ARM/Banana_Pi_M64.md)
- [BeagleBone Black](NixOS_on_ARM/BeagleBone_Black.md)
- [Building Images](NixOS_on_ARM/Building_Images.md)
- [Clockworkpi A06 uConsole](NixOS_on_ARM/Clockworkpi_A06_uConsole.md)
- [Firefly AIO-3399C](NixOS_on_ARM/Firefly_AIO-3399C.md)
- [FriendlyELEC CM3588](NixOS_on_ARM/FriendlyELEC_CM3588.md)
- [Initial Configuration](NixOS_on_ARM/Initial_Configuration.md)
- [Installation](NixOS_on_ARM/Installation.md)
- [Jetson TK1](NixOS_on_ARM/Jetson_TK1.md)
- [Kosagi Novena](NixOS_on_ARM/Kosagi_Novena.md)
- [LS1046A](NixOS_on_ARM/LS1046A.md)
- [Libre Computer AML-S905X-CC-V2](NixOS_on_ARM/Libre_Computer_AML-S905X-CC-V2.md)
- [Libre Computer ROC-RK3328-CC](NixOS_on_ARM/Libre_Computer_ROC-RK3328-CC.md)
- [Libre Computer ROC-RK3399-PC](NixOS_on_ARM/Libre_Computer_ROC-RK3399-PC.md)
- [NanoPC-T4](NixOS_on_ARM/NanoPC-T4.md)
- [NanoPi-R6C](NixOS_on_ARM/NanoPi-R6C.md)
- [ODROID-C2](NixOS_on_ARM/ODROID-C2.md)
- [ODROID-HC1](NixOS_on_ARM/ODROID-HC1.md)
- [ODROID-HC4](NixOS_on_ARM/ODROID-HC4.md)
- [OLIMEX Teres-A64](NixOS_on_ARM/OLIMEX_Teres-A64.md)
- [Orange Pi 5](NixOS_on_ARM/Orange_Pi_5.md)
- [Orange Pi 5 Plus](NixOS_on_ARM/Orange_Pi_5_Plus.md)
- [Orange Pi One](NixOS_on_ARM/Orange_Pi_One.md)
- [Orange Pi PC](NixOS_on_ARM/Orange_Pi_PC.md)
- [Orange Pi Zero Plus2 H5](NixOS_on_ARM/Orange_Pi_Zero_Plus2_H5.md)
- [Orange Pi Zero2 H616](NixOS_on_ARM/Orange_Pi_Zero2_H616.md)
- [PINE A64-LTS](NixOS_on_ARM/PINE_A64-LTS.md)
- [PINE64 Pinebook](NixOS_on_ARM/PINE64_Pinebook.md)
- [PINE64 Pinebook Pro](NixOS_on_ARM/PINE64_Pinebook_Pro.md)
- [PINE64 ROCK64](NixOS_on_ARM/PINE64_ROCK64.md)
- [PINE64 ROCKPro64](NixOS_on_ARM/PINE64_ROCKPro64.md)
- [PcDuino3 Nano](NixOS_on_ARM/PcDuino3_Nano.md)
- [QEMU](NixOS_on_ARM/QEMU.md)
- [Radxa ROCK 4](NixOS_on_ARM/Radxa_ROCK_4.md)
- [Radxa ROCK 5 ITX](NixOS_on_ARM/Radxa_ROCK_5_ITX.md)
- [Radxa ROCK5 Model A](NixOS_on_ARM/Radxa_ROCK5_Model_A.md)
- [Radxa ROCK5 Model B](NixOS_on_ARM/Radxa_ROCK5_Model_B.md)
- [Raspberry Pi](NixOS_on_ARM/Raspberry_Pi.md)
- [Raspberry Pi 3](NixOS_on_ARM/Raspberry_Pi_3.md)
- [Raspberry Pi 4](NixOS_on_ARM/Raspberry_Pi_4.md)
- [Raspberry Pi 5](NixOS_on_ARM/Raspberry_Pi_5.md)
- [Scaleway C1](NixOS_on_ARM/Scaleway_C1.md)
- [Toshiba AC100](NixOS_on_ARM/Toshiba_AC100.md)
- [UEFI](NixOS_on_ARM/UEFI.md)
- [Wandboard](NixOS_on_ARM/Wandboard.md)

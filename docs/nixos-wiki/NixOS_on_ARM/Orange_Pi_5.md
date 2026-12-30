---
title: "NixOS on ARM/Orange Pi 5"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_on_ARM/Orange_Pi_5"
license: "MIT"
updated: "2025-05-19"
revision: 21563
categories: ["NixOS on ARM"]
---

# NixOS on ARM/Orange Pi 5

| Orange Pi 5 | |
|---|---|
| **Manufacturer** | Orange Pi |
| **Architecture** | AArch64 |
| **Bootloader** | vendor's u-boot |
| **Startup order** | SPI NOR Flash, SD, NVMe |
| **Maintainer** | [ryan4yin](https://wiki.nixos.org/wiki/User:Ryan4yin) |

## Orange PI 5

The Orange Pi 5 is a Single-Board Computer with a Rockchip RK3588s SoC.

### System configuration

None of the basic components (Kernel, HW acceleration drivers) are available from upstream NixOS.

Building a working system requires additional configuration.

#### @ryan4yin's flake

A minimal flake that makes NixOS running on Orange Pi 5: <https://github.com/ryan4yin/nixos-rk3588>

## Orange PI 5B

The next version of OPI5 which added eMMC and WIFI/BT by default.

Flake: <https://github.com/fb87/nixos-orangepi-5x/blob/v5.10.x/flake.nix>

This flake which is extended version of [ryan4yin](https://wiki.nixos.org/wiki/User:Ryan4yin) by adding bootloader by default to create the bootable SDImage( The prebuilt <https://github.com/fb87/nixos-orangepi-5x/releases/download/v0.1.0/nixos-sd-image-23.05.20230613.c702c94-aarch64-linux.img.zst> can already be used).

Note: bootloader requires \`python2\` which is no longer receiving updates since 2020.  The \`NIXPKGS_ALLOW_INSECURE=1\` has to be passed in order to build.

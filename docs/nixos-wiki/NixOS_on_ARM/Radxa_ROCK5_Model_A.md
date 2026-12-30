---
title: "NixOS on ARM/Radxa ROCK5 Model A"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_on_ARM/Radxa_ROCK5_Model_A"
license: "MIT"
updated: "2025-05-19"
revision: 21568
categories: ["NixOS on ARM"]
---

# NixOS on ARM/Radxa ROCK5 Model A

| Rock 5 Model A | |
|---|---|
| **Manufacturer** | Radxa |
| **Architecture** | AArch64 |
| **Bootloader** | vendor's u-boot |
| **Startup order** | SPI NOR Flash, SD, NVMe |
| **Maintainer** | [ryan4yin](https://wiki.nixos.org/wiki/User:Ryan4yin) |

## Rock 5A

The Rock 5A is a Single-Board Computer with a Rockchip RK3588s SoC.

### System configuration

None of the basic components (Kernel, HW acceleration drivers) are available from upstream NixOS.

Building a working system requires additional configuration.

#### @ryan4yin's flake

A minimal flake that makes NixOS running on Orange Pi 5: <https://github.com/ryan4yin/nixos-rk3588>

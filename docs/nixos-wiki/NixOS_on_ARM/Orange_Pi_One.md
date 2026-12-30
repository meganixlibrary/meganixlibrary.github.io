---
title: "NixOS on ARM/Orange Pi One"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_on_ARM/Orange_Pi_One"
license: "MIT"
updated: "2024-09-14"
revision: 17426
---

# NixOS on ARM/Orange Pi One

| Orange Pi One | |
|---|---|
| [Image: Orange Pi One.](https://wiki.nixos.org/wiki/File:Orange_pi_one.jpg) | |
| **Manufacturer** | Xunlong / Orange Pi |
| **Architecture** | ARMv7 |
| **Bootloader** | Upstream u-boot |
| **Maintainer** | [makefu](https://wiki.nixos.org/wiki/User:Makefu) |
| **URL** | [Sunxi Wiki](http://linux-sunxi.org/Xunlong_Orange_Pi_One_%26_Lite) |

The Orange Pi One is an Xunlong SoC based on the Allwinner H3. As the board is on the market for quite some time and the device is relatively cheap, the community effort resulted in a better than average mainline support with the current kernel (5.0). Refer to the H3 column in the [SunXI Mainline Status Matrix](http://linux-sunxi.org/Mainlining_Effort#Status_Matrix).

## Status

> **This article or section is outdated.** Section refers to old user-provided images. Should be reviewed with cross-compilation, or native compilation through userspace emulation.

**@dezgeg'**s porting efforts to ARMv7 works on the Orange Pi One, using the proper upstream u-boot.

Even though the upstream uboot does support the Orange Pi One, it is not part of nixpkgs. However with the new cross-compiler toolchain added with nixpkgs-18.09 it is straight forward to build the bootloader yourself.

## Board-specific installation notes

First follow the [generic installation steps](../NixOS_on_ARM.md#installation) to get the installer image on an SD card.

U-Boot needs to be copied to specific sectors on the microSD card with `dd`. At first, build the u-boot for the device, then  copy it to the correct location with (again, replace `/dev/sdX` with the correct path to the SD card device):

```bash
nix-build -E 'let plat = ((import <nixpkgs> ){}).pkgsCross.armv7l-hf-multiplatform; in plat.buildUBoot{defconfig = "orangepi_one_defconfig"; extraMeta.platforms = ["armv7l-linux"]; filesToInstall = ["u-boot-sunxi-with-spl.bin"];}'
sudo dd if=result/uboot-orangepi_pc_defconfig-2017.11.nixpkgs.*.u-boot-sunxi-with-spl.bin of=/dev/sdX bs=1024 seek=8
```

Then, install using the [installation and configuration steps](../NixOS_on_ARM.md).

## Serial console

Your configuration.nix will need to add `console=ttyS0,115200n8` to the `boot.kernelParams` configuration to use the serial console.

`/etc/nixos/configuration.nix`
```nix
{ config, pkgs, lib, ... }:
{
  boot.kernelParams = [
    "console=ttyS0,115200n8"
  ];
}
```

## Compatibility notes

- Ethernet works with 4.19 kernel
- HDMI should work since kernel  4.17 (untested)

## Resources

- [Official product page](http://www.orangepi.org/)
- [linux-sunxi wiki page](https://linux-sunxi.org/Xunlong_Orange_Pi_PC)

---
title: "NixOS on ARM/Orange Pi PC"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_on_ARM/Orange_Pi_PC"
license: "MIT"
updated: "2024-09-14"
revision: 17425
---

# NixOS on ARM/Orange Pi PC

| Orange Pi PC | |
|---|---|
| **Manufacturer** | Xunlong / Orange Pi |
| **Architecture** | ARMv7 |
| **Bootloader** | Upstream u-boot |
| **Maintainer** | |

## Status

> **This article or section is outdated.** Section refers to old user-provided images. Should be reviewed with cross-compilation, or native compilation through userspace emulation.

**@dezgeg'**s porting efforts to ARMv7 works on the Orange Pi PC, using the proper upstream u-boot.

U-boot support [has been merged 2017-12-11](https://github.com/NixOS/nixpkgs/pull/32554).

## Board-specific installation notes

First follow the [generic installation steps](../NixOS_on_ARM.md#installation) to get the installer image on an SD card.

U-Boot needs to be copied to specific sectors on the microSD card with `dd`. Download u-boot for the board (`uboot-orangepi_pc_defconfig-2017.11.nixpkgs.*.u-boot-sunxi-with-spl.bin`), and copy it to the correct location with (again, replace `/dev/sdX` with the correct path to the SD card device):

```bash
sudo dd if=uboot-orangepi_pc_defconfig-2017.11.nixpkgs.*.u-boot-sunxi-with-spl.bin of=/dev/sdX bs=1024 seek=8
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

- Using the upstream kernel at 4.13, neither HDMI nor Ethernet will work.
  - [#29569 has a comment with a compatible linux kernel overlay derivation.](https://github.com/NixOS/nixpkgs/issues/29569#issuecomment-347023896)
  - Support for ethernet may land in 4.15.
  - HDMI support isn't in the maintainer's requirements, it may start working in the future.

## Resources

- [Official product page](http://www.orangepi.org)
- [linux-sunxi wiki page](https://linux-sunxi.org/Xunlong_Orange_Pi_PC)

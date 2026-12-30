---
title: "NixOS on ARM/Orange Pi Zero Plus2 H5"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_on_ARM/Orange_Pi_Zero_Plus2_H5"
license: "MIT"
updated: "2024-09-14"
revision: 17424
---

# NixOS on ARM/Orange Pi Zero Plus2 H5

| Orange Pi Zero Plus2 (H5) | |
|---|---|
| [Image: An Orange Pi Zero Plus2 (H5).](https://wiki.nixos.org/wiki/File:Orange-pi-zero-plus-two-h5_20180922_165004.jpg) | |
| **Manufacturer** | Xunlong / Orange Pi |
| **Architecture** | AArch64 |
| **Bootloader** | [Upstream u-boot](https://hydra.nixos.org/job/nixpkgs/trunk/ubootOrangePiZeroPlus2H5.aarch64-linux)[^1] |
| **Maintainer** | |

> **Note:** While made by the same manufacturer and using an Allwinner SOC, the *H3 variant* does not use the same architecture; this page does not relate to the H3 variant.

## Status

Upstream NixOS AArch64 image will boot on the Orange Pi Zero Plus2 (H5), using the proper upstream u-boot.

## Board-specific installation notes

First follow the [generic installation steps](../NixOS_on_ARM.md#installation) to get the installer image on an SD card.

U-Boot needs to be copied to specific sectors on the microSD card with `dd`. Download u-boot for the board, and copy it to the correct location with (again, replace `/dev/sdX` with the correct path to the SD card device):

```bash
sudo dd if=u-boot-sunxi-with-spl.bin of=/dev/sdX bs=1024 seek=8
```

Then, install using the [installation and configuration steps](../NixOS_on_ARM.md).

## Serial console

> **This article or section needs to be expanded.**

## Wireless

The wireless does not currently work using the upstream firmware from the firmware-linux-nonfree package. However there is a version of the firmware which does work in the Armbian [firmware repository](https://github.com/armbian/firmware). See [here](https://github.com/Thra11/nixpkgs/commit/f55c75458821de4af189d6e43ce497cb52694bb1) for an example of how the firmware from this repository can be added to nixpkgs, such that it overrides the upstream files.

## Compatibility notes

- Using the upstream kernel at 4.18, HDMI does work currently.

## Resources

- [Official product page](http://www.orangepi.org/html/hardWare/computerAndMicrocontrollers/details/Orange-Pi-Zero-Plus-2.html)
- [linux-sunxi wiki page](http://linux-sunxi.org/Xunlong_Orange_Pi_Zero_Plus_2)

[^1]: <https://github.com/NixOS/nixpkgs/pull/47187>

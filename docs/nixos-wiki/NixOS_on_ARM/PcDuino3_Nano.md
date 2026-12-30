---
title: "NixOS on ARM/PcDuino3 Nano"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_on_ARM/PcDuino3_Nano"
license: "MIT"
updated: "2021-12-26"
revision: 4766
---

# NixOS on ARM/PcDuino3 Nano

| pcDuino3 Nano | |
|---|---|
| **Architecture** | ARMv7 |

## Status

> **This article or section is outdated.** Section refers to old user-provided images. Should be reviewed with cross-compilation, or native compilation through userspace emulation.

**@dezgeg'**s porting efforts to ARMv7 should work.

## Board-specific installation notes

First follow the [generic installation steps](../NixOS_on_ARM.md#installation) to get the installer image.

U-Boot needs to be copied to specific sectors on the microSD card with dd. Download U-Boot for the board (`uboot-Linksprite_pcDuino3_Nano_defconfig-2015.07_u-boot-sunxi-with-spl.bin`), and copy it to the correct location with (again, replace `/dev/sdX` with the correct path to the SD card device):

```bash
sudo dd if=uboot-Linksprite_pcDuino3_Nano_defconfig-2015.07_u-boot-sunxi-with-spl.bin of=/dev/sdX bs=1024 seek=8
```

Then, install using the [installation and configuration steps](../NixOS_on_ARM.md).

## Serial console

> **This article or section needs to be expanded.**

## Notes about the boot process

USB keyboards and HDMI displays work perfectly. Also a 3.3v serial port via the 3-pin header works.

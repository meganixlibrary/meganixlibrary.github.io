---
title: "NixOS on ARM/PINE64 Pinebook Pro"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_on_ARM/PINE64_Pinebook_Pro"
license: "MIT"
updated: "2024-09-15"
revision: 17493
---

# NixOS on ARM/PINE64 Pinebook Pro

| PINEBOOK Pro | |
|---|---|
| [Image: A Pinebook Pro.](https://wiki.nixos.org/wiki/File:Pinebook-Pro-glamour.jpg) | |
| **Manufacturer** | PINE64 (Pine Microsystems Inc.) |
| **Architecture** | AArch64 |
| **Bootloader** | U-Boot[^1] |
| **Boot order** | SPI, eMMC, SD |
| **Maintainer** | |

The Pinebook Pro is a laptop design based on the Rockchip RK3399 SoC.

It can boot from SD or from an included and replaceable eMMC module.

## Status

Hardware support is partially complete and can be achieved using the overlay provided by [nixos-hardware](https://github.com/NixOS/nixos-hardware). A [README](https://github.com/NixOS/nixos-hardware/blob/master/pine64/pinebook-pro/README.md) with more information can be found into the specific device folder.

You can also consider looking at previous work:

- <https://github.com/Thra11/nixpkgs-overlays-rk3399>

There is more information in the respective READMEs, but the gist of it is that those repositories can be used to build a system image either through cross-compilation or native aarch64-linux build, with the usual caveats.

The repositories also serve as an overlay that can be used in your system configuration thereafter.

## Board-specific installation notes

1. [Install the board-specific TowBoot to SPI](https://tow-boot.org/devices/pine64-pinebookPro.html)
2. [ Get the generic aarch64 sd-image and boot from it](../NixOS_on_ARM.md)
3. Just follow the normal installation procedure

## Serial console

Details about the pinout for the headphone jack are available [on the PINE64 wiki](https://wiki.pine64.org/wiki/Pinebook#Pinebook_Schematics_and_Certifications). It is [also available on their store](https://pine64.com/product/14%e2%80%b3-pinebook-pro-linux-laptop-ansi-us-keyboard/). The serial settings are the usual Rockchip settings.

## Compatibility notes

- The keyboard may not send input when pressing mod4(pine key)+cursor combinations. This issue is resolved using the [revised keyboard firmware](https://github.com/jackhumbert/pinebook-pro-keyboard-updater.git).

> **This article or section needs to be expanded.**

## Resources

- [Official product page](https://www.pine64.org/pinebook-pro/)
- [Pinebook Pro @ Pine64 Wiki](https://wiki.pine64.org/index.php?title=Pinebook_Pro)

[^1]: Mainline patch: <https://patchwork.ozlabs.org/patch/1194525/>

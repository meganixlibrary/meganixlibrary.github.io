---
title: "UP Board"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/UP_Board"
license: "GFDL-1.3-or-later"
categories: ["Mainboards and BIOS"]
revision: 861425
updated: "2026-01-15"
---

# UP Board

The [UP Board](https://up-board.org) is an Intel-based [System on a chip](https://en.wikipedia.org/wiki/System_on_a_chip) (SOC) device by Aaeon. There is a companion device, the UP Core, that uses the same chipset and devices. Installation of Arch is no different, except that you do not have the GPIO bus to enable.

The [UP Squared](https://up-board.org) is a larger and more powerful version of the UP Board. It differs in chipset, CPU, memory type and size; however, it shares the same storage using Intel's eMMC 5.0 specification.

## Installation

The UP Board features a [UEFI](Unified_Extensible_Firmware_Interface.md) only setup (no BIOS emulation). The standard UEFI installation process may be followed. [systemd-boot](Systemd-boot.md) works well as a simple [boot loader](Arch_boot_process.md#boot-loader).

> **Note:** The installation disk for the UP Board is `/dev/mmcblk0`. [GPT](Partitioning.md#guid-partition-table) is the recommended partition type.

## GPIO

The [GPIO](https://en.wikipedia.org/wiki/GPIO) pins on the UP board are routed through a [CPLD](https://en.wikipedia.org/wiki/CPLD) that requires a custom driver. This driver has not yet been added to the mainline kernel, so it is required to build a custom kernel or patch it in order to add the functionality. See [UP's official wiki page](https://wiki.up-community.org/Software#Linux_Kernel) for more information.

## Troubleshooting

### Reboot causing kernel panic

Rebooting the board multiple times without disconnecting power, as what could happen if using as a server, could fail with a kernel panic. This is possibly due to a bug in the `i915` kernel module, as discussed at ["UPboard Ubilinux Freezing"](https://forum.up-community.org/discussion/comment/8980#Comment_8980) forum topic and [Bug 106721](https://bugs.freedesktop.org/show_bug.cgi?id=106721) in Freedesktop.org bug tracker.

To make rebooting the board more reliable, try adding the following to your [kernel parameters](Kernel_parameters.md):

```
reboot=efi,cold
```

If you are using this board in a headless configuration, a possible workaround is to [blacklist](Kernel_module.md#blacklisting) the `i915` module, as reported on [a message in the "UPboard Ubilinux Freezing" forum discussion](https://forum.up-community.org/discussion/comment/12165/#Comment_12165).

## See also

- [Homepage](https://www.up-board.org)

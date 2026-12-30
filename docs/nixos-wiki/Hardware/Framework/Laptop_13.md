---
title: "Framework Laptop 13"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Hardware/Framework/Laptop_13"
license: "MIT"
updated: "2026-11-09"
revision: 35391
categories: ["Incomplete"]
---

# Framework Laptop 13

| Framework Laptop 13 | |
|---|---|
| **Laptop 13** | |
| **Manufacturer** | [Framework](../Framework.md) |
| **Support** | [components](https://knowledgebase.frame.work/framework-component-linux-support-matrix-B1gwmFtPgg) |
| **Architecture** | x86_64- linux |
| **AI 300 Series** | |
| **7040 Series** | |
| **13 Gen** | |
| **12 Gen** | |
| **11 Gen** | |
| **Status** | supported |
| **Maintainer** | [0x4A6F](https://wiki.nixos.org/wiki/User:0x4A6F) |

The [Framework Laptop 13](https://frame.work/laptop13) is a configurable, upgradeable, and repairable laptop made by the Framework company.

## Status

The device boots NixOS.

## Known issues

In order to boot you need to disable Secure Boot. To do that, press F2 during boot and go into the "Administer Secure Boot" menu.

### Brightness keys not working in KDE Plasma

If the brightness keys (`F7` and `F8`) do nothing in KDE Plasma and cannot be bound to a shortcut, check that the Framework "Consumer Control" input device has not been disabled in System Settings > Input Devices > Mouse. Plasma lists some devices there that are not mice, and disabling this one stops the brightness keys from working. Re-enabling it restores them.[^1]

## Configuration

Framework-specific NixOS hardware options are bundled within the [nixos-hardware](https://github.com/NixOS/nixos-hardware) project. Also consider checking the [Laptop](../../Laptop.md) page for laptop specific behavior, such as what action to take when the lid is closed.

### BIOS

BIOS updates are distributed through [LVFS](https://fwupd.org/), which can be used by enabling the fwupd service:

```nix
services.fwupd.enable = true;
```

To check for updates and install them, run:

```console
$ fwupdmgr update
```

Further instructions and release notes can be found on the [Framework BIOS and Drivers knowledgebase](https://knowledgebase.frame.work/bios-and-drivers-downloads-rJ3PaCexh).

### AMD AI 300 Series

Use an installer with Linux kernel 6.12 or later (at least NixOS Release 25.05 / [NixOS Unstable](https://channels.nixos.org/?prefix=nixos-unstable/)).

- NixOS Hardware module for flakes: `nixos-hardware.nixosModules.framework-amd-ai-300-series`
- NixOS Hardware module for channels: `<nixos-hardware/framework/13-inch/amd-ai-300-series>`

### AMD 7040 Series

It is recommended to use [power-profiles-daemon](https://search.nixos.org/options?show=services.power-profiles-daemon.enable) over [`tlp`](../../Laptop.md#tlp) for the AMD framework. If standby power consumption is too high (multiple watts) ensure the BIOS version is at least [3.05](https://community.frame.work/t/framework-laptop-13-ryzen-7040-bios-3-05-release-and-driver-bundle/48276)[^2].

- NixOS Hardware module for flakes: `nixos-hardware.nixosModules.framework-13-7040-amd`
- NixOS Hardware module for channels: `<nixos-hardware/framework/13-inch/7040-amd>`

### Intel Core Ultra Series 1

Personal experience: On NixOS 24.11 the default kernel appears to be to old (no display brightness adjustment and increased power consumption). Using a newer kernel seems to run nicely:

```nix
boot.kernelPackages = pkgs.linuxPackages_6_14;
```

### Intel 13 Gen

- NixOS Hardware module for flakes: `nixos-hardware.nixosModules.framework-13th-gen-intel`
- NixOS Hardware module for channels: `<nixos-hardware/framework/13-inch/13th-gen-intel>`

Check the [nixos-hardware](https://github.com/NixOS/nixos-hardware/tree/master/framework/13-inch/13th-gen-intel#getting-the-fingerprint-sensor-to-work) Readme on how to get your fingerprint reader to work.

### Intel 12 Gen

- NixOS Hardware module for flakes: `nixos-hardware.nixosModules.framework-12th-gen-intel`
- NixOS Hardware module for channels: `<nixos-hardware/framework/13-inch/12th-gen-intel>`

### Intel 11 Gen

- NixOS Hardware module for flakes: `nixos-hardware.nixosModules.framework-11th-gen-intel`
- NixOS Hardware module for channels: `<nixos-hardware/framework/13-inch/11th-gen-intel>`

[^1]: [KDE Bug 528272: Brightness Keys Unrecognized on Framework Laptop 13](https://bugs.kde.org/show_bug.cgi?id=528272)
[^2]: <https://community.frame.work/t/framework-laptop-13-ryzen-7040-bios-3-05-release-and-driver-bundle/48276/239>

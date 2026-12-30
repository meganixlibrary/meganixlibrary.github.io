---
title: "Systemd/boot"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Systemd/boot"
license: "MIT"
updated: "2026-04-23"
revision: 31170
categories: ["Booting", "Systemd"]
---

# Systemd/boot

`systemd-boot` is a simple [UEFI](../UEFI.md) boot manager. It is the recommended [bootloader](../Bootloader.md) to use with NixOS.

## Usage

To install and enable systemd-boot, add this to your system configuration:

`/etc/nixos/configuration.nix`
```nix
  boot.loader.systemd-boot.enable = true;
  boot.loader.systemd-boot.editor = false;
```

For addition systemd-boot module configuration options, refer to [`boot.loader.systemd-boot`](https://search.nixos.org/options?show=boot.loader.systemd-boot).

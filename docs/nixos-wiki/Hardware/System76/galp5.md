---
title: "System76 Galago Pro"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Hardware/System76/galp5"
license: "MIT"
updated: "2025-10-07"
revision: 27124
categories: ["Incomplete"]
---

# System76 Galago Pro

| System76 Galago Pro | |
|---|---|
| **Manufacturer** | System76 |
| **Architecture** | x86_64-linux |
| **galp5** | |
| **Status** | supported |
| **Maintainer** | Ahoneybun |

The System76 Galago Pro is a Linux laptop running System76 Open Firmware (based on coreboot+EDK2) from System76

## Status

The device boots NixOS.

## Configuration

### BIOS

These are handled by the firmware-manager package which can be enabled in your configuration like this:

`configuration.nix`
```nix
{
  hardware.system76.enableAll = true;
};
```

### galp5

#### GTX 1650/1650 Ti

- NixOS Hardware module for flakes: `nixos-hardware.nixosModules.system76-galp5-1650`
- NixOS Hardware module for channels: `<nixos-hardware/system76/galp5-1650>`

### Tech Docs

This goes over replacing and upgrading components such as RAM and drives. <https://tech-docs.system76.com/models/galp5/README.html>

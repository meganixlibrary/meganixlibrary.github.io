---
title: "System76 Darter Pro"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Hardware/System76/darp6"
license: "MIT"
updated: "2025-05-17"
revision: 21494
categories: ["Hardware"]
---

# System76 Darter Pro

| System76 Darter Pro | |
|---|---|
| **System76 Darter Pro** | |
| **Manufacturer** | System76 |
| **Architecture** | x86_64-linux |
| **darp6** | |
| **Status** | supported |
| **Maintainer** | Ahoneybun |

The System76 Darter Pro is a Linux laptop running System76 Open Firmware (based on coreboot+EDK2) from System76

## Status

The device boots NixOS.

## Configuration

### BIOS

These are handled by the firmware-manager package which can be enabled in your configuration like this:

```
 {
   hardware.system76.enableAll = true;
 };
```

### darp6

#### Intel 10th Gen

- NixOS Hardware module for flakes: `nixos-hardware.nixosModules.system76-darp6`
- NixOS Hardware module for channels: `<nixos-hardware/system76/darp6>`

### Tech Docs

This goes over replacing and upgrading components such as RAM and drives.

<https://tech-docs.system76.com/models/darp6/README.html>

---
title: "Microchip Icicle-kit board support"
source: "nixos-hardware"
url: "https://github.com/NixOS/nixos-hardware/blob/d53962be76d4a0852b24401eb6c65904cfb3b7fb/microchip/README.md"
license: "CC0-1.0"
---

# Microchip Icicle-kit board support

## 1. Supported devices
 - [Microchip Icicle Kit](https://www.microchip.com/en-us/development-tool/MPFS-ICICLE-KIT-ES) (**mpfs-icicle-kit**) - device-specific U-boot and Linux kernel, nixos configuration example.

## 2. How to use?
Currently this overlay is used for generating bootable NixOS SD images.

Code snippet example that enables icicle-kit configuration:
```
{ nixos-hardware, }: {
  system = "riscv64-linux";
  modules = [
    nixos-hardware.nixosModules.icicle-kit
  ];
}
```

---
title: "Alienware m16 R1 AMD"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Alienware_m16_R1_AMD"
license: "GFDL-1.3-or-later"
categories: ["Alienware"]
revision: 845567
updated: "2025-08-29"
---

# Alienware m16 R1 AMD

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard | `0d62:c2b0` | Yes |
| GPU (Integrated) | `1002:164e` | Yes |
| GPU (Dedicated) | `1002:7480` | Yes |
| Webcam | `0c45:6739` | Yes |
| Ethernet | `10ec:8125` | Yes |
| Bluetooth | `0489:e0e3` | Yes |
| SD-card reader | `10ec:525a` | Yes |
| Audio | `1022:15e3` | Yes |
| Wi-Fi | `17cb:1103` | Yes |
| TPM | `1022:1649` | Untested |

## Installation

Turn off [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md).

## Graphics

There are occasional graphics crashes when you have both GPUs on. You can either:

- Live with it,
- Turn off the hybrid GPU and only activate one in the BIOS,
- Try the [kernel parameter](Kernel_parameters.md) `amdgpu.ppfeaturemask=0xfffd3fff`.

## USB

When plugging in a device, only power is available from the port and no kernel message that something got plugged in.

This can be fixed by disabling USB autosuspend with the `usbcore.autosuspend=-1` [kernel parameter](Kernel_parameters.md).

## See also

[Hardware probe](https://linux-hardware.org/?probe=98aaf575cc)

---
title: "Dell Latitude 7280"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_Latitude_7280"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 845577
updated: "2025-08-29"
---

# Dell Latitude 7280

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU | `8086:1916` | Yes |
| Webcam | `0bda:568c` | Yes |
| Ethernet | `8086:15d7` | Yes |
| Bluetooth | `8087:0a2b` | Yes |
| SD-card reader | `10ec:525a` | Yes |
| Audio | `8086:9dc8` | Yes |
| Wi-Fi | `8086:24fd` | Yes |
| Fingerprint reader |  | Untested |
| Smart Card reader | `0a5c:5834` | Untested |
| TPM |  | Untested |

## Installation

Before installing, disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) in the UEFI or configure it.

Pressing `F2` on startup enters straight into UEFI/firmware setup.

## Accessibility

The UEFI uses Dell's classic/legacy style, which is mostly dark text on bright background. Should be readable by OCR.

Can be fully navigated with keyboard (arrow keys + `Tab` to navigate, `Space` to expand left hand sections and change options on the right), or with mouse/touchpad if preferred.

The Latitude 7280 has a 12.5" screen, which might discourage use for those who need large screen elements and fonts.

Hardware errors are indicated with diagnostic light patterns on the power button LED, these are documented in [the owner's manual](Dell_Latitude_7280.md#see-also).

> **Note:** The owner's manual makes no reference to any beep codes.

## GPU

### Screen flickering

As of writing this, there seems to be some issues with Intel GPUs relating to how kernels >= 5.10 handle C-states. Wayland doesn't seem to be affected by this but if you care about TTY mode working properly and if you experience flickering, add this [kernel parameter](Kernel_parameters.md):

```
intel_idle.max_cstate=4
```

> **Note:** Limiting C-states will likely affect your battery life and possibly thermals. If you don't care about the flickering in TTY mode you should probably ignore it and not add the above kernel parameter.

See discussion [on the forums](https://bbs.archlinux.org/viewtopic.php?id=263720).

## Firmware

[fwupd](Fwupd.md) currently has updates for the Thunderbolt NVM but [not for UEFI system firmware](https://fwupd.org/lvfs/search?value=latitude+7280).

## See also

- Model overview page: <https://www.dell.com/support/home/en-us/product-support/product/latitude-12-7280-laptop/overview>
- Owner's manual: <https://www.dell.com/support/manuals/en-us/latitude-12-7280-laptop/latitude_7280_ownersmanual/>
- System-diagnostic lights: <https://dl.dell.com/topicspdf/latitude-12-7280-laptop_owners-manual_en-us.pdf#_OPENTOPIC_TOC_PROCESSING_d112e17861>

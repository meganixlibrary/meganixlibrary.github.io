---
title: "TUXEDO InfinityBook 14 v6"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/TUXEDO_InfinityBook_14_v6"
license: "GFDL-1.3-or-later"
categories: ["TUXEDO"]
revision: 845626
updated: "2025-08-29"
---

# TUXEDO InfinityBook 14 v6

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `8086:9a49` | Yes |
| Wi-Fi | `8086:a0f0` | Yes |
| Bluetooth | `8087:0026` | Yes |
| Audio | `8086:a0c8` | Yes |
| Touchpad | `093a:0255` | Yes |
| Card Reader | `0bda:0316` | Yes |
| Webcam | `04f2:b71a` | Yes |
| IR Camera | `04f2:b71a` | Yes |

## GPU

Add `i915.enable_psr=0` to the [kernel command line](Kernel_parameters.md) to the kernel command line if you are experiencing [flickering, artifacts or low GPU performance](Intel_graphics.md#screen-flickering).

## Function keys

The most `Fn` function keys work out of the box. For the `Fn` function keys `F10`, `F11` and `F12` the following must be set as [kernel parameter](Kernel_parameters.md) (unless [tuxedo-drivers-dkms](https://aur.archlinux.org/packages/tuxedo-drivers-dkms/) (AUR) is installed):

```
acpi_os_name=Linux acpi_osi=
```

## TUXEDO Control Center

See [TUXEDO InfinityBook Pro 15v4#TUXEDO Control Center](TUXEDO_InfinityBook_Pro_15v4.md#tuxedo-control-center).

## Power Management

### Suspend

See [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method).

Read more at the help page from TUXEDO [\[1\]](https://www.tuxedocomputers.com/en/Infos/Help-Support/Instructions/Fine-tuning-of-power-management-with-suspend-standby.tuxedo).

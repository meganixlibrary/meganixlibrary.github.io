---
title: "ASUS ROG Zephyrus G14 (2022) GA402"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_ROG_Zephyrus_G14_(2022)_GA402"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 846750
updated: "2025-09-12"
---

# ASUS ROG Zephyrus G14 (2022) GA402

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `1002:1681` | Yes |
| Wi-Fi | `14c3:7922` | Yes |
| Bluetooth | `13d3:3568` | Yes |
| Audio | `1022:15e3` | Yes |
| Touchpad | `04F3:319B` | Yes |
| Keyboard | `0b05:19b6` | Yes |
| Webcam | `13d3:56eb` | Yes |

This page is applicable to the [Asus ROG Zephyrus G14 GA402](https://rog.asus.com/laptops/rog-zephyrus/rog-zephyrus-g14-2022-series/).

## VFIO

The GPUs being muxed makes this laptop great for PCI Passthrough.

[Kernel parameters](Kernel_parameters.md) can be set to bind vfio-pci to the discrete GPU.

```
rd.driver.pre=vfio-pci nogpumanager vfio-pci.ids=1002:73ef,1002:ab28
```

The GPU can then later be unbound from vfio-pci and rebound to AMDGPU later without disturbing the X11 session.

```
# echo 0000:03:00.0 > /sys/bus/pci/devices/0000:03:00.0/driver/unbind  
# echo 0000:03:00.1 > /sys/bus/pci/devices/0000:03:00.1/driver/unbind
# modprobe amdgpu
# echo 0000:03:00.0 > /sys/module/amdgpu/drivers/pci:amdgpu/bind 
# echo 1 > /sys/bus/pci/rescan
```

## Power Management

See [Power management](Power_management.md), [Laptop#Power management](Laptop.md#power-management), [AMDGPU#Power profiles](AMDGPU.md#power-profiles)

## Suspend

See [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method).

## Wireless

### Wi-Fi

The MediaTek MT7922 works with the MT7921e driver, but has oddly high ping times (~20ms for a single hop) with high variability (>2ms jitter). So it is functional, but has problems.

Some have recommended switching it out for the more popular and widely supported Intel Wi-Fi cards.

## ASUS Linux

The [ASUS Linux](ASUS_Linux.md) stack provides users of this laptop with a great many ASUS specific functions, to name a few:

- Battery Charge Limit,
- Multiplexer (GPU) Controls,
- Panel Overdrive,
- Much more.

It is highly recommended to install these tools for the optimal experience on these laptops.

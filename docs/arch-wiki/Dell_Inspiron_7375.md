---
title: "Dell Inspiron 7375"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_Inspiron_7375"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 857805
updated: "2025-12-20"
---

# Dell Inspiron 7375

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Bluetooth | `0cf3:e009` |  |
| Webcam | `0bda:58f3` |  |
| Touchscreen | `04f3:2494` |  |
| SD card reader | `0bda:0129` |  |
| Sensor hub | `0483:91d1` |  |

This is an install and configuration guide for the Dell Inspiron 13 7000 Series (Model 7375) laptop, Ryzen 7 2700U with Vega Mobile graphics.

See the [Laptop/Dell](Laptop/Dell.md) chart for information on other Dell laptops.

## Installation

### Kernel parameters

> **The factual accuracy of this article or section is disputed.** **Reason:** No reference or explanation why these specific parameters were chosen. "System will be unstable" could mean anything (Discuss in [Talk:Dell Inspiron 7375](https://wiki.archlinux.org/title/Talk:Dell_Inspiron_7375))

System will be unstable without [kernel parameters](Kernel_parameters.md). For [linux](https://archlinux.org/packages/?name=linux) 5.4 and newer, use:

```
acpi_osi=Linux idle=nomwait
```

## Power management

### On battery

To improve battery time, use the `powersave` governor:

```
# cpupower frequency-set -g powersave
# echo low > /sys/class/drm/card0/device/power_dpm_force_performance_level
```

For further improvements, see [Power saving](Power_management.md) or [TLP](TLP.md).

### Fan Control

[Install](Help/Reading.md#installation-of-packages) the [nbfc](https://aur.archlinux.org/packages/nbfc/) (AUR) package.

### Disable IPMI

There is no support for IPMI in this laptop. [Blacklist](Kernel_module.md#blacklisting) `sp5100_tco` to prevent some warnings while booting.

### Disable Time Throttling STAPM

Is you only want CPU/GPU temperature-based throttling, [install](Help/Reading.md#installation-of-packages) [ryzenadj-git](https://aur.archlinux.org/packages/ryzenadj-git/) (AUR) and run:

```
# ryzenadj --slow-time=0xffffffff --stapm-time=0xffffffff
```

Run this command before running high demand tasks. The setting will be disabled after suspension.

## Wireless

See [Broadcom](Broadcom_wireless.md).

## Function keys

> **This article or section needs expansion.** **Reason:** Certain columns in the table still need to be populated. It may also be useful to consult [Dell Latitude 3500#Function keys](Dell_Latitude_3500.md#function-keys). See also [Help:Laptop page guidelines#"Function keys" section](https://wiki.archlinux.org/title/Help:Laptop_page_guidelines#%22Function_keys%22_section), in particular, using [xev(1)](https://man.archlinux.org/man/xev.1) to capture keys and populate the "Visible?" and "Effect" columns. (Discuss in [Talk:Dell Inspiron 7375](https://wiki.archlinux.org/title/Talk:Dell_Inspiron_7375))

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+F1` |  | Yes | Toggles Mute |
| `Fn+F2` |  | Yes | Volume Down |
| `Fn+F3` |  | Yes | Volume Up |
| `Fn+F4` |  | Yes |  |
| `Fn+F5` |  | Yes |  |
| `Fn+F6` |  | Yes |  |
| `Fn+F8` |  | Yes |  |
| `Fn+F9` |  | Yes |  |
| `Fn+F10` |  | Yes | Toggles keyboard backlight |
| `Fn+F11` |  | Yes |  |
| `Fn+F12` |  | Yes |  |
| `Fn+PrintScreen` |  | Yes |  |
| `Fn+b` |  | No |  |
| `Fn+Ins` |  | No |  |
| `Fn+s` |  | No |  |
| `Fn+h` |  | No |  |
| `Fn+r` |  | No |  |
| `Fn+Ctrl` |  | Yes |  |
| `Fn+Esc` |  | Yes | Toggles Fn lock |
| `Fn+Right` |  | Yes |  |
| `Fn+Left` |  | Yes |  |
| `Fn+Down` |  | Yes |  |
| `Fn+Up` |  | Yes |  |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function.

## See also

- [Service manual](https://dl.dell.com/topicspdf/inspiron-13-7375-2-in-1-laptop_service-manual_en-us.pdf)
- [Setup and specifications](https://dl.dell.com/topicspdf/inspiron-13-7375-2-in-1-laptop_setup-guide_en-us.pdf)
- [Hardware modifications](https://www.dell.com/community/Inspiron/Dell-7375-temperature/td-p/7256906) **(voids warranty)**

---
title: "Lenovo V15 G2-ALC"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_V15_G2-ALC"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 854917
updated: "2025-12-01"
---

# Lenovo V15 G2-ALC

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `04f3:31be` | Yes |
| Keyboard |  | Yes |
| GPU (amdgpu) | `1002:164c` | Yes |
| Webcam | `5986:2137` | Yes |
| Ethernet | `10ec:8168` | Yes |
| Bluetooth | `0cf3:e300` | Yes |
| Audio | `1022:15e3` | Yes |
| Wi-Fi | `168c:003e` | Yes |
| Microphone |  | Yes |
| TPM |  | Untested |

## Installation

Wi-Fi and possibly Bluetooth are blocked by [rfkill(8)](https://man.archlinux.org/man/rfkill.8), you can enable them by running `rfkill unblock all`.

As mentioned in the [Installation guide](https://wiki.archlinux.org/title/Installation_guide) too, [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) should be disabled from BIOS while installing Arch Linux.

## Firmware

> **This article or section needs expansion.** **Reason:** This section should contain instructions about Secure Boot (Discuss in [Talk:Lenovo V15 G2-ALC](https://wiki.archlinux.org/title/Talk:Lenovo_V15_G2-ALC))

### fwupd

[fwupd](Fwupd.md) is supported on this device.

### Journalctl warnings

#### PS/2 appears to have AUX port disabled

Following warning message gets logged to [journalctl(1)](https://man.archlinux.org/man/journalctl.1) despite all the ports are working:

```
PS/2 appears to have AUX port disabled, if this is incorrect please boot with i8042.nopnp
```

If you do not want to see this message, add `i8042.nopnp` to your [kernel parameters](Kernel_parameters.md).

#### Failed to load regulatory.db

[Regulatory domain](Network_configuration/Wireless/tips-and-tricks.md#respecting-the-regulatory-domain) related warning message can be fixed by installing [wireless-regdb](https://archlinux.org/packages/?name=wireless-regdb) from official repositories:

```
kernel: platform regulatory.0: Direct firmware load for regulatory.db failed with error -2
kernel: cfg80211: failed to load regulatory.db
```

## Function Keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+Esc` | Yes | Yes | Toggles Fn lock |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F7` | Yes | Yes | Inputs `Super+p`³ |
| `Fn+F8` | Yes | Yes | `XF86RFKill` |
| `Fn+F9` | No | Yes | Unknown |
| `Fn+F10` | No | Yes | Unknown |
| `Fn+F11` | No | Yes | Unknown |
| `Fn+F12` | Yes | Yes | `XF86Calculator` |
| `Fn+Insert` | No | Yes | Unknown |
| `Fn+Print` | Yes | Yes | Inputs `Super+Shift+s`⁴ |
| `Fn+Left` | Yes | Yes | `Home` |
| `Fn+Right` | Yes | Yes | `End` |
| `Fn+Up` | Yes | Yes | `Prior` |
| `Fn+Down` | Yes | Yes | `Next` |
| `Fn+Q` | Yes | No | `XF86Launch4`⁵ |
| `Fn+I` | Yes | No | `Insert` |
| `Fn+P` | Yes | No | `Pause` |
| `Fn+S` | Yes | No | `Print` |
| `Fn+K` | Yes | No | `Scroll_Lock` |
| `Fn+B` | Yes | No | Inputs `Ctrl+Break` |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function
3. Default shortcut for opening "project" (as in projector) menu on Windows
4. Default shortcut for capturing screenshots on Windows
5. Default shortcut for changing power mode on Windows

## Known Issues

### Touchpad acceleration speed drops randomly

This issue happens while charging the machine. It is currently unsolved but you can try to;

1. Not use your device on charging,
2. Use an external mouse,

until a proper solution is found. Follow [this forum thread](https://bbs.archlinux.org/viewtopic.php?id=272654) and [this GitLab issue](https://gitlab.freedesktop.org/libinput/libinput/-/issues/723) for updates.

## See also

- Official manuals: <https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/lenovo-v-series-laptops/v15-g2-alc/documentation/doc_userguide>
- Linux Hardware: <https://linux-hardware.org/?probe=ff8e890649>

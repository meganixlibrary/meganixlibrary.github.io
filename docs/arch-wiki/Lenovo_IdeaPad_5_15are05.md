---
title: "Lenovo IdeaPad 5 15are05"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_IdeaPad_5_15are05"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831046
updated: "2025-04-05"
---

# Lenovo IdeaPad 5 15are05

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| Video | `1002:1636` | Yes |
| Webcam (Acer) | `5986:212b` | Yes |
| Webcam (Chicony) | `04f2:b6c2` | Yes |
| Bluetooth (Intel) | `8087:0029` | Yes |
| Bluetooth (Realtek) | `0bda:c123` | Yes |
| SD card reader | `0bda:0177` | Yes |
| Audio | `1022:15e3` | Yes |
| Wireless (Intel) | `8086:2723` | Yes |
| Wireless (Realtek) | `10ec:c822` | Yes |
| Fingerprint reader | `27c6:55a2` | No |

## Installation

Before installing, disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) in the BIOS. You can access the BIOS by pressing `F2` at the Splash screen. The boot menu can also be accessed by pressing `F12`.

## Wireless

This laptop is available with either Intel AX200 or Realtek RTL8822CE, both work well on modern kernel. Realtek has pretty bad performance when using Bluetooth A2DP together with 2.4 GHz Wi-Fi network. Use either 5 GHz wireless network or external Bluetooth adapter for better speed when using Bluetooth audio devices.

## Microphone

See [Laptop/Lenovo#IdeaPad "Pink Sardine" internal microphone not working](Laptop/Lenovo/troubleshooting.md#ideapad-pink-sardine-internal-microphone-not-working).

## Power management

Battery Conservation Mode is a feature that limits battery charging to 55-60% of its capacity to improve battery life, being most useful when the laptop tends to run on external power much of the time. It can be controlled with [ideapad-cm](https://aur.archlinux.org/packages/ideapad-cm/) (AUR). With [ideapad2024-power-management](https://aur.archlinux.org/packages/ideapad2024-power-management/) (AUR) [battmngr](https://aur.archlinux.org/packages/battmngr/) (AUR) it is possible to control both Battery Conservation and System performance modes.

### Kernel method

Set the `ideapad_laptop.allow_v4_dytc=1` [kernel parameter](Kernel_parameters.md).

To use without reboot:

```
# rmmod ideapad_laptop
# modprobe ideapad_laptop allow_v4_dytc=1
```

[Restart](Help/Reading.md#control-of-systemd-units) `power-profiles-daemon.service`. Now [power-profiles-daemon](CPU_frequency_scaling.md#power-profiles-daemon) can do everything below.

Apply this across reboots by setting it [permanently](Kernel_module.md#using-modprobed).

### System Performance Mode

> **This article or section is a candidate for merging with [Laptop/Lenovo#Lenovo](Laptop/Lenovo/lenovo.md).** **Notes:** This is shared across multiple models and should be put on the generic page instead of duplicated for every model. (Discuss in [Talk:Lenovo IdeaPad 5 15are05](https://wiki.archlinux.org/title/Talk:Lenovo_IdeaPad_5_15are05))

There are 3 modes available: *Intelligent Cooling*, *Extreme Performance* and *Battery Saving*. To toggle it, you need to call some ACPI methods.

First install [acpi_call](https://archlinux.org/packages/?name=acpi_call) (or [acpi_call-lts](https://archlinux.org/packages/?name=acpi_call-lts) for LTS kernel, [acpi_call-dkms](https://archlinux.org/packages/?name=acpi_call-dkms) for other [kernels](Kernel.md)) and load the [kernel module](Kernel_module.md):

```
# modprobe acpi_call
```

Set it to *Intelligent Cooling* mode:

```
# echo '\_SB.PCI0.LPC0.EC0.VPC0.DYTC 0x000FB001' > /proc/acpi/call
```

Set it to *Extreme Performance* mode:

```
# echo '\_SB.PCI0.LPC0.EC0.VPC0.DYTC 0x0012B001' > /proc/acpi/call
```

Set it to *Battery Saving* mode:

```
# echo '\_SB.PCI0.LPC0.EC0.VPC0.DYTC 0x0013B001' > /proc/acpi/call
```

To verify your setting:

```
# echo '\_SB.PCI0.LPC0.EC0.SPMO' > /proc/acpi/call
# cat /proc/acpi/call; printf '\n'
```

As a result you get the value for the bit SPMO (either `0x0`, `0x1` or `0x2`).

```
# echo '\_SB.PCI0.LPC0.EC0.FCMO' > /proc/acpi/call
# cat /proc/acpi/call; printf '\n'
```

As a result you get the value for the bit FCMO (either `0x0`, `0x1` or `0x2`). To interpret the results the following table can be used:

| SPMO | FCMO | Mode |
|---|---|---|
| 0x0 | 0x0 | Intelligent Cooling |
| 0x1 | 0x1 | Extreme Performance |
| 0x2 | 0x2 | Battery Saving |

### Rapid Charge

Make sure you have set up [acpi_call](https://archlinux.org/packages/?name=acpi_call).

Turn on:

```
# echo '\_SB.PCI0.LPC0.EC0.VPC0.SBMC 0x07' > /proc/acpi/call
```

Turn off:

```
# echo '\_SB.PCI0.LPC0.EC0.VPC0.SBMC 0x08' > /proc/acpi/call
```

To verify your setting:

```
# echo '\_SB.PCI0.LPC0.EC0.QCHO' > /proc/acpi/call
# cat /proc/acpi/call; printf '\n'
```

where `0x0` stands for *off* and `0x1` stands for *on*.

Also see the [note](Lenovo_IdeaPad_5_15are05.md#note)

### Battery Conservation

Similarly to the [#Rapid Charge](Lenovo_IdeaPad_5_15are05.md#rapid-charge), make sure you have set up [acpi_call](https://archlinux.org/packages/?name=acpi_call).

Turn on:

```
# echo '\_SB.PCI0.LPC0.EC0.VPC0.SBMC 0x03' > /proc/acpi/call
```

Turn off:

```
# echo '\_SB.PCI0.LPC0.EC0.VPC0.SBMC 0x05' > /proc/acpi/call
```

To verify your setting:

```
# echo '\_SB.PCI0.LPC0.EC0.BTSM' > /proc/acpi/call
# cat /proc/acpi/call; printf '\n'
```

where `0x0` stands for *off* and `0x1` stands for *on*.

There is also an [alternative](Laptop/Lenovo/lenovo.md#battery-conservation-mode) way to control the conservation mode of the battery.

#### Note

It is worth noting that the Lenovo Vantage software for Windows when turning on Battery Conservation mode also turns off [#Rapid Charge](Lenovo_IdeaPad_5_15are05.md#rapid-charge) (if it was on). The same is also valid for the [#Rapid Charge](Lenovo_IdeaPad_5_15are05.md#rapid-charge): turning it on will bring the battery conservation mode down. The aforementioned acpi call [#Battery Conservation](Lenovo_IdeaPad_5_15are05.md#battery-conservation) will not do this for you, but [#Rapid Charge](Lenovo_IdeaPad_5_15are05.md#rapid-charge) will. So it is possible to get the state where both battery conservation and rapid charge modes are active if you activate [#Battery Conservation](Lenovo_IdeaPad_5_15are05.md#battery-conservation) after [#Rapid Charge](Lenovo_IdeaPad_5_15are05.md#rapid-charge). You generally do not want this, as Rapid Charging puts more strain on the battery than regular charging, defeating the purpose of Battery Conservation Mode.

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
| `Fn+F9` | No | Yes | Inputs `Super+i`⁴ |
| `Fn+F10` | No | Yes | Inputs `Super+l`⁵ |
| `Fn+F11` | No | Yes | Inputs `ctrl+alt+Tab`⁶ |
| `Fn+F12` | Yes | Yes | `XF86Calculator` |
| `Fn+Insert` | Yes | Yes | `Insert` |
| `Fn+Print` | Yes | Yes | `Print` |
| `Fn+Left` | Yes | Yes | `Home` |
| `Fn+Right` | Yes | Yes | `End` |
| `Fn+Up` | Yes | Yes | `Prior` |
| `Fn+Down` | Yes | Yes | `Next` |
| `Fn+Q` | Yes | No | `XF86Launch4` |
| `Fn+I` | Yes | No | `Insert` |
| `Fn+P` | Yes | No | `Pause` |
| `Fn+S` | Yes | No | `Print` |
| `Fn+K` | Yes | No | `Scroll_Lock` |
| `Fn+B` | Yes | No | Inputs `Ctrl+Break` |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function
3. Default shortcut for opening "project" (as in projector) menu on Windows
4. Default shortcut for opening "Windows Settings" on Windows
5. Default shortcut for "Lock Screen" on Windows
6. Default shortcut for "Task View" on Windows
7. Default shortcut for capturing screenshots on Windows

## See also

- [Product Specifications Reference (PSREF)](https://psref.lenovo.com/syspool/Sys/PDF/IdeaPad/IdeaPad_5_15ARE05/IdeaPad_5_15ARE05_Spec.pdf)
- [Hardware maintenance manual](https://download.lenovo.com/consumer/mobiles_pub/ideapad5_hmm_202002.pdf)
- [User guide](https://download.lenovo.com/consumer/mobiles_pub/ideapad5_ug_en_202001.pdf)

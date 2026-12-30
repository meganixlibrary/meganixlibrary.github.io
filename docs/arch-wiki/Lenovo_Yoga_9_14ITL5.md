---
title: "Lenovo Yoga 9 14ITL5"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_Yoga_9_14ITL5"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 845946
updated: "2025-09-01"
---

# Lenovo Yoga 9 14ITL5

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| Touchscreen |  | Yes |
| Stylus |  | Yes |
| Video | `8086:9a49` | Yes |
| Webcam (Chicony) | `04f2:b61e` | Yes |
| Bluetooth | `8087:0026` | Yes |
| Audio | `8086:a0c8` | Yes |
| Wi-Fi | `8086:a0f0` | Yes |
| Accelerometer | `8086:a0fc` | Yes |
| Tablet mode trigger |  | Yes |
| Fingerprint reader | `0bda:5812` | No |

## Installation

Use `F2` to enter BIOS. You must disable Secure Boot to be able to boot from the installation media. UEFI boot mode (OS Optimized Defaults) is working fine and can be used.

## Firmware

Support for firmware updates through [fwupd](Fwupd.md) is supported. But Lenovo so far only provides firmware updates for devices where Linux is officially supported (Thinkpad/ThinkCentre series). As this is not a device of these series, do not expect firmware updates through *fwupd*.

Firmware updates through *fwupd* are supported (but unavailable) for the following components:

- System firmware (Lenovo)
- UEFI (Lenovo)
- NVM Express Solid State Drive (Sandisk)

## Suspend

Suspending to system sleep state S3 is not available on the Intel 11th gen mobile CPUs found in this laptop [\[1\]](https://news.ycombinator.com/item?id=31435132). Forcibly suspending the device to S3 leads to it locking up. If this happens, you can restore your device to working order via a hard reset. To hard reset the Yoga 9, press the power button for at least 15 seconds.

More recent Linux kernels will instead detect and use system sleep state S0ix automatically. Depending on your specific hardware configuration you may experience fast battery drain when using S0ix. The likely cause is a bug in the firmware of the SSD (WDC PC SN730 SDBPNTY-1T00-1101, Firmware ([fwupd](Fwupd.md)): 11170001) that keeps it in the D0 state (fully on state). This keeps part of the platform in an inefficient S0ix state with some PCIe busses running on full power. To verify whether this bug impacts your specific setup, use the [S0ixSelftestTool](https://github.com/intel/S0ixSelftestTool). Discussion around this bug and potential solutions can be found in [Talk:Lenovo Yoga 9 14ITL5](https://wiki.archlinux.org/title/Talk:Lenovo_Yoga_9_14ITL5).

If you wish to eliminate battery drain, but still want to benefit from the fast wakeup times of S0ix, consider using **Suspend then Hibernate** ([Power management/Suspend and hibernate#Hibernation](Power_management/Suspend_and_hibernate.md#hibernation)). You can configure your machine to hibernate after sleeping in S0ix for a specific duration of time by [configuring the lid close action](https://askubuntu.com/questions/1072504/lid-closed-suspend-then-hibernate) to `suspend-then-hibernate` and tuning `HibernateDelaySec`.

## Accelerometer

You must use [iio-sensor-proxy-git](https://aur.archlinux.org/packages/iio-sensor-proxy-git/) (AUR) instead of [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) for the accelerometer to work. It is important to note, that the trigger for tablet mode does currently not work. At least within KDE you can enable automatic screen rotation only globally.

## Audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) in order for the soundcard to work.

## Thermals

It is recommended to enable `OS Optimized Defaults` in the BIOS settings. Enabling this option improves the thermal properties of the system tremendously. Without it, [thermald](CPU_frequency_scaling.md#thermald) will not throttle the system before it is near its critical temperature. You may want to select the appropriate cooling strategy in the BIOS (intelligent/performance/power saving).

## Power management

Tools like [tp_smapi](Tp_smapi.md) or [tpacpi-bat](Tp_smapi.md#2nd-option-tpacpi-bat) do not work with this device.

To set the Battery Conservation Mode see [Laptop/Lenovo#Battery conservation mode](Laptop/Lenovo/lenovo.md#battery-conservation-mode).

## Wireless devices

[Rfkill](Network_configuration/Wireless/tips-and-tricks.md#rfkill-caveat) reports two additional devices (`ideapad_wlan`, `ideapad_bluetooth`). Blocking or unblocking these devices has no effect. Instead use the devices:

- `phy0` for Wireless LAN
- `hci0` for Bluetooth

## Function keys

Fn lock only locks for `F1` to `F12`. The `Ins` and the `PrintScreen` buttons still require the use of `Fn` even with Fn lock enabled.

The keys `Fn+Ins` and `Fn+PrintScreen` only function with [ideapad-wmi-fn-keys-dkms-git](https://aur.archlinux.org/packages/ideapad-wmi-fn-keys-dkms-git/) (AUR).

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+Esc` | No | Yes | Toggles Fn lock |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F7` | Yes | Yes | `Super+p` |
| `Fn+F8` | Yes | Yes | `XF86RFKill` |
| `Fn+F9` | Yes | Yes | `Super+i` |
| `Fn+F10` | Yes | Yes | `Super+l` |
| `Fn+F11` | Yes | Yes | `Ctrl+Alt+Tab` |
| `Fn+F12` | Yes | Yes | `XF86Calculator` |
| "Star" with 'S' | Yes⁴ | Yes | `XF86Launch1` |
| "Star" with 'S' (long pressed) | Yes⁴ | Yes | `XF86XK_Favorites` |
| "Dashed circle" with "scissor" | Yes⁴ | Yes | `F14` |
| `Fn+Space` | No | Yes | Cycles states of keyboard backlight |
| `Fn+Up` | Yes | Yes | `PageUp` (in xev `Prior`) |
| `Fn+Down` | Yes | Yes | `PageDown` (in xev `Next`) |
| `Fn+Left` | Yes | Yes | `Home` |
| `Fn+Right` | Yes | Yes | `End` |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function.
3. systemd-logind handles this by default.
4. Only with [ideapad-wmi-fn-keys-dkms-git](https://aur.archlinux.org/packages/ideapad-wmi-fn-keys-dkms-git/) (AUR)

## Tablet Mode

Installing [yoga-usage-mode-dkms-git](https://aur.archlinux.org/packages/yoga-usage-mode-dkms-git/) (AUR) will generate the necessary events to trigger tablet mode.

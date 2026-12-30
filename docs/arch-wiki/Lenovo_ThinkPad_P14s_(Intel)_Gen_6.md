---
title: "Lenovo ThinkPad P14s (Intel) Gen 6"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_P14s_(Intel)_Gen_6"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 862662
updated: "2026-01-24"
---

# Lenovo ThinkPad P14s (Intel) Gen 6

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (Intel) | `8086:7d51` | Yes |
| GPU (NVIDIA) | `10de:2db8` | Yes |
| Wi-Fi | `8086:7740` | Yes |
| Bluetooth | `8087:0037` | Yes |
| Ethernet | `8086:57a0` | Yes |
| Audio | `8086:7728` | Yes |
| [TrackPoint](TrackPoint.md) |  | Yes |
| Touchpad |  | Yes |
| [Touchscreen](Touchscreen.md) |  | Untested |
| Webcam | `30c9:00f4` | Yes |
| [TPM](Trusted_Platform_Module.md) |  | Yes |
| Fingerprint reader | `27c6:6594` | Yes |
| [Smartcard reader](Smartcards.md) | `2ce3:9563` | Yes |
| [NFC](NFC.md) |  | Untested |

**Model Number:** `21QT000WPB`

This article covers the installation and configuration of [Arch Linux](https://wiki.archlinux.org/title/Arch_Linux) on the [Lenovo](Laptop/Lenovo.md) [ThinkPad](Laptop/Lenovo.md) P14s (Intel) Gen 6 laptop.

For a general overview of ThinkPad-related articles and recommendations, see [Laptop/Lenovo](Laptop/Lenovo.md).

## Firmware

This model is fully compatible with [fwupd](Fwupd.md).

Run the following command to detect system components: `fwupdmgr get-devices`

This will detect:

- System Firmware
- UEFI BIOS
- Webcam
- Fingerprint sensor
- CPU/GPU
- TPM
- NVMe controller

## CPU

The laptop features an Intel Arrow Lake-H processor with a hybrid architecture (Performance-cores and Efficient-cores).

The [intel-ucode](https://archlinux.org/packages/?name=intel-ucode) package should be installed for microcode updates.

Frequency scaling is handled by the `intel_pstate` driver in active mode by default.

> **Tip:** Verify your CPU frequency scaling driver with [cpupower](https://archlinux.org/packages/?name=cpupower) or:
>
> `$ cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_driver`
> ```
> intel_pstate
> ```

## GPU

This laptop uses a hybrid graphics solution: see [NVIDIA Optimus](NVIDIA_Optimus.md) for configuration options (e.g., [PRIME](PRIME.md)).

## Touchpad

To disable sleep wake-up from touchpad, see [Lenovo ThinkPad T14s (AMD) Gen 3#Disable wakeup from sleep on touchpad activity](Lenovo_ThinkPad_T14s_(AMD)_Gen_3.md#disable-wakeup-from-sleep-on-touchpad-activity) (applicable to most ThinkPads).

## Audio

It requires [sof-firmware](https://archlinux.org/packages/?name=sof-firmware) and [alsa-ucm-conf](https://archlinux.org/packages/?name=alsa-ucm-conf) for proper functionality. The microphone and speakers should work out of the box with PipeWire or PulseAudio.

## Smartcard reader

See [Smartcards](Smartcards.md) for configuration.

## Fingerprint reader

The Goodix reader is supported by [fprintd](Fprint.md).

## Power management

### Sleep modes

S3 (`deep`) sleep is typically not supported on Intel Arrow Lake mobile CPUs.

`s2idle` (S0ix) is the default and works out of the box.

### Charge thresholds

Battery charge thresholds (also called [Battery conservation mode](Laptop/Lenovo/lenovo.md#battery-conservation-mode)) can be set using: [TLP](TLP.md), [KDE](KDE.md) and [GNOME](GNOME.md) power management.

> **Note:** TLP and [power-profiles-daemon](CPU_frequency_scaling.md#power-profiles-daemon) are conflicting. Choose one method.

## Function keys

| Key | Visible?¹ | Marked?² | Effect | Note |
|---|---|---|---|---|
| `Fn` | Yes | Yes | `XF86WakeUp` | Can be swapped with left Ctrl in BIOS |
| `Fn+4` | Yes | No | `XF86Sleep` |  |
| `Fn+Esc` | Yes | Yes | Toggles Fn lock | Has status led |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` | Has status led |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |  |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |  |
| `Fn+F4` | Yes | Yes | `XF86AudioMicMute` | Has status led |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |  |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |  |
| `Fn+F7` | Yes | Yes | `XF86Display` |  |
| `Fn+F8` | Yes | Yes | `XF86WLAN` | Marked with airplane mode |
| `Fn+F9` | Yes | Yes | `XF86Messenger` | Marked with message box |
| `Fn+F10` | Yes | Yes | `XF86Go` | Marked with phone answer call |
| `Fn+F11` | Yes | Yes | `Cancel` | Marked with phone end call |
| `Fn+F12` | Yes | Yes | `XF86Favorites` |  |
| `Fn+PrtSc` | Yes | Yes | `XF86Launch2` |  |
| `Fn+Space` | Yes | Yes | Change keyboard backlight level |  |

1. The key is visible to [xev](Keyboard_input.md#identifying-keycodes-in-xorg) or [wev](https://archlinux.org/packages/?name=wev) and similar tools.
2. The physical key has a symbol on it, which describes its function.

## See also

- [Lenovo ThinkPad P14s (AMD) Gen 6](Lenovo_ThinkPad_P14s_(AMD)_Gen_6.md)
- [Lenovo ThinkPad P14s (AMD) Gen 5](Lenovo_ThinkPad_P14s_(AMD)_Gen_5.md)
- [Lenovo ThinkPad P14s (AMD) Gen 4](Lenovo_ThinkPad_P14s_(AMD)_Gen_4.md)

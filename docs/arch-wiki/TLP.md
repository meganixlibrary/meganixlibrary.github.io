---
title: "TLP"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/TLP"
license: "GFDL-1.3-or-later"
aliases: ["Tlp"]
categories: ["Power management"]
revision: 871782
updated: "2026-04-21"
---

# TLP

**Related articles**

- [Laptop](Laptop.md)
- [Laptop Mode Tools](Laptop_Mode_Tools.md)
- [Powertop](Powertop.md)

[TLP](https://linrunner.de/tlp/) is a feature-rich command line utility for Linux, saving laptop battery power without the need to delve deeper into technical details.

TLP's default settings are already optimized for battery life and implement [Powertop](Powertop.md)'s recommendations out of the box, so additional configuration is not needed. Also, TLP is completely customizable, which means you can get even more power savings or meet your exact requirements.

TLP [intentionally excludes](https://linrunner.de/tlp/faq/misc.html) some settings from the project, notably [Fan speed control](Fan_speed_control.md) and [Backlight](Backlight.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [tlp](https://archlinux.org/packages/?name=tlp) package. Installing the optional dependencies may help provide additional power saving.

[Enable/start](Help/Reading.md#control-of-systemd-units) `tlp.service`.

One should also [mask](Help/Reading.md#control-of-systemd-units) the service `systemd-rfkill.service` and socket `systemd-rfkill.socket` to avoid conflicts and ensure proper operation of TLP's radio device switching options.

### Replace power-profiles-daemon support in Desktop Environments

To be able to use the *power profiles* interface in [power-profiles-daemon](CPU_frequency_scaling.md#power-profiles-daemon) used by [GNOME](GNOME.md#power-modes) and [KDE](KDE/configuration.md#power-management), install [tlp-pd](https://archlinux.org/packages/?name=tlp-pd).

See [TLP FAQ](https://linrunner.de/tlp/faq/ppd.html) for details.

### Radio Device Wizard (tlp-rdw)

When using the Radio Device Wizard ([tlp-rdw](https://archlinux.org/packages/?name=tlp-rdw)), it is required to use [NetworkManager](NetworkManager.md) and [enabling](Help/Reading.md#control-of-systemd-units) `NetworkManager-dispatcher.service`.

See [TLP settings](https://linrunner.de/tlp/settings/rdw.html) for details.

### Front end

- [tlpui](https://archlinux.org/packages/?name=tlpui) is a [GTK](GTK.md) user interface for TLP written in Python.
- [slimbookbattery](https://aur.archlinux.org/packages/slimbookbattery/) (AUR) is a different GTK interface that works with additional drivers like AMD and NVIDIA.

### ThinkPads only

Controlling the charge thresholds using D-Bus without root privileges is possible using [threshy](https://aur.archlinux.org/packages/threshy/) (AUR) and its example Qt user interface [threshy-gui](https://aur.archlinux.org/packages/threshy-gui/) (AUR). Note: *threshy* is no longer maintained by its developer.

#### Before Sandy Bridge (until 2010)

For ThinkPads before model year 2011, the [tp_smapi](Tp_smapi.md) kernel module is required. See [tp_smapi#Installation](Tp_smapi.md#installation) for kernel-specific installation instructions.

## Configuration

The configuration file is located at `/etc/tlp.conf` and provides a largely optimized power saving by default. For a full explanation of options see: [TLP settings](https://linrunner.de/tlp/settings/). Instead of editing this file directly, you can also place files in `/etc/tlp.d/`, for example `/etc/tlp.d/00-enable-wifi-at-startup.conf` with the desired changes. If the same parameter is defined in both places, the value set in `/etc/tlp.conf` takes precedence.

### USB autosuspend

When starting TLP with the default configuration, some USB devices such as audio DACs will be **powered down when running on battery** due to TLP's autosuspend feature. Some devices such as keyboards and scanners are blacklisted from autosuspend by default.

You may simply want to disable USB autosuspend entirely with the following setting:

`/etc/tlp.conf`
```
# Do not suspend USB devices
USB_AUTOSUSPEND=0
```

Or blacklist specific devices from being auto-suspended. See the [TLP documentation on USB devices](https://linrunner.de/tlp/settings/usb.html) for details.

### Force balanced (BAL) power profile

When no power supply can be detected, the performance power profile (PRF) will be used on devices like desktops and embedded hardware.

You may want to force the balanced (BAL) or power-saving (SAV) profile when using TLP on these devices to enable more power saving:

(Note: Legacy values AC and BAT continue to work. They are mapped to PRF and BAL, respectively.)

`/etc/tlp.conf`
```
# Operation mode when no power supply can be detected:
#    PRF=performance, BAL=balanced, SAV=power-saver

TLP_DEFAULT_MODE=BAL

# Operation mode select: 0=depend on power source, 1=always use TLP_DEFAULT_MODE
TLP_PERSISTENT_DEFAULT=1
```

### Bumblebee with NVIDIA driver

If you are running [Bumblebee](Bumblebee.md) with NVIDIA driver, you need to disable power management for the GPU in TLP in order to make Bumblebee control the power of the GPU.

Depending on the driver(s) that you are using, blacklist one or more of them, preventing TLP from managing their power state:

`/etc/tlp.conf`
```
RUNTIME_PM_DRIVER_DENYLIST="nouveau nvidia"
```

### PRIME with NVIDIA driver

If you are running [PRIME](PRIME.md) with NVIDIA driver, do not disable power management for the GPU in TLP. Instead, you may want to enable power management all the time to prevent your laptop from heating by adding the NVIDIA card PCI ID (`lspci -d 10de::03xx`) to the variable `RUNTIME_PM_ENABLE`:

`/etc/tlp.conf`
```
RUNTIME_PM_ENABLE="01:00.0"
```

### PCI(e) runtime power management on AC

Enabling [runtime power management](https://linrunner.de/tlp/settings/runtimepm.html) for PCI(e) bus devices while on AC may improve power saving on some laptops. This is enabled by default on battery, but not on AC. To enable on AC, set:

`/etc/tlp.conf`
```
RUNTIME_PM_ON_AC=auto
```

### Enable Wi-Fi radio on boot

By default, TLP stops the Wi-Fi radio from automatically powering on. Although definitely power-saving, most users might find this behavior undesirable. To make Wi-Fi start on boot, set the following:

`/etc/tlp.conf`
```
DEVICES_TO_ENABLE_ON_STARTUP="wifi"
```

### Command line

TLP provides several command line tools. See [TLP commands](https://linrunner.de/tlp/usage/index.html#commands).

## Troubleshooting

For debugging you can display information about the currently used Mode(AC/BAT) and applied configurations:

```
# tlp-stat
```

See also the [upstream troubleshooting](https://linrunner.de/tlp/support/troubleshooting.html) guide.

### hci0: link tx timeout

If your bluetooth headphones suddenly stop working and you see this error from [dmesg](Core_utilities.md#essentials), it may be caused by TLP suspending your device. Add device ID to `USB_DENYLIST` in `/etc/tlp.conf`:

```
# Disable bluetooth autosuspend
USB_DENYLIST="8087:0aaa"
```

Get the device ID for your bluetooth device from `lsusb -v`. Restart TLP and the `bluetooth` service.

## See also

- [TLP - Optimize Linux Laptop Battery Life](https://linrunner.de/tlp) — Project homepage & documentation
- [Project FAQ](https://linrunner.de/tlp/faq/)

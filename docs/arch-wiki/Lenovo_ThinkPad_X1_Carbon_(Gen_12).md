---
title: "Lenovo ThinkPad X1 Carbon (Gen 12)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X1_Carbon_(Gen_12)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 845911
updated: "2025-09-01"
---

# Lenovo ThinkPad X1 Carbon (Gen 12)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `8086:7d55` | Yes |
| NPU | `8086:7d1d` | No |
| Wi-Fi | `8086:7e40` | Yes |
| Bluetooth | `8087:0033` | Yes |
| Mobile broadband | `2c7c:0310` | Yes |
| Mobile broadband | `1eac:1007` | Yes |
| Audio | `8086:7e28` | Yes |
| TouchPad |  | Yes |
| TrackPoint |  | Yes |
| Webcam | `30c9:005f` | Yes |
| Webcam | "Intel IPU6" | Partial |
| Fingerprint reader |  | Yes |

## Audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) in order to make the sound card working.

## Video

See [Lenovo ThinkPad X1 Carbon (Gen 9)#Video](Lenovo_ThinkPad_X1_Carbon_(Gen_9).md#video).

This machine uses OLED 2880\*1800@120Hz monitor. Users should apply [HiDPI](HiDPI.md) settings and Scaled by System is not recommended, as it will blur the programs.

### Xe driver

This laptop uses Intel Iris Arc Graphics according to [Intel's official specification page](https://www.intel.com/content/www/us/en/products/sku/237327/intel-core-ultra-7-processor-155u-12m-cache-up-to-4-80-ghz/specifications.html), but it is in the [official support list](https://www.intel.com/content/www/us/en/download/785597/intel-arc-iris-xe-graphics-windows.html) of Xe driver. From Linux kernel 6.8, Xe driver has been made as a [kernel module](Kernel_module.md) but not enabled by default. See [Intel graphics#Testing the new experimental Xe driver](Intel_graphics.md) for any update.

## Fingerprint reader

The fingerprint reader works out of the box using [fprintd](https://archlinux.org/packages/?name=fprintd). See [Fprint](Fprint.md).

## Function keys

In the firmware configuration it is possible to swap the `Ctrl` and `Fn` keys.

Similar to [Lenovo ThinkPad X1 Carbon (Gen 10)#Function keys](Lenovo_ThinkPad_X1_Carbon_(Gen_10).md#function-keys),some of the function keys [have keycodes with values that are too high to use in X](https://gitlab.gnome.org/GNOME/gtk/-/issues/4353), which truncates values past 248. In Wayland, these keys might be difficult to map but can be doable manually using the in your desktop environment by specifying the XF86 keysym by hand from the table below. For example, in Gnome you can use [dconf-editor](https://archlinux.org/packages/?name=dconf-editor) to modify entries in `/org/gnome/settings-daemon/plugins/media-keys/` and other settings locations.

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+Esc` | No | Yes | Toggles Fn lock |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F7` | Yes | Yes | `XF86Display` |
| `Fn+F8` | No | No |  |
| `Fn+F9` | No | No |  |
| `Fn+F10` | No | Yes | `XF86Launch2` |
| `Fn+F11` | No | No | No |
| `Fn+F12` | Yes | Yes | `XF86Favorites` |
| `Fn+PrtSc` | No | No |  |
| `Fn+Space` | Yes | Yes | Toggle Keyboard Backlight |
| `Fn+4` | Yes | No | `XF86Sleep` |
| `Fn+Left` | Yes | No | `Home` |
| `Fn+Right` | Yes | No | `End` |
| `Fn+l` | No | No | Switch to low power mode |
| `Fn+m` | No | No | Switch to balanced/medium power mode |
| `Fn+h` | No | No | Switch to performance/high power mode |
| `Fn+u, Fn+s` | No | No | Enable/Disable USB-C restricted mode³ |

1. The key is visible to `xev` and similar tools. `Wayland-only` indicates the code can only be seen from a Wayland session.
2. The physical key has a symbol on it, which describes its function.
3. Security feature that disables data transfer through USB-C connectors while the charge function is kept

## Mobile broadband

This generation currently supports three WWAN modules from Quectel: two 4G-LTE modules (EM160R-GL and EM05-CN) and a 5G module (RM520N-GL). [\[1\]](https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/thinkpad-x-series-laptops/thinkpad-x1-carbon-12th-gen-type-21kc-21kd/21kd/21kds00600/pf4ztedh/downloads/driver-list/component?name=Networking%3A%20Wireless%20WAN&id=49B19606-BEF8-41DD-BE7F-95B570C212C8)

WWAN modules are detected with [lspci(8)](https://man.archlinux.org/man/lspci.8). For example, RM520N-GL is shown running `lspci -nn` as:

```
08:00.0 Unassigned class [ff00]: Quectel Wireless Solutions Co., Ltd. Device [1eac:1007]
```

The three WWAN modules are detected out-of-the-box. However, FCC must be unlocked before the modules can be used with a SIM or an eSIM.

For example, [modemmanager](https://archlinux.org/packages/?name=modemmanager) can automatically unlock the module RM520N-GL by adding the following symlink:

```
# ln -s /usr/share/ModemManager/fcc-unlock.available.d/1eac /etc/ModemManager/fcc-unlock.d/1eac:1007
```

For other modules, read [Mobile broadband modem#FCC locking](Mobile_broadband_modem.md#fcc-locking) and [the ModemManager documentation](https://modemmanager.org/docs/modemmanager/fcc-unlock/).

## Firmware

Similar to [Lenovo ThinkPad X1 Carbon (Gen 10)#Firmware](Lenovo_ThinkPad_X1_Carbon_(Gen_10).md#firmware), UEFI firmware and other device firmware is available through the [Linux Vendor Firmware Service (LVFS)](https://fwupd.org/), and can be installed using [fwupd](https://archlinux.org/packages/?name=fwupd). Updates to the UEFI firmware include updates to the Intel Management Engine, so they may fail altogether if IME is disabled on the UEFI settings. A workaround for this is to temporarily enable IME, upgrade the firmware with [fwupd](https://archlinux.org/packages/?name=fwupd), and disable IME after that.

Secure boot works out of the box with custom keys from multiple tools, including [sbctl](https://archlinux.org/packages/?name=sbctl).

## Webcam

> **This article or section needs expansion.** **Reason:** See [Lenovo ThinkPad X1 Yoga (Gen 8)#Webcam](Lenovo_ThinkPad_X1_Yoga_(Gen_8).md#webcam) or [Dell XPS 16 (9640)#Webcam](Dell_XPS_16_(9640).md#webcam) for a potential solution. The hardware should appear with *lspci* under the "Intel Multimedia controller" name. Using [hw-probe](Hardware_probe.md) and putting a list to the result in a [#See also](Lenovo_ThinkPad_X1_Carbon_(Gen_12).md) section would help other to compare their hardware to the one used to write the page. (Discuss in [Talk:Lenovo ThinkPad X1 Carbon (Gen 12)](https://wiki.archlinux.org/title/Talk:Lenovo_ThinkPad_X1_Carbon_%28Gen_12%29))

This webcam by Intel had little success in operating under Linux. Intel has [available drivers](https://github.com/intel/ipu6-drivers), but these drivers require special userspace libraries and are not compatible with V4L2.

Please note the webcam is not detected by neither [lspci(8)](https://man.archlinux.org/man/lspci.8) nor [lsusb(8)](https://man.archlinux.org/man/lsusb.8).

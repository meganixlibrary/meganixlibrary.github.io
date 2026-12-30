---
title: "Lenovo ThinkPad T14/T14s (Intel) Gen 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_T14/T14s_(Intel)_Gen_2"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 879488
updated: "2026-06-16"
---

# Lenovo ThinkPad T14/T14s (Intel) Gen 2

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `06CB:CE68` | Yes |
| TrackPoint | PS/2 | Yes |
| GPU | `8086:9A49` | Yes |
| Webcam | `13D3:5439` | Yes |
| Bluetooth | `8087:0026` | Yes |
| Audio | `8086:A0C8` | Yes |
| Wi-Fi | `8086:A0F0` | Yes |
| Ethernet | `8086:15FC` | Yes |
| Mobile broadband | `1EAC:2001` | Yes |
| Fingerprint reader | `06CB:00F9` | Yes |

The Lenovo ThinkPad T14/T14s (Intel) Gen 2 was introduced in 2020. It features a 14" screen, 11th-gen Intel Core processors, and integrated Intel Iris Xe graphics.

To ensure you have this version, [install](../Help/Reading.md#installation-of-packages) the package [dmidecode](https://archlinux.org/packages/?name=dmidecode) and run:

`# dmidecode -s system-version`
```
ThinkPad T14s Gen 2i
```

For a general overview of laptop-related articles and recommendations, see [Laptop](../Laptop.md).

## Installation

### Intel Turbo Boost

Check that Intel® Turbo Boost Technology 2.0 is enabled using

```
$ cat /sys/devices/system/cpu/intel_pstate/no_turbo
```

An output of 1 means it is not enabled, so you will have to reset your BIOS to defaults. After doing that, running the command again should print 0. You should be able to see your CPU boosting way higher.

### Suspend

The BIOS has two options for suspend: *Windows and Linux* (aka S0ix or "modern standby") and *Linux S3*. Both S0ix and S3 modes work on this system, but there is [a bug that causes the trackpad to become laggy after resuming from S3 suspend](https://forums.lenovo.com/t5/Fedora/Touchpad-become-lag-and-Jumping-after-S3-suspend/m-p/5081818).

### Graphics

The onboard Intel Iris Xe graphics requires [linux-firmware](https://archlinux.org/packages/?name=linux-firmware). Testing the experimental Xe driver is possible, see [Intel graphics#Testing the new experimental Xe driver](../Intel_graphics.md).

Screen tearing might be visible on some desktop environments on this machines built-in display. Installing the [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel) package resolves the issue. Note that there might be caveats in installing the packages as discussed in [Intel graphics](../Intel_graphics.md): users willing to compile [xorg-server-git](https://aur.archlinux.org/packages/xorg-server-git/) (AUR) may want to use it instead to use the [TearFree option from the modesetting driver](../Intel_graphics.md#with-the-modesetting-driver-1).

### Sound

This laptop requires [Sound Open Firmware](../Advanced_Linux_Sound_Architecture.md#firmware) for the internal sound card to work. See [Linux firmware](../Linux_firmware.md) to see what modules the default kernel loads.

### Mobile broadband

The Quectel EM120 WWAN (4G / LTE) is [supported](https://gist.github.com/Strykar/1bea10e9bb571fb5c720b3b89bc40a35) but needs an [FCC unlock](../ThinkPad_mobile_Internet.md) first.

You may also need to swap to the active physical SIM in case it is stuck with no eSIM profiles.

```
# mmcli -m /org/freedesktop/ModemManager1/Modem/3 --set-primary-sim-slot=1
```

## Accessibility

> **Note:** Blind users should request the help of a sighted person to change firmware settings.

The UEFI defaults to classic text and phone OCR will work well. It has an option to use classic text display instead of graphical by navigating to *Config > Setup UI* and choosing *Simple Text*.

You can choose an external USB drive to boot off by pressing the `Enter` key, waiting 10 seconds followed by `F12` to choose the device, usually found at the bottom of the list.

The default configuration will beep when normal startup is interrupted with `F1` / `Enter` / `F12` providing audio feedback.

Audio notifications (beep) for Lenovo Power On / TCG OPAL passwords can be enabled by navigating to *Config > Beep and Alarm* and enabling both *Password Beep* and *Keyboard Beep*.

## Firmware

[fwupd](../Fwupd.md) supports updating the UEFI BIOS, NVMe SSD, and fingerprint reader (via the [LVFS testing remote](https://github.com/fwupd/fwupd/wiki/LVFS-Testing-remote)) out of the box.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+Esc` | No | Yes | Enables Fn lock |
| `Fn` | Yes | Yes | `XF86WakeUp` |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F7` | Yes | Yes | `XF86Display` |
| `Fn+F8` | Yes | Yes | `XF86WLAN` |
| `Fn+F9` | Yes | Yes | `XF86NotificationCenter` |
| `Fn+F10` | Yes | Yes | `XF86PickupPhone` |
| `Fn+F11` | Yes | Yes | `XF86HangupPhone` |
| `Fn+F12` | Yes | Yes | `XF86Favorites` |
| `Fn+PrtSc` | Yes | Yes | `XF86SelectiveScreenshot` |
| `Fn+Space` | No | Yes | Toggle Keyboard Backlight |
| `Fn+S` | Yes | No | `Sys_Req` |
| `Fn+P` | Yes | No | `Pause` |
| `Fn+B` | Yes | No | `Break` |
| `Fn+K` | Yes | No | `Scroll_Lock`³ |
| `Fn+←` | Yes | No | `Home` |
| `Fn+→` | Yes | No | `End` |
| `Fn+4` | Yes | No | `XF86Sleep` |
| `Fn+Tab` | Yes | No | `XF86FullScreen` |
| `Fn+Shift_R` | Yes | No | `XF86Launch3` |
| `Fn+End` | Yes | No | `Insert` |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function.
3. The Scroll Lock is non-latching

## Keyboard backlight

There is no button on the keyboard to toggle it, but it can be controlled by software.

If the keyboard backlight does not automatically turn on when typing, you can enable it with either of:

- [keyboard-backlightd](https://aur.archlinux.org/packages/keyboard-backlightd/) (AUR)
- [Lenovo ThinkPad X1 Carbon (Gen 2)#Automatically turn on keyboard backlight when typing](../Lenovo_ThinkPad_X1_Carbon_(Gen_2).md#automatically-turn-on-keyboard-backlight-when-typing)

## Display

Panel part number is: [LP140WF9-SPF2](https://www.panelook.com/LP140WFA-SPF2_LG_Display_14.0_LCM_overview_47798.html). The color calibration file is available [at NotebookCheck under the "Download ICC File" link](https://www.notebookcheck.net/Lenovo-ThinkPad-T14-Gen-2-laptop-review-Familiar-benefits-from-Intel-Tiger-Lake.537486.0.html).

## See also

### T14 links

- [Product Specifications Reference (PSREF)](https://psref.lenovo.com/syspool/Sys/PDF/ThinkPad/ThinkPad_T14_Gen_2_Intel/ThinkPad_T14_Gen_2_Intel_Spec.pdf)
- [Hardware maintenance manual](https://download.lenovo.com/pccbbs/mobiles_pdf/t14_gen2_p14s_gen2_hmm_en.pdf)
- [User guide](https://download.lenovo.com/pccbbs/mobiles_pdf/t14_gen2_t15_gen2_p14s_gen2_p15s_gen2_ug_en.pdf)
- <https://ubuntu.com/certified/202104-28912>

### T14s links

- [Product Specifications Reference (PSREF)](https://psref.lenovo.com/syspool/Sys/PDF/ThinkPad/ThinkPad_T14s_Gen_2_Intel/ThinkPad_T14s_Gen_2_Intel_Spec.pdf)
- [Hardware maintenance manual](https://download.lenovo.com/pccbbs/mobiles_pdf/t14s_gen2_x13_gen2_hmm_en.pdf)
- [User guide](https://download.lenovo.com/pccbbs/mobiles_pdf/t14s_gen_2_x13_gen_2_ug_en.pdf)
- <https://ubuntu.com/certified/202103-28856>

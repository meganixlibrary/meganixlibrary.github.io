---
title: "Lenovo ThinkPad T14 (AMD) Gen 3"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_T14_(AMD)_Gen_3"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 886493
updated: "2026-09-30"
---

# Lenovo ThinkPad T14 (AMD) Gen 3

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `1002:1681` | Yes |
| Wi-Fi | `17cb:1103` | Yes |
| Bluetooth | `17cb:1103` | Yes |
| Webcam | `04f2:b74f` | Yes |
| TrackPoint |  | Yes |
| Touchpad | `06cb:00f9` | Yes |
| Fingerprint reader |  | Yes |
| Smartcard reader | `058f:9540` | Yes |
| Mobile broadband | `2c7c:030a` | Yes |

This article covers the installation and configuration of Arch Linux on a Lenovo Thinkpad T14 (AMD) Gen 3 21CFCT01WW laptop. Everything works, except the keyboard does not feel the same as the first generation and the battery life is not great.

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## Firmware

> **Warning:**
> - If you run system firmware version 0.1.17 **do not** set the suspend mode in UEFI setup to Linux (S3). This sleep mode is not supported by the CPU. If you set S3 mode and upgrade the system firmware you need to do a downgrade to 0.1.17 to change it back, because the option is removed in newer firmware. If you set S3 mode nevertheless and try to suspend to mem/S3 mode the system will crash and you need to reset it by holding the power button for a few seconds. s2Idle works even in S3 mode but the power consumption is much higher with 4W instead of 0.5W and would drain the battery very fast.
> - If you already set the firmware to S3 mode and upgrade to a newer firmware, you can find the older firmware upgrade iso image on the lenovo support page for your device under bios. There you need to click on the small document symbol named "details" to see the older versions. Before you can do a downgrade you have do disable the UEFI rollback prevention under security in the UEFI setup.
> - **If you are on firmware version 0.1.49 or above, you will NOT be able to downgrade prior to 0.1.49, which includes firmware version 0.1.17.** This is due to "[AMD Secure Processor Rollback protection](https://fwupd.github.io/libfwupdplugin/hsi.html#org.fwupd.hsi.Amd.RollbackProtection)" being enabled, which disallows a user to downgrade to a system firmware once you have one with a security vulnerability fix, even if you have "Secure Rollback Prevention" disabled in the UEFI setup. There's currently no known way to disable it.

### fwupd

[fwupd](Fwupd.md) supports the UEFI BIOS, the webcam, the touchpad, the CPU/GPU, TPM and the NVMe controller.

## Sleep to idle (s2idle, S0ix)

[According to Lenovo staff](https://forums.lenovo.com/t5/Other-Linux-Discussions/T14s-G3-AMD-Linux-Sleep/m-p/5172287?page=1#5758208) the CPU generation in this device only supports s2idle and not S3 sleep.

See [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method).

## Suspend/Hibernate

There is a [known bug](https://lore.kernel.org/linux-wireless/1263051271.53086.1674425560245.JavaMail.zimbra@nod.at/) in the `ath11k` [kernel module](Kernel_module.md) that could block the resume process, freeze the graphics interface and cause loss of wireless card interface. A manual fix is to disable the `ath11k_pci` module before hibernate and re-enable it after resume.

This also seems to fix an intermittent issue causing the laptop to immediately wake up after suspend.

See [Dell XPS 13 (9310)#Wi-Fi](Dell_XPS_13_(9310).md#wi-fi) for a systemd service to automate this procedure.

This can be automated via sleep hooks - if the module is unloaded before hibernating or suspending it unloads immediately with no delay, and the resume kernel bug does not happen:

`/etc/systemd/system/ath11k-suspend.service`
```
[Unit]
Description=Suspend: rmmod ath11k_pci
Before=sleep.target

[Service]
Type=oneshot
ExecStart=/usr/bin/rmmod ath11k_pci

[Install]
WantedBy=sleep.target
```

`/etc/systemd/system/ath11k-resume.service`
```
[Unit]
Description=Resume: modprobe ath11k_pci
After=suspend.target suspend-then-hibernate.target hibernate.target hybrid-sleep.target

[Service]
Type=oneshot
ExecStart=/usr/bin/modprobe ath11k_pci

[Install]
WantedBy=suspend.target suspend-then-hibernate.target hibernate.target hybrid-sleep.target
```

You need to [enable](Help/Reading.md#control-of-systemd-units) `ath11k-suspend.service` and `ath11k-resume.service`.

## Disable wakeup from sleep on touchpad activity

Use the following to disable wake-up events caused by the touchpad. Note that this only applies to the touchpad itself and the integrated buttons for left/right click at its bottom, not the 3 buttons at its top or any other input.

`/etc/udev/rules.d/99-disable-touchpad-wakeup.rules`
```
KERNEL=="i2c-ELAN0678:00", SUBSYSTEM=="i2c", ATTR{power/wakeup}="disabled"
```

> **Tip:** You can find the device name with `grep -i touchpad -A 1 /proc/bus/input/devices`.

## Quectel EM05-G 4G LTE Modem

> **Note:** The script was merged by [this PR in the ModemManager Gitlab](https://gitlab.freedesktop.org/mobile-broadband/ModemManager/-/merge_requests/902) and is included in ModemManager >= 1.20-1.

The integrated modem is supported by default, but you need a custom FCC unlock script for [ModemManager](Mobile_broadband_modem.md#modemmanager). This script should be located at `/usr/share/ModemManager/fcc-unlock.available.d/2c7c` and has to be linked from `/etc/ModemManager/fcc-unlock.d/2c7c:030a`

`/usr/share/ModemManager/fcc-unlock.available.d/2c7c`
```
 #!/bin/bash

# SPDX-License-Identifier: CC0-1.0
# 2022 Leah Oswald <mail@leahoswald.de>
#
# Queltec EM05-G FCC unlock mechanism
#

# require program name and at least 2 arguments
[ $# -lt 2 ] && exit 1

# first argument is DBus path, not needed here
shift

# second and next arguments are control port names
for PORT in "$@"; do
  # match port name
  echo "$PORT" | grep -q cdc-wdm && {
    CDC_WDM_PORT=$PORT
    break
  }
done

# fail if no cdc-wdm port exposed
[ -n "$CDC_WDM_PORT" ] || exit 2

# run mbimcli operation
mbimcli --device-open-proxy --device="/dev/$CDC_WDM_PORT" --quectel-set-radio-state=on
exit $?
```

Then link them:

```
# ln -s /usr/share/ModemManager/fcc-unlock.available.d/2c7c /etc/ModemManager/fcc-unlock.d/2c7c:030a
```

After that everything should work normal.

There is an [issue at the ModemManager Gitlab](https://gitlab.freedesktop.org/mobile-broadband/ModemManager/-/issues/640) to add this script to make this obsolete in the future.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn` | Yes | No | `XF86WakeUp` |
| `Fn+Esc` | No | Yes | Toggles the Fn lock |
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
| `Fn+End` | Yes | No | `Insert` |
| `Fn+4` | Yes | No | `XF86Sleep` |
| `Fn+Tab` | Yes | No | `XF86FullScreen` |
| `Fn+s` | Yes | No | `Alt_L` `Alt_L+Sys_Req` |
| `Fn+d` | No | No | Toggles the PrivacyGuard feature |
| `Fn+k` | Yes | No | `Scroll_Lock` |
| `Fn+p` | Yes | No | `Pause` |
| `Fn+b` | Yes | No | `Pause` |
| `Fn+Right Shift` | Yes | No | `XF86FnRightShift` |
| `Fn+Space` | No | Yes | Controls the keyboard backlight |
| `Fn+Print` | Yes | Yes | `XF86SelectiveScreenshot` |
| `Fn+Left Arrow` | Yes | No | `Home` |
| `Fn+Right Arrow` | Yes | No | `End` |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function

## Mute Mic LED always on

There is an issue where the [LED light on the mic button is always on](https://github.com/alsa-project/alsa-ucm-conf/issues/100).

Using [alsamixer(1)](https://man.archlinux.org/man/alsamixer.1) from [alsa-utils](https://archlinux.org/packages/?name=alsa-utils):

- Select the *Realtek ALCXXX* sound card (with `F6`). The card label may be *HD-Audio Generic* (it should have 5 channels).
- Disable *Auto-Mute Mode*.
- Use `Fn+F4` to test the mute/unmute functionality for your microphone. The LED should now properly toggle on and off as expected. If it doesn’t work, try rebooting.
- Keep the state of *Auto-Mute Mode* disabled, do not re-enable it.

## Audio

[Install](Help/Reading.md#installation-of-packages) [sof-firmware](https://archlinux.org/packages/?name=sof-firmware).

## See also

- [Youtube install playlist](https://www.youtube.com/playlist?list=PLiKgVPlhUNuyQCaycSYhLoJPem2-LdDXt)
- [An issue coming out of Hibernate](https://youtu.be/bHTgcZ7mmcE?t=730)
- [Impossible to downgrade bios even when "Secure Rollback Prevention" is turned off](https://nobuto-m.github.io/post/2024/no-you-can-t-downgrade-t14-gen-3-amd-s-uefi-bios-even-when-secure-rollback-prevention-is-turned-off/)

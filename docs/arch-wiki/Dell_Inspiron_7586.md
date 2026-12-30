---
title: "Dell Inspiron 7586"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_Inspiron_7586"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 857806
updated: "2025-12-20"
---

# Dell Inspiron 7586

| Hardware | Hardware ID | Working? |
|---|---|---|
| GPU (Intel) | `8086:3ea0` | Yes |
| GPU (NVIDIA) | `10de:1d10` | Yes |
| Touchpad | `04F3:30B6` | Yes |
| Touchscreen | `04F3:2784` | Partial |
| Pen | `04F3:2784` | Yes |
| Fingerprint reader | `27c6:538c` | Yes |
| Webcam | `0bda:5538` | Yes |
| Sensors | `8086:9dfc` | Yes |
| Wi-Fi | `8086:9df0` | Yes |
| Bluetooth | `8087:0aaa` | Yes |
| Audio | `8086:9dc8` | Yes |
| SD card reader |  | Yes |
| TPM | `MSFT0101` | Yes |

## Installation

RAID mode is enabled by default. AHCI mode **must** be used, otherwise the disks will be invisible[\[1\]](https://bbs.archlinux.org/viewtopic.php?id=242282). Using RAID mode will trigger a relevant log message in the [journal](Systemd/Journal.md).

Occasionally, USB devices may not show up in the boot menu. Consult [#Booting from external media](Dell_Inspiron_7586.md#booting-from-external-media) for more information on this topic.

## Accessibility

The appearance of the UEFI settings is relatively simple and not very colorful, so it might work well with OCR software. It does, however, require the user to use a keyboard, mouse, touchpad, touchscreen, or pen.

> **Note:** Visually impaired users should request the help of a sighted person to change UEFI settings.

[The service manual](Dell_Inspiron_7586.md#see-also) contains shortcuts which are needed to trigger certain features, such as the boot menu (`F12`), settings (`F2`), and power/disk activity LED (`Fn+H`).

## Firmware

[fwupd](Fwupd.md) does not support this device yet.

As mentioned in [#Installation](Dell_Inspiron_7586.md#installation), AHCI mode must be manually enabled in place of RAID mode.

### Secure Boot

[Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) is enabled by default. Custom keys may be used.

### ESP files

The UEFI stores logs and recovery images in `/EFI/Dell`. These files may be deleted at any time, though deleting the recovery images will prevent the UEFI from recovering itself if it gets damaged.

Recovery images (created when the UEFI is updated) are stored in `/EFI/Dell/Bios/Recovery` and are roughly 15 MB in size. It appears that there will only be two images kept at the same time, `BIOS_CUR.rcv` and `BIOS_PRE.rcv`.

Diagnostic logs (created by Dell SupportAssist PreBoot Diagnostics) are stored in `/EFI/Dell/logs`. It appears that there will only be two files kept at the same time, `diags_current.xml` and `diags_previous.xml`.

### Important updates

UEFI version 1.5.0 or above is required to change thermal profiles through [dell-command-configure](https://aur.archlinux.org/packages/dell-command-configure/) (AUR) (or [Dell Power Manager](https://www.dell.com/support/contents/en-au/article/product-support/self-support-knowledgebase/software-and-downloads/dell-power-manager) on Windows). [\[2\]](https://www.dell.com/support/home/en-au/drivers/driversdetails?driverid=2fc08&oscode=wt64a&productcode=inspiron-15-7586-2-in-1-laptop)

### Booting from external media

Often, external media will not show up in the boot menu. To work around this, open the UEFI settings, navigate to the boot section, and add the standard removable EFI binary at `\EFI\BOOT\BOOTX64.EFI` on the drive's ESP partition to the boot menu.

## Input

### Function keys

> **Note:**
> - The following table assumes that function lock is off. When it is on, `Fn` does not need to be held for many of the shortcuts (denoted by the asterisk). Function lock can be toggled with a keyboard shortcut or in the UEFI settings.
> - Emitted keys are identified by their [XFree86 symbols](https://wiki.linuxquestions.org/wiki/XF86_keyboard_symbols).

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn` | No | Yes | A modifier, to be used with other keys. |
| `Fn+Esc` | No | Yes | Function lock. See the note above for more details. |
| `Fn+F1`\* | Yes | Yes | `XF86AudioMute` |
| `Fn+F2`\* | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3`\* | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4`\* | Yes | Yes | `XF86AudioPrev` |
| `Fn+F5`\* | Yes | Yes | `XF86AudioPlay` |
| `Fn+F6`\* | Yes | Yes | `XF86AudioNext` |
| `Fn+F8`\* | Yes | Yes | `Super_L+p` |
| `Fn+F9`\* | Yes | Yes | `XF86Search` |
| `Fn+F10`\* | No | Yes | Changes keyboard backlight brightness. Rotates through three levels (including zero). |
| `Fn+F11`\* | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F12`\* | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+PrintScreen` | Yes | Yes | `XF86RFKill` |
| `Fn+Ins` | Yes³ | No | `XF86Sleep` |
| `Fn+q`, `Fn+w`, `Fn+e`, `Fn+t`, `Fn+a`, `Fn+d`, `Fn+f`, `Fn+g` | Yes | No | `XF86Launch3` |
| `Fn+r` | Yes | No | `Print` |
| `Fn+s` | Yes | No | `Scroll_Lock` |
| `Fn+h` | No | No | Toggles between LED power and disk usage modes. |
| `Fn+b` | Yes | No | `Pause` |
| `Fn+Up` | Yes | Yes | `Prior` |
| `Fn+Left` | Yes | Yes | `Home` |
| `Fn+Down` | Yes | Yes | `Next` |
| `Fn+Right` | Yes | Yes | `End` |
| Fold screen over 180 degrees | Yes | No | Dell WMI keypress, entering/exiting tablet mode |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function.
3. systemd-logind handles this by default.

### Fingerprint reader

[Install](Help/Reading.md#installation-of-packages) [libfprint-2-tod1-xps9300-bin](https://aur.archlinux.org/packages/libfprint-2-tod1-xps9300-bin/) (AUR).

The fingerprint reader requires a proprietary driver.

### Power buttons

This device has one power button and one sleep button.

`$ loginctl seat-status`
```
├─/sys/devices/LNXSYSTM:00/LNXSYBUS:00/PNP0C0C:00/input/input1
│ input:input1 "Power Button"
├─/sys/devices/LNXSYSTM:00/LNXSYBUS:00/PNP0C0E:00/input/input2
│ input:input2 "Sleep Button"
[...]
```

See [logind.conf(5)](https://man.archlinux.org/man/logind.conf.5) for more information on handling specific keys.

## See also

- Setup and specifications guide: <https://www.dell.com/support/manuals/en-au/inspiron-15-7586-2-in-1-laptop/inspiron_7586_setupandspecs>
- Official service manual: <https://www.dell.com/support/manuals/en-au/inspiron-15-7586-2-in-1-laptop/insprion_7586_servicemanual>

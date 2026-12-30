---
title: "Lenovo IdeaPad Flex 3 CB 11IGL05 Chromebook"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_IdeaPad_Flex_3_CB_11IGL05_Chromebook"
license: "GFDL-1.3-or-later"
categories: ["Lenovo", "Chrome OS devices"]
revision: 871674
updated: "2026-04-19"
---

# Lenovo IdeaPad Flex 3 CB 11IGL05 Chromebook

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `8086:3185` | Yes |
| MicroSD card reader |  | Yes |
| Keyboard |  | Yes |
| Wi-Fi | `8086:31dc` | Yes |
| Bluetooth | `8087:0aaa` | Yes |
| Audio | `8086:3198` | Yes |
| Touchpad | `04f3:00a2` | Yes |
| Touchscreen |  | Yes |
| Webcam | `30c9:001c` | Yes |

## Firmware

This device is not supported by [fwupd](Fwupd.md). To change or update the firmware, follow the instructions in [Chrome OS devices/Custom firmware](Chrome_OS_devices/Custom_firmware.md).

This Chromebook does not support [Legacy Boot Mode](Chrome_OS_devices.md#legacy-boot-mode). Even if you try to invoke it by pressing `Ctrl+l` on the Developer Mode boot screen, it will show two options without a choice. Therefore it is necessary to flash a custom firmware before the installation.

> **Warning:**
> - This step relies on third-party scripts and firmware and may damage your hardware or data.
> - After performing this step, it will not be possible to use ChromeOS (unless you flash the original firmware back).

> **Note:**
> - If you decide to boot without the battery to disable Firmware Write Protection, remove the battery according to [the official manual](https://download.lenovo.com/consumer/mobiles_pub/flex_3cb_igl05_hmm_202004.pdf) and do not connect it back until the new firmware is flashed.
> - If your Chromebook has turned into a brick, you can try to [unbrick](https://wiki.mrchromebox.tech/Unbricking#Unbricking.2FFlashing_with_a_Suzy-Q_cable) it by flashing the original firmware with a special cable called [SuzyQable](https://chromium.googlesource.com/chromiumos/third_party/hdctools/+/HEAD/docs/ccd.md#suzyq-suzyqable).

1. Disable Firmware Write Protection by booting without battery (use original power supply) or [using SuzyQable](https://wiki.mrchromebox.tech/Firmware_Write_Protect#Disabling_WP_on_CR50_Devices_via_CCD).
2. [Enable Developer Mode](https://mrchromebox.tech/#devmode).
3. Use MrChromebox's [Firmware Utility Script](https://mrchromebox.tech/#fwscript).

## Accessibility

The appearance of the [SeaBIOS](https://doc.coreboot.org/) is pretty simple and not very colorful, so it might work well with OCR software because it is completely in text mode.

> **Note:** Blind users should request the help of a sighted person to change BIOS settings

## Installation

> **Note:**
> - Use UEFI-compatible [boot loaders](Arch_boot_process.md#boot-loader).
> - The MMC disk is `/dev/mmcblk0`.

Use [auditctl(8)](https://man.archlinux.org/man/auditctl.8) to suppress audit messages that appear every second:

```
# auditctl -e0
```

Follow the [Installation guide](https://wiki.archlinux.org/title/Installation_guide).

## Audio

> **The factual accuracy of this article or section is disputed.** **Reason:** PulseAudio is a hardware-independent thing. If there is a reason for its recommendation—such reason should be stated, or PulseAudio recommendation should be removed, or replaced with a list like "JACK, PipeWire, PulseAudio". (Discuss in [Talk:Lenovo IdeaPad Flex 3 CB 11IGL05 Chromebook](https://wiki.archlinux.org/title/Talk:Lenovo_IdeaPad_Flex_3_CB_11IGL05_Chromebook))

Install the following packages:

- [sof-firmware](https://archlinux.org/packages/?name=sof-firmware) — sound driver
- [alsa-ucm-conf](https://archlinux.org/packages/?name=alsa-ucm-conf) — contains [ALSA](Advanced_Linux_Sound_Architecture.md) configuration profile for `sof-glkda7219max` device
- [pulseaudio](https://archlinux.org/packages/?name=pulseaudio) — [PulseAudio](PulseAudio.md)
- [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa) — required to connect ALSA with PulseAudio
- [acpid](https://archlinux.org/packages/?name=acpid) — required to correctly respond to headset plug in
- [pulseaudio-bluetooth](https://archlinux.org/packages/?name=pulseaudio-bluetooth) — optional, required for Bluetooth headsets
- [alsa-utils](https://archlinux.org/packages/?name=alsa-utils) — optional, can be used to control the sound from a terminal (e.g. [alsamixer(1)](https://man.archlinux.org/man/alsamixer.1))

Create the following script to switch sinks with [acpid](Acpid.md) when plugging in a 3.5mm jack headset:

`/etc/acpi/headphones_jack.sh`
```
#!/bin/bash
case "$1" in
    jack/headphone)
        case "$2" in
            HEADPHONE)
                case "$3" in plug)
                    for i in `users` #adjust the sink for all active users
                    do
                        userid=`id -u $i` #get the ID for a user
                        sudo -u "$i" XDG_RUNTIME_DIR=/run/user/$userid pacmd set-default-sink alsa_output.pci-0000_00_0e.0-platform-glk_da7219_mx98357a.HiFi__hw_sofglkda7219max_1__sink
                    done
                    ;;
                esac 
                ;;
        esac
        ;;
esac
```

Make the script [executable](Help/Reading.md#make-executable).

Register the script as a listener:

`/etc/acpi/events/headphones_jack`
```
event=jack/headphone
action=/etc/acpi/headphones_jack.sh %e
```

[Enable](Help/Reading.md#control-of-systemd-units) `acpid.service`, the sound should work after reboot.

## Function keys

### Default assignment

This Chromebook model [\[1\]](https://download.lenovo.com/pccbbs/pubs/flex_3cb_11igl/html_en/index.html#t=EN%2FUse_the_special_keys_%28topic%29_T0000682120.html) has many of the Chromebook special keys and they are mostly assigned correctly. The `Search` key is assigned to `Super` by default.

| Key | Visible? | Marked? | Effect |
|---|---|---|---|
| `previous` | Yes | Yes | Previous/Back |
| `next` | Yes | Yes | Next |
| `refresh` | Yes | Yes | Refresh/Reload |
| `full screen` | Yes ¹ | Yes | No default action -> adjust to `F11` |
| `overview` | Yes | Yes | "Scale" action --> adjust to `PrintScreen` |
| `decrease brightness` | Yes | Yes | Decrease Brightness |
| `increase brightness` | Yes | Yes | Increase Brightness |
| `mute` | Yes | Yes | Mute toggle |
| `decrease volume` | Yes | Yes | Decrease Volume |
| `increase volume` | Yes | Yes | Increase Volume |
| `lock` | Yes | Yes | Sleep |
| `Search` | Yes | Yes | Assigned "Left Meta" = `Super` |

1. This key is visible to kernel/udev but not within X11.

The following table gives an overview of the underlying default keycodes. This information is needed to change the configuration.

See [Keyboard input](Keyboard_input.md) for more information

| Chromebook special key | Scancode | Keycode | Keysym |
|---|---|---|---|
| `previous` | ea | 158 | KEY_BACK |
| `next` | e9 | 159 | KEY_FORWARD |
| `refresh` | e7 | 173 | KEY_REFRESH |
| `full screen` | 91 | 372 | KEY_ZOOM |
| `overview` | 92 | 120 | KEY_SCALE |
| `decrease brightness` | 94 | 224 | KEY_BRIGHTNESSDOWN |
| `increase brightness` | 95 | 225 | KEY_BRIGHTNESSUP |
| `mute` | ea0 | 113 | KEY_MUTE |
| `decrease volume` | ae | 114 | KEY_VOLUMEDOWN |
| `increase volume` | b0 | 115 | KEY_VOLUMEUP |
| `lock` | 5d | 142 | KEY_SLEEP |

### Adjust non-responsive keys for Xorg

There is only one key that is completely unresponsive in Xorg, because the keycode is above 255: `KEY_ZOOM` has a keycode of 371. By changing this key to an unused key with a lower keycode we can resolve this issue.

Create the following file as root:

`/etc/udev/hwdb.db/60-keyboard.hwdb`
```
evdev:atkbd:dmi:bvn*:bvr*:bd*:svn*:pn*:pvr*
 KEYBOARD_KEY_91=coffee
```

and [update the hardware database index](Udev.md#updating-the-hardware-database-index).

After reboot you will see this change in the table above:

| Chromebook special key | Scancode | Keycode | Keysym |
|---|---|---|---|
| `full screen` | 91 | 152 | KEY_SCREENLOCK |

### Create additional key bindings

To also have function keys, Chromebook shortcuts (page-up, home, delete, ...) by using a combination of the Search key (that is assigned meta or `Super` by default) as an overlay, there are many options:

[xbindkeys](Xbindkeys.md), [sxhkd](Sxhkd.md), [desktop environments](Desktop_environment.md) keyboard shortcuts,...

A good option is [keyd](https://archlinux.org/packages/?name=keyd), because this way all the bindings work in console, Xorg and Wayland without any delay.

After installing, create the following file:

`/etc/keyd/chromebook.conf`
```
[ids]
*

[main]
coffee = f11 # reassign the coffee/scrollock key to F11 to emulate full-screen within most window managers
scale = print # reassign the scale key to printscreen

[meta] #assign the leftmeta (search) key as an overlay key, do not forget to hold the "search" key to use the shortcuts below
back = f1
forward = f2
refresh = f3
coffee = f4
scale = f5
brightnessdown = f6
brightnessup = f7
mute = f8
volumedown = f9
volumeup = f10
up = pageup
down = pagedown
left = home
right = end
backspace = delete
```

[Enable/start](Help/Reading.md#control-of-systemd-units) `keyd.service`.

This makes it possible to go to a console tty by holding `Ctrl+Alt+Search+Back` (which is translated to `Ctrl+Alt+F1`) And also to come back to graphical mode by holding `Ctrl+Alt+Search+BrightnessUp`(which is translated to `Ctrl+Alt+F7`)

## See also

- [Lenovo » Product Specifications Reference (PSREF) - IdeaPad Flex 3 CB 11IGL05](https://psref.lenovo.com/syspool/Sys/PDF/IdeaPad/IdeaPad_Flex_3_CB_11IGL05/IdeaPad_Flex_3_CB_11IGL05_Spec.pdf)
- [Lenovo » Hardware Maintenance Manual - Flex 3 CB-11IGL05](https://download.lenovo.com/consumer/mobiles_pub/flex_3cb_igl05_hmm_202004.pdf)

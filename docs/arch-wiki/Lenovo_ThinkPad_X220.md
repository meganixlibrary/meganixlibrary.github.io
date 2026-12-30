---
title: "Lenovo ThinkPad X220"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X220"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 845915
updated: "2025-09-01"
---

# Lenovo ThinkPad X220

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| TrackPoint |  | Yes |
| Keyboard |  | Yes |
| Video | `8086:0126` | Yes |
| Webcam | `04f2:b217` | Yes |
| Ethernet | `8086:1502` | Yes |
| Bluetooth |  | Yes |
| SD-card reader | `1180:e823` | Yes |
| Audio | `8086:1c20` | Yes |
| Wi-Fi | `8086:0085` | Yes |
| Fingerprint Reader | `147e:2016` | Yes |

## Installation

The X220 can not boot from a [GPT](Partitioning.md#guid-partition-table) disk in `Legacy BIOS` mode, it is necessary to either switch to `UEFI` booting or create a [MBR Partition Table](Partitioning.md#master-boot-record).

## Firmware

[fwupd](Fwupd.md) does not support this device yet.

To update the firmware on the device, get the latest [bootable CD](https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/thinkpad-x-series-laptops/thinkpad-x220/downloads/DS018805) and follow the steps in [Flashing BIOS from Linux#Bootable optical disk emulation](Flashing_BIOS_from_Linux.md#bootable-optical-disk-emulation).

## Power management

After waking up the device from suspend, the device might get stuck in a reboot loop. This can be caused by the EFI storage getting too full. To free up some space, clear the pstore:

```
# mkdir -p /dev/pstore
# mount -t pstore pstore /dev/pstore
```

Nothing important should be here, but check first anyway:

```
# ls /dev/pstore
```

Then empty the directory:

```
# rm /dev/pstore/*
```

Next some EFI variables. These are used/created by pstore, but everyone should have had them even though the pstore data was deleted using the above commands:

```
# rm /sys/firmware/efi/efivars/dump-type0-*
```

## Microphone

The internal microphone can generate a lot of static or hissing, the workaround is to [mute the right mic input channel](PulseAudio/Examples/remapping-sinks.md#remap-left-or-right-input-to-mono-for-stereo-use).

> **Tip:** Noise cancellation is preferred: it also mutes the internal fans. See the [pulseaudio documentation](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Modules/#module-echo-cancel) for more information.

## Touchpad

If the touchpad is jumpy/imprecise, create the following configuration:

`/etc/udev/hwdb.d/90-libinput-x220-touchpad-fw81.hwdb`
```
touchpad:i8042:*
 LIBINPUT_MODEL_LENOVO_X220_TOUCHPAD_FW81=1
```

Then follow the steps at [Map scancodes to keycodes#Using udev](Map_scancodes_to_keycodes.md#using-udev).

See [Fedora bug #1264453](https://bugzilla.redhat.com/show_bug.cgi?id=1264453) for more details.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `ThinkVantage` | Yes | Yes | `KEY_PROG1` |
| `Audio mute` | Yes | Yes | `KEY_MUTE` |
| `Mic mute` | Yes | Yes | `KEY_F20` |
| `Volume down` | Yes | Yes | `KEY_VOLUMEDOWN` |
| `Volume up` | Yes | Yes | `KEY_VOLUMEUP` |
| `Fn+F1` | Yes | No | `KEY_FN_F1` |
| `Fn+F2` | Yes | Yes | `KEY_COFFEE` |
| `Fn+F3` | Yes | Yes | `KEY_BATTERY` |
| `Fn+F4` | Yes | Yes | `KEY_SLEEP` |
| `Fn+F5` | Yes | Yes | `KEY_WLAN` |
| `Fn+F6` | Yes | Yes | `KEY_CAMERA` |
| `Fn+F7` | Yes | Yes | `KEY_SWITCHVIDEOMODE` |
| `Fn+F8` | Yes | Yes | `KEY_F21` |
| `Fn+F12` | Yes | Yes | `KEY_SUSPEND` |
| `Fn+Home` | Yes | Yes | `KEY_BRIGHTNESSUP` |
| `Fn+End` | Yes | Yes | `KEY_BRIGHTNESSDOWN` |
| `Fn+Space` | Yes | Yes | `KEY_FULL_SCREEN` |
| `Fn+Left` | Yes | Yes | `KEY_PREVIOUSSONG` |
| `Fn+Right` | Yes | Yes | `KEY_NEXTSONG` |
| `Fn+Up` | Yes | Yes | `KEY_STOPCD` |
| `Fn+Down` | Yes | Yes | `KEY_PLAYPAUSE` |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function

## See also

- Arch user blogs about the X220
  - [Thinkpad X220 model 4287CTO](https://natalian.org/archives/2011/11/10/Thinkpad_X220/) using a msata SSD for 64 bit Arch Linux
  - [X220 i5](https://blog.jamiek.it/2011/10/arch-linux-on-thinkpad-x220.html)
- [Thinkwiki X220 reference](https://www.thinkwiki.org/wiki/Category:X220)
- [Power saving options for the X220 - Notebook Review Forum](http://forum.notebookreview.com/lenovo-ibm/575569-linux-x220-29.html#post8075286)
- [thinkpad-scripts](https://aur.archlinux.org/packages/thinkpad-scripts/) (AUR) for ThinkPad X220 Tablet rotation, docking, etc scripts

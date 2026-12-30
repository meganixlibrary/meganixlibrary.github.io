---
title: "Toshiba Portege Z30-A"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Toshiba_Portege_Z30-A"
license: "GFDL-1.3-or-later"
categories: ["Toshiba"]
revision: 868372
updated: "2026-03-08"
---

# Toshiba Portege Z30-A

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `8086:0a16` | Yes |
| Audio | `8086:9c20` | Yes |
| Wi-Fi | `8086:08b1` | Yes |
| Wi-Fi | `8086:08b3` | Yes |
| Ethernet | `8086:155a` | Yes |
| Ethernet | `8086:1559` | Yes |
| Card reader | `10ec:5227` | Untested |
| Bluetooth | `8087:07dc` | Yes |
| Webcam | `04f2:b3b2` | Untested |
| Smartcart reader | `0b97:7772` | Yes |
| Fingerprint sensor | `138a:0010` | Yes |

High-performance ultrabook laptop of Toshiba made for professionals and business. Portégé Z30-A has a long-lasting battery, full-size ports in a laptop of 13.3" and 1.2Kg.

## Bluetooth

The `toshiba_bluetooth` kernel module is auto-loaded but is not necessary and, in fact, is counter-productive since as soon as you disable Bluetooth (e.g. with *rfkill*), it seems to attempt to re-load the Intel Bluetooth firmware every few seconds. Just blacklist the module, to make it permanent [create](Help/Reading.md#append-add-create-edit):

`/etc/modprobe.d/toshiba-blacklist.conf`
```
blacklist toshiba_bluetooth
```

## Wi-Fi

[linux-firmware](https://archlinux.org/packages/?name=linux-firmware) is needed for the correct working of Wi-Fi, see [Network configuration/Wireless](Network_configuration/Wireless.md).

## Smartcard reader

Works perfectly with [ccid](https://archlinux.org/packages/?name=ccid) & [opensc](https://archlinux.org/packages/?name=opensc), see [Smartcards](Smartcards.md).

## Display backlight control

See [Backlight](Backlight.md).

## Keyboard backlight control

The backlight works correctly if it is configured on BIOS. `toshiba_acpi` kernel module add support for configuring the backlit of the keyboard. However, `Fn+Z` does not work. The modules can be changed in `/sys/devices/LNXSYSTM:00/LNXSYBUS:00/TOS6208:00/kbd_backlight_mode` with the modes: 2,8,16.

```
# echo 2 > /sys/devices/LNXSYSTM:00/LNXSYBUS:00/TOS6208:00/kbd_backlight_mode
```

## Fingerprint reader

[Fprint](Fprint.md) has support for it. However, the image usually is wrong (lengthened) and needs two, three or more tries to obtain verifications.

## See also

- [Microcode](Microcode.md) - for the CPU
- [Intel](Intel_graphics.md) - For the GPU

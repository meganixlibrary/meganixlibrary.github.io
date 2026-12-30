---
title: "Acer TimelineX"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Acer_TimelineX"
license: "GFDL-1.3-or-later"
categories: ["Acer"]
revision: 886883
updated: "2026-10-05"
---

# Acer TimelineX

> **This article or section is out of date.** **Reason:** This page is ancient (Discuss in [Talk:Laptop#Old laptop pages](https://wiki.archlinux.org/title/Talk:Laptop#Old_laptop_pages))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (Intel) |  | Yes |
| GPU (ATi) |  | Yes |
| Bluetooth |  | Yes |
| Ethernet |  | Yes |
| Wireless |  | Yes |
| Audio |  | Yes |
| Webcam |  | Yes |
| Card Reader |  | Yes |

Hardware is a 4820TG/5820TG, but should be similar for all these laptops.

## ACPI

ACPI works with BIOS v1.18 and higher.

If you do not have Windows installed, you can flash with a [FreeDOS thumb drive](https://www.freedos.org/).

## Bluetooth

On some machines, Bluetooth cannot turn on because of `Fn+F3` switching only WLAN. [Updating the BIOS](https://ubuntuforums.popey.com/showthread.php?t=1495123#post-189) seems to solve the problem.

On the 3820TG, Bluetooth might not work even if `Fn`+`F3` is used to turn it on. (Symptoms include "usb disconnect" messages in [dmesg](Core_utilities.md#essentials), and the adapter not showing up in *hcitool dev*.) In this case, copying `/lib/firmware/ath3k-2.fw` to `/lib/firmware/ath3k-1.fw` helps, see [this mailing list thread](https://www.mail-archive.com/ubuntu-bugs@lists.ubuntu.com/msg2579867.html). If it does not work for you, please change this note!

For some models of 4820TG, Bluetooth can be turned on with acer_wmi driver. To check that the driver is installed:

```
$ lsmod | grep acer_wmi
```

To check bluetooth state (1 is on, 0 is off):

`$ cat /sys/devices/platform/acer-wmi/rfkill/rfkill2/{name,state}`
```
acer-bluetooth
0
```

To turn on bluetooth:

```
# echo -n 1 > /sys/devices/platform/acer-wmi/rfkill/rfkill2/state
```

## Wireless (TimelineX 5820)

Wi-Fi driver needs to be installed. Open source [brcm80211](Broadcom_wireless.md#brcm80211) driver causes kernel panics; the proprietary [broadcom-wl](Broadcom_wireless.md#broadcom-wl) driver works fine.

## Wireless

Wi-Fi driver does not work by default. You need to install [broadcom-wl](Broadcom_wireless.md#broadcom-wl) and [b43-firmware](https://aur.archlinux.org/packages/b43-firmware/) (AUR).

## Display brightness control

Sometimes brightness control for integrated card does not work (at least with the 2.6.36.2-1 kernel). You may add `acpi_osi=Linux` to the kernel line in the [GRUB](GRUB.md) config to fix this.

## Links

1. [Ubuntu-it thread](https://forum.ubuntu-it.org/index.php/topic,382092.0.html)
2. [Usind acpi_call module to switch on/off](https://linux-hybrid-graphics.blogspot.com/2010/07/using-acpicall-module-to-switch-onoff.html)

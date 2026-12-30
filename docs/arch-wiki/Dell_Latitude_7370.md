---
title: "Dell Latitude 7370"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_Latitude_7370"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 871172
updated: "2026-04-13"
---

# Dell Latitude 7370

These laptops are a part of the Latitude 13 7000 Series featuring Intel Skylake [\[1\]](https://www.dell.com/us/business/p/latitude-13-7370-laptop/pd). This series does have *some* relation to the [Dell XPS 13 (2016)](Dell_XPS_13_(9350).md) for general reference.

## Dock

The TB15 Thunderbolt dock is no longer supported by DELL, and is no longer being sold [\[2\]](http://www.itcentralpoint.com/dell-recalls-tb15-docking-station). The TB15 thunderbolt dock is still a work-in-progress for support, but the use of it is anecdotal [\[3\]](https://web.archive.org/web/20170716092537/https://en.community.dell.com/techcenter/os-applications/f/4613/t/19678284). It seems to currently work best when plugged in before booting and avoiding any form of hot-plugging [\[4\]](https://github.com/01org/thunderbolt-software/issues/2).

The TB15 has been replaced by the TB16 [\[5\]](https://www.dell.com/en-us/shop/dell-thunderbolt-dock-tb16-240w/apd/452-bcnu/pc-accessories).

Alternative, the WD15 seems to work as an alternative docking station [\[6\]](https://www.dell.com/en-us/shop/dell-dock-wd15-with-180w-adapter/apd/450-aeuo/pc-accessories).

## Updating BIOS

Download the BIOS update [from the DELL website](https://www.dell.com/support/home/en-us?app=drivers) and place it either at the root of a FAT-formatted USB disk, or within `/boot` on the hard drive (if using EFI). Reboot and hit `F12` during startup, selecting "BIOS Flash Update". The simple file browser should see the executable, select it and allow the update to occur.

## Card reader

The Broadcom reader "should work" via [ccid](https://archlinux.org/packages/?name=ccid) and [pcsclite](https://archlinux.org/packages/?name=pcsclite), but requires an firmware/BIOS update that must be run in Windows [\[7\]](https://web.archive.org/web/20161221164028/https://www.dell.com/support/home/us/en/19/Drivers/DriversDetails?driverId=JP80V&fileId=3559873652&osCode=W764&productCode=latitude-e5570-laptop&languageCode=en&categoryId=SY) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2023-04-23—HTTP 404\].

Supporting documentation regarding the card reader: [\[8\]](https://ludovicrousseau.blogspot.fr/2016/08/broadcom-ccid-readers.html) [\[9\]](https://bugs.launchpad.net/ubuntu/+source/pcsc-lite/+bug/1596662).

## Touchpad

There is a known issue where the touchpad is detected as "ImPS/2 BYD TouchPad", a patch is in the works [\[10\]](https://patchwork.kernel.org/patch/9204273/).

## Display

Due to being HiDPI it is also common to notice latency when using [desktop environments](Desktop_environment.md) like GNOME. Installing [vulkan-intel](https://archlinux.org/packages/?name=vulkan-intel) appears to alleviate some of these issues.

## DisplayLink

In order to connect to external projectors using an external dongle, you will need to configure [DisplayLink](DisplayLink.md).

## Known issues

> **This article or section is out of date.** **Reason:** No updated since 2017, is this still relevant? (Discuss in [Talk:Dell Latitude 7370](https://wiki.archlinux.org/title/Talk:Dell_Latitude_7370))

### Suspend

It appears the system can get into a state in which suspend will stop working (system will suspend but upon attempt to resume will cold boot)[\[11\]](https://bbs.archlinux.org/viewtopic.php?id=207543). Current resolution appears to be to perform a shutdown within the system and suspend should start working again. Newer BIOS versions also have improved this issue, though it can still occur.

### No keyboard

It appears that on [linux-mainline](https://aur.archlinux.org/packages/linux-mainline/) (AUR) the system will boot without a keyboard. This can be resolved by adding `i8042` to the `MODULES` array in [mkinitcpio.conf](Mkinitcpio.md#configuration).

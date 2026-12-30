---
title: "Lenovo ThinkPad X201 Tablet"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X201_Tablet"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 771327
updated: "2023-03-06"
---

# Lenovo ThinkPad X201 Tablet

## Power management

### Fan control

There are some discussions concerning overheating-related shutdowns when running under full load (video encoding, etc) ([\[1\]](https://forums.lenovo.com/t5/X-Series-ThinkPad-Laptops/x201-random-shutdown/td-p/227471) [\[2\]](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/751689)).

[ThinkPad Fan Control](Fan_speed_control.md#thinkpad-laptops) contains instructions to install tpfand as a custom replacement for hardware (bios-) fan control.

### Kernel parameters

Add these [kernel parameters](Kernel_parameters.md) to make use of power saving mechanisms which are turned off by default because of reported instabilities.

> **Warning:** These options can cause instability on your system! Try them and remove them if you are experiencing problems.

```
i915_enable_rc6=1 i915_enable_fbc=1
```

## Firmware

### Using non-Lenovo Network cards

If you get

```
 1802: Unauthorized network card is plugged in - Power off and remove the miniPCI network card.
```

on boot, that means your BIOS does not include that specific card in its whitelist. The only option is either coreboot or a custom BIOS with the whitelist "disabled".

Such a bios can be found at [this forum post at mydigitallife.info.](https://forums.mydigitallife.net/threads/remove-whitelist-check-add-ids-to-break-hardware-restrictions-mod-requests.20223/page-184#post-770633)

You can either use Windows to flash, or a DOS boot disk with [phlash16.exe](https://www.wimsbios.com/files/flashers/phoenix/phlash16-1.7.0.21.zip) and the 02C2100.ROM from the forum post's rar like I did. To do it this way, first upgrade the BIOS to the [latest version from Lenovo.](https://download.lenovo.com/ibmdl/pub/pc/pccbbs/mobiles/6quj19us.iso) Then, rename "02C2100.ROM" to "BIOS.WPH", save it to your DOS boot disk and run phlash16.exe.

## See also

- <https://www.thinkwiki.org/wiki/Category:X201_Tablet>

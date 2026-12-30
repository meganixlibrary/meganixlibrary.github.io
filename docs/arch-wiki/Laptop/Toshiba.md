---
title: "Laptop/Toshiba"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Laptop/Toshiba"
license: "GFDL-1.3-or-later"
categories: ["Toshiba"]
revision: 860197
updated: "2026-01-05"
---

# Laptop/Toshiba

[Acer](Acer.md) – [Apple](Apple.md) – [ASUS](ASUS.md) – [Dell](Dell.md) – [Framework](Framework.md) – [HP](HP.md) – [IBM/Lenovo](Lenovo.md) – [MSI](MSI.md) – [Samsung](Samsung.md) – [Sony](Sony.md) – Toshiba – [Other](Other.md)

## Satellite

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Satellite L30 | 2017-01-31 | Yes | Yes | Yes | Partial | – | Suspend<br>Hibernation: No | Modem<br>Card reader: Untested | Wi-Fi unreliable even with `ath5k.nohwcrypt=1` |
| Satellite C650-160 | 2017-03-02 | Yes | Yes | Yes | Yes | Untested | Hibernation: Untested | Card reader: Untested |  |
| Satellite U405-S2856 | – | Yes | Yes\* | Yes | Yes | Untested | Hibernation: Untested |  | \*Volume dial requires xorg configuration |
| Satellite P205D | 2008-12-01 | Yes | Yes | Yes | Yes | – | Yes | Untested:<br>Modem<br>Firewire |  |
| Satellite A200-1TO | 2008-10-06 | Yes | Yes | Yes | Yes | – | Yes |  |  |
| Satellite A660 | 2011-01-19 | Yes | Yes | Yes | Yes\* | – | Untested |  | \*Only works with `brcm80211` but still buggy |
| Satellite P500-ST2G02 | 2012-04-03 | Yes | Yes | Yes | [Yes](../Network_configuration/Wireless/troubleshooting-drivers-and-firmware.md#rtl8192cu) | Untested | Untested |  |  |
| Satellite C50-B032 | 2016-07-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Satellite P100-PSPA3C-MA502C | 2007-07-08 | Yes | Yes\* | Yes | Yes | – | Untested | Modem: With linuxant non-free driver | \*See [Gentoo Forum](https://forums.gentoo.org/viewtopic-t-444743-postdays-0-postorder-asc-highlight-sndhdaintel-start-75.html?sid=828e309bdcb54c13b94980fba7e38d17).<br>Need BIOS v.2.40: do not use BIOS v.3.30, GPU may overheat. |
| Satellite U305-S7446 | 2008-02-11 | Yes | Yes\* | Yes | Yes | – | Untested | 5 in 1 Media Adapter: Untested | \*Volume Control Dial is buggy. Keep getting events even when not turning the wheel. Most likely a bug in Xorg |
| Satellite Pro L300-EZ1501 | 2014-04-05 | Yes | Yes | Yes | Yes | – | Untested |  |  |
| Satellite Pro L300D-13S | 2009-06-29 | Yes | Yes | Yes | Yes | – | Untested |  | – |
| Satellite Pro U300 | 2010-02-13 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Satellite U405-S2856 | 2009-01-14 | Yes | Yes | Yes | Yes | Untested | Hibernation: Untested | 5 in 1 Media Adapter: Untested | – |
| Satellite A200-1M5 | 2008-06 | Yes | Yes | Yes | Yes | Yes | Untested | Winmodem | – |
| Satellite A300D | 2010-03-03 | Yes | Yes | Yes | Yes | – | Untested |  |  |
| Satellite L50D-C | – | Yes | Yes | Yes | Yes | Untested | Untested |  |  |

## Portege

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Portege z835-P330 | 2016-03-30 | Yes | Yes | Yes | Yes | – | Hibernate: Untested | Make sure to enable `i915_enable_rc6` and `i915_enable_fbc` for maximum battery life<br>No fan control, noisy fan [fixed with 1.6 bios update](https://benobs.blogspot.fr/2012/04/toshiba-z835-p330-bios-update-from.html) |  |
| Portege z930-S9311 | 2016-02-11 | Yes | Yes | Yes | Yes | Untested | Hibernate: Untested |  |  |
| Portege Z10T-A | 2013-06-11 | Yes | Yes | Yes | Yes | – | Hibernate: Untested | No: Touchpad | The touchpad don't work, the lock rotation button is a super button. |
| Portege Z20t-B2112 | 2019-01-16 | Yes | Partial\* | Yes | Yes | Yes | Hibernate: Untested | \*[No sound from speaker after suspend](https://bbs.archlinux.org/viewtopic.php?id=213720)<br>Dual monitor setup needs one cable to the screen and the other one to the base (keyboard), both cables to the base does not work. |  |
| [Portege Z30-A](../Toshiba_Portege_Z30-A.md) | 2015-10-10 | Yes | Yes | Yes | Yes\* | Yes\* | Untested |  | \*See dedicated page |
| Portege X40-G | 2022-12-29 | Yes | Yes | Yes | Yes | Yes | Poor | For roughly 80% of reboots, inbuilt keyboard and mouse input are buffered by ~2 seconds, with same issue on Ubuntu. Difficult to use without external keyboard and mouse. |  |
| Portege m700 | 2023-01-26 | Yes | Yes | Untested | Yes | Untested | Hibernate: Untested | Untested: Touchscreen | Volume can not be controlled by the wheel. |

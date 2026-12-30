---
title: "Laptop/Lenovo: IBM/Lenovo"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Laptop/Lenovo#IBM/Lenovo"
license: "GFDL-1.3-or-later"
aliases: ["Lenovo", "Lenovo IdeaPad S400 Touch", "Lenovo ThinkPad Edge E335", "Lenovo ThinkPad X260", "ThinkPad"]
categories: ["Lenovo"]
revision: 887019
updated: "2026-10-06"
part_of: "Laptop/Lenovo.md"
---

# Laptop/Lenovo: IBM/Lenovo

From [Wikipedia](https://en.wikipedia.org/wiki/ThinkPad):

ThinkPad is a line of business-oriented laptop and tablet computers produced since 1992. It was originally designed, created and manufactured by the American International Business Machines (IBM) Corporation. IBM sold its PC business to the Chinese company Lenovo in 2005; since 2007, all ThinkPad models have been manufactured by Lenovo.

## ThinkPad battery control

Since kernel 4.17, newer ThinkPads can leverage the `natacpi` API (part of the `thinkpad_acpi` [kernel module](../../Kernel_module.md)) via [TLP](../../TLP.md). Older (pre-Ivy-Bridge / pre-2011) models may require [tp_smapi](../../Tp_smapi.md) instead. Refer to its documentation for supported devices and installation details.

See also - [Which external kernel module do I need for my ThinkPad](https://linrunner.de/tlp/faq/battery.html#which-external-kernel-module-do-i-need-for-my-thinkpad)?

## UltraBay devices

[UltraBay](https://www.thinkwiki.org/wiki/Ultrabay) was IBM's, now Lenovo's name for the swappable bay. It is possible to hotswap an UltraBay by just releasing the UltraBay eject lever or pressing hotkeys such as `Fn+F9`. Consult [ThinkWiki](https://www.thinkwiki.org/wiki/How_to_hotswap_Ultrabay_devices)'s page for detail.

## T series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| ThinkPad T60 | 2010-08-19 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad T60p | 2013-03-25 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad T61 | 2011-04-20 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad T61p | 2009-11-05 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| [ThinkPad T400](../../Lenovo_ThinkPad_T400.md) | 2012-02-17 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| ThinkPad T400s | 2012-12-03 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| ThinkPad T410 | 2014-10-24 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| ThinkPad T420 | 2014-12-17 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad T420s | 2025-08-26 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad T430 | 2026-05-22 | Yes | Yes | Yes | Yes | Yes | Yes |  | Add `libata.noacpi=1` to kernel parameters if experiencing random system freezes caused by ACPI ATA power management loop on primary SATA port. |
| ThinkPad T430s | 2018-03-14 | Yes | Yes | Yes | Yes | Yes | Yes | Use `acpi_sleep=nonvs` for resume issues, `acpi_osi='!Windows 2012'` for brightness control issues. |  |
| ThinkPad T430u | 2021-07-03 | Yes | Yes | Yes | Yes | Yes | Untested | SD card reader | Requires `noapic` or `intremap=off` to boot reliably |
| ThinkPad T440p | 2018-10-25 | Yes | Yes | Yes | Yes | Yes | Untested |  | See [#ThinkPad T440p](troubleshooting.md#thinkpad-t440p) |
| [ThinkPad T440s](../../Lenovo_ThinkPad_T440s.md) | 2020-05-14 | Yes | Yes | Yes | [Yes\*](../../Lenovo_ThinkPad_T440s.md#wi-fi) | Yes | Yes |  |  |
| [ThinkPad T450](../../Lenovo_ThinkPad_T450(s).md) | 2021-04-11 | Yes | Yes | Yes | Yes | Untested | Untested |  |  |
| [ThinkPad T450s](../../Lenovo_ThinkPad_T450(s).md) | 2021-04-11 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad T460s](../../Lenovo_ThinkPad_T460s.md) | – | Yes | No beep | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad T25](../../Lenovo_ThinkPad_T25.md) | 2017-10-28 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad T470](../../Lenovo_ThinkPad_T470.md) | 2017-10-28 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad T470s](../../Lenovo_ThinkPad_T470s.md) | 2017-04-17 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint scanner works with [python-validity](https://aur.archlinux.org/packages/python-validity/) (AUR) |  |
| [ThinkPad T480](../../Lenovo_ThinkPad_T480.md) | 2018-07-01 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint scanner works with [python-validity](https://aur.archlinux.org/packages/python-validity/) (AUR) |  |
| [ThinkPad T480s](../../Lenovo_ThinkPad_T480s.md) | 2018-03-01 | Yes | No beep | Yes | Yes | Yes | Yes | Fingerprint scanner works with [python-validity](https://aur.archlinux.org/packages/python-validity/) (AUR) |  |
| [ThinkPad T490](../../Lenovo_ThinkPad_T490.md) | 2020-05-02 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad T490s](../../Lenovo_ThinkPad_T490s.md) | 2025-11-07 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad T495](../../Lenovo_ThinkPad_T495.md) | 2019-11-18 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad T495s](../../Lenovo_ThinkPad_T495s.md) | 2020-01-05 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad T500 | 2015-06-20 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| [ThinkPad T520](../../Lenovo_ThinkPad_T520.md) | 2013-11-01 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| ThinkPad T530 | 2022-05-19 | Yes | Yes | Yes | Yes | Yes | Yes | Modem may need `cdc_ncm prefer_mbim=N` to enable data. | Update firmware to avoid visual freeze at boot |
| [ThinkPad T550](../../Lenovo_ThinkPad_T550.md) | 2015-07-31 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad T560 | 2017-05-06 | Yes | Yes | Yes | Yes | Yes | Yes\* | \*No automatic brightness adjustment when switching from battery to AC |  |
| [ThinkPad T570](../../Lenovo_ThinkPad_T570.md) | 2017-06-27 | Yes | Yes | Yes | Yes | Untested | Yes\* |  |  |
| ThinkPad T580 | 2021-07-14 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint scanner works with [python-validity](https://aur.archlinux.org/packages/python-validity/) (AUR) |  |
| [ThinkPad T590](../../Lenovo_ThinkPad_T590.md) | 2020-06-09 | Yes | Yes | Yes | Yes | Yes | Yes | Similar to the T490, the pointer occasionally jumps while pressing trackpad buttons |  |
| [ThinkPad T14 (AMD) Gen 1](../../Lenovo_ThinkPad_T14_(AMD)_Gen_1.md) | 2020-12-30 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad T14s (AMD) Gen 1](../../Lenovo_ThinkPad_T14s_(AMD)_Gen_1.md) | 2020-12-30 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad T14/T14s (Intel) Gen 1](../../Lenovo_ThinkPad_T14/T14s_(Intel)_Gen_1.md) | 2020-08-26 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad T14/T14s (Intel) Gen 2](../../Lenovo_ThinkPad_T14/T14s_(Intel)_Gen_2.md) | 2021-03-10 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad T14 (AMD) Gen 2](../../Lenovo_ThinkPad_T14_(AMD)_Gen_2.md) | 2021-11-20 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes |  |  |
| ThinkPad T14s (AMD) Gen 2 | 2021-06-26 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Untested | Untested |  |  |
| [ThinkPad T14/T14s (Intel) Gen 3](../../Lenovo_ThinkPad_T14/T14s_(Intel)_Gen_3.md) | 2023-08-01 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Untested |  |  |
| [ThinkPad T14 (AMD) Gen 3](../../Lenovo_ThinkPad_T14_(AMD)_Gen_3.md) | 2025-05-06 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Untested |  |  |
| [ThinkPad T14/T14s (Intel) Gen 4](../../Lenovo_ThinkPad_T14/T14s_(Intel)_Gen_4.md) | 2024-11-04 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Untested |  |  |
| [ThinkPad T14 (AMD) Gen 4](../../Lenovo_ThinkPad_T14_(AMD)_Gen_4.md) | 2023-09-25 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Not optimal |  |  |
| ThinkPad T14 Gen 5 (Type 21ML, 21MM) | 2024-09-12 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Untested |  |  |
| ThinkPad T14 (AMD) Gen 6 | 2025-12-23 | Yes | Yes | Yes | Yes | Yes | Yes | Trackpad, Trackpoint, Webcam, Fingerprint scanner | [linux-firmware-mediatek](https://archlinux.org/packages/?name=linux-firmware-mediatek) may improve wifi/bluetooth reliability and performance. |
| [ThinkPad T14s (AMD) Gen 6](../../Lenovo_ThinkPad_T14s_(AMD)_Gen_6.md) | 2025-11-28 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes |  |  |
| ThinkPad T15 (Intel) Gen 2 | 2021-05-22 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Untested |  |  |
| ThinkPad T15g (Intel) Gen 1 | 2024-10-19 | Yes | Yes | Yes | Yes | Yes | Partial | For reliable CPU clock operation under full stress, ensure the battery charge limit is set to a value below **100%** (e.g. **90% or lower**). The optimal value may vary, so some experimentation may be necessary. See [#TLP](../../TLP.md) and adjust `charge_stop_threshold`. |  |
| ThinkPad T15p (Intel) Gen 1 | 2024-05-07 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad T16 (Intel) Gen 1 | 2023-06-09 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes | S2idle works. S3: Available in BIOS, the power button wakes the system but keyboard does not. |  |
| ThinkPad T16 (Intel) Gen 2 | 2023-11-01 | Yes | Yes | Yes | Yes | Yes | Untested | S2idle works. S3: Not available. |  |
| ThinkPad T16 Gen 4 | 2025-06-26 | HDMI: Untested | Yes | Untested | Yes | Untested | Untested | Fingerprint Reader is not found by the kernel |  |
| ThinkPad T16 Gen 5 AMD | 2026-07-04 | Yes | Yes | Yes | Yes | Yes | Yes | NFC |  |

## X series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| ThinkPad X1 | 2016-08-03 | Yes | Yes | Yes | Yes | [Yes](../../Bluetooth_headset.md#hsp-problem-the-bluetooth-sink-and-source-are-created-but-no-audio-is-being-transmitted) | Hibernation: Untested | See [BBS#158775](https://bbs.archlinux.org/viewtopic.php?id=158775) for brightness | [Unofficial](https://web.archive.org/web/20150729124740/http://www.station-drivers.com/index.php/downloads/Drivers/Renesas-Nec/USB-3.0/Renesas-Nec-uPD720200a-USB-3.0-Controller-Firmware-Version-4.0.2.1.0.3/) update fixes USB3 issues. |
| ThinkPad X60 Tablet | 2011-07-12 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| ThinkPad X60s | 2014-11-23 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| ThinkPad X61s | 2014-11-23 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X100e](https://wiki.archlinux.org/title/Lenovo_ThinkPad_X100e) | 2012-10-08 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| ThinkPad X120e | – | Yes | Yes\* | Yes | Yes\* | Yes | Yes\* | - See [ALSA#Card index](../../Advanced_Linux_Sound_Architecture.md#card-index) to make HDMI the secondary device<br>- Flaky Realtek Wi-Fi card, needs a [BIOS patch](https://web.archive.org/web/20140906221353/http://forums.mydigitallife.info/threads/20223-Remove-whitelist-check-add-ID-s-to-break-hardware-restrictions-mod-requests/page175) to replace outside of the whitelist.<br>- Hibernation needs an [adjustment](../../Power_management/Suspend_and_hibernate.md#system-does-not-power-off-when-hibernating) |  |
| ThinkPad X131e | – | Yes | Yes | Yes | Yes | Yes | Yes | [WLAN Led seems not controlled](https://bbs.archlinux.org/viewtopic.php?id=159014) |  |
| ThinkPad X140e | 2020-03-21 | Yes | Yes | Yes | Yes | Yes | Yes | [WLAN Led seems not controlled](https://bbs.archlinux.org/viewtopic.php?id=159014) | If suspend hangs, try `echo 0 > /sys/power/pm_async`. |
| [ThinkPad X200](../../Lenovo_ThinkPad_X200.md) | 2018-04-30 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| [ThinkPad X200S](../../Lenovo_ThinkPad_X200.md) | 2017-04-11 | Yes | Yes | Yes | Yes | Yes | Untested | Fingerprint, SD card and webcam: Untested. Modem might needs reset after sleep. |  |
| [ThinkPad X201](../../Lenovo_ThinkPad_X201.md) | 2015-06-16 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X220](../../Lenovo_ThinkPad_X220.md) | 2020-02-13 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X230](../../Lenovo_ThinkPad_X230.md) | 2017-03-03 | Yes | Yes | Yes | Yes | Yes | Yes | No: Accelerometer |  |
| [ThinkPad X240](../../Lenovo_ThinkPad_X240.md) | 2018-07-04 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad X250 | 2017-04-21 | Yes | Yes\* | Yes | Yes | Yes | Yes |  | \*Use the `index=1,0` [kernel module parameter](../../Kernel_module.md#setting-module-options) for `snd_hda_intel` to [set the default sound card](../../Advanced_Linux_Sound_Architecture.md#set-the-default-sound-card) properly |
| [ThinkPad X260](../Lenovo.md) | 2020-06-01 | Yes | Yes | Yes | Yes | Yes | Yes |  | PSR powersaving is [causing some microfreezes](troubleshooting.md#thinkpad-x260). |
| [ThinkPad X270](../../Lenovo_ThinkPad_X270.md) | 2021-07-18 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad X280 | 2019-08-23 | Yes | Yes | Yes | Yes | Yes | Yes |  | Like the X260 the PSR powersaving is [causing some microfreezes](troubleshooting.md#thinkpad-x260) |
| [ThinkPad X380 Yoga](../../Lenovo_ThinkPad_X380_Yoga.md) | 2025-11-18 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X390](../../Lenovo_ThinkPad_X390.md) | 2019-10-25 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X390 Yoga](../../Lenovo_ThinkPad_X390_Yoga.md) | 2020-02-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X395](../../Lenovo_ThinkPad_X395.md) | 2020-05-09 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader: See [dedicated page](../../Lenovo_ThinkPad_X1_Carbon_(Gen_7).md#fingerprint-sensor). | Prevent amdgpu issues by [updating to latest BIOS](https://support.lenovo.com/us/en/downloads/ds540046) |
| [ThinkPad X13 Gen 1 (AMD)](../../Lenovo_ThinkPad_X13_Gen_1_(AMD).md) | 2020-12-26 | Yes | Yes | Yes | Yes | Proprietary/nonfree | Yes |  |  |
| [Lenovo ThinkPad X13 Gen 3](../../Lenovo_ThinkPad_X13_Gen_3.md) | 2024-04-05 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X13 Gen 4 (AMD)](../../Lenovo_ThinkPad_X13_Gen_4_(AMD).md) | 2026-01-09 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X13 Gen 5](../../Lenovo_ThinkPad_X13_Gen_5.md) | 2024-06-25 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X13 Yoga (Gen 2)](../../Lenovo_ThinkPad_X13_Yoga_(Gen_2).md) | 2021-06-26 | Yes | Yes | – | Yes | Yes | Yes | Modem: No, Untested: NFC, Smart Card |  |
| [ThinkPad X1 Carbon](../../Lenovo_ThinkPad_X1_Carbon.md) | – | Yes | Yes | Yes | Yes | Proprietary/nonfree | Yes |  |  |
| [ThinkPad X1 Carbon (Gen 2)](../../Lenovo_ThinkPad_X1_Carbon_(Gen_2).md) | – | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X1 Carbon (Gen 3)](../../Lenovo_ThinkPad_X1_Carbon_(Gen_3).md) | – | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X1 Carbon (Gen 4)](../../Lenovo_ThinkPad_X1_Carbon_(Gen_4).md) | – | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X1 Carbon (Gen 5)](../../Lenovo_ThinkPad_X1_Carbon_(Gen_5).md) | 2018-09-04 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X1 Carbon (Gen 6)](../../Lenovo_ThinkPad_X1_Carbon_(Gen_6).md) | 2018-05-13 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X1 Carbon (Gen 7)](../../Lenovo_ThinkPad_X1_Carbon_(Gen_7).md) | 2019-12-14 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X1 Carbon (Gen 8)](../../Lenovo_ThinkPad_X1_Carbon_(Gen_8).md) | 2020-08-22 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X1 Carbon (Gen 9)](../../Lenovo_ThinkPad_X1_Carbon_(Gen_9).md) | 2021-11-05 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X1 Carbon (Gen 10)](../../Lenovo_ThinkPad_X1_Carbon_(Gen_10).md) | 2022-06-23 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| [ThinkPad X1 Carbon (Gen 11)](../../Lenovo_ThinkPad_X1_Carbon_(Gen_11).md) | 2023-07-29 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| [ThinkPad X1 Carbon (Gen 12)](../../Lenovo_ThinkPad_X1_Carbon_(Gen_12).md) | 2024-04-12 | Yes | Yes | Yes | Yes | Yes | Yes |  | MIPI camera problems |
| [ThinkPad X1 Extreme](../../Lenovo_ThinkPad_X1_Extreme.md) | 2018-12-26 | Yes | Yes | Yes | Yes | Yes | Yes | Thunderbolt: Untested |  |
| [ThinkPad X1 Extreme (Gen 2)](../../Lenovo_ThinkPad_X1_Extreme_(Gen_2).md) | 2020-12-20 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad X1 Extreme (Gen 3)](../../Lenovo_ThinkPad_X1_Extreme_(Gen_3).md) | 2021-06-21 | Yes | Yes | Yes | Untested | Untested | Yes |  |  |
| [ThinkPad X1 Extreme (Gen 4i)](../../Lenovo_ThinkPad_X1_Extreme_(Gen_4i).md) | 2022-11-14 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| ThinkPad X1 Titanium (Gen 1) | 2022-07-04 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Untested | Untested: TPM, fingerprint reader, IR webcam, stylus, mobile broadband |  |
| [ThinkPad X1 Yoga (Gen 1)](../../Lenovo_ThinkPad_X1_Yoga_(Gen_1).md) | 2022-01-30 | Yes | Yes | Yes | Yes | Yes | Partial | No: Accelerometer |  |
| [ThinkPad X1 Yoga (Gen 3)](../../Lenovo_ThinkPad_X1_Yoga_(Gen_3).md) | 2018-11-23 | Yes | Yes | Yes | Yes | Yes | Partial |  |  |
| [ThinkPad X1 Yoga (Gen 4)](../../Lenovo_ThinkPad_X1_Yoga_(Gen_4).md) | – | Yes | Yes | Yes | Yes | Yes | Yes | No: NFC |  |

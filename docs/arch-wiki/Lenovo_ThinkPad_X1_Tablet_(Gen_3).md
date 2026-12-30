---
title: "Lenovo ThinkPad X1 Tablet (Gen 3)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X1_Tablet_(Gen_3)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo", "Tablet PCs"]
revision: 845941
updated: "2025-09-01"
---

# Lenovo ThinkPad X1 Tablet (Gen 3)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Touchscreen |  | Yes |
| TrackPoint |  | Yes |
| Keyboard | `17ef:60b5` | Yes |
| Video | `8086:1616` | Yes |
| Webcam | `04f2:b5f4` | Yes |
| Ethernet |  | Untested |
| Bluetooth | `8087:0a2a` | Yes |
| Audio | `8086:160c` | Yes |
| Wi-Fi | `8087:0a2b` | Yes |
| Mobile broadband | `1199:9079` | Yes |
| Fingerprint Reader |  | No |
| Back camera |  | No |

The Lenovo ThinkPad X1 Tablet (Gen 3) is the third iteration of Lenovos business 2-in-1 device, close to the X1 series. It 13 inch display has a resolution of 3000x2000 pixels, it comes with two webcams and optionally with a pen. The keyboard has a touchpad and a trackpoint, is fully detachable and has no internal battery.[\[1\]](https://psref.lenovo.com/syspool/Sys/PDF/Think_Tablets/ThinkPad_X1_Tablet_3rd_Gen/ThinkPad_X1_Tablet_3rd_Gen_Spec.pdf)

## Mobile broadband

If you have trouble with the ES7345 set the following [kernel module parameter](Kernel_module.md#setting-module-options) and reboot:[\[2\]](https://forums.linuxmint.com/viewtopic.php?f=239&t=262003&p=1416825#p1416825) `cdc_ncm prefer_mbim=Y`

## See also

- [German article on Thinkwiki.de](https://thinkwiki.de/X1_Tablet_Gen_3)

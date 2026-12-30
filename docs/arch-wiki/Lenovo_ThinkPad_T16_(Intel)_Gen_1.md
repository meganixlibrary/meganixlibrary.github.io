---
title: "Lenovo ThinkPad T16 (Intel) Gen 1"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_T16_(Intel)_Gen_1"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 850767
updated: "2025-10-26"
---

# Lenovo ThinkPad T16 (Intel) Gen 1

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `04F3:320B` | Yes |
| TrackPoint | `0002:000a` | Yes |
| GPU (Intel) | `8086:4626` | Yes |
| Webcam | `30c9:0050` | Yes |
| Bluetooth | `8087:0033` | Yes |
| Audio | `8086:51c8` | Yes |
| Wi-Fi | `8086:51f0` | Yes |
| Ethernet | `8086:1a1f` | Yes |
| Mobile broadband |  | Untested |
| Fingerprint reader | `06cb:00f9` | Yes |

To ensure you have this version, [install](Help/Reading.md#installation-of-packages) the package [dmidecode](https://archlinux.org/packages/?name=dmidecode) and run:

`# dmidecode -s system-version`
```
ThinkPad T16 Gen 1
```

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

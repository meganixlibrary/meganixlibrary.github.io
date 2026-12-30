---
title: "Dell XPS 17 (L702x)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_XPS_17_(L702x)"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 845585
updated: "2025-08-29"
---

# Dell XPS 17 (L702x)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (Intel) | `8086:0116` | Yes |
| GPU (Intel) | `8086:0126` | Yes |
| GPU (NVIDIA) | `10de:0dcd` | Yes |
| GPU (NVIDIA) | `10de:0dd6` | Yes |
| GPU (NVIDIA) | `10de:1246` | Yes |
| GPU (NVIDIA) | `10de:124d` | Yes |
| Audio | `8086:1c20` | Yes |
| Ethernet | `10ec:8168` | Yes |
| Wi-Fi | `8086:0083` | Yes |
| Wi-Fi | `8086:008a` | Yes |
| Wi-Fi | `8086:0091` | Yes |
| Wi-Fi | `8086:08b1` | Yes |
| Wi-Fi | `8086:422c` | Yes |
| Bluetooth | `8086:0189` | Yes |
| Bluetooth | `8087:07dc` | Yes |
| Webcam | `0408:1802` | Yes |
| Webcam | `0408:2fb1` | Yes |
| SD card reader | `197b:2392` | Yes |

This page is about Dell XPS l702x hardware configuration.

## Card reader

With a card inside a card reader:

```
# echo 1 > /sys/bus/pci/rescan
```

The command is not needed until the next start of the machine.

## Special touch keys

Only two keys can be remaped to use on DE, second and third touch keys.

Touchkeys Scancodes:

```
0xDB # First touch key, Dell apparently uses a key sequence here where 0xDB is a modifer, 0x2D stands for the touch key and 0x19 for the monitor toggle
0x85 # Second touch key
0x84 # Third touch key
```

One method to remap it is as [systemd](Systemd.md) service:

`/etc/systemd/system/multi-user.target.wants/setsecondkey.service`
```
[Unit]
Description=Setkeycode Second Key

[Service]
Type=oneshot
ExecStart=/usr/bin/setkeycodes 0x85 202

[Install]
WantedBy=multi-user.target
```

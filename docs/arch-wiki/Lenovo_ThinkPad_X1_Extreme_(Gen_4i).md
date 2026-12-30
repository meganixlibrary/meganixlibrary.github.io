---
title: "Lenovo ThinkPad X1 Extreme (Gen 4i)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X1_Extreme_(Gen_4i)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831154
updated: "2025-04-05"
---

# Lenovo ThinkPad X1 Extreme (Gen 4i)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `04f3:3197` | Yes |
| GPU (Intel) | `8086:9a60` | Yes |
| GPU (NVIDIA) | `10de:249c` | Yes |
| Webcam | `13d3:5271` | Yes |
| Bluetooth | `8087:0032` | Yes |
| SD-card reader | `10ec:525a` | Yes |
| Touch Screen | `056a:52a3` | Yes |
| Audio | `8086:51c8` | Yes |
| Wi-Fi | `8086:2725` | Yes |
| Fingerprint reader | `06cb:00f9` | Yes |

To ensure you have this version, [install](Help/Reading.md#installation-of-packages) the package [dmidecode](https://archlinux.org/packages/?name=dmidecode) and run:

`# dmidecode -s system-version`
```
ThinkPad X1 Extreme Gen 4i
```

## Audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) in order for the soundcard to work.

## Fingerprint Sensor

Works fine, the packages [fprintd](https://archlinux.org/packages/?name=fprintd) and [libfprint](https://archlinux.org/packages/?name=libfprint) are required.

## Suspend

For suspend to work properly, you must go to *Config > Power > Sleep state*, and set to `Linux S3`.

> **Note:** Under `System Firmware 0.1.19` The sleep state `Windows and Linux` does not seem to be fully effective. For instance, if you close the lid of the laptop while the fans are running the fans will continue to run even though the CPU suspends.

## Video

If you want Nouveau and Wayland to work, you must set *Config > Display > Graphics Device* to `Discrete Graphics`. Unfortunately this will make the laptop very hot and consume lots of power! Also, sometimes the graphics get glitchy.

Following [PRIME#Open-source drivers](PRIME.md#open-source-drivers) did not work for the author in X11. Following [PRIME#Closed-source drivers](PRIME.md) works fine.

Either way, consider installing [zcfan](https://aur.archlinux.org/packages/zcfan/) (AUR) or [thinkfan](https://aur.archlinux.org/packages/thinkfan/) (AUR).

### KMS

If you use the closed source NVIDIA driver, see [NVIDIA#Early loading](NVIDIA.md#early-loading).

## Touchpad

Touchpad might not be recognized when `acpi_osi=Linux` is set.

## Wi-Fi

If you found Wi-Fi is slow when enabling power save mode for iwlwifi, try switch to use [iwd](Iwd.md) and optionally setup iwd as backend for NM [NetworkManager](NetworkManager/tips-and-tricks.md#using-iwd-as-the-wi-fi-backend).

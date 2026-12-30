---
title: "Lenovo Thinkpad P17 (Gen 2)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_Thinkpad_P17_(Gen_2)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831082
updated: "2025-04-05"
---

# Lenovo Thinkpad P17 (Gen 2)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU (Intel) | `8086:9a60` | Yes |
| GPU (NVIDIA) | `10de:25b8` | Yes |
| Webcam | `04f2:b6be` | Yes |
| Ethernet | `8086:15f3` | Yes |
| Bluetooth | `8086:2725` | Yes |
| SD-card reader | `8086:43bf` | Yes |
| Audio | `8086:43c8` | Yes |
| Wi-Fi | `8086:2725` | Yes |
| Fingerprint reader | `06cb:00bd` | Yes |
| TPM |  | Untested |

## Installation

In the UEFI setup, turn off "OS-Optimized defaults" and "[Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md)".

## Accessibility

> **This article or section needs expansion.** **Reason:** This section needs to be more descriptive (e.g. what key(s) to access the UEFI, can switching to text mode be done blindly and if so how, etc...). (Discuss in [Talk:Lenovo Thinkpad P17 (Gen 2)](https://wiki.archlinux.org/title/Talk:Lenovo_Thinkpad_P17_%28Gen_2%29))

There is an option to change the UEFI from GUI mode to text mode, which may be useful.

## Audio

Install [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) to support the audio card.

## Video

The nouveau kernel module is used by default, but is unusable. Install the proprietary [NVIDIA](NVIDIA.md) driver. See [NVIDIA Optimus](NVIDIA_Optimus.md) for setup details. Note that the video output ports are hardwired to the NVIDIA GPU.

## Wi-Fi

If the Intel AX210 Wi-Fi card is slow, write `options iwlwifi 11n_disable=8 power_save=0` to `/etc/modprobe.d/iwlwifi.conf`.

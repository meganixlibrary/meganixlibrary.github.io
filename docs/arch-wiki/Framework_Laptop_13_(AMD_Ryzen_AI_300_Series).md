---
title: "Framework Laptop 13 (AMD Ryzen AI 300 Series)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Framework_Laptop_13_(AMD_Ryzen_AI_300_Series)"
license: "GFDL-1.3-or-later"
categories: ["Framework"]
revision: 882101
updated: "2026-07-22"
---

# Framework Laptop 13 (AMD Ryzen AI 300 Series)

> **This article or section needs expansion.** **Reason:** This page is under construction - read [Framework Laptop 13](Framework_Laptop_13.md) for the time being (Discuss in [Talk:Framework_Laptop_13#Page_per_mainboard](https://wiki.archlinux.org/title/Talk:Framework_Laptop_13#Page_per_mainboard))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `1002:150e` | Yes |
| Wi-Fi | `14c3:0717` | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| Webcam (2nd Gen) | `32ac:001c` | Yes |
| Fingerprint reader | `27c6:609c` | [Yes](Framework_Laptop_13_(AMD_Ryzen_AI_300_Series).md#fingerprint-reader) |
| Bluetooth | `0e8d:0717` | Yes |
| TPM |  | [Yes](Framework_Laptop_13_(AMD_Ryzen_AI_300_Series).md#tpm) |
| Ambient light sensor |  | Yes |

This article covers the installation and configuration of Arch Linux on a Framework Laptop 13 with a AMD Ryzen AI 300 Series mainboard.

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## Installation

It is highly recommended to use the latest stable kernel ([linux](https://archlinux.org/packages/?name=linux)) as [linux-lts](https://archlinux.org/packages/?name=linux-lts) does not yet include patches for the Strix Point, Krackan Point APU and Zen 5 platform that improve stability, power efficiency and performance.

> **Note:** Ensure you have [linux-firmware](https://archlinux.org/packages/?name=linux-firmware) installed, as pointed out by [Installation guide#Install essential packages](https://wiki.archlinux.org/title/Installation_guide#Install_essential_packages) before reporting hardware issues on the Arch bug tracker or Framework Community boards. It is an optional dependency of [linux](https://archlinux.org/packages/?name=linux) and does not automatically get installed as part of [base](https://archlinux.org/packages/?name=base). Without it, much of the hardware will be detected but may not be fully functional. You will see firmware loading issues in the [journal](Systemd/Journal.md).

## Fingerprint reader

Install [fprint](Fprint.md) to enable fingerprint authentication. You will need to upgrade the fingerprint reader firmware following the article on the [Framework knowledgebase](https://knowledgebase.frame.work/en_us/updating-fingerprint-reader-firmware-on-linux-for-13th-gen-and-amd-ryzen-7040-series-laptops-HJrvxv_za) if your reader isn't recognised.

## TPM

The firmware TPM works for LUKS2 auto-unlock via [systemd-cryptenroll](Systemd-cryptenroll.md) with the `sd-encrypt` [mkinitcpio](Mkinitcpio.md) hook (tested with BIOS 04.02). Keep a passphrase keyslot enrolled as a fallback, since a firmware update can invalidate the TPM enrollment; see [Trusted Platform Module](Trusted_Platform_Module.md).

## See also

- [ArchWiki vendor page](Laptop/Framework.md)
- [Framework Linux forum](https://community.frame.work/c/framework-laptop/linux/91)

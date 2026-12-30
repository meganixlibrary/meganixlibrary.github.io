---
title: "TUXEDO Aura 15"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/TUXEDO_Aura_15"
license: "GFDL-1.3-or-later"
categories: ["TUXEDO"]
revision: 845624
updated: "2025-08-29"
---

# TUXEDO Aura 15

> **This article or section is a candidate for merging with [Clevo NL51RU](Clevo_NL51RU.md).** **Notes:** This should be the same hardware so we might no need two pages. (Discuss in [Talk:TUXEDO Aura 15#TUXEDO Aura 15#Please don't merge into Clevo page](https://wiki.archlinux.org/title/Talk:TUXEDO_Aura_15#TUXEDO_Aura_15%23Please_don't_merge_into_Clevo_page))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Video | `1002:1636` | Yes |
| Ethernet | `10ec:8168` | Yes |
| Card Reader | `1217:8621` | Yes |
| Wi-Fi | `8086:2723` | Yes |
| Mobile broadband |  | Untested |
| Bluetooth | `8087:0029` | Yes |
| Audio | `1002:1637` | Yes |
| Touchpad |  | Yes |
| Webcam | `5986:9102` | Yes |
| Function keys |  | Yes |
| Fingerprint sensor | `04f3:0c63` | Yes |

## Keyboard

To control the RGB keyboard and improve function keys functionality, install [tuxedo-drivers-dkms](https://aur.archlinux.org/packages/tuxedo-drivers-dkms/) (AUR).

## Power management

See [TUXEDO InfinityBook Pro 15v4#TUXEDO Control Center](TUXEDO_InfinityBook_Pro_15v4.md#tuxedo-control-center).

## Video

The Aura 15 uses an AMD Radeon RX Vega graphics chip with GCN5 GPU architecture, hence [xf86-video-amdgpu](https://archlinux.org/packages/?name=xf86-video-amdgpu) should be the correct video driver.

## Fingerprint scanner

> **Warning:** The following is probably insecure, even if in practice the false positive rate is extremely low.

Using a [modified libfprint](https://github.com/michaelb/libfprint-elan0c63-insecure), it is possible to use `fprintd` as authentication agent alongside PAM just like with regular [libfprint](https://archlinux.org/packages/?name=libfprint). The patch brings changes that improve the (previously catastrophic) false negative rate, making the fingerprint scanner actually usable and convenient.

---
title: "Panasonic CF-SZ5"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Panasonic_CF-SZ5"
license: "GFDL-1.3-or-later"
categories: ["Panasonic"]
revision: 845618
updated: "2025-08-29"
---

# Panasonic CF-SZ5

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | PS/2 | Partial |
| GPU | `8086:1916` | Yes |
| Webcam | `5986:054c` | Yes |
| Infrared Camera |  | Untested |
| Ethernet | `8086:156f` | Yes |
| Bluetooth | `8087:0a2b` | Yes |
| Card reader | `1217:8520` | Yes |
| Audio | `8086:9d70` | Yes |
| Wi-Fi | `8086:24f3` | Yes |
| Fingerprint reader |  | Untested |
| TPM |  | Yes |
| Light sensor |  | Untested |

## Accessibility

> **Note:** The BIOS menus defaults to Japanese, pressing `Enter` followed by `Up` then `Up` then `Enter` immediately after entering setup changes the language to English.

The BIOS setup and battery calibration utility have a standard text based UI, only the keyboard is required to interact with both programs. The menus should be easy to OCR. The `Esc` or `Del` key can be used to enter BIOS setup, and `F9` can be used to enter the built-in battery calibration utility.

- To restore factory default settings, press `F9` in BIOS setup.
- To save changes and reboot, press `F10` in BIOS setup.

## Firmware

[fwupd](Fwupd.md) detects the device, but fails to provide any firmware updates. Firmware updates for [BIOS](https://faq.askpc.panasonic.co.jp/faq/docs/005106?no=4&p1=103&p2=103106&p3=103106358&score=1.0&sri=7730298&trn_org=2), [ME](https://faq.askpc.panasonic.co.jp/faq/docs/005271?no=3&p1=103&p2=103106&p3=103106358&score=1.0&sri=7730298&trn_org=2) and [EC](https://faq.askpc.panasonic.co.jp/faq/docs/004526?no=7&p1=103&p2=103106&p3=103106358&score=1.0&sri=7730298&trn_org=2) can be downloaded from Panasonic's official website.

> **Note:** The firmware can only be flashed under windows, a [dual boot with Windows](Dual_boot_with_Windows.md) can be used to update the firmware.

## Battery

Battery can be swapped while the system is connected to external power and in sleep state without causing the system to lose power. ECO mode state (80% Charging restriction to preserve battery life) will persist across reboots and in Linux if toggled on in the *Panasonic PC Settings Utility* under Windows.

## Touchpad

See [Panasonic CF-SV9#Touchpad](Panasonic_CF-SV9.md#touchpad).

## TPM

> **Warning:** Do this at your own risk - if done improperly you may permanently "brick" your laptop. This procedure is only required if systemd integration is desired.

CF-SZ5 has a `SLB9660VQ1.2` TPM 1.2 onboard, which can be unofficially upgraded to support TPM 2.0 for better integrations with systemd. BIOS version V3xxL25 and later have built in TPM 2.0 support and is able to interact with the TPM upon upgrade. A firmware upgrade tool from Supermicro can be used to perform the upgrade. [A detailed blog post](https://silvenga.com/upgrading-firmware-infineon-tpm/) provides instructions to perform an Infineon TPM upgrade.

## See also

- [Panasonic CF-SV9](Panasonic_CF-SV9.md)

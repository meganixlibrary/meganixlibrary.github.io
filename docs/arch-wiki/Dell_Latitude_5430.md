---
title: "Dell Latitude 5430"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_Latitude_5430"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 857808
updated: "2025-12-20"
---

# Dell Latitude 5430

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Ethernet |  | Yes |
| Wireless |  | Yes |
| Bluetooth |  | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| Camera |  | Yes |
| Fingerprint reader |  | Yes |
| Smartcard Reader |  | Yes |

## SmartCard reader

Works out-of-the-box with [ccid](https://archlinux.org/packages/?name=ccid) & [opensc](https://archlinux.org/packages/?name=opensc) . Read [Smartcards](Smartcards.md) for more info.

## NFC reader

Although it is detected by pc_scan, RF field is not present thus no signal is detected. For enabling the NFC, this python script is needed:

<https://github.com/jacekkow/controlvault2-nfc-enable>

[python](https://archlinux.org/packages/?name=python) and [python-pyusb](https://archlinux.org/packages/?name=python-pyusb) are needed.

## Fingerprint reader

[libfprint-2-tod1-broadcom](https://aur.archlinux.org/packages/libfprint-2-tod1-broadcom/) (AUR) is needed to enable the [fprint](Fprint.md).

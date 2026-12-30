---
title: "Lenovo IdeaPad 720s (AMD)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_IdeaPad_720s_(AMD)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 868386
updated: "2026-03-08"
---

# Lenovo IdeaPad 720s (AMD)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Audio |  | Yes |
| GPU |  | Yes |
| Wi-Fi |  | Yes |
| Bluetooth |  | Yes |
| Webcam |  | Yes |
| Touchpad |  | Yes |

The [Lenovo IdeaPad 720s (AMD)](https://www3.lenovo.com/us/en/laptops/ideapad/ideapad-700-series/Ideapad-720S-13-AMD/p/88IP70S0929) is a laptop computer with a 13.3" screen, AMD Ryzen™ processor, webcam, microphone, audio in/out, 80211ac wireless card with Bluetooth 4.1, 1 USB 3.0 Type-C (DP & Power Delivery), 1 x USB 3.0 Type-C (DP), 2 USB3 ports, and a fingerprint reader.

## Installation

Before installing, disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) in the BIOS. You can access the BIOS by pressing `F2` at the Splash screen. The boot menu can also be accessed by pressing `F12`.

## Video

X works natively with a current [linux](https://archlinux.org/packages/?name=linux) and [xf86-video-amdgpu](https://archlinux.org/packages/?name=xf86-video-amdgpu).

If you are having video issues with only the [xf86-video-amdgpu](https://archlinux.org/packages/?name=xf86-video-amdgpu) installed, also install the AMD PRO package [amdgpu-pro-oglp](https://aur.archlinux.org/packages/amdgpu-pro-oglp/) (AUR). See [AMDGPU](AMDGPU.md)

## Wireless

The [rtl8821ce-dkms-git](https://aur.archlinux.org/packages/rtl8821ce-dkms-git/) (AUR) wireless driver is required in order for Wi-Fi and Bluetooth to work.

Sometimes upon reboot, rfkill may block wireless communications. To unblock, run : `rfkill unblock all`.

Active bluetooth may lock up the PC on lid close/suspend, then `rfkill block bluetooth`.

## Function keys

No dedicated keys. The `Fn` functions on the `F1` to `F12` keys are correctly recognized by X11 and work out of the box (Touchpad on/off etc.). The default state can be inverted in the BIOS menu.

## ACPI annoyances

ttys get filled with massive amounts of ACPI complaints, and are unusable as such. Mitigate by passing the `pci=noaer` kernel commandline option.

## CPU soft lockup

The mwait cpu instruction can cause a CPU soft lockup.

To fix the issue, add `idle=nomwait` to kernel parameters.

## See also

- [Random Freeze on Ryzen 2500U using amdgpu driver](https://bugzilla.redhat.com/show_bug.cgi?id=1562530)

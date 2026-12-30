---
title: "Lenovo ThinkPad T14s (AMD) Gen 6"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_T14s_(AMD)_Gen_6"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 868397
updated: "2026-03-08"
---

# Lenovo ThinkPad T14s (AMD) Gen 6

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Audio | `1022:15e3` | Yes |
| Bluetooth | `0489:e0fc` | Yes |
| Fingerprint reader | `27c6:6594` | Yes |
| GPU | `1002:150e` | Yes |
| Touchpad |  | Yes |
| TrackPoint |  | Yes |
| WWAN (5G) | `1eac:1007` | Yes |
| Webcam | `30c9:00cd` | Yes |
| Wi-Fi | `17cb:1107` | Yes |

## Installation

Wi-Fi does work during installation, although connectivity issues have been observed on 5 GHz Wi-Fi channels. Consider using 2.4 GHz in that case.

## Fan / Thermal management

The default thermal management leads to the fan almost always running (seems to be a common issue as also [being mentioned in a review](https://www.notebookcheck.net/Lenovo-ThinkPad-T14s-Gen-6-laptop-review-The-AMD-version-returns-with-the-Ryzen-AI-7-Pro-360.923414.0.html#c12324992)).

The good news is that the devices are supported by thinkfan, so this can be mitigated. See [Fan speed control](Fan_speed_control.md).

## WWAN

This Thinkpad model seems to use the same WWAN modules as the [Lenovo ThinkPad X1 Carbon (Gen 12)](Lenovo_ThinkPad_X1_Carbon_(Gen_12).md). Following instructions on that wiki page works for the 5G module with identifier `1eac:1007`.

## Accessibility

The BIOS has a newer graphical user interface with pointer navigation. It is still readable and can be navigated with the keyboard. A user manual with explanations is available, see [#See also](Lenovo_ThinkPad_T14s_(AMD)_Gen_6.md#see-also).

## See also

- [Lenovo Guides & Manuals](https://pcsupport.lenovo.com/gb/en/products/laptops-and-netbooks/thinkpad-t-series-laptops/thinkpad-t14s-gen-6-type-21m1-21m2/document-userguide/doc_userguide)

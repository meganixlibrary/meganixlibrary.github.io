---
title: "Lenovo ThinkPad T495s"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_T495s"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 861776
updated: "2026-01-17"
---

# Lenovo ThinkPad T495s

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Ethernet | `10ec:8168` | Untested |
| Wi-Fi | `8086:2526` | Yes |
| Audio |  | Yes |
| TrackPoint |  | Yes |
| Touchpad |  | Yes |
| Webcam | `13d3:56ba` | Yes |
| Fingerprint reader | `06cb:00bd` | Yes |
| Mobile broadband |  | Untested |
| Bluetooth | `8087:0025` | Yes |
| Smartcard Reader | `058f:9540` | Yes |

This article covers the installation and configuration of Arch Linux on a Lenovo T495s laptop.

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## Fingerprint reader

The fingerprint reader works: use [fwupd](Fwupd.md) to install the latest firmware for "Synaptics Prometheus Fingerprint Reader".

[fprint](Fprint.md) has more details on how to setup the fingerprint, for [PAM](PAM.md)-based authentication for example.

## Backlight

Backlight works correctly by manipulating the values, between 0-255, inside `/sys/class/backlight/amdgpu_bl0/brightness` or using a backlight managing utility.

`systemd-backlight@backlight:acpi_video0.service` requires [masking](Systemd.md#using-units) as it seems to be triggered and fails on boot.

## Firmware

Although the [fwupd](Fwupd.md) utility works to update some of the components, Lenovo does not support BIOS updates for the T495s yet. A BIOS update Bootable CD iso that is OS agnostic may be downloaded from Lenovo support[\[1\]](https://pcsupport.lenovo.com/).

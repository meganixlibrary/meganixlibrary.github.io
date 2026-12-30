---
title: "Unified Extensible Firmware Interface/Secure Boot: Protecting Secure Boot"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Unified_Extensible_Firmware_Interface/Secure_Boot#Protecting_Secure_Boot"
license: "GFDL-1.3-or-later"
aliases: ["Secure Boot"]
categories: ["Boot process"]
revision: 888685
updated: "2026-10-25"
part_of: "Unified_Extensible_Firmware_Interface/Secure_Boot.md"
---

# Unified Extensible Firmware Interface/Secure Boot: Protecting Secure Boot

The only way to prevent anyone with physical access from disabling Secure Boot is to protect the firmware settings with a password. Most UEFI firmwares provide such a feature, usually listed under the "Security" section in the firmware settings.

Consider enabling [kernel lockdown mode](../../Security/kernel-hardening.md#kernel-lockdown-mode). See [\[11\]](https://stackoverflow.com/a/60104165).

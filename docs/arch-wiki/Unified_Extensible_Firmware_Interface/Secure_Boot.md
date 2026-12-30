---
title: "Unified Extensible Firmware Interface/Secure Boot"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Unified_Extensible_Firmware_Interface/Secure_Boot"
license: "GFDL-1.3-or-later"
aliases: ["Secure Boot"]
categories: ["Boot process"]
revision: 888685
updated: "2026-10-25"
---

# Unified Extensible Firmware Interface/Secure Boot

**Related articles**

- [Arch boot process](../Arch_boot_process.md)
- [Security](../Security.md)

[Secure Boot](https://en.wikipedia.org/wiki/Unified_Extensible_Firmware_Interface#Secure_Boot) is a security feature found in the [UEFI](../Unified_Extensible_Firmware_Interface.md) standard, designed to add a layer of protection to the [pre-boot process](../Arch_boot_process.md): by maintaining a cryptographically signed list of binaries authorized or forbidden to run at boot, it helps in improving the confidence that the machine core boot components (boot manager, kernel, initramfs) have not been tampered with.

As such it can be seen as a continuation or complement to the efforts in [securing](../Security.md) one's computing environment, reducing the attack surface that other software security solutions such as [system encryption](../Dm-crypt/Encrypting_an_entire_system.md) cannot easily [cover](../Dm-crypt/Encrypting_an_entire_system/encrypted-boot-partition-grub.md), while being totally distinct and not dependent on them. Secure Boot just stands on its own as a component of current security practices, with its own set of pros and [cons](https://en.wikipedia.org/wiki/Unified_Extensible_Firmware_Interface#Secure_Boot_2).

> **Note:** For a deeper overview about Secure Boot in Linux, see [Rodsbooks' Secure Boot](https://www.rodsbooks.com/efi-bootloaders/secureboot.html) article and [other online resources](Secure_Boot/see-also.md). This article focuses on how to set up Secure Boot in Arch Linux.

## Parts of this page

- [Checking Secure Boot status](Secure_Boot/checking-secure-boot-status.md)
- [Booting an installation medium](Secure_Boot/booting-an-installation-medium.md)
- [Implementing Secure Boot](Secure_Boot/implementing-secure-boot.md)
- [Protecting Secure Boot](Secure_Boot/protecting-secure-boot.md)
- [Tips and tricks](Secure_Boot/tips-and-tricks.md)
- [See also](Secure_Boot/see-also.md)

---
title: "Unified Extensible Firmware Interface/Secure Boot: Booting an installation medium"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Unified_Extensible_Firmware_Interface/Secure_Boot#Booting_an_installation_medium"
license: "GFDL-1.3-or-later"
aliases: ["Secure Boot"]
categories: ["Boot process"]
revision: 888685
updated: "2026-10-25"
part_of: "Unified_Extensible_Firmware_Interface/Secure_Boot.md"
---

# Unified Extensible Firmware Interface/Secure Boot: Booting an installation medium

The official installation image does not support Secure Boot ([archlinux/archiso#69](https://gitlab.archlinux.org/archlinux/archiso/-/issues/69)). Secure Boot support was initially added in `archlinux-2013.07.01-dual.iso` and later removed in `archlinux-2016.06.01-dual.iso`. At that time *prebootloader* was replaced with [efitools](https://archlinux.org/packages/?name=efitools), even though the latter uses unsigned EFI binaries. There has been no support for Secure Boot in the official installation medium ever since.

In order to boot an installation medium in a Secure Boot system, you will need to either disable Secure Boot or modify the image in order to add a signed boot loader.

[Archboot](https://archboot.com) images provide a way to use secure boot on installation media.

## Disabling Secure Boot

The Secure Boot feature can be disabled via the UEFI firmware interface. How to access the firmware configuration is described in [#Before booting the OS](checking-secure-boot-status.md#before-booting-the-os).

If using a hotkey did not work and you can boot Windows, you can force a reboot into the firmware configuration in the following way (for Windows 10): *Settings > Update & Security > Recovery > Advanced startup (Restart now) > Troubleshoot > Advanced options > UEFI Firmware settings > restart*.

Note that some motherboards (this is the case in a Packard Bell laptop and recent Xiaomi laptops) only allow to disable secure boot if you have set an administrator password (that can be removed afterwards). See also [Rod Smith's Disabling Secure Boot](https://www.rodsbooks.com/efi-bootloaders/secureboot.html#disable).

## Repacking the installation image

See [#ISO repacking](tips-and-tricks.md#iso-repacking).

## Editing the installation medium

If you are using a [USB flash installation medium](../../USB_flash_installation_medium.md), then it is possible to manually edit the [EFI system partition](../../EFI_system_partition.md) on the medium to add support for Secure Boot.

Plug in the USB drive, then [mount](../../File_systems.md#mount-a-file-system) the partition:

```
# mount /dev/disk/by-label/ARCHISO_EFI /mnt
```

Then follow the instructions in [#Using a signed boot loader](implementing-secure-boot.md#using-a-signed-boot-loader) to install any signed boot loader. For example, to install [#PreLoader](implementing-secure-boot.md#preloader):

```
# mv /mnt/EFI/BOOT/BOOTx64.EFI /mnt/EFI/BOOT/loader.efi
# cp /usr/share/preloader-signed/PreLoader.efi /mnt/EFI/BOOT/BOOTx64.EFI
# cp /usr/share/preloader-signed/HashTool.efi /mnt/EFI/BOOT/HashTool.efi
```

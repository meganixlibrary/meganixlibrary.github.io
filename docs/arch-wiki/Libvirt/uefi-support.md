---
title: "libvirt: UEFI support"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libvirt#UEFI_support"
license: "GFDL-1.3-or-later"
aliases: ["Libvirtd"]
categories: ["Virtualization"]
revision: 887425
updated: "2026-10-09"
part_of: "Libvirt.md"
---

# libvirt: UEFI support

Libvirt can support [UEFI](../Unified_Extensible_Firmware_Interface.md) virtual machines through QEMU and [OVMF](https://github.com/tianocore/edk2).

[Install](../Help/Reading.md#installation-of-packages) the [edk2-ovmf](https://archlinux.org/packages/?name=edk2-ovmf) package.

> **Note:** As of November 16th 2025, [edk2-ovmf](https://archlinux.org/packages/?name=edk2-ovmf) `202505-1` or newer causes hanging on boot for many Linux distributions using [GRUB](../GRUB.md). See [QEMU/Troubleshooting#Linux guest boot hangs with GRUB in UEFI mode](../QEMU/Troubleshooting.md#linux-guest-boot-hangs-with-grub-in-uefi-mode) for workarounds.

[Restart](../Help/Reading.md#control-of-systemd-units) `libvirtd.service`.

Now you are ready to create a UEFI virtual machine. Create a new virtual machine through [virt-manager](../Virt-manager.md). When you get to the final page of the *New VM* wizard, do the following:

1. Click *Customize configuration before install*, then select *Finish*.
2. In the *Overview* screen, change the *Firmware* field to:
   - `UEFI x86_64: /usr/share/edk2/x64/OVMF_CODE.4m.fd` for x64 UEFI without Secure Boot support,
   - `UEFI x86_64: /usr/share/edk2/x64/OVMF_CODE.secboot.4m.fd` for x64 UEFI with Secure Boot support (without any pre-enrolled certificates).
3. Click *Apply*.
4. Click *Begin Installation*.

See [Fedora:Using UEFI with QEMU](https://fedoraproject.org/wiki/Using_UEFI_with_QEMU) for more information.

For enrolling keys, [virt-firmware](https://archlinux.org/packages/?name=virt-firmware) can be used, see [KVM#Secure Boot](../KVM.md#secure-boot).

---
title: "GRUB: GRUB removal"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GRUB#GRUB_removal"
license: "GFDL-1.3-or-later"
aliases: ["GRUB2", "Grub"]
categories: ["Boot loaders", "GNU"]
revision: 887250
updated: "2026-10-08"
part_of: "GRUB.md"
---

# GRUB: GRUB removal

## UEFI systems

Before removing *grub*, make sure that some other boot loader is installed and configured to take over.

`$ efibootmgr`
```
BootOrder: 0003,0001,0000,0002
Boot0000* Windows Boot Manager  HD(2,GPT,4dabbedf-191b-4432-bc09-8bcbd1d7dabf,0x109000,0x32000)/File(\EFI\Microsoft\Boot\bootmgfw.efi)
Boot0001* GRUB  HD(2,GPT,4dabbedf-191b-4432-bc09-8bcbd1d7dabf,0x109000,0x32000)/File(\EFI\GRUB\grubx64.efi)
Boot0002* Linux-Firmware-Updater        HD(2,GPT,5dabbedf-191b-4432-bc09-8bcbd1d7dabf,0x109000,0x32000)/File(\EFI\arch\fwupdx64.efi)
Boot0003* Linux Boot Manager    HD(2,GPT,4dabbedf-191b-4432-bc09-8bcbd1d7dabf,0x109000,0x32000)/File(\EFI\systemd\systemd-bootx64.efi)
```

If `BootOrder` has *grub* as the first entry, install another [boot loader](../Arch_boot_process.md#boot-loader) to put it in front, such as [systemd-boot](../Systemd-boot.md) above. *grub* can then be removed using its *bootnum*.

```
# efibootmgr --delete-bootnum -b 1
```

Also delete the `esp/EFI/grub` and `/boot/grub` directories.

## BIOS systems

To replace *grub* with any other BIOS boot loader, simply install them, which will overwrite the [MBR boot code](../Partitioning.md#master-boot-record-bootstrap-code).

`grub-install` creates the `/boot/grub` directory that needs to be removed manually. Though some users will want to keep it, should they want to install *grub* again.

After migrating to UEFI/GPT one may want to [remove the MBR boot code using dd](../Dd.md#remove-boot-loader).

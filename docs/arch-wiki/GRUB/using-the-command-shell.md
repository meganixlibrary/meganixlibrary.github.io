---
title: "GRUB: Using the command shell"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GRUB#Using_the_command_shell"
license: "GFDL-1.3-or-later"
aliases: ["GRUB2", "Grub"]
categories: ["Boot loaders", "GNU"]
revision: 887250
updated: "2026-10-08"
part_of: "GRUB.md"
---

# GRUB: Using the command shell

Since the MBR is too small to store all GRUB modules, only the menu and a few basic commands reside there. The majority of GRUB functionality remains in modules in `/boot/grub/`, which are inserted as needed. In error conditions (e.g. if the partition layout changes) GRUB may fail to boot. When this happens, a command shell may appear.

GRUB offers multiple shells/prompts. If there is a problem reading the menu but the [boot loader](../Arch_boot_process.md#boot-loader) is able to find the disk, you will likely be dropped to the "normal" shell:

```
grub>
```

If there is a more serious problem (e.g. GRUB cannot find required files), you may instead be dropped to the "rescue" shell:

```
grub rescue>
```

The rescue shell is a restricted subset of the normal shell, offering much less functionality. If dumped to the rescue shell, first try inserting the "normal" module, then starting the "normal" shell:

```
grub rescue> set prefix=(hdX,Y)/boot/grub
grub rescue> insmod (hdX,Y)/boot/grub/i386-pc/normal.mod
rescue:grub> normal
```

## Pager support

GRUB supports pager for reading commands that provide long output (like the `help` command). This works only in normal shell mode and not in rescue mode. To enable pager, in GRUB command shell type:

```
sh:grub> set pager=1
```

## Using the command shell environment to boot operating systems

```
grub>
```

The GRUB's command shell environment can be used to boot operating systems. A common scenario may be to boot Windows / Linux stored on a drive/partition via **chainloading**.

*Chainloading* means to load another boot-loader from the current one, ie, chain-loading.

The other [boot loader](../Arch_boot_process.md#boot-loader) may be embedded at the start of a partitioned disk (MBR), at the start of a partition or a partitionless disk (VBR), or as an EFI binary in the case of UEFI.

### Chainloading a partition's VBR

```
set root=(hdX,Y)
chainloader +1
boot
```

X=0,1,2... Y=1,2,3...

For example to chainload Windows stored in the first partition of the first hard disk,

```
set root=(hd0,1)
chainloader +1
boot
```

Similarly GRUB installed to a partition can be chainloaded.

### Chainloading a disk's MBR or a partitionless disk's VBR

```
set root=hdX
chainloader +1
boot
```

### Chainloading Windows/Linux installed in UEFI mode

```
insmod fat
set root=(hd0,gpt4)
chainloader /EFI/Microsoft/Boot/bootmgfw.efi
boot
```

`insmod fat` is used for loading the FAT file system module for accessing the Windows [boot loader](../Arch_boot_process.md#boot-loader) on the UEFI system partition. `(hd0,gpt4)` or `/dev/sda4` is the UEFI system partition in this example. The entry in the `chainloader` line specifies the path of the *.efi* file to be chain-loaded.

## Using the rescue console (normal loading)

See [#Using the command shell](using-the-command-shell.md) first. If unable to activate the standard shell, one possible solution is to boot using a live CD or some other rescue disk to correct configuration errors and reinstall GRUB. However, such a boot disk is not always available (nor necessary); the rescue console is surprisingly robust.

The available commands in GRUB rescue include `insmod`, `ls`, `set`, and `unset`. This example uses `set` and `insmod`. `set` modifies variables and `insmod` inserts new modules to add functionality.

Before starting, the user must know the location of their `/boot` partition (be it a separate partition, or a subdirectory under their root):

```
grub rescue> set prefix=(hdX,Y)/boot/grub
```

where `X` is the physical drive number and `Y` is the partition number.

> **Note:** With a separate boot partition, omit `/boot` from the path (i.e. type `set prefix=(hdX,Y)/grub`).

To expand console capabilities, insert the `linux` module:

```
grub rescue> insmod i386-pc/linux.mod
```

or simply

```
grub rescue> insmod linux
```

This introduces the `linux` and `initrd` commands, which should be familiar.

An example, booting Arch Linux:

```
set root=(hd0,5)
linux /boot/vmlinuz-linux root=/dev/sda5
initrd /boot/initramfs-linux.img
boot
```

With a separate boot partition (e.g. when using UEFI), again change the lines accordingly:

> **Note:** Since boot is a separate partition and not part of your root partition, you must address the boot partition manually, in the same way as for the prefix variable.

```
set root=(hd0,5)
linux (hdX,Y)/vmlinuz-linux root=/dev/sda6
initrd (hdX,Y)/initramfs-linux.img
boot
```

> **Note:** If you experienced `error: premature end of file /YOUR_KERNEL_NAME` during execution of `linux` command, you can try `linux16` instead.

After successfully booting the Arch Linux installation, users can correct `grub.cfg` as needed and then reinstall GRUB.

To reinstall GRUB and fix the problem completely, changing `/dev/sda` if needed. See [#Installation](uefi-systems.md#installation) for details.

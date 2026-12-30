---
title: "Moving an existing install into (or out of) a virtual machine"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Moving_an_existing_install_into_(or_out_of)_a_virtual_machine"
license: "GFDL-1.3-or-later"
categories: ["Installation process", "Virtualization"]
revision: 888968
updated: "2026-10-28"
---

# Moving an existing install into (or out of) a virtual machine

**Related articles**

- [QEMU](QEMU.md)
- [VirtualBox](VirtualBox.md)
- [VMware](VMware.md)
- [Migrate installation to new hardware](Migrate_installation_to_new_hardware.md)

This article describes how to transfer your current Arch Linux installation in or out of a virtual environment (i.e. QEMU, VirtualBox, VMware). A virtual machine uses different hardware, which needs to be addressed by re-generating the initramfs image and possibly adjusting the fstab – especially if it is an [SSD](Solid_state_drive.md).

## Moving out of a virtual machine

Moving out of a virtual environment is relatively easy.

### Set up a shared folder

Setting up a shared folder between the guest virtual machine and the host depends on the hypervisor you use. Please thus refer to their specific wiki page or manual.

If you do not already have an ext4 partition, see [File systems](File_systems.md).

> **The factual accuracy of this article or section is disputed.** **Reason:** Ext2Fsd 0.66 does not support extended attributes and ACL. (Discuss in [Talk:Moving an existing install into (or out of) a virtual machine#Ext2FSD is (probably) deprecated](https://wiki.archlinux.org/title/Talk:Moving_an_existing_install_into_%28or_out_of%29_a_virtual_machine#Ext2FSD_is_%28probably%29_deprecated))

If you are on Windows, install [Ext2Fsd](https://www.ext2fsd.com/) to be able to mount ext volumes.

### Transfer the system

From the virtual machine, open a terminal and [transfer](Rsync.md) the system:

```
# rsync -aAXHSv /* /path/to/shared/folder --exclude={/dev/*,/proc/*,/sys/*,/tmp/*,/run/*,/mnt/*,/media/*,/lost+found,/home/*/.gvfs}
```

This can also be done with [clonezilla boot disk](https://clonezilla.org/) or [dd](Dd.md#disk-cloning-and-restore) from a random Linux live-cd. If you are using Virtualbox you need to connect the target drive through USB (or SATA to USB cable) otherwise use an external USB drive to save the disk image (with dd or clonezilla).

### Chroot and reinstall the boot loader

Boot a "live" GNU/Linux distribution, mount the root partition and [chroot](Chroot.md) into it.

Reinstall your [boot loader](Arch_boot_process.md#boot-loader). Do not forget to update their configuration file.

> **Note:** You might be able to boot directly without reinstalling the boot loader. Try that before using a chroot. That way you could (possibly) reinstall the boot loader and regenerate the initramfs from a graphical environment.

### Adjust the fstab

Since your entire root tree has been transferred to a single partition, edit the [fstab](Fstab.md) file to reflect the right partition(s).

Check with the `blkid` command, since `lsblk` is not very useful inside a chroot.

### Re-generate the initramfs image

Because the hardware has changed, while you are still in the chroot, [regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation).

You will most likely need to set up the network, since the virtual machine was probably piggybacking on the host OS's network settings. See [Network configuration](Network_configuration.md).

## Moving into a virtual machine

Moving *into* a virtual environment takes a little more effort.

### Create the container

This will create a 32 GiB raw image:

```
# fallocate -l 32GiB -o 1024 /media/Backup/backup.img
```

> **The factual accuracy of this article or section is disputed.** **Reason:** `fdisk -l` now shows a `Sectors` column instead `Blocks`. Does the same affirmation apply? (Discuss in [Talk:Moving an existing install into (or out of) a virtual machine](https://wiki.archlinux.org/title/Talk:Moving_an_existing_install_into_%28or_out_of%29_a_virtual_machine))

If you want to create one the exact size of your root partition, run `fdisk -l` and use the value from the `Blocks` column for the `count=` parameter. Note that you will transfer your entire root tree, so that includes the `/boot` and `/home` folders. If you have any separate partitions for those, you need to take them into account when creating the container.

Partition the `/media/Backup/backup.img` file by running your favourite [partitioning tool](Partitioning.md#partitioning-tools). Create a partition table on it (e.g. `msdos`), choose the [partition scheme](Partitioning.md#partition-scheme) and create the partitions.

Now load the necessary module and mount it as a loopback device, on `/dev/loop5` (for example):

```
# modprobe loop
# losetup --partscan /dev/loop5 /media/Backup/backup.img
```

Then create a [file system](File_systems.md) on the partitions, which will appear as `/dev/loop5p1`, `/dev/loop5p2`, etc.

### Transfer the system

Mount the loopback device and [transfer](Rsync.md) the system:

> **Note:** If the container was saved somewhere other than `/mnt` or `/media`, do not forget to add it to the exclude list.

```
# mount --mkdir /dev/loop5p1 /mnt/Virtual
# rsync -aAXv /* /mnt/Virtual --exclude={/dev/*,/proc/*,/sys/*,/tmp/*,/run/*,/mnt/*,/media/*,/lost+found,/home/*/.gvfs}
```

### Convert the container to a compatible format

Choose the appropriate command depending on the desired virtual machine.

To convert into a [KVM](KVM.md) container, use [qemu-desktop](https://archlinux.org/packages/?name=qemu-desktop) with the following command line:

```
$ qemu-img convert -c -f raw -O qcow /media/backup.img /media/backup.qcow2
```

To convert into a [VirtualBox](VirtualBox.md) container, use [virtualbox](https://archlinux.org/packages/?name=virtualbox) with the following command line:

```
$ VBoxManage convertfromraw --format VDI /media/backup.img /media/backup.vdi
```

To convert into a [VMware](VMware.md) container, use *virtualbox* with the following command line:

```
$ VBoxManage convertfromraw --format VMDK /media/backup.img /media/backup.vmdk
```

### Chroot and reinstall the boot loader

Connect the container to the virtual machine and temporarily attach a Linux LiveCD (e.g. the latest Arch Linux ISO) to the virtual machine's virtual CD-ROM. Then start the virtual machine, boot the Linux LiveCD and [chroot](Chroot.md) into your container:

```
# mount /dev/sda1 /mnt
# arch-chroot -S /mnt
```

Reinstall the [boot loader](Arch_boot_process.md#boot-loader) and update its configuration file.

### Adjust the fstab

Since your entire root tree has been transferred to a single partition, edit the [fstab](Fstab.md) file. You may use the UUID or label if you want, but those are more useful in multi-drive, multi-partition configurations (to avoid confusions). For now, `/dev/sda1` for your entire system is just fine.

`/etc/fstab`
```
tmpfs                    /tmp      tmpfs     nodev,nosuid          0   0
/dev/sda1                /         ext4      defaults,noatime      0   1
```

### Disable any Xorg-related files

Having an `nvidia`, `nouveau`, `radeon`, `intel`, etc., entry in the `Device` section from one of the Xorg configuration files will prevent it from starting, since you will be using *emulated* hardware (including the video card). So it is recommended that you move/rename or delete the following:

```
# mv /etc/X11/xorg.conf /etc/X11/xorg.conf.bak
# mv /etc/X11/xorg.conf.d/10-monitor /etc/X11/xorg.conf.d/10-monitor.bak
```

### Re-generate the initramfs image

Because the hardware has changed, while you are still in the chroot, re-generate the initramfs image and do a proper shutdown:

```
# mkinitcpio -p linux
# exit
# umount -R /mnt
# poweroff
```

Finally, detach the LiveCD (the ISO file), so that you do not boot back into it, and start the virtual machine.

## Troubleshooting

### "mount: special device /dev/loop5p1 does not exist"

Use `losetup --partscan`, for example:

```
# losetup --partscan /dev/loop5 /media/Backup/backup.img
```

This should create device nodes for each partition you have created inside the loop device.

### "Waiting 10 seconds for device /dev/sda1; ERROR: Unable to find root device '/dev/sda1'"

```
Waiting 10 seconds for device /dev/sda1 ...
ERROR: Unable to find root device '/dev/sda1'.
You are being dropped to a recovery shell
    Type 'exit' to try and continue booting
sh: cannot access tty; job control turned off
[rootfs /]# _
```

It most likely means that you did not run `poweroff` like *you were instructed to*, and closed the virtual machine with the "close" button, which is the equivalent of a power outage. Now you need to regenerate your initramfs image. To do that, you can start the virtual machine using the Fallback entry. If you do not have a Fallback entry, press `Tab` (for Syslinux) or `e` (for GRUB) and rename it `initramfs-linux-fallback.img`. After it boots, open up a terminal and run:

```
# mkinitcpio -p linux
# poweroff
```

### "Missing operating system. FATAL: INT18: BOOT FAILURE"

- You either need to install or reinstall a boot loader. See [Arch boot process#Boot loader](Arch_boot_process.md#boot-loader).
- You are using a [Btrfs](Btrfs.md) filesystem with compression for `/boot`, for which [Syslinux](Syslinux.md) currently cannot boot from.
- The boot order from the BIOS or from the virtual machine's settings is not properly set up. Make sure that the drive containing the boot loader is the first one to boot.

### I am asked for the root password, for maintenance

```
:: Checking Filesystems                        [BUSY]
fsck.ext4: Unable to resolve '...'
```

This means that you forgot to add the drive's UUID, label or device name in `/etc/fstab`. The UUID is different every time you format it (or in this case, create one from scratch), and they likely do not match. Check with `blkid`.

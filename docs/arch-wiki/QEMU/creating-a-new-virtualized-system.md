---
title: "QEMU: Creating a new virtualized system"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#Creating_a_new_virtualized_system"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: Creating a new virtualized system

## Creating a hard disk image

> **The factual accuracy of this article or section is disputed.** **Reason:** If I get the man page right the raw format only allocates the full size if the filesystem does not support "holes" or it is explicitly told to preallocate. See [qemu-img(1) § NOTES](https://man.archlinux.org/man/qemu-img.1#NOTES). (Discuss in [Talk:QEMU](https://wiki.archlinux.org/title/Talk:QEMU))

> **Tip:** See [Wikibooks:QEMU/Images](https://en.wikibooks.org/wiki/QEMU/Images) for more information on QEMU images.

To run QEMU you will need a hard disk image, unless you are booting a live system from CD-ROM or the network (and not doing so to install an operating system to a hard disk image). A hard disk image is a file which stores the contents of the emulated hard disk.

A hard disk image can be *raw*, so that it is literally byte-by-byte the same as what the guest sees, and will always use the full capacity of the guest hard drive on the host. This method provides the least I/O overhead, but can waste a lot of space, as not-used space on the guest cannot be used on the host.

Alternatively, the hard disk image can be in a format such as *qcow2* which only allocates space to the image file when the guest operating system actually writes to those sectors on its virtual hard disk. The image appears as the full size to the guest operating system, even though it may take up only a very small amount of space on the host system. This image format also supports QEMU snapshotting functionality (see [#Creating and managing snapshots via the monitor console](qemu-monitor.md#creating-and-managing-snapshots-via-the-monitor-console) for details). However, using this format instead of *raw* will likely affect performance.

QEMU provides the `qemu-img` command to create hard disk images. For example to create a 4 GiB image in the *raw* format:

```
$ qemu-img create -f raw image_file 4G
```

You may use `-f qcow2` to create a *qcow2* disk instead.

> **Note:** You can also simply create a *raw* image by creating a file of the needed size using [dd](../Dd.md) or [fallocate(1)](https://man.archlinux.org/man/fallocate.1).

> **Warning:** If you store the hard disk images on a [Btrfs](../Btrfs.md) file system, you should consider disabling [Copy-on-Write](../Btrfs/configuring-the-file-system.md#copy-on-write-cow) for the directory before creating any images. Can be specified in the option *nocow* for the qcow2 format when creating image:
> ```
> $ qemu-img create -f qcow2 image_file -o nocow=on 4G
> ```

### Overlay storage images

You can create a storage image once (the 'backing' image) and have QEMU keep mutations to this image in an overlay image. This allows you to revert to a previous state of this storage image. You could revert by creating a new overlay image at the time you wish to revert, based on the original backing image.

To create an overlay image, issue a command like:

```
$ qemu-img create -o backing_file=img1.raw,backing_fmt=raw -f qcow2 img1.cow
```

After that you can run your QEMU virtual machine as usual (see [#Running a virtualized system](running-a-virtualized-system.md)):

```
$ qemu-system-x86_64 img1.cow
```

The backing image will then be left intact and mutations to this storage will be recorded in the overlay image file.

When the path to the backing image changes, repair is required.

> **Warning:** The backing image's absolute filesystem path is stored in the (binary) overlay image file. Changing the backing image's path requires some effort.

Make sure that the original backing image's path still leads to this image. If necessary, make a symbolic link at the original path to the new path. Then issue a command like:

```
$ qemu-img rebase -b /new/img1.raw /new/img1.cow
```

At your discretion, you may alternatively perform an 'unsafe' rebase where the old path to the backing image is not checked:

```
$ qemu-img rebase -u -b /new/img1.raw /new/img1.cow
```

### Resizing an image

> **Warning:** Resizing an image containing an NTFS boot file system could make the operating system installed on it unbootable. It is recommended to create a backup first.

The `qemu-img` executable has the `resize` option, which enables easy resizing of a hard drive image. It works for both *raw* and *qcow2*. For example, to increase image space by 10 GiB, run:

```
$ qemu-img resize disk_image +10G
```

After enlarging the disk image, you must use file system and partitioning tools inside the virtual machine to actually begin using the new space.

#### Shrinking an image

When shrinking a disk image, you must first reduce the allocated file systems and partition sizes using the file system and partitioning tools inside the virtual machine and then shrink the disk image accordingly. For a Windows guest, this can be performed from the "create and format hard disk partitions" control panel.

> **Warning:** Proceeding to shrink the disk image without reducing the guest partition sizes will result in data loss.

Then, to decrease image space by 10 GiB, run:

```
$ qemu-img resize --shrink disk_image -10G
```

### Converting an image

You can convert an image to other formats using `qemu-img convert`. This example shows how to convert a *raw* image to *qcow2*:

```
$ qemu-img convert -f raw -O qcow2 input.img output.qcow2
```

This will not remove the original input file.

## Preparing the installation media

To install an operating system into your disk image, you need the installation medium (e.g. optical disc, USB-drive, or ISO image) for the operating system. The installation medium should not be mounted because QEMU accesses the media directly.

> **Tip:** If using an optical disc, it is a good idea to first dump the media to a file because this both improves performance and does not require you to have direct access to the devices (that is, you can run QEMU as a regular user without having to change access permissions on the media's device file). For example, if the CD-ROM device node is named `/dev/cdrom`, you can dump it to a file with the command:
> ```
> $ dd if=/dev/cdrom of=cd_image.iso bs=4k
> ```

## Installing the operating system

This is the first time you will need to start the emulator. To install the operating system on the disk image, you must attach both the disk image and the installation media to the virtual machine, and have it boot from the installation media.

For example on i386 guests, to install from a bootable ISO file as CD-ROM and a raw disk image:

```
$ qemu-system-x86_64 -cdrom iso_image -boot order=d -drive file=disk_image,format=raw
```

See [qemu(1)](https://man.archlinux.org/man/qemu.1) for more information about loading other media types (such as floppy, disk images or physical drives) and [#Running a virtualized system](running-a-virtualized-system.md) for other useful options.

After the operating system has finished installing, the QEMU image can be booted directly (see [#Running a virtualized system](running-a-virtualized-system.md)).

> **Note:** By default only 128 MiB of memory is assigned to the machine. The amount of memory can be adjusted with the `-m` switch, for example `-m 512M` or `-m 2G`.

> **Tip:**
> - Instead of specifying `-boot order=x`, some users may feel more comfortable using a boot menu: `-boot menu=on`, at least during configuration and experimentation.
> - When running QEMU in headless mode, it starts a local VNC server on port 5900 per default. You can use [TigerVNC](../TigerVNC.md) to connect to the guest OS: `vncviewer :5900`
> - If you need to replace floppies or CDs as part of the installation process, you can use the QEMU machine monitor (press `Ctrl+Alt+2` in the virtual machine's window) to remove and attach storage devices to a virtual machine. Type `info block` to see the block devices, and use the `change` command to swap out a device. Press `Ctrl+Alt+1` to go back to the virtual machine.

## Pre-made virtual machine images

In many cases, it is not necessary or desired to manually install your own operating system, for instance in a cloud environment. Luckily, many pre-made images are available for download from different providers.

For Arch Linux, the official [arch-boxes](https://gitlab.archlinux.org/archlinux/arch-boxes) project provides [weekly image releases](https://gitlab.archlinux.org/archlinux/arch-boxes/-/packages).

There are similar images available for [Fedora](https://fedoraproject.org/cloud/download) and [Debian](https://cloud.debian.org/images/cloud).

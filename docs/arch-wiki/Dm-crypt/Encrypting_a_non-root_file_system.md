---
title: "dm-crypt/Encrypting a non-root file system"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dm-crypt/Encrypting_a_non-root_file_system"
license: "GFDL-1.3-or-later"
categories: ["Data-at-rest encryption"]
revision: 888262
updated: "2026-10-18"
---

# dm-crypt/Encrypting a non-root file system

The following are examples of encrypting a secondary, i.e. non-root, filesystem with dm-crypt.

## Overview

Encrypting a secondary filesystem usually protects only sensitive data while leaving the operating system and program files unencrypted. This is useful for encrypting an external medium, such as a USB drive, so that it can be moved to different computers securely. One might also choose to encrypt sets of data separately according to who has access to it.

Because dm-crypt is a [block-level encryption](../Data-at-rest_encryption.md#block-device-encryption) layer, it only encrypts whole [block devices](../Device_file.md#block-devices), e.g. [partitions](Encrypting_a_non-root_file_system.md#partition) and [loop devices](Encrypting_a_non-root_file_system.md#file-container). Encrypting individual files requires a filesystem-level encryption layer. See [Data-at-rest encryption](../Data-at-rest_encryption.md) for general information about securing private data and the article's [comparison](../Data-at-rest_encryption.md#comparison-table) of common tools.

## Partition

This example covers the encryption of the `/home` partition, but it can be applied to any other comparable non-root partition containing user data.

> **Tip:** You can either have a single user's `/home` directory on a partition, or create a common partition for all user's `/home` directories.

It is assumed that the [partition already exists](../Partitioning.md). If it contained data before, you may consider [securely erasing the partition (dm-crypt specific methods)](Drive_preparation.md#dm-crypt-specific-methods). Erasing a single partition instead of the entire disk may still leak some data.

Then setup the LUKS header with:

```
# cryptsetup options luksFormat device
```

Replace `device` with the previously created partition. See [dm-crypt/Device encryption#Encryption options for LUKS mode](Device_encryption.md#encryption-options-for-luks-mode) for details like the available `options`.

To gain access to the encrypted partition, unlock it with the device mapper, using:

```
# cryptsetup open device name
```

After unlocking the partition, it will be available at `/dev/mapper/name`. Now create a [file system](../File_systems.md) of your choice with:

```
# mkfs.fstype /dev/mapper/name
```

Mount the file system to `/home`, or if it should be accessible to only one user to `/home/username`, see [#Manual mounting and unmounting](Encrypting_a_non-root_file_system.md#manual-mounting-and-unmounting).

> **Tip:** Unmount and mount once to verify that the mapping is working as intended.

### Manual mounting and unmounting

To mount the partition:

```
# cryptsetup open device name
# mount /dev/mapper/name /mnt/home
```

To unmount it:

```
# umount /mnt/home
# cryptsetup close name
```

> **Tip:** [GVFS](../File_manager_functionality.md#mounting) can also mount encrypted partitions. One can use a file manager with gvfs support (e.g. [Thunar](../Thunar.md)) to mount the partition, and a password dialog will pop-up. For other desktops, [zulucrypt](https://aur.archlinux.org/packages/zulucrypt/) (AUR) also provides a GUI.

### Automated unlocking and mounting

There are three different solutions for automating the process of unlocking the partition and mounting its filesystem.

#### At boot time

Using the `/etc/crypttab` configuration file, unlocking happens at boot time by systemd's automatic parsing. This is the recommended solution if you want to use one common partition for all users' home partitions or automatically mount another encrypted block device.

See [dm-crypt/System configuration#Unlocking in late userspace](System_configuration.md#unlocking-in-late-userspace) for configuration options and examples.

#### On user login

- Using `pam_exec`: [dm-crypt/Mounting at login](Mounting_at_login.md) covers a custom example setup for a single user's home directory on a partition.
- Using [pam_mount](../Pam_mount.md).

## File container

Cryptsetup operates with devices, therefore a loop device is required when using a file container. But *cryptsetup* can take care of the loop device management in the background (see [Gentoo:Custom Initramfs#Encrypted keyfile](https://wiki.gentoo.org/wiki/Custom_Initramfs#Encrypted_keyfile)), the user is not required to invoke *losetup* manually.

First, start by creating an encrypted file container with [dd](../Dd.md), using an appropriate [random number generator](../Random_number_generation.md):

```
$ dd if=/dev/urandom of=bigsecret.img bs=100M count=1 iflag=fullblock
```

This will create the file `bigsecret.img` with a size of 100 mebibytes.

Make sure to not omit the `iflag=fullblock` option, otherwise *dd* might return a partial read. See [dd#Partial read: copied data is smaller than requested](../Dd.md#partial-read-copied-data-is-smaller-than-requested) for details.

To avoid having to [resize](Device_encryption.md#loopback-file-system) the container later on, make sure to make it larger than the total size of the files to be encrypted, plus internal file-system/metadata overhead, plus LUKS header. If you are going to use LUKS mode, its metadata header alone requires up to 16 mebibytes. Creating a file smaller than the LUKS2 header (16 MiB) will give a `Requested offset is beyond real size of device bigsecret.img` error when trying to open the device.

The subsequent steps are the same as described in [#Partition](Encrypting_a_non-root_file_system.md#partition), but instead of using a `device` use `bigsecret.img`.

In the background, cryptsetup will take care of finding a free loop device and attaching the file to it. After unmouting, the file container should be closed accordingly; cryptsetup will also detach the used loop device afterwards.

> **Tip:** Containers with *dm-crypt* can be very flexible. Have a look at the features and documentation of [Tomb](../Tomb.md). It provides a *dm-crypt* script wrapper for fast and flexible handling.

### Manual mounting and unmounting using losetup

To manually mount a LUKS file container, *cryptsetup* automatically finds an available `/dev/loopX` device on opening it:

```
# cryptsetup open bigsecret.img
# mount -t ext4 /dev/mapper/bigsecret /mnt
```

Proceed in reverse order to unmount the container properly:

```
# umount /mnt
# cryptsetup close bigsecret
```

The `/dev/loopX` device will be automatically detached.

> **Note:** If you unexpectedly encounter an error `/dev/loopX: No such file or directory`, you can also proceed as follows.

First find an unused loop device, executing the *losetup* command loads the `loop` kernel module:

```
# losetup --find
```

Then attach the file container to the named loop device, e.g. `/dev/loopY`:

```
# losetup /dev/loopY bigsecret.img
```

Open and mount the attached container:

```
# cryptsetup open /dev/loopY bigsecret
# mount -t ext4 /dev/mapper/bigsecret /mnt
```

The reverse order to unmount, close and detach the loop device:

```
# umount /mnt
# cryptsetup close bigsecret
# losetup --detach /dev/loopY
```

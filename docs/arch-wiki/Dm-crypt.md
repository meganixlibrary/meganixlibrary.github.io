---
title: "dm-crypt"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dm-crypt"
license: "GFDL-1.3-or-later"
aliases: ["Dm-crypt with LUKS", "LUKS"]
categories: ["Data-at-rest encryption"]
revision: 886502
updated: "2026-09-30"
---

# dm-crypt

**Related articles**

- [Data-at-rest encryption](Data-at-rest_encryption.md)
- [Removing system encryption](Removing_system_encryption.md)

dm-crypt is the Linux kernel's [device mapper](https://en.wikipedia.org/wiki/device_mapper) crypto target. From [Wikipedia:dm-crypt](https://en.wikipedia.org/wiki/dm-crypt), it is:

a transparent disk encryption subsystem in \[the\] Linux kernel... \[It is\] implemented as a device mapper target and may be stacked on top of other device mapper transformations. It can thus encrypt whole disks (including removable media), partitions, software RAID volumes, logical volumes, as well as files. It appears as a block device, which can be used to back file systems, swap or as an LVM physical volume.

## Usage

- **[/Drive preparation](Dm-crypt/Drive_preparation.md)**: Deals with operations like [securely erasing the drive](Dm-crypt/Drive_preparation.md#secure-erasure-of-the-drive) and *dm-crypt* specific points for [partitioning it](Dm-crypt/Drive_preparation.md#partitioning).
- **[/Device encryption](Dm-crypt/Device_encryption.md)**: Covers how to manually utilize dm-crypt to encrypt a system through the [cryptsetup](Dm-crypt/Device_encryption.md#cryptsetup-usage) command. It covers examples of the [encryption options](Dm-crypt/Device_encryption.md#encryption-options), deals with the creation of [keyfiles](Dm-crypt/Device_encryption.md#keyfiles), LUKS specific commands for [key management](Dm-crypt/Device_encryption.md#key-management) as well as for [Backup and restore](Dm-crypt/Device_encryption.md#backup-and-restore).
- **[/System configuration](Dm-crypt/System_configuration.md)**: Illustrates how to configure [mkinitcpio](Dm-crypt/System_configuration.md#mkinitcpio), [kernel parameters](Dm-crypt/System_configuration.md#kernel-parameters) and the [crypttab](Dm-crypt/System_configuration.md#crypttab) file when encrypting a system.
- **[/Swap encryption](Dm-crypt/Swap_encryption.md)**: Covers how to add swap to an encrypted system, as swap must be encrypted as well to protect any data swapped out by the system. This part details methods [without](Dm-crypt/Swap_encryption.md#without-suspend-to-disk-support) and [with](Dm-crypt/Swap_encryption.md#with-suspend-to-disk-support) suspend-to-disk support.
- **[/Specialties](Dm-crypt/Specialties.md)**: Deals with special operations like [securing the unencrypted boot partition](Dm-crypt/Specialties.md#securing-the-unencrypted-boot-partition), [using GPG or OpenSSL encrypted keyfiles](Dm-crypt/Specialties.md#using-gpg-luks-or-openssl-encrypted-keyfiles), a method to [boot and unlock via the network](Dm-crypt/Specialties.md#remote-unlocking-of-root-or-other-partition), another for [setting up discard/TRIM for a SSD](Dm-crypt/Specialties.md#discardtrim-support-for-solid-state-drives-ssd), and sections dealing with [the encrypt hook and multiple disks](Dm-crypt/Specialties.md#the-encrypt-hook-and-multiple-disks).

## Example scenarios

- **[/Encrypting a non-root file system](Dm-crypt/Encrypting_a_non-root_file_system.md)**: If you need to encrypt a device that is not used for booting a system, like a [partition](Dm-crypt/Encrypting_a_non-root_file_system.md#partition) or a [file container](Dm-crypt/Encrypting_a_non-root_file_system.md#file-container).
- **[/Encrypting an entire system](Dm-crypt/Encrypting_an_entire_system.md)**: If you want to encrypt an entire system, in particular a root partition. Several scenarios are covered, including the use of *dm-crypt* with the *LUKS* extension, *plain* mode encryption and encryption and *LVM*.

## See also

- [dm-crypt](https://gitlab.com/cryptsetup/cryptsetup/wikis/DMCrypt) - The project homepage
- [cryptsetup](https://gitlab.com/cryptsetup/cryptsetup) - The LUKS homepage and [FAQ](https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions) - the main and foremost help resource.

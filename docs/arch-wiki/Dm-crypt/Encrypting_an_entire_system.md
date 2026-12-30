---
title: "dm-crypt/Encrypting an entire system"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dm-crypt/Encrypting_an_entire_system"
license: "GFDL-1.3-or-later"
aliases: ["Full disk encryption"]
categories: ["Data-at-rest encryption", "Installation process"]
revision: 886861
updated: "2026-10-04"
---

# dm-crypt/Encrypting an entire system

The following are examples of common scenarios of full system encryption with *dm-crypt*. They explain all the adaptations that need to be done to the normal [installation procedure](https://wiki.archlinux.org/title/Installation_guide). All the necessary tools are on the [installation image](https://archlinux.org/download/).

If you want to encrypt an existing unencrypted file system, see [dm-crypt/Device encryption#Encrypt an existing unencrypted file system](Device_encryption.md#encrypt-an-existing-unencrypted-file-system).

## Parts of this page

- [Overview](Encrypting_an_entire_system/overview.md)
- [LUKS on a partition](Encrypting_an_entire_system/luks-on-a-partition.md)
- [LUKS on a partition with TPM2 and Secure Boot](Encrypting_an_entire_system/luks-on-a-partition-with-tpm2-and-secure-boot.md)
- [LVM on LUKS](Encrypting_an_entire_system/lvm-on-luks.md)
- [LUKS on LVM](Encrypting_an_entire_system/luks-on-lvm.md)
- [LUKS on software RAID](Encrypting_an_entire_system/luks-on-software-raid.md)
- [Plain dm-crypt](Encrypting_an_entire_system/plain-dm-crypt.md)
- [Encrypted boot partition (GRUB)](Encrypting_an_entire_system/encrypted-boot-partition-grub.md)
- [Root on ZFS](Encrypting_an_entire_system/root-on-zfs.md)

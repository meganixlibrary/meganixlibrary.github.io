---
title: "dm-crypt/Encrypting an entire system: Root on ZFS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dm-crypt/Encrypting_an_entire_system#Root_on_ZFS"
license: "GFDL-1.3-or-later"
aliases: ["Full disk encryption"]
categories: ["Data-at-rest encryption", "Installation process"]
revision: 886861
updated: "2026-10-04"
part_of: "Dm-crypt/Encrypting_an_entire_system.md"
---

# dm-crypt/Encrypting an entire system: Root on ZFS

> **This article or section is being considered for removal.** **Reason:** There is nothing inherently different in the encryption setup between ZFS on LUKS or plain dm-crypt compared to any other file system on LUKS or plain dm-crypt. ZFS native encryption is out of scope of this article. (Discuss in [Talk:Dm-crypt/Encrypting an entire system](https://wiki.archlinux.org/title/Talk:Dm-crypt/Encrypting_an_entire_system))

To use dm-crypt with [ZFS](../../ZFS.md), see [ZFS#Encryption in ZFS using dm-crypt](../../ZFS/tips-and-tricks.md#encryption-in-zfs-using-dm-crypt).

Additionally, ZFS features [native encryption](../../ZFS/datasets.md#native-encryption), which may also be utilized to encrypt the system root, excluding the boot loader and file system metadata. See [Install Arch Linux on ZFS](https://wiki.archlinux.org/title/Install_Arch_Linux_on_ZFS).

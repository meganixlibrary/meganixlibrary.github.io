---
title: "Btrfs: Known issues"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Btrfs#Known_issues"
license: "GFDL-1.3-or-later"
categories: ["File systems"]
revision: 887521
updated: "2026-10-11"
part_of: "Btrfs.md"
---

# Btrfs: Known issues

A few limitations should be known before trying.

## Encryption

Btrfs has no built-in encryption support, but there is an ongoing effort [\[18\]](https://lore.kernel.org/linux-btrfs/20240124195831.GA1212739@perftesting/T/) to incorporate encryption based on [Fscrypt](../Fscrypt.md).

Users can however encrypt the partition before running `mkfs.btrfs`, see [dm-crypt/Encrypting an entire system](../Dm-crypt/Encrypting_an_entire_system.md). Another approach is [stacked filesystem encryption](../Data-at-rest_encryption.md#stacked-filesystem-encryption).

## btrfs check issues

The tool `btrfs check` has known issues and should not be run without further reading; see section [#btrfs check](troubleshooting.md#btrfs-check).

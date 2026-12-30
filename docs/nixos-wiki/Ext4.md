---
title: "Ext4"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Ext4"
license: "MIT"
updated: "2026-07-19"
revision: 33777
categories: ["Filesystem"]
---

# Ext4

Ext4 is a widely used journaling [filesystem](Filesystems.md) for Linux.

## Usage

In NixOS, Ext4 can be specified when formatting partitions during installation. For example:

```console
# mkfs.ext4 /dev/sdX1
```

And configured in your system configuration like so:

`/etc/nixos/configuration.nix`
```nix
fileSystems."/".device = "/dev/disk/by-uuid/XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX";
fileSystems."/".fsType = "ext4";
```

Replace the UUID or device path with your actual partition identifier.

## Tools

Some common tools that are installed by default on NixOS for working with the Ext4 filesystem as part of the [`e2fsprogs`](https://search.nixos.org/packages?show=e2fsprogs) package:

- `e2fsck`: check and repair the file system
- `tune2fs`: adjust tunable file system parameters
- `resize2fs`: file system resizer

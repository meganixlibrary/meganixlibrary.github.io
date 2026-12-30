---
title: "btrfs(5): SWAPFILE SUPPORT"
source: "btrfs-docs"
url: "https://btrfs.readthedocs.io/en/latest/btrfs-man5.html#swapfile-support"
license: "GPL-2.0-only"
part_of: "btrfs-man5.md"
---

# btrfs(5): SWAPFILE SUPPORT

A swapfile, when active, is a file-backed swap area. It is supported since kernel 5.0. Use [swapon(8)](https://man7.org/linux/man-pages/man8/swapon.8.html) to activate it, until then (respectively again after deactivating it with [swapoff(8)](https://man7.org/linux/man-pages/man8/swapoff.8.html)) it's just a normal file (with NODATACOW set), for which the special restrictions for active swapfiles don't apply.

There are some limitations of the implementation in BTRFS and Linux swap subsystem:

- filesystem - must be only single device
- filesystem - must have only *single* data profile
- subvolume - cannot be snapshotted if it contains any active swapfiles
- swapfile - must be preallocated (i.e. no holes)
- swapfile - must be NODATACOW (i.e. also NODATASUM, no compression)

The limitations come namely from the COW-based design and mapping layer of blocks that allows the advanced features like relocation and multi-device filesystems. However, the swap subsystem expects simpler mapping and no background changes of the file block location once they've been assigned to swap. The constraints mentioned above (single device and single profile) are related to the swapfile itself, i.e. the extents and their placement. It is possible to create swapfile on multi-device filesystem as long as the extents are on one device but this cannot be affected by user and depends on free space fragmentation and available unused space for new chunks.

With active swapfiles, the following whole-filesystem operations will skip some block groups or may fail:

- balance - block groups with extents of any active swapfiles are skipped and reported through dmesg, the rest will be processed normally
- scrub - ditto
- resize grow - unaffected
- resize shrink - works as long as the extents of any active swapfiles are outside of the shrunk range
- device add - if the new devices do not interfere with any already active swapfiles this operation will work, though no new swapfile can be activated afterwards
- device delete - if the device has been added as above, it can be also deleted
- device replace - ditto

The above limitations will significantly affect btrfs maintenance routines, namely balance and scrub. Balance and scrub will skip those block groups which have extents of an active swapfile on them, and those block groups may also contain extents belonging to other files. This means swapfiles will have an amplified impact, much larger than the size of the swapfile itself.

For balance, it means data block groups may not be properly balanced, causing unbalanced data/metadata usage, which can lead to early ENOSPC errors.

For scrub, it means data block groups may not be verified, degrading the integrity of data.

Users should be aware of the impact when using swapfiles alongside other data. This is especially discouraged for root filesystem.

When there are no active swapfiles and a whole-filesystem exclusive operation is running (e.g. balance, device delete, shrink), the swapfiles cannot be temporarily activated. The operation must finish first.

To create and activate a swapfile run the following commands:

```bash
# truncate -s 0 swapfile
# chattr +C swapfile
# fallocate -l 2G swapfile
# chmod 0600 swapfile
# mkswap swapfile
# swapon swapfile
```

Since version 6.1 it's possible to create the swapfile in a single command (except the activation):

```bash
# btrfs filesystem mkswapfile --size 2G swapfile
# swapon swapfile
```

Please note that the UUID returned by the *mkswap* utility identifies the swap "filesystem" and because it's stored in a file, it's not generally visible and usable as an identifier unlike if it was on a block device.

Once activated the file will appear in `/proc/swaps`:

```none
# cat /proc/swaps
Filename          Type          Size           Used      Priority
/path/swapfile    file          2097152        0         -2
```

The swapfile can be created as one-time operation or, once properly created, activated on each boot by the `swapon -a` command (usually started by the service manager). Add the following entry to */etc/fstab*, assuming the filesystem that provides the */path* has been already mounted at this point. Additional mount options relevant for the swapfile can be set too (like priority, not the BTRFS mount options).

```none
/path/swapfile        none        swap        defaults      0 0
```

From now on the subvolume with the active swapfile cannot be snapshotted until the swapfile is deactivated again by `swapoff`. Then the swapfile is a regular file and the subvolume can be snapshotted again, though this would prevent another activation any swapfile that has been snapshotted. New swapfiles (not snapshotted) can be created and activated.

Otherwise, an inactive swapfile does not affect the containing subvolume. Activation creates a temporary in-memory status and prevents some file operations, but is not stored permanently.

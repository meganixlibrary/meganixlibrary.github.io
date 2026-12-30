---
title: "btrfs(5): Exceptions"
source: "btrfs-docs"
url: "https://btrfs.readthedocs.io/en/latest/btrfs-man5.html#exceptions"
license: "GPL-2.0-only"
part_of: "btrfs-man5.md"
---

# btrfs(5): Exceptions

Any file that has been touched by the *fallocate* system call will always be excepted from compression even if *force-compress* mount option is used.

The reason for this is that a successful *fallocate* call must guarantee that future writes to the allocated range will not fail because of lack of space. This is difficult to guarantee in a COW filesystem. To reduce the chances of it happening, btrfs preallocates space and disables compression for the file.

As a workaround, one can trigger a compressed rewrite for such a file using the *btrfs defrag* command. Be aware that if the file is touched again by the *fallocate* system call, it will be excepted again from compression for all the new data written to it.

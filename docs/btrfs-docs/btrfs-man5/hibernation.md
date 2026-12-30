---
title: "btrfs(5): Hibernation"
source: "btrfs-docs"
url: "https://btrfs.readthedocs.io/en/latest/btrfs-man5.html#hibernation"
license: "GPL-2.0-only"
part_of: "btrfs-man5.md"
---

# btrfs(5): Hibernation

A swapfile can be used for hibernation but it's not straightforward. Before hibernation a resume offset must be written to file */sys/power/resume_offset* or the kernel command line parameter *resume_offset* must be set.

The value is the physical offset on the device. Note that **this is not the same value that** `filefrag` **prints as physical offset!**

Btrfs filesystem uses mapping between logical and physical addresses but here the physical can still map to one or more device-specific physical block addresses. It's the device-specific physical offset that is suitable as resume offset.

Since version 6.1 there's a command [btrfs inspect-internal map-swapfile](../btrfs-inspect-internal.md) that will print the device physical offset and the adjusted value for `/sys/power/resume_offset`. Note that the value is divided by page size, i.e. it's not the offset itself.

```bash
# btrfs filesystem mkswapfile swapfile
# btrfs inspect-internal map-swapfile swapfile
Physical start: 811511726080
Resume offset:     198122980
```

For scripting and convenience the option *-r* will print just the offset:

```bash
# btrfs inspect-internal map-swapfile -r swapfile
198122980
```

The command `map-swapfile` also verifies all the requirements, i.e. no holes, single device, etc.

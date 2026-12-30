---
title: "The kernel's command-line parameters: root="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=root%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: root=

```
root=           [KNL] Root filesystem
                Usually this is a block device specifier of some kind,
                see the early_lookup_bdev comment in
                block/early-lookup.c for details.
                Alternatively this can be "ram" for the legacy initial
                ramdisk, "nfs" and "cifs" for root on a network file
                system, or "mtd" and "ubi" for mounting from raw flash.
```

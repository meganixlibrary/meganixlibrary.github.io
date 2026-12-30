---
title: "The kernel's command-line parameters: initramfs_async="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=initramfs_async%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: initramfs_async=

```
initramfs_async= [KNL]
                Format: <bool>
                Default: 1
                This parameter controls whether the initramfs
                image is unpacked asynchronously, concurrently
                with devices being probed and
                initialized. This should normally just work,
                but as a debugging aid, one can get the
                historical behaviour of the initramfs
                unpacking being completed before device_ and
                late_ initcalls.
```

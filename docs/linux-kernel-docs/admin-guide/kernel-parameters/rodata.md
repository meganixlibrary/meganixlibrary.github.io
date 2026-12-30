---
title: "The kernel's command-line parameters: rodata="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rodata%3D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rodata=

```
rodata=         [KNL,EARLY]
        on      Mark read-only kernel memory as read-only (default).
        off     Leave read-only kernel memory writable for debugging.
        noalias Mark read-only kernel memory as read-only but retain
                writable aliases in the direct map for regions outside
                of the kernel image. [arm64]
```

---
title: "The kernel's command-line parameters: rootwait, rootwait="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rootwait,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rootwait, rootwait=

```
rootwait        [KNL] Wait (indefinitely) for root device to show up.
                Useful for devices that are detected asynchronously
                (e.g. USB and MMC devices).

rootwait=       [KNL] Maximum time (in seconds) to wait for root device
                to show up before attempting to mount the root
                filesystem.
```

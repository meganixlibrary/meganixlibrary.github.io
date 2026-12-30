---
title: "The kernel's command-line parameters: nfs4.layoutstats_timer="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nfs4.layoutstats_timer%3D,-%5BNFSv4.2%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nfs4.layoutstats_timer=

```
nfs4.layoutstats_timer=
                [NFSv4.2] Change the rate at which the kernel sends
                layoutstats to the pNFS metadata server.

                Setting this to value to 0 causes the kernel to use
                whatever value is the default set by the layout
                driver. A non-zero value sets the minimum interval
                in seconds between layoutstats transmissions.
```

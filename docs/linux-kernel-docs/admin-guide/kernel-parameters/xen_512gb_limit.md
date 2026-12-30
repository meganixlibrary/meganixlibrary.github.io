---
title: "The kernel's command-line parameters: xen_512gb_limit"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=xen_512gb_limit,-%5BKNL%2CX86%2D64%2CXEN%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: xen_512gb_limit

```
xen_512gb_limit         [KNL,X86-64,XEN]
                Restricts the kernel running paravirtualized under Xen
                to use only up to 512 GB of RAM. The reason to do so is
                crash analysis tools and Xen tools for doing domain
                save/restore/migration must be enabled to handle larger
                domains.
```

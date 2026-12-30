---
title: "The kernel's command-line parameters: initrdmem="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=initrdmem%3D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: initrdmem=

```
initrdmem=      [KNL,EARLY] Specify a physical address and size from which to
                load the initrd. If an initrd is compiled in or
                specified in the bootparams, it takes priority over this
                setting.
                Format: ss[KMG],nn[KMG]
                Default is 0, 0
```

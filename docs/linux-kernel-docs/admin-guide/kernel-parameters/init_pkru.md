---
title: "The kernel's command-line parameters: init_pkru="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=init_pkru%3D,-%5BX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: init_pkru=

```
init_pkru=      [X86] Specify the default memory protection keys rights
                register contents for all processes.  0x55555554 by
                default (disallow access to all but pkey 0).  Can
                override in debugfs after boot.
```

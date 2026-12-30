---
title: "The kernel's command-line parameters: csdlock_debug="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=csdlock_debug%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: csdlock_debug=

```
csdlock_debug=  [KNL] Enable or disable debug add-ons of cross-CPU
                function call handling. When switched on,
                additional debug data is printed to the console
                in case a hanging CPU is detected, and that
                CPU is pinged again in order to try to resolve
                the hang situation.  The default value of this
                option depends on the CSD_LOCK_WAIT_DEBUG_DEFAULT
                Kconfig option.
```

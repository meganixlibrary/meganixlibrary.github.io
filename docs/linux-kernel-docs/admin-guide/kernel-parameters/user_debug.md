---
title: "The kernel's command-line parameters: user_debug="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=user_debug%3D,-%5BKNL%2CARM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: user_debug=

```
user_debug=     [KNL,ARM]
                Format: <int>
                See arch/arm/Kconfig.debug help text.
                         1 - undefined instruction events
                         2 - system calls
                         4 - invalid data aborts
                         8 - SIGSEGV faults
                        16 - SIGBUS faults
                Example: user_debug=31
```

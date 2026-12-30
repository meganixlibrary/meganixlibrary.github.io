---
title: "The kernel's command-line parameters: cpu_init_udelay="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=cpu_init_udelay%3DN,-%5BX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: cpu_init_udelay=

```
cpu_init_udelay=N
                [X86,EARLY] Delay for N microsec between assert and de-assert
                of APIC INIT to start processors.  This delay occurs
                on every CPU online, such as boot, and resume from suspend.
                Default: 10000
```

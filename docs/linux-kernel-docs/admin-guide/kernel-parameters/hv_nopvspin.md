---
title: "The kernel's command-line parameters: hv_nopvspin"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hv_nopvspin,-%5BX86%2CHYPER_V%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hv_nopvspin

```
hv_nopvspin     [X86,HYPER_V,EARLY]
                Disables the paravirt spinlock optimizations
                which allow the hypervisor to 'idle' the guest
                on lock contention.
```

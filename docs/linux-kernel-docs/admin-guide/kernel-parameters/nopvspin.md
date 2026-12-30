---
title: "The kernel's command-line parameters: nopvspin"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nopvspin,-%5BX86%2CXEN%2CKVM%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nopvspin

```
nopvspin        [X86,XEN,KVM,EARLY]
                Disables the qspinlock slow path using PV optimizations
                which allow the hypervisor to 'idle' the guest on lock
                contention.
```

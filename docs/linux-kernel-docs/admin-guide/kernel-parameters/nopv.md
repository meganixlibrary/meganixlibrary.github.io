---
title: "The kernel's command-line parameters: nopv="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nopv%3D,-%5BX86%2CXEN%2CKVM%2CHYPER_V%2CVMWARE%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nopv=

```
nopv=           [X86,XEN,KVM,HYPER_V,VMWARE,EARLY]
                Disables the PV optimizations forcing the guest to run
                as generic guest with no PV drivers. Currently support
                XEN HVM, KVM, HYPER_V and VMWARE guest.
```

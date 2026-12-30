---
title: "The kernel's command-line parameters: ppc_strict_facility_enable"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ppc_strict_facility_enable,-%5BPPC%2CENABLE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ppc_strict_facility_enable

```
ppc_strict_facility_enable
                [PPC,ENABLE] This option catches any kernel floating point,
                Altivec, VSX and SPE outside of regions specifically
                allowed (eg kernel_enable_fpu()/kernel_disable_fpu()).
                There is some performance impact when enabling this.
```

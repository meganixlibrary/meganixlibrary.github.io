---
title: "The kernel's command-line parameters: kvm_cma_resv_ratio="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kvm_cma_resv_ratio%3Dn,-%5BPPC%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kvm_cma_resv_ratio=

```
kvm_cma_resv_ratio=n [PPC,EARLY]
                Reserves given percentage from system memory area for
                contiguous memory allocation for KVM hash pagetable
                allocation.
                By default it reserves 5% of total system memory.
                Format: <integer>
                Default: 5
```

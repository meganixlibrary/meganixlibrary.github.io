---
title: "The kernel's command-line parameters: kvm-intel.vmentry_l1d_flush="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kvm%2Dintel.vmentry_l1d_flush%3D%5BKVM%2CIntel%5D,-Mitigation"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kvm-intel.vmentry_l1d_flush=

```
kvm-intel.vmentry_l1d_flush=[KVM,Intel] Mitigation for L1 Terminal Fault
                CVE-2018-3620.

                Valid arguments: never, cond, always

                always: L1D cache flush on every VMENTER.
                cond:   Flush L1D on VMENTER only when the code between
                        VMEXIT and VMENTER can leak host memory.
                never:  Disables the mitigation

                Default is cond (do L1 cache flush in specific instances)
```

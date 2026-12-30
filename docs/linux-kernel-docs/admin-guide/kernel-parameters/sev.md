---
title: "The kernel's command-line parameters: sev="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=sev%3Doption%5B%2Coption...%5D,-%5BX86%2D64%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: sev=

```
sev=option[,option...] [X86-64]

        debug
                Enable debug messages.

        nosnp
                Do not enable SEV-SNP (applies to host/hypervisor
                only). Setting 'nosnp' avoids the RMP check overhead
                in memory accesses when users do not want to run
                SEV-SNP guests.
```

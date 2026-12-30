---
title: "The kernel's command-line parameters: apic_extnmi="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=apic_extnmi%3D,-%5BAPIC%2CX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: apic_extnmi=

```
apic_extnmi=    [APIC,X86,EARLY] External NMI delivery setting
                Format: { bsp (default) | all | none }
                bsp:  External NMI is delivered only to CPU 0
                all:  External NMIs are broadcast to all CPUs as a
                      backup of CPU 0
                none: External NMI is masked for all CPUs. This is
                      useful so that a dump capture kernel won't be
                      shot down by NMI
```

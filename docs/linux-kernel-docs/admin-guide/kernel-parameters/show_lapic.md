---
title: "The kernel's command-line parameters: show_lapic="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=show_lapic%3D,-%5BAPIC%2CX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: show_lapic=

```
show_lapic=     [APIC,X86] Advanced Programmable Interrupt Controller
                Limit apic dumping. The parameter defines the maximal
                number of local apics being dumped. Also it is possible
                to set it to "all" by meaning -- no limit here.
                Format: { 1 (default) | 2 | ... | all }.
                The parameter valid if only apic=debug or
                apic=verbose is specified.
                Example: apic=debug show_lapic=all
```

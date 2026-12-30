---
title: "The kernel's command-line parameters: lapic, lapic="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=lapic,-%5BX86%2D32%2CAPIC%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: lapic, lapic=

```
lapic           [X86-32,APIC,EARLY] Enable the local APIC even if BIOS
                disabled it.

lapic=          [X86,APIC] Do not use TSC deadline
                value for LAPIC timer one-shot implementation. Default
                back to the programmable timer unit in the LAPIC.
                Format: notscdeadline
```

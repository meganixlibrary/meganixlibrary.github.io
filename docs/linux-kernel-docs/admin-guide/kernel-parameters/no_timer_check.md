---
title: "The kernel's command-line parameters: no_timer_check"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=no_timer_check,-%5BX86%2CAPIC%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: no_timer_check

```
no_timer_check  [X86,APIC] Disables the code which tests for broken
                timer IRQ sources, i.e., the IO-APIC timer. This can
                work around problems with incorrect timer
                initialization on some boards.
```

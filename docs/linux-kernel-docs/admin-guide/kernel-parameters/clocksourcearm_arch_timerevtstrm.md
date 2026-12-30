---
title: "The kernel's command-line parameters: clocksource.arm_arch_timer.evtstrm="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=clocksource.arm_arch_timer.evtstrm%3D,-%5BARM%2CARM64%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: clocksource.arm_arch_timer.evtstrm=

```
clocksource.arm_arch_timer.evtstrm=
                [ARM,ARM64,EARLY]
                Format: <bool>
                Enable/disable the eventstream feature of the ARM
                architected timer so that code using WFE-based polling
                loops can be debugged more effectively on production
                systems.
```

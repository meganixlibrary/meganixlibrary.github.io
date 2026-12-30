---
title: "The kernel's command-line parameters: powersave="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=powersave%3Doff,-%5BPPC%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: powersave=

```
powersave=off   [PPC] This option disables power saving features.
                It specifically disables cpuidle and sets the
                platform machine description specific power_save
                function to NULL. On Idle the CPU just reduces
                execution priority.
```

---
title: "The kernel's command-line parameters: rcutorture.stall_gp_kthread="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.stall_gp_kthread%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.stall_gp_kthread=

```
rcutorture.stall_gp_kthread= [KNL]
                Duration (s) of forced sleep within RCU
                grace-period kthread to test RCU CPU stall
                warnings, zero to disable.  If both stall_cpu
                and stall_gp_kthread are specified, the
                kthread is starved first, then the CPU.
```

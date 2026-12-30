---
title: "The kernel's command-line parameters: rcupdate.rcu_task_stall_info_mult="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcupdate.rcu_task_stall_info_mult%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcupdate.rcu_task_stall_info_mult=

```
rcupdate.rcu_task_stall_info_mult= [KNL]
                Multiplier for time interval between successive
                RCU task stall informational messages for a given
                RCU tasks grace period.  This value is clamped
                to one through ten, inclusive.  It defaults to
                the value three, so that the first informational
                message is printed 10 seconds into the grace
                period, the second at 40 seconds, the third at
                160 seconds, and then the stall warning at 600
                seconds would prevent a fourth at 640 seconds.
```

---
title: "The kernel's command-line parameters: rcupdate.rcu_exp_cpu_stall_timeout="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcupdate.rcu_exp_cpu_stall_timeout%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcupdate.rcu_exp_cpu_stall_timeout=

```
rcupdate.rcu_exp_cpu_stall_timeout= [KNL]
                Set timeout for expedited RCU CPU stall warning
                messages.  The value is in milliseconds
                and the maximum allowed value is 21000
                milliseconds. Please note that this value is
                adjusted to an arch timer tick resolution.
                Setting this to zero causes the value from
                rcupdate.rcu_cpu_stall_timeout to be used (after
                conversion from seconds to milliseconds).
```

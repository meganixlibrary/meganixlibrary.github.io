---
title: "The kernel's command-line parameters: rcutorture.gp_cond_wi_exp="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.gp_cond_wi_exp%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.gp_cond_wi_exp=

```
rcutorture.gp_cond_wi_exp= [KNL]
                Nominal wait interval for expedited conditional
                grace periods (specified by rcutorture's
                gp_cond_exp and gp_cond_exp_full module
                parameters), in microseconds.  The actual wait
                interval will be randomly selected to nanosecond
                granularity up to this wait interval.  Defaults to
                128 microseconds.
```

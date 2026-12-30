---
title: "The kernel's command-line parameters: rcutree.do_rcu_barrier="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.do_rcu_barrier%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.do_rcu_barrier=

```
rcutree.do_rcu_barrier= [KNL]
                Request a call to rcu_barrier().  This is
                throttled so that userspace tests can safely
                hammer on the sysfs variable if they so choose.
                If triggered before the RCU grace-period machinery
                is fully active, this will error out with EAGAIN.
```

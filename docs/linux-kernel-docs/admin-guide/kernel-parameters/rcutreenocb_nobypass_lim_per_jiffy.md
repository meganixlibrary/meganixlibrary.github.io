---
title: "The kernel's command-line parameters: rcutree.nocb_nobypass_lim_per_jiffy="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.nocb_nobypass_lim_per_jiffy%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.nocb_nobypass_lim_per_jiffy=

```
rcutree.nocb_nobypass_lim_per_jiffy= [KNL]
                On callback-offloaded (rcu_nocbs) CPUs,
                RCU reduces the lock contention that would
                otherwise be caused by callback floods through
                use of the ->nocb_bypass list.  However, in the
                common non-flooded case, RCU queues directly to
                the main ->cblist in order to avoid the extra
                overhead of the ->nocb_bypass list and its lock.
                But if there are too many callbacks queued during
                a single jiffy, RCU pre-queues the callbacks into
                the ->nocb_bypass queue.  The definition of "too
                many" is supplied by this kernel boot parameter.
```

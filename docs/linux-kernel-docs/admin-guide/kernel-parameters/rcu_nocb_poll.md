---
title: "The kernel's command-line parameters: rcu_nocb_poll"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcu_nocb_poll,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcu_nocb_poll

```
rcu_nocb_poll   [KNL]
                Rather than requiring that offloaded CPUs
                (specified by rcu_nocbs= above) explicitly
                awaken the corresponding "rcuoN" kthreads,
                make these kthreads poll for callbacks.
                This improves the real-time response for the
                offloaded CPUs by relieving them of the need to
                wake up the corresponding kthread, but degrades
                energy efficiency by requiring that the kthreads
                periodically wake up to do the polling.
```

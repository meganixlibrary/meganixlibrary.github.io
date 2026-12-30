---
title: "The kernel's command-line parameters: srcutree.srcu_max_nodelay"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=srcutree.srcu_max_nodelay,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: srcutree.srcu_max_nodelay

```
srcutree.srcu_max_nodelay [KNL]
                Specifies the number of no-delay instances
                per jiffy for which the SRCU grace period
                worker thread will be rescheduled with zero
                delay. Beyond this limit, worker thread will
                be rescheduled with a sleep delay of one jiffy.
```

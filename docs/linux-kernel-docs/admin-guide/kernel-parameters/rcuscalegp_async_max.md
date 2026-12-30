---
title: "The kernel's command-line parameters: rcuscale.gp_async_max="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcuscale.gp_async_max%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcuscale.gp_async_max=

```
rcuscale.gp_async_max= [KNL]
                Specify the maximum number of outstanding
                callbacks per writer thread.  When a writer
                thread exceeds this limit, it invokes the
                corresponding flavor of rcu_barrier() to allow
                previously posted callbacks to drain.
```

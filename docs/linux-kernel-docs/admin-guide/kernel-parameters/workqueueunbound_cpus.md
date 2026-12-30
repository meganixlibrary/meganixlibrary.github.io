---
title: "The kernel's command-line parameters: workqueue.unbound_cpus="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=workqueue.unbound_cpus%3D,-%5BKNL%2CSMP%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: workqueue.unbound_cpus=

```
workqueue.unbound_cpus=
                [KNL,SMP] Specify to constrain one or some CPUs
                to use in unbound workqueues.
                Format: <cpu-list>
                By default, all online CPUs are available for
                unbound workqueues.
```

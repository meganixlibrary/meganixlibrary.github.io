---
title: "The kernel's command-line parameters: workqueue.default_affinity_scope="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=workqueue.default_affinity_scope%3D,-Select"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: workqueue.default_affinity_scope=

```
workqueue.default_affinity_scope=
                Select the default affinity scope to use for unbound
                workqueues. Can be one of "cpu", "smt", "cache",
                "numa" and "system". Default is "cache". For more
                information, see the Affinity Scopes section in
                Documentation/core-api/workqueue.rst.

                This can be changed after boot by writing to the
                matching /sys/module/workqueue/parameters file. All
                workqueues with the "default" affinity scope will be
                updated accordingly.
```

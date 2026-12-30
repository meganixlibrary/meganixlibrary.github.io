---
title: "The kernel's command-line parameters: scftorture.use_cpus_read_lock="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=scftorture.use_cpus_read_lock%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: scftorture.use_cpus_read_lock=

```
scftorture.use_cpus_read_lock= [KNL]
                Use use_cpus_read_lock() instead of the default
                preempt_disable() to disable CPU hotplug
                while invoking one of the smp_call_function*()
                functions.
```

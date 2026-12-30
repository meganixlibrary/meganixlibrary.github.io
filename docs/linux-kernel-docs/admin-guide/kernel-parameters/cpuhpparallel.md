---
title: "The kernel's command-line parameters: cpuhp.parallel="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=cpuhp.parallel%3D,-%5BSMP%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: cpuhp.parallel=

```
cpuhp.parallel=
                [SMP] Enable/disable parallel bringup of secondary CPUs
                Format: <bool>
                Default is enabled if CONFIG_HOTPLUG_PARALLEL=y. Otherwise
                the parameter has no effect.
```

---
title: "The kernel's command-line parameters: pm_async="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=pm_async%3D,-%5BPM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: pm_async=

```
pm_async=       [PM]
                Format: off
                This parameter sets the initial value of the
                /sys/power/pm_async sysfs knob at boot time.
                If set to "off", disables asynchronous suspend and
                resume of devices during system-wide power transitions.
                This can be useful on platforms where device
                dependencies are not well-defined, or for debugging
                power management issues. Asynchronous operations are
                enabled by default.
```

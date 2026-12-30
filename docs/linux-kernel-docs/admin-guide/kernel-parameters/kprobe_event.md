---
title: "The kernel's command-line parameters: kprobe_event="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kprobe_event%3D%5Bprobe%2Dlist%5D,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kprobe_event=

```
kprobe_event=[probe-list]
                [FTRACE] Add kprobe events and enable at boot time.
                The probe-list is a semicolon delimited list of probe
                definitions. Each definition is same as kprobe_events
                interface, but the parameters are comma delimited.
                For example, to add a kprobe event on vfs_read with
                arg1 and arg2, add to the command line;

                      kprobe_event=p,vfs_read,$arg1,$arg2

                See also Documentation/trace/kprobetrace.rst "Kernel
                Boot Parameter" section.
```

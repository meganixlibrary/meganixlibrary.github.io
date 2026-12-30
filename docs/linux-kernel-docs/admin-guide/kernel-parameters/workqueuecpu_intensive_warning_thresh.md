---
title: "The kernel's command-line parameters: workqueue.cpu_intensive_warning_thresh="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=workqueue.cpu_intensive_warning_thresh%3D%3Cuint%3E,-If"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: workqueue.cpu_intensive_warning_thresh=

```
workqueue.cpu_intensive_warning_thresh=<uint>
                If CONFIG_WQ_CPU_INTENSIVE_REPORT is set, the kernel
                will report the work functions which violate the
                intensive_threshold_us repeatedly. In order to prevent
                spurious warnings, start printing only after a work
                function has violated this threshold number of times.

                The default is 4 times. 0 disables the warning.
```

---
title: "The kernel's command-line parameters: workqueue.cpu_intensive_thresh_us="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=workqueue.cpu_intensive_thresh_us%3D,-Per%2Dcpu"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: workqueue.cpu_intensive_thresh_us=

```
workqueue.cpu_intensive_thresh_us=
                Per-cpu work items which run for longer than this
                threshold are automatically considered CPU intensive
                and excluded from concurrency management to prevent
                them from noticeably delaying other per-cpu work
                items. Default is 10000 (10ms).

                If CONFIG_WQ_CPU_INTENSIVE_REPORT is set, the kernel
                will report the work functions which violate this
                threshold repeatedly. They are likely good
                candidates for using WQ_UNBOUND workqueues instead.
```

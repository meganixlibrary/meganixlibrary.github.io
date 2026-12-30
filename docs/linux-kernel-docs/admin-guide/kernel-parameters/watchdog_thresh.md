---
title: "The kernel's command-line parameters: watchdog_thresh="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=watchdog_thresh%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: watchdog_thresh=

```
watchdog_thresh=
                [KNL]
                Set the hard lockup detector stall duration
                threshold in seconds. The soft lockup detector
                threshold is set to twice the value. A value of 0
                disables both lockup detectors. Default is 10
                seconds.
```

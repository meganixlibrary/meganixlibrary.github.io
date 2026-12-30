---
title: "The kernel's command-line parameters: test_suspend="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=test_suspend%3D,-%5BSUSPEND%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: test_suspend=

```
test_suspend=   [SUSPEND]
                Format: { "mem" | "standby" | "freeze" }[,N]
                Specify "mem" (for Suspend-to-RAM) or "standby" (for
                standby suspend) or "freeze" (for suspend type freeze)
                as the system sleep state during system startup with
                the optional capability to repeat N number of times.
                The system is woken from this state using a
                wakeup-capable RTC alarm.
```

---
title: "The kernel's command-line parameters: irqpoll"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=irqpoll,-%5BHW%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: irqpoll

```
irqpoll         [HW]
                When an interrupt is not handled search all handlers
                for it. Also check all handlers each timer
                interrupt. Intended to get systems with badly broken
                firmware running.
```

---
title: "The kernel's command-line parameters: rcutorture.irqreader="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.irqreader%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.irqreader=

```
rcutorture.irqreader= [KNL]
                Run RCU readers from irq handlers, or, more
                accurately, from a timer handler.  Not all RCU
                flavors take kindly to this sort of thing.
```

---
title: "The kernel's command-line parameters: netdev="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=netdev%3D,-%5BNET%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: netdev=

```
netdev=         [NET] Network devices parameters
                Format: <irq>,<io>,<mem_start>,<mem_end>,<name>
                Note that mem_start is often overloaded to mean
                something different and driver-specific.
                This usage is only documented in each driver source
                file if at all.
```

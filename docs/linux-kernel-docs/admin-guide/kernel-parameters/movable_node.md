---
title: "The kernel's command-line parameters: movable_node"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=movable_node,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: movable_node

```
movable_node    [KNL,EARLY] Boot-time switch to make hotplugable memory
                NUMA nodes to be movable. This means that the memory
                of such nodes will be usable only for movable
                allocations which rules out almost all kernel
                allocations. Use with caution!
```

---
title: "The kernel's command-line parameters: hashdist="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hashdist%3D,-%5BKNL%2CNUMA%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hashdist=

```
hashdist=       [KNL,NUMA] Large hashes allocated during boot
                are distributed across NUMA nodes.  Defaults on
                for 64-bit NUMA, off otherwise.
                Format: 0 | 1 (for off | on)
```

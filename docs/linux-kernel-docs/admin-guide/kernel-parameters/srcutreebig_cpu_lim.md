---
title: "The kernel's command-line parameters: srcutree.big_cpu_lim"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=srcutree.big_cpu_lim,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: srcutree.big_cpu_lim

```
srcutree.big_cpu_lim [KNL]
                Specifies the number of CPUs constituting a
                large system, such that srcu_struct structures
                should immediately allocate an srcu_node array.
                This kernel-boot parameter defaults to 128,
                but takes effect only when the low-order four
                bits of srcutree.convert_to_big is equal to 3
                (decide at boot).
```

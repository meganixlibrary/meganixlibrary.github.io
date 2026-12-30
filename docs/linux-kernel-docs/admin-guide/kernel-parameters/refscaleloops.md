---
title: "The kernel's command-line parameters: refscale.loops="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=refscale.loops%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: refscale.loops=

```
refscale.loops= [KNL]
                Set the number of loops over the synchronization
                primitive under test.  Increasing this number
                reduces noise due to loop start/end overhead,
                but the default has already reduced the per-pass
                noise to a handful of picoseconds on ca. 2020
                x86 laptops.
```

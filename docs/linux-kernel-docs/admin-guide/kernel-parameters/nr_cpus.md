---
title: "The kernel's command-line parameters: nr_cpus="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nr_cpus%3D,-%5BSMP%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nr_cpus=

```
nr_cpus=        [SMP,EARLY] Maximum number of processors that an SMP kernel
                could support.  nr_cpus=n : n >= 1 limits the kernel to
                support 'n' processors. It could be larger than the
                number of already plugged CPU during bootup, later in
                runtime you can physically add extra cpu until it reaches
                n. So during boot up some boot time memory for per-cpu
                variables need be pre-allocated for later physical cpu
                hot plugging.
```

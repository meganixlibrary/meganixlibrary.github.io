---
title: "The kernel's command-line parameters: clocksource.verify_n_cpus="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=clocksource.verify_n_cpus%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: clocksource.verify_n_cpus=

```
clocksource.verify_n_cpus= [KNL]
                Limit the number of CPUs checked for clocksources
                marked with CLOCK_SOURCE_VERIFY_PERCPU that
                are marked unstable due to excessive skew.
                A negative value says to check all CPUs, while
                zero says not to check any.  Values larger than
                nr_cpu_ids are silently truncated to nr_cpu_ids.
                The actual CPUs are chosen randomly, with
                no replacement if the same CPU is chosen twice.
```

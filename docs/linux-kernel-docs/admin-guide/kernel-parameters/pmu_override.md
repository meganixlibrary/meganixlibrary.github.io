---
title: "The kernel's command-line parameters: pmu_override="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=pmu_override%3D,-%5BPPC%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: pmu_override=

```
pmu_override=   [PPC] Override the PMU.
                This option takes over the PMU facility, so it is no
                longer usable by perf. Setting this option starts the
                PMU counters by setting MMCR0 to 0 (the FC bit is
                cleared). If a number is given, then MMCR1 is set to
                that number, otherwise (e.g., 'pmu_override=on'), MMCR1
                remains 0.
```

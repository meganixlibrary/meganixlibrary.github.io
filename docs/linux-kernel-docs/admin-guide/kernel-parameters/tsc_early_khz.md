---
title: "The kernel's command-line parameters: tsc_early_khz="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=tsc_early_khz%3D,-%5BX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: tsc_early_khz=

```
tsc_early_khz=  [X86,EARLY] Skip early TSC calibration and use the given
                value instead. Useful when the early TSC frequency discovery
                procedure is not reliable, such as on overclocked systems
                with CPUID.16h support and partial CPUID.15h support.
                Format: <unsigned int>
```

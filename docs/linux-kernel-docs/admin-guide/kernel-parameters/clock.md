---
title: "The kernel's command-line parameters: clock="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=clock%3D,-%5BBUGS%3DX86%2D32%2C"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: clock=

```
clock=          [BUGS=X86-32, HW] gettimeofday clocksource override.
                [Deprecated]
                Forces specified clocksource (if available) to be used
                when calculating gettimeofday(). If specified
                clocksource is not available, it defaults to PIT.
                Format: { pit | tsc | cyclone | pmtmr }
```

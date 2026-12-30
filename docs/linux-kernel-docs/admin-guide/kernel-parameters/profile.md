---
title: "The kernel's command-line parameters: profile="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=profile%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: profile=

```
profile=        [KNL] Enable kernel profiling via /proc/profile
                Format: [<profiletype>,]<number>
                Param: <profiletype>: "schedule" or "kvm"
                        [defaults to kernel profiling]
                Param: "schedule" - profile schedule points.
                Param: "kvm" - profile VM exits.
                Param: <number> - step/bucket size as a power of 2 for
                        statistical time based profiling.
```

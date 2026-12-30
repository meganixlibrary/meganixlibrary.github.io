---
title: "The kernel's command-line parameters: cgroup_v1_proc="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=cgroup_v1_proc%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: cgroup_v1_proc=

```
cgroup_v1_proc= [KNL] Show also missing controllers in /proc/cgroups
                Format: { "true" | "false" }
                /proc/cgroups lists only v1 controllers by default.
                This compatibility option enables listing also v2
                controllers (whose v1 code is not compiled!), so that
                semi-legacy software can check this file to decide
                about usage of v2 (sic) controllers.
```

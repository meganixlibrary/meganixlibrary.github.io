---
title: "The kernel's command-line parameters: cgroup_no_v1="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=cgroup_no_v1%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: cgroup_no_v1=

```
cgroup_no_v1=   [KNL] Disable cgroup controllers and named hierarchies in v1
                Format: { { controller | "all" | "named" }
                          [,{ controller | "all" | "named" }...] }
                Like cgroup_disable, but only applies to cgroup v1;
                the blacklisted controllers remain available in cgroup2.
                "all" blacklists all controllers and "named" disables
                named mounts. Specifying both "all" and "named" disables
                all v1 hierarchies.
```

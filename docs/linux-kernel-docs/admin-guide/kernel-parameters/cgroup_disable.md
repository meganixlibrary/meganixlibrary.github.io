---
title: "The kernel's command-line parameters: cgroup_disable="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=cgroup_disable%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: cgroup_disable=

```
cgroup_disable= [KNL] Disable a particular controller or optional feature
                Format: {name of the controller(s) or feature(s) to disable}
                The effects of cgroup_disable=foo are:
                - foo isn't auto-mounted if you mount all cgroups in
                  a single hierarchy
                - foo isn't visible as an individually mountable
                  subsystem
                - if foo is an optional feature then the feature is
                  disabled and corresponding cgroup files are not
                  created
                {Currently only "memory" controller deal with this and
                cut the overhead, others just disable the usage. So
                only cgroup_disable=memory is actually worthy}
                Specifying "pressure" disables per-cgroup pressure
                stall information accounting feature
```

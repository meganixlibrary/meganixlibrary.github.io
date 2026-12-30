---
title: "Control Group v2: Deprecated v1 Core Features"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/cgroup-v2.html#deprecated-v1-core-features"
license: "GPL-2.0-only"
part_of: "admin-guide/cgroup-v2.md"
---

# Control Group v2: Deprecated v1 Core Features

- Multiple hierarchies including named ones are not supported.
- All v1 mount options are not supported.
- The "tasks" file is removed and "cgroup.procs" is not sorted.
- "cgroup.clone_children" is removed.
- /proc/cgroups is meaningless for v2. Use "cgroup.controllers" or "cgroup.stat" files at the root instead.

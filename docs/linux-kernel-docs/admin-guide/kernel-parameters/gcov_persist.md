---
title: "The kernel's command-line parameters: gcov_persist="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=gcov_persist%3D,-%5BGCOV%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: gcov_persist=

```
gcov_persist=   [GCOV] When non-zero (default), profiling data for
                kernel modules is saved and remains accessible via
                debugfs, even when the module is unloaded/reloaded.
                When zero, profiling data is discarded and associated
                debugfs files are removed at module unload time.
```

---
title: "The kernel's command-line parameters: hung_task_panic="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hung_task_panic%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hung_task_panic=

```
hung_task_panic=
                [KNL] Should the hung task detector generate panics.
                Format: 0 | 1

                A value of 1 instructs the kernel to panic when a
                hung task is detected. The default value is controlled
                by the CONFIG_BOOTPARAM_HUNG_TASK_PANIC build-time
                option. The value selected by this boot parameter can
                be changed later by the kernel.hung_task_panic sysctl.
```

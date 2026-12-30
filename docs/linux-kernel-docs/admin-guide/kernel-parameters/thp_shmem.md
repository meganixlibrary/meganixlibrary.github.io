---
title: "The kernel's command-line parameters: thp_shmem="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=thp_shmem%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: thp_shmem=

```
thp_shmem=      [KNL]
                Format: <size>[KMG],<size>[KMG]:<policy>;<size>[KMG]-<size>[KMG]:<policy>
                Control the default policy of each hugepage size for the
                internal shmem mount. <policy> is one of policies available
                for the shmem mount ("always", "inherit", "never", "within_size",
                and "advise").
                It can be used multiple times for multiple shmem THP sizes.
                See Documentation/admin-guide/mm/transhuge.rst for more
                details.
```

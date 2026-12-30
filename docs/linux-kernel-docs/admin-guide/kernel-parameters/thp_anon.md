---
title: "The kernel's command-line parameters: thp_anon="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=thp_anon%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: thp_anon=

```
thp_anon=       [KNL]
                Format: <size>[KMG],<size>[KMG]:<state>;<size>[KMG]-<size>[KMG]:<state>
                state is one of "always", "madvise", "never" or "inherit".
                Control the default behavior of the system with respect
                to anonymous transparent hugepages.
                Can be used multiple times for multiple anon THP sizes.
                See Documentation/admin-guide/mm/transhuge.rst for more
                details.
```

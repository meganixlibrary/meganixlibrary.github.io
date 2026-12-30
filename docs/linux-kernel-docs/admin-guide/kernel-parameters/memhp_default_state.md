---
title: "The kernel's command-line parameters: memhp_default_state="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=memhp_default_state%3Donline%2Foffline%2Fonline_kernel%2Fonline_movable,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: memhp_default_state=

```
memhp_default_state=online/offline/online_kernel/online_movable
                [KNL] Set the initial state for the memory hotplug
                onlining policy. If not specified, the default value is
                set according to the
                CONFIG_MHP_DEFAULT_ONLINE_TYPE kernel config
                options.
                See Documentation/admin-guide/mm/memory-hotplug.rst.
```

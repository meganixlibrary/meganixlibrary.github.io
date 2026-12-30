---
title: "The kernel's command-line parameters: vm_debug="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=vm_debug%5B%3Doptions%5D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: vm_debug=

```
vm_debug[=options]      [KNL] Available with CONFIG_DEBUG_VM=y.
                May slow down system boot speed, especially when
                enabled on systems with a large amount of memory.
                All options are enabled by default, and this
                interface is meant to allow for selectively
                enabling or disabling specific virtual memory
                debugging features.

                Available options are:
                  P     Enable page structure init time poisoning
                  -     Disable all of the above options
```

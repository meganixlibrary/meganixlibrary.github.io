---
title: "The kernel's command-line parameters: stack_guard_gap="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=stack_guard_gap%3D,-%5BMM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: stack_guard_gap=

```
stack_guard_gap=        [MM]
                override the default stack gap protection. The value
                is in page units and it defines how many pages prior
                to (for stacks growing down) resp. after (for stacks
                growing up) the main stack are reserved for no other
                mapping. Default value is 256 pages.
```

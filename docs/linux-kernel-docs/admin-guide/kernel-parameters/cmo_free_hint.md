---
title: "The kernel's command-line parameters: cmo_free_hint="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=cmo_free_hint%3D,-%5BPPC%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: cmo_free_hint=

```
cmo_free_hint=  [PPC] Format: { yes | no }
                Specify whether pages are marked as being inactive
                when they are freed.  This is used in CMO environments
                to determine OS memory pressure for page stealing by
                a hypervisor.
                Default: yes
```

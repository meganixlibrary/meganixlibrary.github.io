---
title: "The kernel's command-line parameters: tsa="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=tsa%3D,-%5BX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: tsa=

```
tsa=            [X86] Control mitigation for Transient Scheduler
                Attacks on AMD CPUs. Search the following in your
                favourite search engine for more details:

                "Technical guidance for mitigating transient scheduler
                attacks".

                off             - disable the mitigation
                on              - enable the mitigation (default)
                user            - mitigate only user/kernel transitions
                vm              - mitigate only guest/host transitions
```

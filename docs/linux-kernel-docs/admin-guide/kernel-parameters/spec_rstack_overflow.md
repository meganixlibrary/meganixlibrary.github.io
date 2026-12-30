---
title: "The kernel's command-line parameters: spec_rstack_overflow="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=spec_rstack_overflow%3D,-%5BX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: spec_rstack_overflow=

```
spec_rstack_overflow=
                [X86,EARLY] Control RAS overflow mitigation on AMD Zen CPUs

                off             - Disable mitigation
                microcode       - Enable microcode mitigation only
                safe-ret        - Enable sw-only safe RET mitigation (default)
                ibpb            - Enable mitigation by issuing IBPB on
                                  kernel entry
                ibpb-vmexit     - Issue IBPB only on VMEXIT
                                  (cloud-specific mitigation)
```

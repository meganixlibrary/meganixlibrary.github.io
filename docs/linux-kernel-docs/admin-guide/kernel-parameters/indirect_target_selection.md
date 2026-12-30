---
title: "The kernel's command-line parameters: indirect_target_selection="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=indirect_target_selection%3D,-%5BX86%2CIntel%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: indirect_target_selection=

```
indirect_target_selection= [X86,Intel] Mitigation control for Indirect
                Target Selection(ITS) bug in Intel CPUs. Updated
                microcode is also required for a fix in IBPB.

                on:     Enable mitigation (default).
                off:    Disable mitigation.
                force:  Force the ITS bug and deploy default
                        mitigation.
                vmexit: Only deploy mitigation if CPU is affected by
                        guest/host isolation part of ITS.
                stuff:  Deploy RSB-fill mitigation when retpoline is
                        also deployed. Otherwise, deploy the default
                        mitigation.

                For details see:
                Documentation/admin-guide/hw-vuln/indirect-target-selection.rst
```

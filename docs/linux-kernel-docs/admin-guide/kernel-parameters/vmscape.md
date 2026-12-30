---
title: "The kernel's command-line parameters: vmscape="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=vmscape%3D,-%5BX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: vmscape=

```
vmscape=        [X86] Controls mitigation for VMscape attacks.
                VMscape attacks can leak information from a userspace
                hypervisor to a guest via speculative side-channels.

                off             - disable the mitigation
                ibpb            - use Indirect Branch Prediction Barrier
                                  (IBPB) mitigation (default)
                force           - force vulnerability detection even on
                                  unaffected processors
```

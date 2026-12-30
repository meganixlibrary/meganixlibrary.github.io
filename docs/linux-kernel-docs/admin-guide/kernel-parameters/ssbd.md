---
title: "The kernel's command-line parameters: ssbd="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ssbd%3D,-%5BARM64%2CHW%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ssbd=

```
ssbd=           [ARM64,HW,EARLY]
                Speculative Store Bypass Disable control

                On CPUs that are vulnerable to the Speculative
                Store Bypass vulnerability and offer a
                firmware based mitigation, this parameter
                indicates how the mitigation should be used:

                force-on:  Unconditionally enable mitigation for
                           for both kernel and userspace
                force-off: Unconditionally disable mitigation for
                           for both kernel and userspace
                kernel:    Always enable mitigation in the
                           kernel, and offer a prctl interface
                           to allow userspace to register its
                           interest in being mitigated too.
```

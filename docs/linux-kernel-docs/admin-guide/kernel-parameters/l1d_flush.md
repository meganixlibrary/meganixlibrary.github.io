---
title: "The kernel's command-line parameters: l1d_flush="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=l1d_flush%3D,-%5BX86%2CINTEL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: l1d_flush=

```
l1d_flush=      [X86,INTEL,EARLY]
                Control mitigation for L1D based snooping vulnerability.

                Certain CPUs are vulnerable to an exploit against CPU
                internal buffers which can forward information to a
                disclosure gadget under certain conditions.

                In vulnerable processors, the speculatively
                forwarded data can be used in a cache side channel
                attack, to access data to which the attacker does
                not have direct access.

                This parameter controls the mitigation. The
                options are:

                on         - enable the interface for the mitigation
```

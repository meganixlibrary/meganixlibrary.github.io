---
title: "The kernel's command-line parameters: strict_sas_size="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=strict_sas_size%3D,-%5BX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: strict_sas_size=

```
strict_sas_size=
                [X86]
                Format: <bool>
                Enable or disable strict sigaltstack size checks
                against the required signal frame size which
                depends on the supported FPU features. This can
                be used to filter out binaries which have
                not yet been made aware of AT_MINSIGSTKSZ.
```

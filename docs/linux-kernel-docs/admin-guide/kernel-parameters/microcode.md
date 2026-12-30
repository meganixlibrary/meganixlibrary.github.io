---
title: "The kernel's command-line parameters: microcode="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=microcode%3D,-%5BX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: microcode=

```
microcode=      [X86] Control the behavior of the microcode loader.
                Available options, comma separated:

                base_rev=X - with <X> with format: <u32>
                Set the base microcode revision of each thread when in
                debug mode.

                dis_ucode_ldr: disable the microcode loader

                force_minrev:
                Enable or disable the microcode minimal revision
                enforcement for the runtime microcode loader.
```

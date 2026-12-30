---
title: "The kernel's command-line parameters: hpet="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hpet%3D,-%5BX86%2D32%2CHPET%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hpet=

```
hpet=           [X86-32,HPET] option to control HPET usage
                Format: { enable (default) | disable | force |
                        verbose }
                disable: disable HPET and use PIT instead
                force: allow force enabled of undocumented chips (ICH4,
                        VIA, nVidia)
                verbose: show contents of HPET registers during setup
```

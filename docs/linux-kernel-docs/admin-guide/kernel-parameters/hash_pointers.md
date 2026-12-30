---
title: "The kernel's command-line parameters: hash_pointers="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hash_pointers%3D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hash_pointers=

```
hash_pointers=
                [KNL,EARLY]
                By default, when pointers are printed to the console
                or buffers via the %p format string, that pointer is
                "hashed", i.e. obscured by hashing the pointer value.
                This is a security feature that hides actual kernel
                addresses from unprivileged users, but it also makes
                debugging the kernel more difficult since unequal
                pointers can no longer be compared. The choices are:
                Format: { auto | always | never }
                Default: auto

                auto   - Hash pointers unless slab_debug is enabled.
                always - Always hash pointers (even if slab_debug is
                         enabled).
                never  - Never hash pointers. This option should only
                         be specified when debugging the kernel. Do
                         not use on production kernels. The boot
                         param "no_hash_pointers" is an alias for
                         this mode.
```

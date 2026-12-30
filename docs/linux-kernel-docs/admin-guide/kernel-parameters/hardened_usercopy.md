---
title: "The kernel's command-line parameters: hardened_usercopy="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hardened_usercopy%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hardened_usercopy=

```
hardened_usercopy=
                [KNL] Under CONFIG_HARDENED_USERCOPY, whether
                hardening is enabled for this boot. Hardened
                usercopy checking is used to protect the kernel
                from reading or writing beyond known memory
                allocation boundaries as a proactive defense
                against bounds-checking flaws in the kernel's
                copy_to_user()/copy_from_user() interface.
                The default is determined by
                CONFIG_HARDENED_USERCOPY_DEFAULT_ON.
        on      Perform hardened usercopy checks.
        off     Disable hardened usercopy checks.
```

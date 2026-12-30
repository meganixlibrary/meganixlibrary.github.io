---
title: "The kernel's command-line parameters: softlockup_panic="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=softlockup_panic%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: softlockup_panic=

```
softlockup_panic=
                [KNL] Should the soft-lockup detector generate panics.
                Format: 0 | 1

                A value of 1 instructs the soft-lockup detector
                to panic the machine when a soft-lockup occurs. It is
                also controlled by the kernel.softlockup_panic sysctl
                and CONFIG_BOOTPARAM_SOFTLOCKUP_PANIC, which is the
                respective build-time switch to that functionality.
```

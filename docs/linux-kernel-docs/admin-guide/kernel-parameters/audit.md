---
title: "The kernel's command-line parameters: audit="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=audit%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: audit=

```
audit=          [KNL] Enable the audit sub-system
                Format: { "0" | "1" | "off" | "on" }
                0 | off - kernel audit is disabled and can not be
                    enabled until the next reboot
                unset - kernel audit is initialized but disabled and
                    will be fully enabled by the userspace auditd.
                1 | on - kernel audit is initialized and partially
                    enabled, storing at most audit_backlog_limit
                    messages in RAM until it is fully enabled by the
                    userspace auditd.
                Default: unset
```

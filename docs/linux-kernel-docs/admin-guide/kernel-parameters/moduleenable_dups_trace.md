---
title: "The kernel's command-line parameters: module.enable_dups_trace"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=module.enable_dups_trace,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: module.enable_dups_trace

```
module.enable_dups_trace
                [KNL] When CONFIG_MODULE_DEBUG_AUTOLOAD_DUPS is set,
                this means that duplicate request_module() calls will
                trigger a WARN_ON() instead of a pr_warn(). Note that
                if MODULE_DEBUG_AUTOLOAD_DUPS_TRACE is set, WARN_ON()s
                will always be issued and this option does nothing.
```

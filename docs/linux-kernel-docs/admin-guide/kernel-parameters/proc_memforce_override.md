---
title: "The kernel's command-line parameters: proc_mem.force_override="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=proc_mem.force_override%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: proc_mem.force_override=

```
proc_mem.force_override= [KNL]
                Format: {always | ptrace | never}
                Traditionally /proc/pid/mem allows memory permissions to be
                overridden without restrictions. This option may be set to
                restrict that. Can be one of:
                - 'always': traditional behavior always allows mem overrides.
                - 'ptrace': only allow mem overrides for active ptracers.
                - 'never':  never allow mem overrides.
                If not specified, default is the CONFIG_PROC_MEM_* choice.
```

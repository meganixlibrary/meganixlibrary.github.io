---
title: "The kernel's command-line parameters: printk.debug_non_panic_cpus="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=printk.debug_non_panic_cpus%3D,-Allows"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: printk.debug_non_panic_cpus=

```
printk.debug_non_panic_cpus=
                Allows storing messages from non-panic CPUs into
                the printk log buffer during panic(). They are
                flushed to consoles by the panic-CPU on
                a best-effort basis.
                Format: <bool> (1/Y/y=enable, 0/N/n=disable)
                Default: disabled
```

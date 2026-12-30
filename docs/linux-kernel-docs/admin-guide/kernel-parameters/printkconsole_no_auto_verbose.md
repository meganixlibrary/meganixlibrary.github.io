---
title: "The kernel's command-line parameters: printk.console_no_auto_verbose="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=printk.console_no_auto_verbose%3D,-Disable"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: printk.console_no_auto_verbose=

```
printk.console_no_auto_verbose=
                Disable console loglevel raise on oops, panic
                or lockdep-detected issues (only if lock debug is on).
                With an exception to setups with low baudrate on
                serial console, keeping this 0 is a good choice
                in order to provide more debug information.
                Format: <bool>
                default: 0 (auto_verbose is enabled)
```

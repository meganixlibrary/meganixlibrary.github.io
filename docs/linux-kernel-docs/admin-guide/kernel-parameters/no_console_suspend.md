---
title: "The kernel's command-line parameters: no_console_suspend"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=no_console_suspend,-%5BHW%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: no_console_suspend

```
no_console_suspend
                [HW] Never suspend the console
                Disable suspending of consoles during suspend and
                hibernate operations.  Once disabled, debugging
                messages can reach various consoles while the rest
                of the system is being put to sleep (ie, while
                debugging driver suspend/resume hooks).  This may
                not work reliably with all consoles, but is known
                to work with serial and VGA consoles.
                To facilitate more flexible debugging, we also add
                console_suspend, a printk module parameter to control
                it. Users could use console_suspend (usually
                /sys/module/printk/parameters/console_suspend) to
                turn on/off it dynamically.
```

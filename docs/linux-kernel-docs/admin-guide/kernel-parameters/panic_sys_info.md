---
title: "The kernel's command-line parameters: panic_sys_info="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=panic_sys_info%3D,-A"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: panic_sys_info=

```
panic_sys_info= A comma separated list of extra information to be dumped
                on panic.
                Format: val[,val...]
                Where @val can be any of the following:

                tasks:          print all tasks info
                mem:            print system memory info
                timers:         print timers info
                locks:          print locks info if CONFIG_LOCKDEP is on
                ftrace:         print ftrace buffer
                all_bt:         print all CPUs backtrace (if available in the arch)
                blocked_tasks:  print only tasks in uninterruptible (blocked) state

                This is a human readable alternative to the 'panic_print' option.
```

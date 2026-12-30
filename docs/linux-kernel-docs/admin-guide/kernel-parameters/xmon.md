---
title: "The kernel's command-line parameters: xmon"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=xmon,-%5BPPC%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: xmon

```
xmon            [PPC,EARLY]
                Format: { early | on | rw | ro | off }
                Controls if xmon debugger is enabled. Default is off.
                Passing only "xmon" is equivalent to "xmon=early".
                early   Call xmon as early as possible on boot; xmon
                        debugger is called from setup_arch().
                on      xmon debugger hooks will be installed so xmon
                        is only called on a kernel crash. Default mode,
                        i.e. either "ro" or "rw" mode, is controlled
                        with CONFIG_XMON_DEFAULT_RO_MODE.
                rw      xmon debugger hooks will be installed so xmon
                        is called only on a kernel crash, mode is write,
                        meaning SPR registers, memory and, other data
                        can be written using xmon commands.
                ro      same as "rw" option above but SPR registers,
                        memory, and other data can't be written using
                        xmon commands.
                off     xmon is disabled.
```

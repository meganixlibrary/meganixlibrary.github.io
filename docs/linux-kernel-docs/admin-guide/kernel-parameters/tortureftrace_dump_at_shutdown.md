---
title: "The kernel's command-line parameters: torture.ftrace_dump_at_shutdown="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=torture.ftrace_dump_at_shutdown%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: torture.ftrace_dump_at_shutdown=

```
torture.ftrace_dump_at_shutdown= [KNL]
                Dump the ftrace buffer at torture-test shutdown,
                even if there were no errors.  This can be a
                very costly operation when many torture tests
                are running concurrently, especially on systems
                with rotating-rust storage.
```

---
title: "The kernel's command-line parameters: alloc_snapshot"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=alloc_snapshot,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: alloc_snapshot

```
alloc_snapshot  [FTRACE]
                Allocate the ftrace snapshot buffer on boot up when the
                main buffer is allocated. This is handy if debugging
                and you need to use tracing_snapshot() on boot up, and
                do not want to use tracing_snapshot_alloc() as it needs
                to be done where GFP_KERNEL allocations are allowed.
```

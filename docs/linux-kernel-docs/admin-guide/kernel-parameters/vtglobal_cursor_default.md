---
title: "The kernel's command-line parameters: vt.global_cursor_default="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=vt.global_cursor_default%3D,-%5BVT%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: vt.global_cursor_default=

```
vt.global_cursor_default=
                [VT]
                Format=<-1|0|1>
                Set system-wide default for whether a cursor
                is shown on new VTs. Default is -1,
                i.e. cursors will be created by default unless
                overridden by individual drivers. 0 will hide
                cursors, 1 will display them.
```

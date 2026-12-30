---
title: "The kernel's command-line parameters: locktorture.nested_locks="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=locktorture.nested_locks%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: locktorture.nested_locks=

```
locktorture.nested_locks= [KNL]
                Specify the maximum lock nesting depth that
                locktorture is to exercise, up to a limit of 8
                (MAX_NESTED_LOCKS).  Specify zero to disable.
                Note that this parameter is ineffective on types
                of locks that do not support nested acquisition.
```

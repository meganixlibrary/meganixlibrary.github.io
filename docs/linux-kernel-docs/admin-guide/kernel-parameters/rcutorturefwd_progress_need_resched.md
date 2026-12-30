---
title: "The kernel's command-line parameters: rcutorture.fwd_progress_need_resched="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.fwd_progress_need_resched%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.fwd_progress_need_resched=

```
rcutorture.fwd_progress_need_resched= [KNL]
                Enclose cond_resched() calls within checks for
                need_resched() during tight-loop forward-progress
                testing.
```

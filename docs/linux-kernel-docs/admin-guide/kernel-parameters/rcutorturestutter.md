---
title: "The kernel's command-line parameters: rcutorture.stutter="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.stutter%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.stutter=

```
rcutorture.stutter= [KNL]
                Time (s) to stutter testing, for example, specifying
                five seconds causes the test to run for five seconds,
                wait for five seconds, and so on.  This tests RCU's
                ability to transition abruptly to and from idle.
```

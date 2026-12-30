---
title: "The kernel's command-line parameters: rcutorture.gp_sync="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.gp_sync%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.gp_sync=

```
rcutorture.gp_sync= [KNL]
                Use normal (non-expedited) synchronous
                update-side primitives, if available.  If all
                of rcutorture.gp_cond=, rcutorture.gp_exp=,
                rcutorture.gp_normal=, and rcutorture.gp_sync=
                are zero, rcutorture acts as if is interpreted
                they are all non-zero.
```

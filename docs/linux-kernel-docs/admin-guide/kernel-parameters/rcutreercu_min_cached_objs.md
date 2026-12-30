---
title: "The kernel's command-line parameters: rcutree.rcu_min_cached_objs="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.rcu_min_cached_objs%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.rcu_min_cached_objs=

```
rcutree.rcu_min_cached_objs= [KNL]
                Minimum number of objects which are cached and
                maintained per one CPU. Object size is equal
                to PAGE_SIZE. The cache allows to reduce the
                pressure to page allocator, also it makes the
                whole algorithm to behave better in low memory
                condition.
```

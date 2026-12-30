---
title: "The kernel's command-line parameters: locktorture.rt_boost_factor="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=locktorture.rt_boost_factor%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: locktorture.rt_boost_factor=

```
locktorture.rt_boost_factor= [KNL]
                Number that determines how often and for how
                long priority boosting is exercised.  This is
                scaled down by the number of writers, so that the
                number of boosts per unit time remains roughly
                constant as the number of writers increases.
                On the other hand, the duration of each boost
                increases with the number of writers.
```

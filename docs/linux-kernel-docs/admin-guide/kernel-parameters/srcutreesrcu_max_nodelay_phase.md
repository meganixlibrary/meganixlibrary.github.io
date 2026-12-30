---
title: "The kernel's command-line parameters: srcutree.srcu_max_nodelay_phase"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=srcutree.srcu_max_nodelay_phase,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: srcutree.srcu_max_nodelay_phase

```
srcutree.srcu_max_nodelay_phase [KNL]
                Specifies the per-grace-period phase, number of
                non-sleeping polls of readers. Beyond this limit,
                grace period worker thread will be rescheduled
                with a sleep delay of one jiffy, between each
                rescan of the readers, for a grace period phase.
```

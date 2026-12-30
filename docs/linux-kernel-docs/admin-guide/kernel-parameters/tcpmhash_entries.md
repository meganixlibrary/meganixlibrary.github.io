---
title: "The kernel's command-line parameters: tcpmhash_entries="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=tcpmhash_entries%3D,-%5BKNL%2CNET%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: tcpmhash_entries=

```
tcpmhash_entries= [KNL,NET]
                Set the number of tcp_metrics_hash slots.
                Default value is 8192 or 16384 depending on total
                ram pages. This is used to specify the TCP metrics
                cache size. See Documentation/networking/ip-sysctl.rst
                "tcp_no_metrics_save" section for more details.
```

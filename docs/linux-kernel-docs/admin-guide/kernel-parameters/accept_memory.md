---
title: "The kernel's command-line parameters: accept_memory="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=accept_memory%3D,-%5BMM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: accept_memory=

```
accept_memory=  [MM]
                Format: { eager | lazy }
                default: lazy
                By default, unaccepted memory is accepted lazily to
                avoid prolonged boot times. The lazy option will add
                some runtime overhead until all memory is eventually
                accepted. In most cases the overhead is negligible.
                For some workloads or for debugging purposes
                accept_memory=eager can be used to accept all memory
                at once during boot.
```

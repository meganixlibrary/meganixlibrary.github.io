---
title: "The kernel's command-line parameters: cachesize="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=cachesize%3D,-%5BBUGS%3DX86%2D32%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: cachesize=

```
cachesize=      [BUGS=X86-32] Override level 2 CPU cache size detection.
                Sometimes CPU hardware bugs make them report the cache
                size incorrectly. The kernel will attempt work arounds
                to fix known problems, but for some CPUs it is not
                possible to determine what the correct size should be.
                This option provides an override for these situations.
```

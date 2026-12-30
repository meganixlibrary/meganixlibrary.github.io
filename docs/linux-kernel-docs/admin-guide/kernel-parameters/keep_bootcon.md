---
title: "The kernel's command-line parameters: keep_bootcon"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=keep_bootcon,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: keep_bootcon

```
keep_bootcon    [KNL,EARLY]
                Do not unregister boot console at start. This is only
                useful for debugging when something happens in the window
                between unregistering the boot console and initializing
                the real console.
```

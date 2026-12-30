---
title: "The kernel's command-line parameters: driver_async_probe="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=driver_async_probe%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: driver_async_probe=

```
driver_async_probe=  [KNL]
                List of driver names to be probed asynchronously. *
                matches with all driver names. If * is specified, the
                rest of the listed driver names are those that will NOT
                match the *.
                Format: <driver_name1>,<driver_name2>...
```

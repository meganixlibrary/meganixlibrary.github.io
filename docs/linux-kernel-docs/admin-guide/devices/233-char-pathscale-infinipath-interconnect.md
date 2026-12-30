---
title: "Linux allocated devices (4.x+ version): 233 char: PathScale InfiniPath interconnect"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=233%20char,-PathScale"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 233 char: PathScale InfiniPath interconnect

```
233 char       PathScale InfiniPath interconnect
               0 = /dev/ipath        Primary device for programs (any unit)
               1 = /dev/ipath0       Access specifically to unit 0
               2 = /dev/ipath1       Access specifically to unit 1
                 ...
               4 = /dev/ipath3       Access specifically to unit 3
               129 = /dev/ipath_sma    Device used by Subnet Management Agent
               130 = /dev/ipath_diag   Device used by diagnostics programs
```

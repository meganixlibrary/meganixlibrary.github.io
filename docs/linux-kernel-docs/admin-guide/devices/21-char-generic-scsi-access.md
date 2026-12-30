---
title: "Linux allocated devices (4.x+ version): 21 char: Generic SCSI access"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=21%20char,-Generic"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 21 char: Generic SCSI access

```
21 char       Generic SCSI access
                0 = /dev/sg0          First generic SCSI device
                1 = /dev/sg1          Second generic SCSI device
                  ...

              Most distributions name these /dev/sga, /dev/sgb...;
              this sets an unnecessary limit of 26 SCSI devices in
              the system and is counter to standard Linux
              device-naming practice.
```

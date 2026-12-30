---
title: "Linux allocated devices (4.x+ version): 45 block: Parallel port IDE disk devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=45%20block,-Parallel"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 45 block: Parallel port IDE disk devices

```
45 block      Parallel port IDE disk devices
                0 = /dev/pda          First parallel port IDE disk
               16 = /dev/pdb          Second parallel port IDE disk
               32 = /dev/pdc          Third parallel port IDE disk
               48 = /dev/pdd          Fourth parallel port IDE disk

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the partition
              limit is 15 rather than 63 per disk.
```
